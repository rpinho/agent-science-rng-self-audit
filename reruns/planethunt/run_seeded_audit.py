"""Audit wrapper: run second_signal.py stages with the light curves already cached
(no network) and with every np.random.default_rng(<orig>) seed remapped by an offset
map given as SEEDMAP env (e.g. "7:101,5:101,3:101"). Original code is untouched."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import numpy as np
_orig = np.random.default_rng
smap = {}
for kv in filter(None, os.environ.get("SEEDMAP", "").split(",")):
    k, v = kv.split(":"); smap[int(k)] = int(v)
def _rng(seed=None, *a, **k):
    s = smap.get(seed, seed) if isinstance(seed, int) else seed
    if seed in smap or seed in (3,5,7,11): print(f"[audit] default_rng({seed}) -> {s}", file=sys.stderr)
    return _orig(s, *a, **k)
np.random.default_rng = _rng
from planet_hunt import config
import crossyear
def _cache_only(tic, sector):
    hit = sorted(config.MAST_DIR.glob(f"tess*-s{sector:04d}-{tic:016d}-*-s_lc.fits"))
    return hit[0] if hit else None
crossyear._lc_path = _cache_only
import audit_second_signal as second_signal
sys.argv = ["second_signal.py"] + sys.argv[1:]
second_signal.main()
