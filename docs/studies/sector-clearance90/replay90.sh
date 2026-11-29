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
parallel 0 check90.py raw; parallel 1 check90.py local; parallel 2 interval90.py; parallel 3 frontier90.py
parallel 4 servicepath90.py; parallel 5 neighbor90.py; parallel 6 handoff90.py; parallel 7 service90.py
join
parallel 0 sphere90.py; parallel 1 yaw90.py; parallel 2 bench90.py; parallel 3 register90.py
parallel 4 supports90.py; parallel 5 bridge90.py; parallel 6 package90.py; parallel 7 relief90.py; parallel 0 allstock90.py; parallel 6 bindings90.py
join
run 0 selector87.py >selector87.json; run 1 eject87.py >eject87.json
run 1 selector_dry87.py >selector_dry87.json
(cd mechanics89 && run 0 selector89.py > selector89.json && run 1 split89.py > split89.json && run 1 wheel89.py > wheel89.json)
run 0 drives90.py
run 0 enclose90.py
run 0 resolve90.py
run 0 narrow90.py
run 0 residual90.py
run 0 seats90.py
run 0 verify90.py
