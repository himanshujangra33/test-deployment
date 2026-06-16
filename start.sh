#!/usr/bin/env bash
set -e
PORT=48495
export PORT
export PYTHONUNBUFFERED=1

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -r requirements.txt -q

exec uvicorn app.main:app --host 0.0.0.0 --port 48495
