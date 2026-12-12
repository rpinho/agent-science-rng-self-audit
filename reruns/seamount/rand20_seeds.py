"""Seed-sensitivity re-run of run_controls.py's rand20 Stage-2 benchmark set."""
import sys, os, json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
from analyzer import OceanDatasets, analyze_candidate, wrap_lon_180, CACHE_DIR
ROOT = Path(__file__).resolve().parent.parent
ORIG13 = ["SIO-00842","SIO-00847","SIO-00848","SIO-00881","SIO-00926","SIO-01053","SIO-01127",
          "SIO-01169","SIO-02112","SIO-02854","SIO-04571","SIO-04802","SIO-04812"]
xl = pd.read_excel(ROOT / "data_catalogs/gevorgian2023/SIO_Seamounts/Methods/smtdata_739.xlsx")
pool = xl[(xl["actual_height"] >= 1000.0) & (xl["base_depth"] <= -2000.0) & (~xl["seamount_name"].isin(ORIG13))]

def cached(lon, lat):
    lon0 = float(wrap_lon_180(lon)); key = f"{lon0:.4f}_{float(lat):.4f}_65.0".replace("-", "m")
    return os.path.exists(f"{CACHE_DIR}/cutout_{key}.npz")

def work(job):
    seed, nm, lon, lat, refh = job
    ds = OceanDatasets(use_opendap=True)
    try:
        res = analyze_candidate(ds.fetch_cutout(lon, lat, half_km=65.0), peak_search_km=6.0)
        return dict(seed=seed, name=nm, status="EVALUATED", pass_all=bool(res["pass_all"]), height_m=res.get("height_m", np.nan),
                    ref_height_m=refh, reject=res.get("reject_reason", ""))
    except Exception as e:
        return dict(seed=seed, name=nm, status="FETCH_FAILED", error=str(e)[:200], ref_height_m=refh)

if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[1:]] or [42, 101, 202, 303]
    jobs = []
    for s in seeds:
        sub = pool.sample(n=20, random_state=s)
        for _, r in sub.iterrows():
            jobs.append((s, r["seamount_name"], float(r["central_longitude"]), float(r["central_latitude"]), float(r["actual_height"])))
    print({s: sum(cached(j[2], j[3]) for j in jobs if j[0] == s) for s in seeds}, "cached of 20", flush=True)
    r42 = set(pool.sample(n=20, random_state=42).seamount_name)
    print({s: len(r42 & {j[1] for j in jobs if j[0] == s}) for s in seeds}, "overlap with seed-42 set", len(pool), "pool", flush=True)
    if os.environ.get("CHECK"): sys.exit(0)
    with ProcessPoolExecutor(max_workers=int(os.environ.get("NW", "4"))) as ex:
        rows = list(ex.map(work, jobs))
    df = pd.DataFrame(rows)
    df.to_csv(ROOT / "audit" / f"rand20_seeds_{'_'.join(map(str, seeds))}.csv", index=False)
    for s in seeds:
        d = df[(df.seed == s) & (df.status == "EVALUATED")]
        p = d[d.pass_all == True]; e = p.height_m - p.ref_height_m
        print(f"seed {s}: evaluated {len(d)}/20, pass {len(p)}/{len(d)}, MAE {e.abs().mean():.1f} m, RMSE {np.sqrt((e**2).mean()):.1f} m", flush=True)
