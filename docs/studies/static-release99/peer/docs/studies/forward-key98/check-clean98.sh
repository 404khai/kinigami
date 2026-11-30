#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/forward-key98" "$tmp/keyed-saddle94"
(cd "$src/../keyed-saddle94" && cut -c 67- SHA256SUMS | tar -cf - -T -) | tar -xf - -C "$tmp/keyed-saddle94"
cp "$src/../keyed-saddle94/SHA256SUMS" "$tmp/keyed-saddle94/"
cp "$src/"*.py "$src/"*.sh "$tmp/forward-key98/"
bash "$tmp/forward-key98/replay98.sh"
cd "$tmp/forward-key98"
cmp <(printf '%s\n' *98.json) <(cd "$src" && printf '%s\n' *98.json)
n=0; for f in *98.json;do cmp "$f" "$src/$f";n=$((n+1));done
echo "$n/$n Take 98 JSON outputs byte-identical (empty output directory)"
