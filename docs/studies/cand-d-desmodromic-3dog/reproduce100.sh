#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="${TAKE100_PY:-/tmp/t82venv/bin/python}"
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C "$PY" -B take100.py >/dev/null
cp take100.json take100_check.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C "$PY" -B take100.py >/dev/null
cmp take100.json take100_check.json
rm -f take100_check.json
sha256sum -c --quiet SHA256SUMS
echo TAKE100_REPLAY_OK
