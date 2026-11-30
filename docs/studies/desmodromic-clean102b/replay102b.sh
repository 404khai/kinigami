#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
P=${PYTHON:-python3}
"$P" - <<'PY'
import sys,numpy,scipy,importlib.metadata as m
assert [m.version(k) for k in ('scikit-fem','meshpy','shapely')]==['11.0.0','2025.1.1','2.0.7']
assert (sys.version_info[:3],numpy.__version__,scipy.__version__,m.version("manifold3d"))==((3,10,12),"2.2.6","1.15.3","3.2.1")
PY
export OUT="${1:-$(mktemp -d)}";mkdir -p "$OUT";OUT=$(realpath "$OUT")
cpus=($("$P" -c 'import os;print(*sorted(os.sched_getaffinity(0)))'))
jobs=(); ix=0
for spec in 'audit.py internal' 'audit.py registered' 'audit.py fits' 'pulls.py' 'access.py' 'measure.py' 'interval.py' 'scene.py' 'engagement.py' 'mechanics.py' 'axial.py' 'exterior.py'; do
 taskset -c "${cpus[$((ix%${#cpus[@]}))]}" "$P" -Bu $spec > "$OUT/run-$ix.log" 2>&1 & jobs+=($!)
 ix=$((ix+1))
done
rc=0;for job in "${jobs[@]}"; do wait "$job" || rc=1; done
[ "$rc" = 0 ] || { grep -A20 Traceback "$OUT"/run-*.log || true;exit 1; }
taskset -c "${cpus[0]}" "$P" -Bu registered_continuous.py
if [ -f RESULTS.sha256 ];then (cd "$OUT"; sha256sum -c --quiet "$OLDPWD/RESULTS.sha256"); fi
echo TAKE102B_REPLAY_OK
