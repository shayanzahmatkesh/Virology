#!/usr/bin/env bash
# Launch the Medical Virology Portal Python backend & mindmap exporter
set -euo pipefail

PORT="${1:-8000}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$ROOT_DIR"
echo "Starting Medical Virology Portal on http://127.0.0.1:${PORT} ..."
python3 python/server.py "$PORT"
