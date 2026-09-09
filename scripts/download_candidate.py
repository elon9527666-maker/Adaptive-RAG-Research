"""Download a pinned public candidate and verify weights; no model execution."""

import argparse
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/local_model_smoke.json"))
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--http", action="store_true", help="Use Hub HTTPS transport instead of native Xet.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    os.environ.setdefault("HF_HOME", str(root / "models/hf-cache"))
    os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
    if args.http:
        os.environ["HF_HUB_DISABLE_XET"] = "1"
    os.environ.setdefault("HF_HUB_DOWNLOAD_TIMEOUT", "60")
    from huggingface_hub import HfApi, snapshot_download

    config = json.loads(args.config.read_text(encoding="utf-8"))
    revision = config["revision"]
    if len(revision) != 40 or any(c not in "0123456789abcdef" for c in revision):
        raise ValueError("A full immutable commit hash is required.")
    target = (root / config["local_dir"]).resolve()
    if not target.is_relative_to((root / "models").resolve()):
        raise ValueError("Model download must stay inside the ignored models directory.")
    info = HfApi(token=False).model_info(config["model_id"], revision=revision, files_metadata=True)
    if info.sha != revision:
        raise RuntimeError("The remote revision did not match the configured hash.")
    names = {
        "config.json", "generation_config.json", "model.safetensors.index.json",
        "tokenizer.json", "tokenizer_config.json", "vocab.json", "merges.txt",
        "LICENSE", "README.md",
    }
    selected = [f for f in info.siblings if f.rfilename in names or f.rfilename.endswith(".safetensors")]
    print(json.dumps({"event": "download_start", "model_id": info.id, "revision": revision,
                      "files": len(selected), "bytes": sum(f.size or 0 for f in selected)}), flush=True)
    snapshot_download(
        repo_id=config["model_id"], revision=revision, local_dir=target,
        allow_patterns=[f.rfilename for f in selected], max_workers=2, token=False,
    )
    verified = []
    for entry in selected:
        path = target / entry.rfilename
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        expected = getattr(entry.lfs, "sha256", None)
        if path.stat().st_size != entry.size or (expected and digest != expected):
            raise RuntimeError(f"Downloaded file verification failed: {entry.rfilename}")
        verified.append({"name": entry.rfilename, "size": path.stat().st_size,
                         "sha256": digest, "upstream_lfs_sha256": expected})
        print(json.dumps({"event": "file_verified", "name": entry.rfilename}), flush=True)
    manifest = {"verified_at_utc": datetime.now(timezone.utc).isoformat(),
                "model_id": info.id, "revision": revision, "local_dir": config["local_dir"],
                "status": "downloaded_and_hash_verified", "transport": "https" if args.http else "xet",
                "files": verified}
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"event": "download_verified", "manifest": str(args.manifest)}), flush=True)


if __name__ == "__main__":
    main()
