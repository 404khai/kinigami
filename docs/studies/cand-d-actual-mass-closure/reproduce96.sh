#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
PY="${PYTHON:-/tmp/t82venv/bin/python3}"
"$PY" -B closure96.py > closure96.json
sha256sum -c --quiet SHA256SUMS
echo "TAKE96_REPLAY_OK"
