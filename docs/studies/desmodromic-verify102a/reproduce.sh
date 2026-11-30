#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
(cd "$here" && sha256sum --quiet -c SHA256SUMS)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp "$here"/*.py "$tmp"/
cp -r "$here"/{base101b,frozen102b} "$tmp"/
export LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset STOCK
cd "$tmp"
py=${PYTHON:-python3}
cpu=$("$py" -c 'import os;print(min(os.sched_getaffinity(0)))')
run(){ taskset -c "$cpu" "$py" -B "$1.py"; cmp "$2.json" "$here/$2.json"; }
# Stock sources and their archived BOM are inputs; no 102a result copied to tmp.
STOCK=base101b run base102 base_track101b
STOCK=base101b run mesh102 base_mesh101b
for n in retention102 mesh102 unlock102 native102 exit102 handoff102 stress102 fe102 keel102; do run "$n" "$n"; done
echo 'TAKE102A_REPLAY_OK: 11/11 generated JSONs byte-identical; SHA256SUMS verified.'
