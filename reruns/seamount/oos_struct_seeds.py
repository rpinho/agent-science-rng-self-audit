"""Seed-sensitivity re-run of controls_v2.corridor_oos / structural_heldout (results kept under audit/, summary JSON untouched)."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, pandas as pd
import controls_v2 as c2
from analyzer import OceanDatasets
from catalog_utils import CatalogMatcher
OUT = Path(__file__).resolve().parent

if __name__ == "__main__":
    jobs = [a.split(":") for a in sys.argv[1:]]  # e.g. struct:11:60 oos:101:30
    cm = CatalogMatcher(); ds = OceanDatasets(use_opendap=True)
    cand = pd.read_csv(c2.ROOT_DIR / "candidates_v1_input.csv")[["peak_lon", "peak_lat"]].values.tolist()
    for kind, seed, n in jobs:
        seed, n = int(seed), int(n)
        if kind == "oos":
            df, meta = c2.corridor_oos(cm, ds, cand, n_target=n, seed=seed)
            ev = df[df.status == "EVALUATED"]
            meta.update(n_pass_and_catalog_clear=int(((ev.pass_all == True) & (ev.ch1_catalog_ok == True)).sum()))
        else:
            df, meta = c2.structural_heldout(cm, ds, n_target=n, seed=seed)
            ev = df[df.status == "EVALUATED"]
        df.to_csv(OUT / f"{kind}_seed{seed}_n{n}.csv", index=False)
        h = ev.height_m.astype(float)
        meta.update(kind=kind, seed=seed, n_target=n, n_seeds=int(len(df)), n_evaluated=int(len(ev)),
                    n_fetch_failed=int((df.status != "EVALUATED").sum()), n_stage2_pass=int((ev.pass_all == True).sum()),
                    n_height_ge_1000=int((h >= 1000).sum()), height_median=float(h.median()), height_max=float(h.max()))
        print("RESULT", json.dumps(meta, default=float), flush=True)
