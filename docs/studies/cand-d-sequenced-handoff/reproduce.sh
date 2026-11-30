#!/bin/sh
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/base"
cp "$src"/*.py "$tmp"/
cp "$src"/base/*.py "$src"/base/*.json "$tmp/base"/
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
cd "$tmp"
for n in handoff sequence selector load pressure clear contactstack rock relief; do
    python "${n}85.py" >"${n}85.json"
    cmp "$src/${n}85.json" "${n}85.json"
    printf '%s: byte-identical\n' "${n}85.json"
done
python verify85.py
(cd "$src" && sha256sum -c SHA256SUMS)
