#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
(cd ../keyed-saddle94 && sha256sum -c --quiet SHA256SUMS)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
P=${PYTHON:-python3}; CPU=$("$P" -c 'import os;print(min(os.sched_getaffinity(0)))')
bash audits98.sh
for f in controls98 train98 servicecontrol98 verify98 manifest98;do taskset -c "$CPU" "$P" -Bu "$f.py";done
