#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for s in corridor99 exit99 key99 sleeve99 eject99 load99 joint99 legacy99; do
    python -B "$s.py"
done
if [[ -f SHA256SUMS ]]; then sha256sum --quiet -c SHA256SUMS; fi
