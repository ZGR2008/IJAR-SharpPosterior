# -*- coding: utf-8 -*-
"""Verify SHA-256 checksums for the IJAR-SharpPosterior v1.0.0 package."""
from __future__ import annotations
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS.txt"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if not MANIFEST.exists():
        print("SHA256SUMS.txt is missing")
        return 1
    checked = 0
    bad = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        target = ROOT / rel
        if not target.is_file():
            bad.append((rel, "missing"))
            continue
        actual = sha256(target)
        if actual != digest:
            bad.append((rel, "mismatch"))
        checked += 1
    if bad:
        for rel, why in bad:
            print(f"FAIL {why}: {rel}")
        return 1
    print(f"checked {checked} files: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
