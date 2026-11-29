#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
PY="${PYTHON:-/tmp/t82venv/bin/python3}"
"$PY" -B mortise93.py > mortise93.json
"$PY" -B detent93.py > detent93.json
"$PY" -B escape93.py > escape93.json
sha256sum -c --quiet SHA256SUMS
echo "TAKE93_REPLAY_OK"
