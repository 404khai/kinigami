#!/usr/bin/env bash
# Replay from sources and frozen inputs only. No archived result is copied into the run.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
root=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python3 - "$d" <<'PY'
from pathlib import Path
import json,shutil,sys
out=Path(sys.argv[1]);j=json.load(open('manifest90.json'))
for f in j['replay_input_and_code']:
 p=out/f;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,p)
PY
(cd "$d" && bash replay90.sh)
python3 - "$d" <<'PY'
import sys,json
from pathlib import Path
o=Path(sys.argv[1]);files=json.load(open('manifest90.json'))['generated_results']
diff=[n for n in files if Path(n).read_bytes()!=(o/n).read_bytes()]
if diff:raise SystemExit('Replay mismatch: '+', '.join(diff))
print(f'{len(files)}/{len(files)} generated JSONs byte-identical.')
PY
