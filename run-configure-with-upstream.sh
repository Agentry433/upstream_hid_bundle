#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

VENV_DIR="${VENV_DIR:-venv}"
PYTHON_BIN="$ROOT_DIR/$VENV_DIR/bin/python"

UPSTREAM_PATH="${1:-}"
if [ -z "$UPSTREAM_PATH" ]; then
  echo "Usage: ./run-configure-with-upstream.sh /path/to/turing-smart-screen-python-main" >&2
  exit 1
fi

shift || true

if [ ! -x "$PYTHON_BIN" ]; then
  echo "Bundle virtual environment not found: $VENV_DIR" >&2
  echo "Run ./install-bundle.sh first." >&2
  exit 1
fi

exec "$PYTHON_BIN" overlay/upstream_hid_adapter/run_upstream_configure.py "$UPSTREAM_PATH" "$@"
