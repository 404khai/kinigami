#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 LC_ALL=C
P=${PYTHON:-python3}
mapfile -t CPUS < <("$P" -c 'import os;print(*sorted(os.sched_getaffinity(0)),sep="\n")')
run(){ local i=$1;shift;taskset -c "${CPUS[$((i % ${#CPUS[@]}))]}" "$P" -Bu "$@"; }
internal(){ run 0 lane98.py check raw && run 0 lane98.py allstock && run 0 lane98.py resolve && run 0 lane98.py narrow; }
registered(){ run 1 lane98.py frontier && run 1 lane98.py register && run 1 lane98.py neighbor neighbor; }
service(){ run 2 lane98.py servicepath; }
body(){ run 3 lane98.py package run && run 3 lane98.py sphere sphere; }
clearances(){ run 4 lane98.py clear run && run 4 lane98.py bindings && run 4 lane98.py bridge && run 4 lane98.py gages; }
other(){ run 5 lane98.py enclose && run 5 lane98.py check sweep; }
run 6 lane98.py yaw
internal & a=$!;registered & b=$!;service & c=$!;body & d=$!;clearances & e=$!;other & f=$!
rc=0;for p in "$a" "$b" "$c" "$d" "$e" "$f";do wait "$p" || rc=1;done;exit $rc
