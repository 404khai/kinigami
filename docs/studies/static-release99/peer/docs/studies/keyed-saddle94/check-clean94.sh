#!/usr/bin/env bash
# Rebuild every declared output in a fresh inputs-only copy, then compare.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd); tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd "$src" && cut -c 67- SHA256SUMS | tar -cf - -T -) | tar -xf - -C "$tmp"
cp "$src/SHA256SUMS" "$tmp/"
cd "$tmp"
export PYTHONDONTWRITEBYTECODE=1
py=${PYTHON:-python3}
"$py" -B - <<'PY'
from pathlib import Path
from verify94 import STEMS
for name in STEMS:
    Path(name + '.json').unlink(missing_ok=True)
PY
bash replay94.sh
sha256sum --check --quiet SHA256SUMS
echo "Clean replay and archived file hashes match."
