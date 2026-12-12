#!/bin/zsh
RR="${RR:-$(cd "$(dirname "$0")" && pwd)}"   # the darkcomp re-run directory (a copy of the repo with its data)
cd $RR
for s in 20261211 101 202 303; do
  echo "== seed $s start $(date)"
  WORKDIR=$RR/run_$s RNG_SEED=$s A4=1 A5=1 nice -n 10 .venv/bin/python base/scripts/04_run.py --workers 9 --out per_source_A5.csv > run_$s/R3.log 2>&1
  WORKDIR=$RR/run_$s RNG_SEED=$s .venv/bin/python base/scripts/05_verdict.py per_source_A5.csv > run_$s/R3_verdict.log 2>&1
  echo "== seed $s done $(date)"
done
