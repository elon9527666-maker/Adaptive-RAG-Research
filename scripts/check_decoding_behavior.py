"""Offline synthetic greedy-versus-sampling behavior check.

This is not the proposal's formal decoding preflight: it uses only fictional
engineering prompts and does not define A(q,y), acceptance criteria, or the
decoding configuration for formal EI/EU sample generation.
"""

import argparse
import gc
import hashlib
import importlib.metadata
import json
import os
import re
import time
import traceback
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def normalize_engineering_reference(text):
    """Minimal diagnostic normalization; explicitly not the formal A(q,y)."""
    value = " ".join(text.strip().casefold().split())
    return re.sub(r"^[\"']|[\"'.,;:!?]+$", "", value)


def has_repeated_ngram(token_ids, n=3):
    if len(token_ids) < n * 2:
        return False
    ngrams = [tuple(token_ids[index : index + n]) for index in range(len(token_ids) - n + 1)]
    return len(ngrams) != len(set(ngrams))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-config", type=Path, default=Path("configs/local_model_smoke.json"))
    parser.add_argument(
        "--check-config", type=Path, default=Path("configs/synthetic_decoding_check.json")
    )
    parser.add_argument("--download-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    for attribute in ["model_config", "check_config", "download_manifest", "output"]:
        path = getattr(args, attribute)
        setattr(args, attribute, path if path.is_absolute() else root / path)

    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    os.environ.setdefault("HF_HOME", str(root / "models/hf-cache"))
    model_config = json.loads(args.model_config.read_text(encoding="utf-8"))
    check_config = json.loads(args.check_config.read_text(encoding="utf-8"))
    source_paths = [
        Path(__file__).resolve(),
        root / "pyproject.toml",
        root / "uv.lock",
        args.model_config.resolve(),
        args.check_config.resolve(),
        args.download_manifest.resolve(),
    ]
    report = {
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": check_config["purpose"],
        "status": "failed",
        "model_configuration": model_config,
        "check_configuration": check_config,
        "source_sha256": {
            str(path.relative_to(root)): sha256(path) for path in source_paths
        },
        "runs": [],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def save():
        args.output.write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    stage = "verify_download_manifest"
    try:
        manifest = json.loads(args.download_manifest.read_text(encoding="utf-8"))
        if manifest["status"] != "downloaded_and_hash_verified":
            raise RuntimeError("Download manifest is not verified.")
        if (
            manifest["revision"] != model_config["revision"]
            or manifest["model_id"] != model_config["model_id"]
        ):
            raise RuntimeError("Config and download manifest identify different model revisions.")
        local_model = root / model_config["local_dir"]
        for entry in manifest["files"]:
            if (local_model / entry["name"]).stat().st_size != entry["size"]:
                raise RuntimeError(f"Downloaded file size mismatch: {entry['name']}")

        stage = "imports"
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, GenerationConfig

        report["packages"] = {
            name: importlib.metadata.version(name)
            for name in ["torch", "transformers", "accelerate", "bitsandbytes"]
        }
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA unavailable.")
        report["gpu"] = torch.cuda.get_device_name(0)

        stage = "load_model"
        print(json.dumps({"event": stage}), flush=True)
        load_started = time.perf_counter()
        tokenizer = AutoTokenizer.from_pretrained(
            local_model, local_files_only=True, trust_remote_code=False
        )
        quantization = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.float16,
        )
        model = AutoModelForCausalLM.from_pretrained(
            local_model,
            local_files_only=True,
            trust_remote_code=False,
            use_safetensors=True,
            dtype=torch.float16,
            quantization_config=quantization,
            device_map=model_config["device_map"],
            attn_implementation=model_config["attention_implementation"],
        ).eval()
        model.requires_grad_(False)
        torch.cuda.synchronize()
        parameter_devices = sorted({str(parameter.device) for parameter in model.parameters()})
        if any(not device.startswith("cuda") for device in parameter_devices):
            raise RuntimeError(f"Unexpected offload: {parameter_devices}")
        report["load"] = {
            "seconds": time.perf_counter() - load_started,
            "parameter_devices": parameter_devices,
            "is_loaded_in_4bit": bool(getattr(model, "is_loaded_in_4bit", False)),
            "model_memory_footprint_bytes": model.get_memory_footprint(),
        }
        print(json.dumps({"event": "model_loaded", **report["load"]}), flush=True)

        eos_ids = model.generation_config.eos_token_id
        eos_ids = [eos_ids] if isinstance(eos_ids, int) else eos_ids
        common_generation = {
            "max_new_tokens": check_config["max_new_tokens"],
            "eos_token_id": eos_ids,
            "pad_token_id": tokenizer.pad_token_id,
            "bos_token_id": model.generation_config.bos_token_id,
            "use_cache": True,
        }
        greedy_config = GenerationConfig(**check_config["greedy"], **common_generation)
        sampling_config = GenerationConfig(**check_config["sampling"], **common_generation)
        report["effective_generation_configs"] = {
            "greedy": greedy_config.to_dict(),
            "sampling": sampling_config.to_dict(),
        }

        run_specs = [
            {
                "run_id": f"greedy-repeat-{index + 1}",
                "mode": "greedy",
                "seed": model_config["seed"],
                "generation_config": greedy_config,
            }
            for index in range(check_config["greedy_repetitions"])
        ]
        run_specs.extend(
            {
                "run_id": f"sampling-seed-{seed}",
                "mode": "sampling",
                "seed": seed,
                "generation_config": sampling_config,
            }
            for seed in check_config["sampling_seeds"]
        )

        stage = "generation_runs"
        for run_spec in run_specs:
            torch.manual_seed(run_spec["seed"])
            torch.cuda.manual_seed_all(run_spec["seed"])
            for case in check_config["cases"]:
                messages = [
                    {"role": "system", "content": check_config["system_prompt"]},
                    {
                        "role": "user",
                        "content": f"Context:\n{case['context']}\nQuestion: {case['question']}",
                    },
                ]
                prompt = tokenizer.apply_chat_template(
                    messages, tokenize=False, add_generation_prompt=True
                )
                inputs_cpu = tokenizer(
                    prompt, add_special_tokens=False, return_tensors="pt"
                )
                inputs = {key: value.to("cuda") for key, value in inputs_cpu.items()}
                input_length = inputs["input_ids"].shape[1]
                gc.collect()
                torch.cuda.empty_cache()
                torch.cuda.reset_peak_memory_stats()
                started = time.perf_counter()
                with torch.inference_mode():
                    sequence = model.generate(
                        **inputs,
                        generation_config=run_spec["generation_config"],
                        logits_to_keep=1,
                    )
                torch.cuda.synchronize()
                generation_seconds = time.perf_counter() - started
                answer_ids = sequence[0, input_length:].tolist()
                content_ids = [token for token in answer_ids if token not in set(eos_ids)]
                output_text = tokenizer.decode(answer_ids, skip_special_tokens=True).strip()
                normalized_output = normalize_engineering_reference(output_text)
                normalized_reference = normalize_engineering_reference(
                    case["synthetic_reference"]
                )
                record = {
                    "run_id": run_spec["run_id"],
                    "mode": run_spec["mode"],
                    "seed": run_spec["seed"],
                    "case_id": case["id"],
                    "input_tokens": input_length,
                    "generated_token_ids": answer_ids,
                    "generated_tokens": len(answer_ids),
                    "content_tokens_excluding_eos": len(content_ids),
                    "output_text": output_text,
                    "ended_with_eos": bool(answer_ids and answer_ids[-1] in eos_ids),
                    "hit_generation_limit": len(answer_ids) >= check_config["max_new_tokens"],
                    "nonempty": bool(output_text),
                    "single_line": "\n" not in output_text and "\r" not in output_text,
                    "short_answer_at_most_8_content_tokens": len(content_ids) <= 8,
                    "repeated_trigram": has_repeated_ngram(content_ids, n=3),
                    "unique_content_token_ratio": (
                        len(set(content_ids)) / len(content_ids) if content_ids else None
                    ),
                    "synthetic_reference": case["synthetic_reference"],
                    "engineering_trim_casefold_match": normalized_output == normalized_reference,
                    "engineering_match_note": (
                        "Diagnostic against a fictional reference using trim/casefold only; "
                        "not the formal A(q,y) rule."
                    ),
                    "generation_seconds": generation_seconds,
                    "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
                    "peak_reserved_bytes": torch.cuda.max_memory_reserved(),
                }
                report["runs"].append(record)
                print(
                    json.dumps(
                        {
                            "event": "case_completed",
                            "run_id": record["run_id"],
                            "case_id": record["case_id"],
                            "tokens": record["generated_tokens"],
                            "eos": record["ended_with_eos"],
                            "limit": record["hit_generation_limit"],
                            "output": record["output_text"],
                        },
                        ensure_ascii=True,
                    ),
                    flush=True,
                )
                save()
                del sequence, inputs, inputs_cpu

        stage = "summarize"
        summaries = {}
        for mode in ["greedy", "sampling"]:
            records = [record for record in report["runs"] if record["mode"] == mode]
            summaries[mode] = {
                "records": len(records),
                "ended_with_eos": sum(record["ended_with_eos"] for record in records),
                "hit_generation_limit": sum(
                    record["hit_generation_limit"] for record in records
                ),
                "nonempty": sum(record["nonempty"] for record in records),
                "single_line": sum(record["single_line"] for record in records),
                "short_answer_at_most_8_content_tokens": sum(
                    record["short_answer_at_most_8_content_tokens"] for record in records
                ),
                "repeated_trigram": sum(record["repeated_trigram"] for record in records),
                "engineering_trim_casefold_match": sum(
                    record["engineering_trim_casefold_match"] for record in records
                ),
                "mean_generated_tokens": sum(
                    record["generated_tokens"] for record in records
                )
                / len(records),
                "mean_generation_seconds": sum(
                    record["generation_seconds"] for record in records
                )
                / len(records),
                "maximum_peak_reserved_bytes": max(
                    record["peak_reserved_bytes"] for record in records
                ),
            }

        trajectory_counts = {}
        for case in check_config["cases"]:
            case_id = case["id"]
            greedy_outputs = [
                tuple(record["generated_token_ids"])
                for record in report["runs"]
                if record["case_id"] == case_id and record["mode"] == "greedy"
            ]
            sampling_outputs = [
                tuple(record["generated_token_ids"])
                for record in report["runs"]
                if record["case_id"] == case_id and record["mode"] == "sampling"
            ]
            trajectory_counts[case_id] = {
                "greedy_repetitions_identical": len(set(greedy_outputs)) == 1,
                "greedy_unique_trajectories": len(set(greedy_outputs)),
                "sampling_unique_trajectories": len(set(sampling_outputs)),
                "sampling_trajectory_frequencies": {
                    " ".join(map(str, tokens)): count
                    for tokens, count in Counter(sampling_outputs).items()
                },
            }
        report["summary"] = summaries
        report["trajectory_summary_by_case"] = trajectory_counts
        report["status"] = "completed"
        report["limitations"] = [
            "Six fictional short-answer prompts; not the proposal's formal preflight set.",
            "The trim/casefold reference match is an engineering diagnostic, not A(q,y).",
            "Two greedy repetitions and three sampling seeds cannot establish broad decoding quality.",
            "No EI/EU labels, formal samples, hidden-state collection, probe training, or recovery actions.",
            "No acceptance threshold or formal decoding configuration is selected by this report.",
        ]
        print(
            json.dumps(
                {
                    "event": "decoding_behavior_completed",
                    "summary": summaries,
                    "sampling_unique_trajectories": {
                        key: value["sampling_unique_trajectories"]
                        for key, value in trajectory_counts.items()
                    },
                }
            ),
            flush=True,
        )
    except Exception as error:
        report["failed_stage"] = stage
        report["error"] = f"{type(error).__name__}: {error}"
        report["traceback"] = traceback.format_exc()
        print(
            json.dumps(
                {"event": "decoding_behavior_failed", "stage": stage, "error": report["error"]}
            ),
            flush=True,
        )
    finally:
        report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        save()
    return 0 if report["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
