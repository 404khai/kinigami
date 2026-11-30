#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
PY=${PYTHON:-python3}
mapfile -t CPUs < <("$PY" -c 'import os;print(*sorted(os.sched_getaffinity(0)),sep="\n")')
run(){ local cpu=$1; shift; taskset -c "${CPUs[$((cpu % ${#CPUs[@]}))]}" "$PY" -B "$@"; }
# Separate, single-CPU geometry processes. Wait for each dependency inside its lane.
jobs=()
lane(){ "$@" & jobs+=("$!"); }
internal(){ run 0 check94.py raw && run 0 allstock94.py && run 0 resolve94.py && run 0 narrow94.py; }
registered(){ run 1 frontier94.py && run 1 register94.py; }
service(){ run 2 servicepath94.py && run 2 service94.py && run 2 bench94.py; }
selectors(){ run 3 selector87.py >selector87.json && run 3 eject87.py >eject87.json && run 3 selector_dry87.py >selector_dry87.json && run 3 drives94.py && (cd mechanics89 && run 3 selector89.py >selector89.json && run 3 split89.py >split89.json && run 3 wheel89.py >wheel89.json); }
body(){ run 4 sphere94.py && run 4 package94.py && run 4 supports94.py && run 4 bindings94.py; }
input(){ run 5 bridge94.py && run 5 enclose94.py && run 5 seats94.py && run 5 handoff94.py && run 5 gages94.py; }
interface(){ run 6 check94.py local && run 6 interval94.py && run 6 relief94.py; }
neighbor(){ run 7 neighbor94.py && run 7 residual94.py; }
extras(){ run 7 bolt94.py && run 7 variants94.py && run 7 joint94.py && run 7 elastic94.py; }
# resolve reads yaw94; generate before the internal lane can adjudicate.
run 0 yaw94.py
lane extras;lane internal;lane registered;lane service;lane selectors;lane body;lane input;lane interface;lane neighbor
fail=0;for p in "${jobs[@]}"; do wait "$p" || fail=1;done
(( !fail ))
run 0 clear94.py
run 0 closure94.py
run 0 strength94.py
run 0 verdict94.py
run 0 verify94.py
