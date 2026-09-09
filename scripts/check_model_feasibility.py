"""Offline, synthetic model engineering check; not an EI/EU research experiment.

The positions/vectors inspected here do not freeze the research extraction protocol.
No dataset, probe training, recovery action or model-quality comparison is run.
"""

import argparse
import gc
import hashlib
import importlib.metadata
import json
import os
import subprocess
import threading
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class UsageSampler:
    """Sample process RAM and whole-device memory; not a precise allocator trace."""

    def __init__(self):
        self.stop_event = threading.Event()
        self.ram_peak = 0
        self.device_peak_mib = 0
        self.samples = 0

    def run(self):
        import psutil
        process = psutil.Process()
        while not self.stop_event.is_set():
            self.ram_peak = max(self.ram_peak, process.memory_info().rss)
            try:
                snapshot = subprocess.run(
                    ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                    capture_output=True, text=True, check=True, timeout=5,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                )
                self.device_peak_mib = max(self.device_peak_mib, int(snapshot.stdout.splitlines()[0]))
                self.samples += 1
            except (ValueError, subprocess.SubprocessError, OSError):
                pass
            self.stop_event.wait(0.5)

    def start(self):
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def stop(self):
        self.stop_event.set()
        self.thread.join(timeout=6)

    def summary(self):
        return {"sampled_process_rss_peak_bytes": self.ram_peak,
                "sampled_whole_device_peak_mib": self.device_peak_mib,
                "device_samples": self.samples,
                "note": "Sampled approximately every 0.5s plus command time; whole-device usage includes other apps."}


