"""Injection loop copied verbatim from sweep_and_controls.py (~l.281-357); baselines rebuilt from the same 40
quiet stars (q_cand.sample(40, random_state=42) on committed negative_controls_rigorous.csv) with Gaia DR4 EP
re-fetched from the ESA CDN. Seed from argv."""
import sys, numpy as np, pandas as pd
seed = int(sys.argv[1])
sids = [int(x) for x in open("../quiet40_sids.txt").read().split()]
ep = pd.read_csv("quiet40_ep.csv")
baselines = []
for s in sids:
    e = ep[ep.source_id == s]
    if len(e):
        epq = e.dropna(subset=["g_mag", "bp_mag", "rp_mag"]).sort_values("g_obs_time")
        if len(epq) >= 35 and (epq["g_mag"].max() - epq["g_mag"].min()) < 0.25:
            baselines.append((s, epq["g_obs_time"].to_numpy(), epq["g_mag"].to_numpy(), epq["bp_mag"].to_numpy(), epq["rp_mag"].to_numpy()))
    if len(baselines) >= 20:
        break
print("n_baselines", len(baselines), file=sys.stderr)
rng_np = np.random.default_rng(seed)
inj_rows = []
for amp in [1.0, 1.5, 2.0, 2.5, 3.0]:
    for dur in [15.0, 60.0, 200.0, 600.0, 1200.0]:
        n_tot = n_s1 = n_full_strict = n_full_relax = 0
        for _, t, g0, bp0, rp0 in baselines:
            tspan = t.max() - t.min()
            for _ in range(15):
                t0 = rng_np.uniform(t.min() + 0.05 * tspan, t.max() - 0.05 * tspan)
                dg = amp * np.exp(-0.5 * ((t - t0) / (dur / 2.355)) ** 2)
                gv = g0 + dg; bpv = bp0 + 1.25 * dg; rpv = rp0 + 0.80 * dg
                keep_g = gv <= 20.7
                keep_xp = keep_g & (bpv <= 20.7) & (rpv <= 20.7)
                gv_k = gv[keep_g]
                n_tot += 1
                s1_ok = (len(gv_k) >= 20 and float(np.median(gv_k)) <= 16.5
                         and float(np.max(gv_k) - np.min(gv_k)) >= 1.5
                         and float(np.quantile(gv_k, 0.95) - np.quantile(gv_k, 0.05)) >= 0.7
                         and float(pd.Series(gv_k).skew()) > 0.8)
                if s1_ok:
                    n_s1 += 1
                if s1_ok and int(keep_xp.sum()) >= 10:
                    gx, bx, rx = gv[keep_xp], bpv[keep_xp], rpv[keep_xp]
                    g_mean_approx = float(-2.5 * np.log10(np.mean(10.0 ** (-0.4 * gv_k))))
                    sync_ok = ((float(np.max(bx) - np.min(bx)) >= 0.4) and (float(np.max(rx) - np.min(rx)) >= 0.4)
                               and (float(np.corrcoef(gx, bx)[0, 1]) > 0.4) and (float(np.corrcoef(gx, rx)[0, 1]) > 0.4))
                    if sync_ok and g_mean_approx <= 16.5:
                        n_full_strict += 1
                    if sync_ok and g_mean_approx < 16.6:
                        n_full_relax += 1
        inj_rows.append({"amp_mag": amp, "dur_days": dur, "n_trials": n_tot,
            "n_s1_strict": n_s1, "rec_s1_strict_pct": round(100.0 * n_s1 / max(n_tot, 1), 1),
            "n_full_strict": n_full_strict, "rec_full_strict_pct": round(100.0 * n_full_strict / max(n_tot, 1), 1),
            "n_full_relaxed": n_full_relax, "rec_full_relaxed_pct": round(100.0 * n_full_relax / max(n_tot, 1), 1)})
pd.DataFrame(inj_rows).to_csv(f"dip_injection_seed{seed}.csv", index=False)
