from __future__ import annotations

from importlib import import_module


def import_project_module(module_name: str):
    try:
        return import_module(module_name)
    except Exception as exc:
        raise RuntimeError(
            f"Project bridge module '{module_name}' is not available. "
            "This abstraction layer currently expects the original reverse-engineered "
            "SmartMonitor modules to be importable from the surrounding project."
        ) from exc
