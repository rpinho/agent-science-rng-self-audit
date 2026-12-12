"""Blacklight-signature scan: do any reported values equal the first N outputs of common seeds?

For each seed in SEEDS and each common generator call, take the first N outputs and index them by
their value rounded to d decimals (d = 2..6). Then walk every released text file (csv/tsv/json/md/txt,
in file order) and look for runs of >= MINRUN consecutive reported numbers that equal consecutive
generator outputs at the reported precision. Single coincidental matches at 2-3 decimals are expected
by chance, so the run length is what counts; we also report how many 4+-decimal values match any
output at all; run it again with SEEDS set to arbitrary seeds for a comparison set.

Usage: python blacklight_scan.py OUT.json ROOT [ROOT ...]   (ROOT = directory or file list)
"""
import json, os, re, random, sys
import numpy as np

SEEDS = [int(x) for x in os.environ.get("SEEDS", "0,1,42,1234,2024,123,2026,7,12345").split(",")]
N = 2000
MINRUN = 3
EXT = (".csv", ".tsv", ".json", ".md", ".txt", ".tex", ".ecsv")
MAXBYTES = 30_000_000
NUM = re.compile(r"(?<![\w.])-?\d+\.\d+(?:[eE][-+]?\d+)?")


def streams():
    out = {}
    for s in SEEDS:
        np.random.seed(s); out[f"np.random.seed({s}).rand"] = np.random.rand(N)
        np.random.seed(s); out[f"np.random.seed({s}).randn"] = np.random.randn(N)
        np.random.seed(s); out[f"np.random.seed({s}).uniform(0,100)"] = np.random.uniform(0, 100, N)
        np.random.seed(s); out[f"np.random.seed({s}).normal(0,1)"] = np.random.normal(0, 1, N)
        g = np.random.default_rng(s); out[f"default_rng({s}).random"] = g.random(N)
        g = np.random.default_rng(s); out[f"default_rng({s}).normal"] = g.normal(size=N)
        g = np.random.default_rng(s); out[f"default_rng({s}).standard_normal"] = g.standard_normal(N)
        g = np.random.default_rng(s); out[f"default_rng({s}).uniform(0,100)"] = g.uniform(0, 100, N)
        r = random.Random(s); out[f"random.Random({s}).random"] = np.array([r.random() for _ in range(N)])
        r = random.Random(s); out[f"random.Random({s}).gauss"] = np.array([r.gauss(0, 1) for _ in range(N)])
    # common scalings of the uniform streams
    for k in list(out):
        if k.endswith((".rand", ".random")):
            out[k + "*100"] = out[k] * 100
            out[k + "*10"] = out[k] * 10
    return out


def build_index(st):
    idx = {}
    for name, arr in st.items():
        for d in range(2, 7):
            r = np.round(arr, d)
            for i, v in enumerate(r):
                idx.setdefault((d, float(v)), []).append((name, i))
    return idx


def files(roots):
    for root in roots:
        if os.path.isfile(root):
            yield root; continue
        for dp, dn, fn in os.walk(root):
            dn[:] = [x for x in dn if x not in (".git", ".venv", "venv", "__pycache__", "node_modules")]
            for f in fn:
                if f.lower().endswith(EXT):
                    p = os.path.join(dp, f)
                    if os.path.getsize(p) <= MAXBYTES:
                        yield p


def scan(path, idx):
    try:
        txt = open(path, errors="ignore").read()
    except Exception:
        return None
    # sequences: whole file in reading order, plus every column of delimited lines (csv/tsv/markdown)
    seqs = [("text", txt)]
    cols = {}
    for line in txt.splitlines():
        parts = re.split(r"[,\t|;]", line)
        if len(parts) >= 2:
            for j, c in enumerate(parts):
                cols.setdefault(j, []).append(c.strip())
        else:
            for j in cols:
                cols[j].append("")
    for j, c in cols.items():
        seqs.append((f"col{j}", "\n".join(c)))
    agg = dict(n_numbers=0, n_4plus_dec=0, hits_4plus_dec=0, runs=[])
    for tag, t in seqs:
        r = scan_seq(t, idx)
        if tag == "text":
            agg.update(n_numbers=r["n_numbers"], n_4plus_dec=r["n_4plus_dec"], hits_4plus_dec=r["hits_4plus_dec"])
        for run in r["runs"]:
            run["seq"] = tag
            agg["runs"].append(run)
    return agg


def scan_seq(txt, idx):
    toks = []
    for m in NUM.finditer(txt):
        s = m.group(0)
        if "e" in s.lower():
            continue
        d = len(s.split(".")[1])
        if d < 2 or d > 6:
            toks.append(None); continue
        toks.append((d, float(s), s))
    hits4 = 0; n4 = 0; runs = []
    # matches per token: set of (name, i)
    M = []
    for t in toks:
        if t is None:
            M.append(set()); continue
        d, v, s = t
        ms = set(idx.get((d, v), []))
        M.append(ms)
        if d >= 4:
            n4 += 1
            if ms:
                hits4 += 1
    for k in range(len(M)):
        for (name, i) in M[k]:
            L = 1
            while k + L < len(M) and (name, i + L) in M[k + L]:
                L += 1
            if L >= MINRUN and not (k > 0 and (name, i - 1) in M[k - 1]):
                runs.append(dict(pos=k, len=L, stream=name, start=i,
                                 values=[toks[k + j][2] for j in range(L)]))
    return dict(n_numbers=len(toks), n_4plus_dec=n4, hits_4plus_dec=hits4, runs=runs)


def main():
    out, roots = sys.argv[1], sys.argv[2:]
    st = streams(); idx = build_index(st)
    res = {"seeds": SEEDS, "N": N, "streams": len(st), "minrun": MINRUN, "files": {}}
    tot = dict(files=0, numbers=0, n4=0, h4=0, runs=0)
    for p in files(roots):
        r = scan(p, idx)
        if not r:
            continue
        tot["files"] += 1; tot["numbers"] += r["n_numbers"]; tot["n4"] += r["n_4plus_dec"]
        tot["h4"] += r["hits_4plus_dec"]; tot["runs"] += len(r["runs"])
        if r["runs"] or r["hits_4plus_dec"]:
            res["files"][p] = r
    res["totals"] = tot
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(tot))
    for p, r in res["files"].items():
        for run in r["runs"]:
            print("RUN", p, run["len"], run["stream"], run["start"], run["values"][:6])


if __name__ == "__main__":
    main()
