#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
cd "$src"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r base *.py "$tmp/"
cd "$tmp"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
run() { python3 "$1.py" > "$1.json"; cmp "$1.json" "$src/$1.json"; printf '%s: byte-identical\n' "$1"; }
run wrench91
run support91
for job in bearing91 handoff91 escape91 clear91 mortise91; do run "$job"; done
# Each independent native model starts with an empty Gmsh instance.
pids=()
for job in fem91 rib91 land91 dish91; do run "$job" & pids+=("$!"); done
rc=0; for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
(( rc == 0 ))
run status91
echo '12/12 JSON outputs reproduced byte-for-byte'
