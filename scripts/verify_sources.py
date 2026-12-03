#!/usr/bin/env python3
"""Verify retained source bytes against the frozen preservation manifest."""
import hashlib
import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "preservation_manifest.json").read_text())
    failures = []
    entries = manifest["files"]
    seen = set()
    for entry in entries:
        relative = Path(entry["path"])
        if relative.is_absolute() or ".." in relative.parts or entry["path"] in seen:
            failures.append({"path": entry["path"], "reason": "unsafe or duplicate manifest path"})
            continue
        seen.add(entry["path"])
        path = root / relative
        if not path.is_file():
            failures.append({"path": entry["path"], "reason": "missing"})
            continue
        raw = path.read_bytes()
        if len(raw) != entry["bytes"] or hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            failures.append({"path": entry["path"], "reason": "byte count or SHA-256 mismatch"})
    actual = {str(p.relative_to(root)) for folder in ["sources", "audit_sources"]
              for p in (root / folder).rglob("*") if p.is_file()}
    for unlisted in sorted(actual - seen):
        failures.append({"path": unlisted, "reason": "unlisted evidence file"})
    print(json.dumps({"status": "PASS" if not failures else "FAIL", "files_checked": len(entries),
                      "failure_count": len(failures), "failures": failures}, indent=2))
    return bool(failures)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({"status": "ERROR", "error_type": type(exc).__name__, "message": str(exc)}))
        sys.exit(1)
