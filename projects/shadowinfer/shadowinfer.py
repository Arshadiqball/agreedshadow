"""shadowinfer — surface a shadow answer only on disagreement."""
from __future__ import annotations


def shadow(primary: str, small: str) -> dict:
    if not primary.strip() or not small.strip():
        raise ValueError("both answers required")
    if primary == small:
        return {"show": False}
    return {"show": True, "primary": primary, "small": small}
