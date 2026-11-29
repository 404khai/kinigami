#!/bin/sh
set -eu
cd "$(dirname "$0")"
here=$(pwd)
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT INT TERM
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
cp ./*.py "$temp/"
mkdir "$temp/base"
cp base/*.py base/*.json "$temp/base/"
cd "$temp"
for name in selector selector_dry eject mesh separation readiness final; do
 python3 "${name}87.py" > "${name}87.json"
 cmp "${name}87.json" "$here/${name}87.json"
 printf '%s\n' "${name}87.json byte-identical"
done
python3 verify87.py
cd "$here"
sha256sum -c SHA256SUMS
