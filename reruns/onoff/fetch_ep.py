import sys, os, pandas as pd
sys.path.insert(0, "reruns/onoff/seed_orig/scripts")
from gaia_cdn import fetch_ep_batch_cdn
sids = [int(x) for x in open("reruns/onoff/quiet40_sids.txt").read().split()]
ep_map = fetch_ep_batch_cdn(sids)
rows = []
for s in sids:
    if s in ep_map:
        d = ep_map[s].copy(); d["source_id"] = s; rows.append(d)
out = pd.concat(rows, ignore_index=True)
for c in out.columns:
    if out[c].dtype == object: out[c] = out[c].astype(str)
out.to_csv("reruns/onoff/d_inject/quiet40_ep.csv", index=False)
print("fetched", len(ep_map), "of", len(sids), "rows", len(out))
