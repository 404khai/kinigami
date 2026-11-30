#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
(cd "$here" && sha256sum --quiet -c SHA256SUMS)
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
cp "$here"/*.py "$out/"
export LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$out"
for study in take100 retention101 separation101 bore101 cock101 unlock101 stress101 elastic101; do
    "${PYTHON:-python3}" -B "$study.py" >/dev/null
    cmp "$study.json" "$here/$study.json"
done
echo 'TAKE101A_REPLAY_OK: 8/8 JSONs generated without reference outputs and byte-identical.'
