#!/usr/bin/env bash
set -euo pipefail
mkdir -p logs
# run pytest and preserve exit code
pytest -q "$@"
