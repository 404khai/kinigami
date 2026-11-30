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
internal(){ run 0 check92.py raw && run 0 allstock92.py && run 0 resolve92.py && run 0 narrow92.py; }
registered(){ run 1 frontier92.py && run 1 register92.py; }
service(){ run 2 servicepath92.py && run 2 service92.py && run 2 bench92.py; }
selectors(){ run 3 selector87.py >selector87.json && run 3 eject87.py >eject87.json && run 3 selector_dry87.py >selector_dry87.json && run 3 drives92.py && (cd mechanics89 && run 3 selector89.py >selector89.json && run 3 split89.py >split89.json && run 3 wheel89.py >wheel89.json); }
body(){ run 4 sphere92.py && run 4 package92.py && run 4 supports92.py && run 4 bindings92.py; }
input(){ run 5 bridge92.py && run 5 enclose92.py && run 5 seats92.py && run 5 handoff92.py && run 5 gages92.py; }
interface(){ run 6 check92.py local && run 6 interval92.py && run 6 relief92.py; }
neighbor(){ run 7 neighbor92.py && run 7 residual92.py; }
# resolve reads yaw92; generate before the internal lane can adjudicate.
run 0 yaw92.py
lane internal;lane registered;lane service;lane selectors;lane body;lane input;lane interface;lane neighbor
fail=0;for p in "${jobs[@]}"; do wait "$p" || fail=1;done
(( !fail ))
run 0 clear92.py
run 0 closure92.py
run 0 strength92.py
run 0 verify92.py
