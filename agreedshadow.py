"""A shadow answer is kept only when it disagrees with the primary."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['shadowinfer']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import shadowinfer

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, primary, small):
    row = shadowinfer.shadow(primary, small)
    if not row["show"]:
        return _refuse("agree")
    return _keep(directory, row["small"])
