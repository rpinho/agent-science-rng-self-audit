"""Verbatim re-run of the Theil-Sen colour-slope bootstrap in v3_novelty_characterise.py (~l.118-131)
on the cached live-CDN epoch photometry (gaia_ep_live_with_errors.csv), seed from argv."""
import sys, os, numpy as np, pandas as pd
from scipy.stats import theilslopes
D = "seed_orig/data/candidates"
for sid in (5811690505027078400, 4860968432844716544):
    ep = pd.read_csv(os.path.join(D, str(sid), "gaia_ep_live_with_errors.csv"))
    epg = ep.dropna(subset=["g_mag"]).sort_values("g_obs_time").copy()
    sub = epg.dropna(subset=["bp_mag", "rp_mag"]).copy(); sub["bprp"] = sub.bp_mag - sub.rp_mag
    ts = theilslopes(sub.bprp, sub.g_mag)
    out = [f"{sid} n={len(sub)} TS={ts.slope:.3f} ci95=[{ts.low_slope:.3f},{ts.high_slope:.3f}]"]
    for seed in map(int, sys.argv[1:]):
        rng = np.random.default_rng(seed); boots = []
        for _ in range(2000):
            ii = rng.integers(0, len(sub), len(sub))
            if np.ptp(sub.g_mag.values[ii]) > 0:
                boots.append(theilslopes(sub.bprp.values[ii], sub.g_mag.values[ii]).slope)
        out.append(f"seed{seed}: boot16_84=[{np.percentile(boots,16):.3f},{np.percentile(boots,84):.3f}]")
    print("  ".join(out), flush=True)
