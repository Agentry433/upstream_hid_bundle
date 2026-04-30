from __future__ import annotations

import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_UPSTREAM_ROOT = REPO_ROOT / "turing-smart-screen-python-main"
DEFAULT_OUTPUT_ROOT = Path("/tmp/tsp_upstream_hid_runtime")

OVERLAY_PATHS = [
    "main.py",
    "configure.py",
    "smartmonitor-theme-editor.py",
    "install.sh",
    "run-configure.sh",
    "run-monitor.sh",
    "requirements.txt",
    "library",
    "tools",
    "res/smartmonitor",
    "vendor",
]


def _ignore_filter(_directory: str, names: list[str]) -> set[str]:
    ignored = {
        ".git",
        ".idea",
        "__pycache__",
        "venv",
        ".venv",
        "tmp",
        "tmp_payloads",
        "tmp_payloads_seq",
    }
    return {name for name in names if name in ignored or name.endswith(".pyc")}


def _copy_path(src: Path, dst: Path):
    if src.is_dir():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst, ignore=_ignore_filter)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def _overlay_dat_themes(overlay_root: Path, output_root: Path):
    src_dir = overlay_root / "res" / "themes"
    dst_dir = output_root / "res" / "themes"
    dst_dir.mkdir(parents=True, exist_ok=True)
    for dat_file in src_dir.glob("*.dat"):
        shutil.copy2(dat_file, dst_dir / dat_file.name)


def prepare_runtime_tree(
    upstream_root: Path = DEFAULT_UPSTREAM_ROOT,
    overlay_root: Path = REPO_ROOT,
    output_root: Path = DEFAULT_OUTPUT_ROOT,
) -> Path:
    upstream_root = upstream_root.resolve()
    overlay_root = overlay_root.resolve()
    output_root = output_root.resolve()

    if not upstream_root.is_dir():
        raise FileNotFoundError(f"Upstream project directory not found: {upstream_root}")

    if output_root.exists():
        shutil.rmtree(output_root)

    shutil.copytree(upstream_root, output_root, ignore=_ignore_filter)

    for relative_path in OVERLAY_PATHS:
        src = overlay_root / relative_path
        if src.exists():
            _copy_path(src, output_root / relative_path)

    _overlay_dat_themes(overlay_root, output_root)
    return output_root
