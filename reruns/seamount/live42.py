"""Re-fetch the seed-42 rand20 cutouts live from GEBCO OPeNDAP into a fresh cache and re-run Stage 2."""
import sys, os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
import analyzer
LIVE = str(Path(__file__).resolve().parent / "livecache42")
analyzer.CACHE_DIR = LIVE
ORIG13 = ["SIO-00842","SIO-00847","SIO-00848","SIO-00881","SIO-00926","SIO-01053","SIO-01127",
          "SIO-01169","SIO-02112","SIO-02854","SIO-04571","SIO-04802","SIO-04812"]
def work(j):
    analyzer.CACHE_DIR = LIVE
    nm, lo, la, h = j
    res = analyzer.analyze_candidate(analyzer.OceanDatasets(True).fetch_cutout(lo, la, 65.0), peak_search_km=6.0)
    return dict(name=nm, pass_all=bool(res["pass_all"]), height_m=res.get("height_m", np.nan), ref_height_m=h, reject=res.get("reject_reason", ""))
if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    xl = pd.read_excel(root / "data_catalogs/gevorgian2023/SIO_Seamounts/Methods/smtdata_739.xlsx")
    pool = xl[(xl.actual_height >= 1000) & (xl.base_depth <= -2000) & (~xl.seamount_name.isin(ORIG13))]
    sub = pool.sample(n=20, random_state=42)
    jobs = [(r.seamount_name, float(r.central_longitude), float(r.central_latitude), float(r.actual_height)) for r in sub.itertuples()]
    with ProcessPoolExecutor(4) as ex: d = pd.DataFrame(list(ex.map(work, jobs)))
    d.to_csv(Path(LIVE).parent / "live42.csv", index=False)
    p = d[d.pass_all]; e = p.height_m - p.ref_height_m
    print(f"LIVE seed 42: pass {len(p)}/20 MAE {e.abs().mean():.1f} RMSE {np.sqrt((e**2).mean()):.1f}", flush=True)
