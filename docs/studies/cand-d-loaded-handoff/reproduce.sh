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
for n in eject handoff sensor strength coupling skew split selector front wheel; do
 python3 "${n}89.py" > "${n}89.json"
 cmp "${n}89.json" "$here/${n}89.json"
 printf '%s\n' "${n}89.json byte-identical"
done
python3 verify89.py
cd "$here"
sha256sum -c SHA256SUMS
