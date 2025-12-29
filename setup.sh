#!/usr/bin/env bash
set -e
python -m venv .venv
# shellcheck source=/dev/null
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete. Activate the virtualenv with: source .venv/bin/activate"