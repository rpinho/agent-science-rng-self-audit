import pandas as pd, numpy as np, sys
RR="reruns/darkcomp"
rd=lambda f: pd.read_csv(f,dtype={"source_id":str})
ref_ps=rd(f"{RR}/base/out/per_source_A5.csv").set_index("source_id"); ref_sc=rd(f"{RR}/base/out/scorecard_A5.csv")
def summ(sc): return int((sc.verdict=="SURVIVES").sum()), int((sc.type_check=="secure").sum()), int(sc[sc.verdict=="SURVIVES"].source_id.nunique())
print("committed: survive/secure/surv_src", summ(ref_sc), sc_vc:=ref_sc.verdict.value_counts().to_dict())
for s in sys.argv[1:]:
    try: ps=rd(f"{RR}/run_{s}/out/per_source_A5.csv").set_index("source_id"); sc=rd(f"{RR}/run_{s}/out/scorecard_A5.csv")
    except FileNotFoundError: print(s,"missing"); continue
    print(f"\n=== seed {s}: survive/secure/surv_src", summ(sc), sc.verdict.value_counts().to_dict())
    m=ref_sc.merge(sc,on="claim_no",suffixes=("_ref",""))
    fl=m[(m.verdict_ref!=m.verdict)|(m.type_check_ref.fillna("")!=m.type_check.fillna(""))]
    for r in fl.itertuples():
        print(f"  claim {r.claim_no} {r.source_id}: {r.verdict_ref}/{r.type_check_ref} -> {r.verdict}/{r.type_check}; boot {r.boot_stable_ref} -> {r.boot_stable}; p {r.p_noise_ref:.4f}->{r.p_noise:.4f}")
    # numeric diffs
    common=ref_ps.index.intersection(ps.index)
    for c in ["p_noise","boot_stable","m2_p05","m2_p50","m2_p95","D_obs","unique_ok","t2"]:
        a=ref_ps.loc[common,c]; b=ps.loc[common,c]
        if a.dtype.kind in "fi":
            d=(a-b).abs(); print(f"  {c}: n_diff={(d>1e-9).sum()} maxabs={np.nanmax(d.values) if d.notna().any() else 0:.4g}")
        else:
            print(f"  {c}: n_diff={(a.astype(str)!=b.astype(str)).sum()}")
    bs=pd.DataFrame({"ref":ref_ps.boot_stable,"new":ps.boot_stable}).dropna()
    print("  boot_stable sources (ref in 0.8-0.97):"); print((bs[(bs.ref>0.8)&(bs.ref<0.97)]).T.to_string())
    ctl=rd(f"{RR}/run_{s}/out/controls_A5.csv"); cref=rd(f"{RR}/base/out/controls_A5.csv")
    cd=cref.merge(ctl,on=["role","source_id"],suffixes=("_ref",""))
    cd=cd[(cd.verdict_ref!=cd.verdict)|(cd.type_ref.fillna("")!=cd.type.fillna(""))]
    print("  control flips:", cd[["role","source_id","verdict_ref","verdict","type_ref","type"]].to_dict("records"))
    k=rd(f"{RR}/run_{s}/out/controls_c4_tjayasinghe_A5.csv"); print("  C4 agree", int(k.agree.sum()), "cat", int(k.reason_agree.sum()))
