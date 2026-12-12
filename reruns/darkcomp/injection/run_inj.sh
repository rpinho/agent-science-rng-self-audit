#!/bin/zsh
RR="${RR:-$(cd "$(dirname "$0")" && pwd)}"   # the darkcomp re-run directory (a copy of the repo with its data)
cd $RR
for off in 0 101 202 303; do
  echo "== offset $off start $(date)"
  WORKDIR=$RR/run_inj SEED_OFFSET=$off nice -n 10 .venv/bin/python base/scripts/08_injection.py 9 > run_inj/inj_$off.log 2>&1
  cp run_inj/out/injection.csv run_inj/injection_offset$off.csv
  echo "== offset $off done $(date)"
done