def make_input(tokenizer, target):
    def encode(repetitions):
        context = "[1] In this fictional record, Mira was born in Luma.\n[2] Irrelevant filler:" + " neutral" * repetitions
        messages = [
            {"role": "system", "content": "Answer using only the supplied context. Return the place name only."},
            {"role": "user", "content": context + "\nQuestion: Where was Mira born?"},
        ]
        text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        return tokenizer(text, add_special_tokens=False, return_tensors="pt"), text

    low, high = 0, target * 2
    best = None
    while low <= high:
        middle = (low + high) // 2
        encoded, text = encode(middle)
        count = encoded["input_ids"].shape[1]
        if count <= target:
            best = (encoded, text)
            low = middle + 1
        else:
            high = middle - 1
    if best is None:
        raise ValueError("Target is too short to retain the complete synthetic prompt.")
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/local_model_smoke.json"))
    parser.add_argument("--download-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--artifacts", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    args.config = args.config if args.config.is_absolute() else root / args.config
    args.download_manifest = (args.download_manifest if args.download_manifest.is_absolute()
                              else root / args.download_manifest)
    args.output = args.output if args.output.is_absolute() else root / args.output
    args.artifacts = args.artifacts if args.artifacts.is_absolute() else root / args.artifacts
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    os.environ.setdefault("HF_HOME", str(root / "models/hf-cache"))
    config = json.loads(args.config.read_text(encoding="utf-8"))
    report = {"started_at_utc": datetime.now(timezone.utc).isoformat(),
              "purpose": "Engineering-only synthetic smoke check; no EI/EU labels or formal samples",
              "status": "failed", "configuration": config, "cases": [],
              "source_sha256": {str(p.relative_to(root)): sha256(p) for p in
                                [Path(__file__), root/"pyproject.toml", root/"uv.lock", args.config.resolve(), args.download_manifest.resolve()]}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.artifacts.mkdir(parents=True, exist_ok=True)

    def save():
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    sampler = UsageSampler()
    stage = "verify_download_manifest"
    try:
        manifest = json.loads(args.download_manifest.read_text(encoding="utf-8"))
        assert manifest["status"] == "downloaded_and_hash_verified"
        assert manifest["revision"] == config["revision"] and manifest["model_id"] == config["model_id"]
        local_model = root / config["local_dir"]
        for entry in manifest["files"]:
            assert (local_model/entry["name"]).stat().st_size == entry["size"]

        stage = "imports"
        import torch
        from safetensors.torch import save_file, load_file
        from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig, GenerationConfig
        report["packages"] = {n: importlib.metadata.version(n) for n in
                              ["torch", "transformers", "accelerate", "bitsandbytes", "safetensors"]}
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA unavailable.")
        torch.manual_seed(config["seed"])
        torch.cuda.manual_seed_all(config["seed"])
        report["gpu"] = torch.cuda.get_device_name(0)
        report["total_vram_bytes"] = torch.cuda.get_device_properties(0).total_memory
        sampler.start()
        torch.cuda.reset_peak_memory_stats()
        stage = "load_model"
        print(json.dumps({"event": stage}), flush=True)
        start = time.perf_counter()
        tokenizer = AutoTokenizer.from_pretrained(local_model, local_files_only=True, trust_remote_code=False)
        quantization = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16,
        )
        model = AutoModelForCausalLM.from_pretrained(
            local_model, local_files_only=True, trust_remote_code=False,
            use_safetensors=True, dtype=torch.float16,
            quantization_config=quantization, device_map=config["device_map"],
            attn_implementation=config["attention_implementation"],
        ).eval()
        model.requires_grad_(False)
        torch.cuda.synchronize()
        devices = sorted({str(p.device) for p in model.parameters()})
        if any(not device.startswith("cuda") for device in devices):
            raise RuntimeError(f"Unexpected offload: {devices}")
        hf_device_map = getattr(model, "hf_device_map", None)
        report["load"] = {"seconds": time.perf_counter()-start, "parameter_devices": devices,
                          "hf_device_map": ({k:str(v) for k,v in hf_device_map.items()}
                                            if hf_device_map is not None else None),
                          "hf_device_map_note": (None if hf_device_map is not None else
                                                 "Attribute not exposed by this Transformers model instance; parameter_devices was checked directly."),
                          "is_loaded_in_4bit": getattr(model,"is_loaded_in_4bit",False),
                          "model_memory_footprint_bytes": model.get_memory_footprint(),
                          "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
                          "peak_reserved_bytes": torch.cuda.max_memory_reserved()}
        print(json.dumps({"event": "model_loaded", **report["load"]}), flush=True)
        save()
        eos_ids = model.generation_config.eos_token_id
        eos_ids = [eos_ids] if isinstance(eos_ids,int) else eos_ids
        decoding = GenerationConfig(
            **config["decoding"], max_new_tokens=config["max_new_tokens"],
            eos_token_id=eos_ids, pad_token_id=tokenizer.pad_token_id,
            bos_token_id=model.generation_config.bos_token_id, use_cache=True,
        )
        report["effective_generation_config"] = decoding.to_dict()
        with torch.inference_mode():
            for target in config["input_token_targets"]:
                stage = f"generate_{target}"
                gc.collect()
                torch.cuda.empty_cache()
                torch.cuda.reset_peak_memory_stats()
                inputs_cpu, prompt = make_input(tokenizer, target)
                inputs = {key:value.to("cuda") for key,value in inputs_cpu.items()}
                input_length = inputs["input_ids"].shape[1]
                started = time.perf_counter()
                sequence = model.generate(**inputs, generation_config=decoding, logits_to_keep=1)
                torch.cuda.synchronize()
                generation_seconds = time.perf_counter()-started
                ids = sequence[0].tolist()
                answer_ids = ids[input_length:]
                case = {"target_input_tokens":target, "actual_input_tokens":input_length,
                        "generated_token_ids":answer_ids, "generated_tokens":len(answer_ids),
                        "output_text":tokenizer.decode(answer_ids,skip_special_tokens=True),
                        "generation_seconds":generation_seconds,
                        "ended_with_eos":bool(answer_ids and answer_ids[-1] in eos_ids),
                        "hit_generation_limit":len(answer_ids)>=config["max_new_tokens"],
                        "generation_peak_allocated_bytes":torch.cuda.max_memory_allocated(),
                        "generation_peak_reserved_bytes":torch.cuda.max_memory_reserved()}
                report["cases"].append(case)
                save()
                stage = f"hidden_states_{target}"
                torch.cuda.reset_peak_memory_stats()
                started = time.perf_counter()
                backbone = model.model(input_ids=sequence, attention_mask=torch.ones_like(sequence),
                                       output_hidden_states=True, use_cache=False, return_dict=True)
                torch.cuda.synchronize()
                hidden = backbone.hidden_states
                expected_shape = (1,len(ids),model.config.hidden_size)
                if len(hidden)!=model.config.num_hidden_layers+1 or any(tuple(h.shape)!=expected_shape for h in hidden):
                    raise RuntimeError("Unexpected hidden-state tuple count/shape.")
                if not all(torch.isfinite(h).all().item() for h in hidden):
                    raise RuntimeError("Non-finite hidden states.")
                nonterminal = [input_length+i for i,t in enumerate(answer_ids) if t not in set(eos_ids+[tokenizer.pad_token_id])]
                if not nonterminal:
                    raise RuntimeError("No nonterminal answer token; cannot check vector extraction.")
                vectors = {
                    "last_input_position":torch.stack([h[0,input_length-1].cpu() for h in hidden]),
                    "generated_nonterminal_mean":torch.stack([h[0,nonterminal].float().mean(0).half().cpu() for h in hidden]),
                    "last_nonterminal_position":torch.stack([h[0,nonterminal[-1]].cpu() for h in hidden]),
                    "last_generated_position":torch.stack([h[0,-1].cpu() for h in hidden]),
                }
                vector_path = args.artifacts/f"vectors-{target}.safetensors"
                save_file(vectors,str(vector_path))
                reloaded = load_file(str(vector_path))
                if any(not torch.equal(vectors[k],reloaded[k]) for k in vectors):
                    raise RuntimeError("Saved-vector round-trip mismatch.")
                token_path = args.artifacts/f"tokens-{target}.json"
                token_path.write_text(json.dumps({"prompt":prompt,"full_token_ids":ids,
                                                  "input_length":input_length,"nonterminal_positions":nonterminal},indent=2)+"\n",encoding="utf-8")
                case["hidden_state_check"] = {
                    "seconds_including_reduction_and_save":time.perf_counter()-started,
                    "tuple_length":len(hidden),"tensor_shape":list(expected_shape),
                    "dtype":str(hidden[0].dtype),"all_finite":True,
                    "index_zero_matches_embedding":torch.equal(hidden[0],model.model.embed_tokens(sequence)),
                    "last_index_matches_last_hidden_state":torch.equal(hidden[-1],backbone.last_hidden_state),
                    "last_input_token":tokenizer.convert_ids_to_tokens(ids[input_length-1]),
                    "last_generated_token":tokenizer.convert_ids_to_tokens(ids[-1]),
                    "nonterminal_answer_tokens":len(nonterminal),
                    "vector_shape":list(vectors["last_input_position"].shape),
                    "saved_vectors":str(vector_path.relative_to(root)),"saved_bytes":vector_path.stat().st_size,
                    "saved_sha256":sha256(vector_path),"tokens_sha256":sha256(token_path),
                    "token_file":str(token_path.relative_to(root)),"round_trip_equal":True,
                    "peak_allocated_bytes":torch.cuda.max_memory_allocated(),
                    "peak_reserved_bytes":torch.cuda.max_memory_reserved(),
                    "caution":"Returned indices and token positions are observations, not the formal research protocol. Full-forward extraction has not been equated to cached generation states."
                }
                case["status"] = "passed"
                print(json.dumps({"event":"case_passed","input_tokens":input_length,
                                  "output":case["output_text"],"states":len(hidden),
                                  "peak_reserved_gib":torch.cuda.max_memory_reserved()/2**30}),flush=True)
                save()
                del hidden,backbone,vectors,reloaded,sequence,inputs,inputs_cpu
        report["status"] = "passed"
        report["limitations"] = [
            "Three synthetic supported-context checks; no EI/EU or benchmark evaluation.",
            "Greedy used only for smoke checks; no greedy-versus-sampling suitability comparison.",
            "No guarantee for longer answers/contexts, larger batches, or formal extraction semantics.",
            "No training, causal interpretation, recovery evaluation or final research protocol freeze.",
        ]
    except Exception as error:
        report["failed_stage"] = stage
        report["error"] = f"{type(error).__name__}: {error}"
        report["traceback"] = traceback.format_exc()
        print(json.dumps({"event":"check_failed","stage":stage,"error":report["error"]}),flush=True)
    finally:
        if hasattr(sampler,"thread"):
            sampler.stop()
        report["usage_samples"] = sampler.summary()
        report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        save()
    return 0 if report["status"]=="passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
