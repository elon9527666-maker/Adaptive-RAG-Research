"""Compare cached-generation and full-forward states on one synthetic prompt.

This is an offline engineering diagnostic. It does not define the formal
EI/EU extraction protocol, generate benchmark samples, or set an acceptance
tolerance for research representations.
"""

import argparse
import gc
import hashlib
import importlib.metadata
import json
import os
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

from check_model_feasibility import make_input


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def comparison_metrics(cached, full):
    import torch

    cached32 = cached.float()
    full32 = full.float()
    difference = cached32 - full32
    full_norm = torch.linalg.vector_norm(full32)
    return {
        "exact_equal": bool(torch.equal(cached, full)),
        "all_finite": bool(torch.isfinite(cached).all() and torch.isfinite(full).all()),
        "max_abs_difference": float(difference.abs().max()),
        "mean_abs_difference": float(difference.abs().mean()),
        "relative_l2_difference": float(
            torch.linalg.vector_norm(difference) / torch.clamp(full_norm, min=1e-12)
        ),
        "cosine_similarity": float(
            torch.nn.functional.cosine_similarity(cached32.unsqueeze(0), full32.unsqueeze(0)).item()
        ),
        "diagnostic_allclose_rtol_1e_3_atol_1e_3": bool(
            torch.allclose(cached, full, rtol=1e-3, atol=1e-3)
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/local_model_smoke.json"))
    parser.add_argument("--download-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--target-input-tokens", type=int, default=512)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    args.config = args.config if args.config.is_absolute() else root / args.config
    args.download_manifest = (
        args.download_manifest
        if args.download_manifest.is_absolute()
        else root / args.download_manifest
    )
    args.output = args.output if args.output.is_absolute() else root / args.output
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    os.environ.setdefault("HF_HOME", str(root / "models/hf-cache"))

    config = json.loads(args.config.read_text(encoding="utf-8"))
    report = {
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": (
            "Engineering-only comparison of cached-generation and full-forward states; "
            "not a formal EI/EU extraction protocol"
        ),
        "status": "failed",
        "target_input_tokens": args.target_input_tokens,
        "configuration": config,
        "source_sha256": {
            str(path.relative_to(root)): sha256(path)
            for path in [
                Path(__file__).resolve(),
                root / "scripts/check_model_feasibility.py",
                root / "pyproject.toml",
                root / "uv.lock",
                args.config.resolve(),
                args.download_manifest.resolve(),
            ]
        },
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
        if manifest["revision"] != config["revision"] or manifest["model_id"] != config["model_id"]:
            raise RuntimeError("Config and download manifest identify different model revisions.")
        local_model = root / config["local_dir"]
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
        torch.manual_seed(config["seed"])
        torch.cuda.manual_seed_all(config["seed"])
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
            device_map=config["device_map"],
            attn_implementation=config["attention_implementation"],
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
        generation_config = GenerationConfig(
            **config["decoding"],
            max_new_tokens=config["max_new_tokens"],
            eos_token_id=eos_ids,
            pad_token_id=tokenizer.pad_token_id,
            bos_token_id=model.generation_config.bos_token_id,
            use_cache=True,
            return_dict_in_generate=True,
            output_hidden_states=True,
        )

        stage = "cached_generation"
        gc.collect()
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        inputs_cpu, _ = make_input(tokenizer, args.target_input_tokens)
        inputs = {key: value.to("cuda") for key, value in inputs_cpu.items()}
        input_length = inputs["input_ids"].shape[1]
        generation_started = time.perf_counter()
        with torch.inference_mode():
            generated = model.generate(
                **inputs,
                generation_config=generation_config,
                logits_to_keep=1,
            )
        torch.cuda.synchronize()
        sequence = generated.sequences
        answer_ids = sequence[0, input_length:].tolist()
        cached_steps = generated.hidden_states
        report["generation"] = {
            "seconds": time.perf_counter() - generation_started,
            "input_tokens": input_length,
            "generated_tokens": len(answer_ids),
            "generated_token_ids": answer_ids,
            "generated_token_strings": tokenizer.convert_ids_to_tokens(answer_ids),
            "output_text": tokenizer.decode(answer_ids, skip_special_tokens=True),
            "ended_with_eos": bool(answer_ids and answer_ids[-1] in eos_ids),
            "cached_steps": len(cached_steps),
            "cached_step_layer_counts": [len(step) for step in cached_steps],
            "cached_step_tensor_shapes": [list(step[0].shape) for step in cached_steps],
            "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
            "peak_reserved_bytes": torch.cuda.max_memory_reserved(),
        }
        expected_layers = model.config.num_hidden_layers + 1
        if len(cached_steps) != len(answer_ids):
            raise RuntimeError("Cached step count does not match generated token count.")
        if any(len(step) != expected_layers for step in cached_steps):
            raise RuntimeError("Unexpected cached hidden-state layer count.")
        if cached_steps[0][0].shape[1] != input_length:
            raise RuntimeError("Cached prefill step does not contain the full prompt.")
        if any(step[0].shape[1] != 1 for step in cached_steps[1:]):
            raise RuntimeError("A cached decode step contains more than one token position.")

        stage = "full_forward"
        torch.cuda.reset_peak_memory_stats()
        forward_started = time.perf_counter()
        with torch.inference_mode():
            full_forward = model.model(
                input_ids=sequence,
                attention_mask=torch.ones_like(sequence),
                output_hidden_states=True,
                use_cache=False,
                return_dict=True,
            )
        torch.cuda.synchronize()
        full_hidden = full_forward.hidden_states
        expected_shape = (1, sequence.shape[1], model.config.hidden_size)
        if len(full_hidden) != expected_layers or any(
            tuple(tensor.shape) != expected_shape for tensor in full_hidden
        ):
            raise RuntimeError("Unexpected full-forward hidden-state count or shape.")
        report["full_forward"] = {
            "seconds": time.perf_counter() - forward_started,
            "layer_count": len(full_hidden),
            "tensor_shape": list(expected_shape),
            "dtype": str(full_hidden[0].dtype),
            "all_finite": bool(all(torch.isfinite(tensor).all() for tensor in full_hidden)),
            "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
            "peak_reserved_bytes": torch.cuda.max_memory_reserved(),
        }

        stage = "compare_states"
        positions = [
            {
                "kind": "prompt_last_position_used_to_predict_first_generated_token",
                "cached_step": 0,
                "full_sequence_position": input_length - 1,
                "token_id": int(sequence[0, input_length - 1]),
                "token_string": tokenizer.convert_ids_to_tokens(int(sequence[0, input_length - 1])),
                "cached_tensor_position": input_length - 1,
            }
        ]
        for cached_step_index in range(1, len(cached_steps)):
            full_position = input_length + cached_step_index - 1
            positions.append(
                {
                    "kind": "generated_token_state_from_following_cached_decode_step",
                    "cached_step": cached_step_index,
                    "full_sequence_position": full_position,
                    "token_id": int(sequence[0, full_position]),
                    "token_string": tokenizer.convert_ids_to_tokens(int(sequence[0, full_position])),
                    "cached_tensor_position": 0,
                }
            )

        comparisons = []
        for position in positions:
            step = cached_steps[position["cached_step"]]
            for layer_index in range(expected_layers):
                cached_vector = step[layer_index][0, position["cached_tensor_position"]]
                full_vector = full_hidden[layer_index][0, position["full_sequence_position"]]
                comparisons.append(
                    {
                        **position,
                        "returned_hidden_state_index": layer_index,
                        "role": "embedding_output" if layer_index == 0 else "transformer_layer_output",
                        "model_transformer_layer_number_one_based": (
                            None if layer_index == 0 else layer_index
                        ),
                        **comparison_metrics(cached_vector, full_vector),
                    }
                )

        worst_max_abs = max(comparisons, key=lambda item: item["max_abs_difference"])
        worst_relative_l2 = max(comparisons, key=lambda item: item["relative_l2_difference"])
        report["alignment"] = {
            "semantic_note": (
                "Cached step 0 is the prompt prefill used to predict generated token 0. "
                "Cached step i>0 contains generated token i-1 and predicts token i. "
                "The final newly generated token has no own cached state unless another decode step runs."
            ),
            "compared_positions": positions,
            "unobserved_generated_positions": list(
                range(input_length + len(cached_steps) - 1, sequence.shape[1])
            ),
            "unobserved_generated_tokens": tokenizer.convert_ids_to_tokens(
                sequence[0, input_length + len(cached_steps) - 1:].tolist()
            ),
            "comparison_count": len(comparisons),
            "exact_equal_count": sum(item["exact_equal"] for item in comparisons),
            "diagnostic_allclose_count": sum(
                item["diagnostic_allclose_rtol_1e_3_atol_1e_3"] for item in comparisons
            ),
            "diagnostic_tolerance_note": (
                "rtol=1e-3, atol=1e-3 is reported only as an engineering diagnostic; "
                "it is not a frozen research acceptance criterion."
            ),
            "worst_max_abs": worst_max_abs,
            "worst_relative_l2": worst_relative_l2,
            "comparisons": comparisons,
        }
        report["status"] = "completed"
        report["limitations"] = [
            "One 512-token synthetic supported-context prompt under the existing NF4 smoke configuration.",
            "The comparison measures numerical agreement but does not choose the formal extraction path.",
            "The final generated token is not fed through another cached decode step and therefore has no cached state.",
            "No EI/EU labels, benchmark samples, probe training, recovery action, or decoding selection.",
        ]
        print(
            json.dumps(
                {
                    "event": "alignment_completed",
                    "comparisons": report["alignment"]["comparison_count"],
                    "exact_equal": report["alignment"]["exact_equal_count"],
                    "diagnostic_allclose": report["alignment"]["diagnostic_allclose_count"],
                    "worst_max_abs": worst_max_abs["max_abs_difference"],
                    "worst_relative_l2": worst_relative_l2["relative_l2_difference"],
                    "unobserved_generated_tokens": report["alignment"]["unobserved_generated_tokens"],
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
                {"event": "alignment_failed", "stage": stage, "error": report["error"]}
            ),
            flush=True,
        )
    finally:
        report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        save()
    return 0 if report["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
