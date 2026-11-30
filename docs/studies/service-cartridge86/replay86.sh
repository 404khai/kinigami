#!/usr/bin/env bash
# Rebuild every reported output, without fetching data or running the Kin simulator.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
PY=${PYTHON:-python3}
mapfile -t CPUs < <("$PY" -c 'import os;print(*sorted(os.sched_getaffinity(0)),sep="\n")')
run(){ local cpu=$1; shift; taskset -c "${CPUs[$((cpu % ${#CPUs[@]}))]}" "$PY" -B "$@"; }
jobs=()
parallel(){ run "$@" & jobs+=("$!"); }
join(){ local fail=0; for p in "${jobs[@]}";do wait "$p" || fail=1; done; jobs=(); return "$fail"; }
parallel 0 check86.py raw; parallel 1 check86.py local; parallel 2 interval86.py
parallel 3 frontier86.py; parallel 4 neighbor86.py; parallel 5 bench86.py
parallel 6 service86.py; parallel 7 sphere86.py
join
parallel 0 yaw86.py; parallel 1 register86.py; parallel 2 ejsearch86.py; parallel 3 material86.py; parallel 4 handoff86.py; parallel 5 relief86.py
join
run 0 package86.py
run 0 verify86.py
