"""Check local CUDA/quantization dependencies without loading a research model.

This is an infrastructure check, not an EI/EU or model-quality experiment.
Run from the repository root with .venv/Scripts/python.exe -B.
"""

import argparse
import importlib.metadata
import json
import platform
import subprocess
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Infrastructure only: CUDA and a synthetic 4-bit linear operation",
        "research_model_loaded": False,
        "dataset_loaded": False,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "executable": sys.executable,
        "base_prefix": sys.base_prefix,
        "packages": {},
        "status": "failed",
    }
    stage = "package_metadata"
    try:
        for name in (
            "torch", "transformers", "accelerate", "bitsandbytes",
            "safetensors", "huggingface-hub",
        ):
            report["packages"][name] = importlib.metadata.version(name)

        stage = "imports"
        import torch
        import accelerate  # noqa: F401
        import bitsandbytes as bnb
        from transformers import BitsAndBytesConfig, Qwen2ForCausalLM  # noqa: F401

        stage = "cuda_detection"
        report["torch_cuda_build"] = torch.version.cuda
        report["cuda_available"] = torch.cuda.is_available()
        if not report["cuda_available"]:
            raise RuntimeError("PyTorch cannot access CUDA.")
        properties = torch.cuda.get_device_properties(0)
        report["gpu"] = {
            "name": properties.name,
            "total_memory_bytes": properties.total_memory,
            "compute_capability": list(torch.cuda.get_device_capability(0)),
            "bf16_supported": torch.cuda.is_bf16_supported(),
        }
        driver = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv,noheader"],
            capture_output=True, text=True, check=True,
        )
        report["nvidia_smi"] = driver.stdout.strip()

        with torch.inference_mode():
            stage = "fp16_cuda_matmul"
            inputs = torch.arange(256, dtype=torch.float16, device="cuda").reshape(16, 16) / 256
            output = inputs @ torch.eye(16, dtype=torch.float16, device="cuda")
            torch.cuda.synchronize()
            max_error = (inputs - output).abs().max().item()
            if not torch.isfinite(output).all().item() or max_error > 0.001:
                raise RuntimeError(f"FP16 identity matmul check failed: max error {max_error}.")
            report["fp16_matmul"] = {"passed": True, "max_absolute_error": max_error}

            stage = "nf4_linear"
            reference_weight = torch.linspace(-0.25, 0.25, 4096, dtype=torch.float16).reshape(64, 64)
            layer = bnb.nn.Linear4bit(
                64, 64, bias=False, compute_dtype=torch.float16,
                compress_statistics=True, quant_type="nf4",
            ).eval()
            layer.weight = bnb.nn.Params4bit(
                reference_weight.clone(), requires_grad=False,
                compress_statistics=True, quant_type="nf4",
            )
            layer = layer.to("cuda")
            test_input = torch.linspace(-1, 1, 256, device="cuda", dtype=torch.float16).reshape(4, 64)
            quantized_output = layer(test_input)
            reference_output = torch.nn.functional.linear(test_input, reference_weight.to("cuda"))
            torch.cuda.synchronize()
            relative_error = (
                (quantized_output.float() - reference_output.float()).norm()
                / reference_output.float().norm().clamp_min(1e-12)
            ).item()
            if (
                tuple(quantized_output.shape) != (4, 64)
                or not torch.isfinite(quantized_output).all().item()
                or relative_error > 0.25
            ):
                raise RuntimeError(f"NF4 smoke check failed: relative L2 error {relative_error}.")
            report["nf4_linear"] = {
                "passed": True,
                "quant_type": "nf4",
                "double_quantization": True,
                "compute_dtype": "float16",
                "weight_storage_dtype": str(layer.weight.dtype),
                "output_shape": list(quantized_output.shape),
                "relative_l2_error": relative_error,
                "smoke_check_tolerance": 0.25,
                "note": "Small synthetic tensor only; not a model-accuracy or research acceptance threshold.",
            }
            config = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4",
                bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16,
            )
            report["transformers_quantization_config"] = config.to_dict()
            report["peak_allocated_bytes_this_check"] = torch.cuda.max_memory_allocated()

        report["status"] = "passed"
        report["limitations"] = [
            "No pretrained model, tokenizer, dataset, hidden states, or decoding protocol tested.",
            "Does not establish that a 7-8B model fits in 8 GB or validate research results.",
        ]
    except Exception as error:
        report["failed_stage"] = stage
        report["error"] = f"{type(error).__name__}: {error}"
        report["traceback"] = traceback.format_exc()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(report, ensure_ascii=False, indent=2)
    args.output.write_text(serialized + "\n", encoding="utf-8")
    print(serialized)
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
