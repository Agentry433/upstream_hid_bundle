from __future__ import annotations

import os
import sys
from pathlib import Path

from prepare_runtime import DEFAULT_OUTPUT_ROOT, DEFAULT_UPSTREAM_ROOT, prepare_runtime_tree


def main():
    upstream_root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_UPSTREAM_ROOT
    runtime_root = prepare_runtime_tree(upstream_root=upstream_root, output_root=DEFAULT_OUTPUT_ROOT)
    os.chdir(runtime_root)
    os.execv(sys.executable, [sys.executable, str(runtime_root / "configure.py")])


if __name__ == "__main__":
    main()
