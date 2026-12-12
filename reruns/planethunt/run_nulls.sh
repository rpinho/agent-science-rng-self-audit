cd reruns/planethunt
A="--tic 259233660 --period 4.213463 --t0 1686.714262 --duration-h 1.68 --known 0.448956:1684.47826:0.734"
PY=~/dev/planet-hunt/.venv/bin/python
for S in orig 101 202 303; do
  if [ $S = orig ]; then M=""; else M="7:$S,5:$S,3:$S"; fi
  SEEDMAP=$M nice $PY run_seeded.py null $A --tag null_$S > null_$S.log 2>&1 &
  SEEDMAP=$M nice $PY run_seeded.py sectornull $A --tag null_$S > sectornull_$S.log 2>&1 &
done
wait
echo ALLDONE
