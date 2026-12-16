#!/usr/bin/env python3
"""Restore binary assets from the base64 copies in this repo.

Decodes assets-b64/*.b64 into game/assets/ and samples-b64/*.b64 into
samples/, verifying SHA-256 against assets-manifest.json.
"""
import base64
import hashlib
import json
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent
manifest = json.loads((root / "assets-manifest.json").read_text())
targets = {"assets-b64": root / "game" / "assets", "samples-b64": root / "samples"}

failed = []
for entry in manifest:
    src = root / entry["dir"] / (entry["file"] + ".b64")
    data = base64.b64decode(src.read_text())
    digest = hashlib.sha256(data).hexdigest()
    if digest != entry["sha256"] or len(data) != entry["bytes"]:
        failed.append(entry["file"])
        continue
    out = targets[entry["dir"]] / entry["file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)

if failed:
    print("Hash mismatch:", ", ".join(failed))
    sys.exit(1)
print(f"Restored {len(manifest)} files. Serve game/ or zip its contents for Cloudflare Pages.")
