import sys, importlib.util
from pathlib import Path
import pandas as pd
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fchk", here / "f_allwise_seeded.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.ROOT = here.parent; m.ARCH = m.ROOT / 'catalogs/stage1'
rows = []
for base in [201035, 101, 202, 303]:
    m.SEED_BASE = base
    for band in (1, 2, 3, 4):
        _, frame, st = m.fit_band(band)
        rows.append(dict(seed_base=base, band=band, n_cal=st['n_cal'], n_empty=st['n_empty'], blank_p=st['empty_p'],
                         target_pos_gain=frame.iloc[0].pos_gain))
        print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(here / "blank_p_by_seed.csv", index=False)
