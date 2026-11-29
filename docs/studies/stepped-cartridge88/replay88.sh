#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
PY=${PYTHON:-python3}
mapfile -t CPUs < <("$PY" -c 'import os;print(*sorted(os.sched_getaffinity(0)),sep="\n")')
run(){ local cpu=$1; shift; taskset -c "${CPUs[$((cpu % ${#CPUs[@]}))]}" "$PY" -B "$@"; }
jobs=()
parallel(){ run "$@" & jobs+=("$!"); }
join(){ local fail=0; for p in "${jobs[@]}";do wait "$p" || fail=1; done; jobs=(); return "$fail"; }
parallel 0 check88.py raw; parallel 1 check88.py local; parallel 2 interval88.py; parallel 3 frontier88.py
parallel 4 servicepath88.py; parallel 5 neighbor88.py; parallel 6 handoff88.py; parallel 7 service88.py
join
parallel 0 sphere88.py; parallel 1 yaw88.py; parallel 2 bench88.py; parallel 3 register88.py
parallel 4 supports88.py; parallel 5 bridge88.py; parallel 6 package88.py; parallel 7 relief88.py
join
run 0 selector87.py >selector87.json; run 1 eject87.py >eject87.json
run 1 selector_dry87.py >selector_dry87.json
run 0 drives88.py
run 0 verify88.py
