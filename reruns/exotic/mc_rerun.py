"""Re-run of the 3-deg Monte Carlo drop test from 05c_reconcile_fields_and_3deg.py (lines ~336-394),
loop copied verbatim; inputs are the committed CSVs + cached field parquets in repo_copy. Seed from argv."""
import json, math, os, sys
import numpy as np, pandas as pd
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "repo_copy")
F3_DIR = os.path.join(W, "data", "field3deg")
seed = int(sys.argv[1])
def get_system_sids(key, row):
    if key == "CAND_6PLUS_008":
        return [5448465189517583360, 5448465189517583232, 5448465052078103040, 5448465052078627584]
    if pd.isna(row["source_ids"]):
        return []
    return [int(x) for x in str(row["source_ids"]).split(";") if x.strip() and x.strip().lower() != "nan"]
vdf = pd.read_csv(os.path.join(W, "vetted_1deg_summary.csv")).set_index("key")
vgs = pd.read_parquet(os.path.join(W, "data", "vet_gaia_source.parquet")).drop_duplicates("source_id").set_index("source_id")
gs_map = {int(sid): r for sid, r in vgs.iterrows()}
emp_df = pd.read_csv(os.path.join(W, "empirical_3deg_rchance.csv"))
mst_df = pd.read_csv(os.path.join(W, "vetted_mst_summary.csv"))
rng = np.random.default_rng(seed)
shuffle_rates = []
for _, er in emp_df.iterrows():
    key = er["key"]
    if key not in mst_df["key"].values or key in ("CAND_6PLUS_006", "CAND_6PLUS_009", "CAND_5EX_017", "CAND_DEB_W00", "CAND_DEB_W04"):
        continue
    f3 = pd.read_parquet(os.path.join(F3_DIR, f"{key}.parquet"))
    vr = vdf.loc[key]
    sids = set(get_system_sids(key, vr))
    f3_oth = f3[~f3["source_id"].astype("int64").isin(sids)]
    g0 = gs_map[get_system_sids(key, vr)[0]]
    sep_rad_deg = float(er["worst_mst_sep_arcsec"]) / 3600.0
    dpm_arr = np.hypot(f3_oth["pmra"].to_numpy() - float(g0.pmra), f3_oth["pmdec"].to_numpy() - float(g0.pmdec))
    dplx_arr = np.abs(f3_oth["parallax"].to_numpy() - float(g0.parallax))
    sig_c = np.hypot(f3_oth["parallax_error"].to_numpy(), max(float(g0.parallax_error), 0.02))
    pts = f3_oth[(dpm_arr < 3.0) & (dplx_arr <= np.maximum(3.0 * sig_c, 0.30))]
    n_bg = len(pts)
    n_mc = 2000
    rr = np.sqrt(rng.uniform(0.1**2, 2.8**2, n_mc))
    tt = rng.uniform(0, 2*np.pi, n_mc)
    ra_c = float(g0.ra) + (rr * np.cos(tt)) / math.cos(math.radians(float(g0.dec)))
    dec_c = float(g0.dec) + rr * np.sin(tt)
    hits = 0
    # diagnostic (not in original): closest approach of any drop to any bg point, in units of sep
    dmin = np.inf
    if n_bg > 0:
        p_ra = pts["ra"].to_numpy(); p_dec = pts["dec"].to_numpy()
        cosd = math.cos(math.radians(float(g0.dec)))
        for rc, dc in zip(ra_c, dec_c):
            d_deg = np.hypot((p_ra - rc) * cosd, p_dec - dc)
            dmin = min(dmin, d_deg.min())
            if np.any(d_deg <= sep_rad_deg):
                hits += 1
    shuffle_rates.append({"key": key, "n_bg_3deg_tight": n_bg, "sep_as": float(er["worst_mst_sep_arcsec"]),
                          "mc_hit_rate": hits / n_mc, "min_drop_dist_over_sep": (dmin / sep_rad_deg) if n_bg else None})
out = {"seed": seed, "mc_shuffle_2000_per_field": shuffle_rates,
       "mc_total_hits": int(sum(x["mc_hit_rate"] * 2000 for x in shuffle_rates)),
       "mc_total_trials": int(2000 * len(shuffle_rates))}
json.dump(out, open(f"mc_seed_{seed}.json", "w"), indent=1)
print(seed, out["mc_total_hits"], "/", out["mc_total_trials"])
for x in shuffle_rates: print(x)
