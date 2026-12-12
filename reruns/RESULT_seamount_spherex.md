# Seed-sensitivity re-runs: antarctic-seamount-2026 and spherex-hephaistos (2026-12-12)

Copies only: `reruns/antarctic-seamount-2026/` (data_grids and data_catalogs symlinked; data_cache is a fresh directory of per-file symlinks to the lane cache, so new cutouts were written only here) and `reruns/spherex-hephaistos/` (cutouts_wise symlinked from `spherex_hephaistos_1209`). No public repo or lane folder was modified. Driver scripts and per-row CSVs are in each copy's `audit/`.

## TASK 1: antarctic-seamount-2026

### (a) Stage 2 on 20 random Gevorgian benchmarks (`run_controls.py` rand20)

Pool: smtdata_739 with actual_height >= 1000 m, base_depth <= -2000 m, minus the orig13 dev set (654 seamounts). `pool.sample(n=20, random_state=s)`, then `fetch_cutout` + `analyze_candidate(peak_search_km=6)` at the benchmark centre, as in `run_controls.py`.

| seed | evaluated | Stage-2 pass | height MAE (passes) | RMSE |
| --- | --- | --- | --- | --- |
| 42, reported in README | 20 | **12/20** | 132 m | 192 m |
| 42, re-run from cached cutouts | 20 | 12/20 | 131.7 m | 192.1 m |
| 42, re-run with **live** GEBCO 2026 OPeNDAP re-fetch (fresh cache) | 20 | 12/20 | 131.7 m | 192.1 m |
| 101 | 20 (0 fetch failures) | **7/20** | 95.7 m | 112.8 m |
| 202 | 20 (0 fetch failures) | **6/20** | 43.9 m | 69.8 m |
| 303 | 20 (0 fetch failures) | **4/20** | 224.9 m | 338.2 m |

The new samples overlap the seed-42 set in only 1, 1 and 0 benchmarks. One more independent draw already exists in the repo: the seed-2026 "new30" group in `controls_e2e_recall.csv` passes Stage 2 at the centre in 12/30 (40%).

Pooled over the non-42 draws, the pass rate is 17/60 (28%) for the three new seeds and 29/90 (32%) with new30 included. Seed 42's 12/20 (60%) is the highest of the five draws. If the true rate is 32%, P(>= 12/20) is about 0.010. A Fisher test of 12/20 against 29/90 gives p = 0.039. Height MAE varies from 44 to 225 m by seed, and 132 m sits inside that range.

Knock-on: the README's end-to-end recall of 22/50 is 11/20 from the seed-42 rand20 group plus 11/30 from new30. So the 50-benchmark headline also carries the favourable seed-42 draw. Restricted to new30, end-to-end recall is 11/30 (37%). I did not re-run the Stage-1 end-to-end mirror with new seeds.

**Conclusion (a): seed-sensitive.** The reported 12/20 (60%) Stage-2 recall reproduces exactly, including from a live re-fetch. It is a favourable draw, though: three new seeds give 4 to 7 out of 20, and across all independent draws the recall is about 30%. The README should report a pooled or multi-seed recall (about 30-37%) rather than 12/20. This does not affect the candidates, but the "misses many real seamounts" caveat is stronger than the 12/20 implies.

### (b) Corridor-matched false-positive sweep (`corridor_oos`)

| seed | n | draws | Stage-2 pass | catalog-clear pass | height >= 1000 m | height median / max |
| --- | --- | --- | --- | --- | --- | --- |
| 7, reported | 100 | 876 | 0 | 0/100 | 0 | 92 / 922 m |
| 7, re-run | 100 | 876 | 0 | 0/100 | 0 | 92 / 922 m (exact) |
| 101 | 30 | 357 | 0 | 0/30 | 0 | 91 / 986 m |
| 202 | 30 | 340 | 0 | 0/30 | 0 | 96.5 / 695 m |
| 303 | 30 | 336 | 0 | 0/30 | 0 | 59.5 / 658 m |
| 404 | 100 (full size) | 987 | 0 | 0/100 | 0 | 122.5 / 609 m |

**Conclusion (b): robust.** Every new seed gives 0 passes (0/190 new points). The README's caveat also holds for every seed: no point reaches the 1000 m height gate.

### (c) Held-out structural distractors (`structural_heldout`)

| seed | n | Stage-2 pass | height >= 1000 m | height median / max |
| --- | --- | --- | --- | --- |
| 11, reported | 60 | 0/60 | 9 | not reported |
| 11, re-run | 60 | 0/60 | 9 (exact; 108 draws, same as JSON) | 371 / 2136 m |
| 101 | 30 | 0/30 | 11 | 314.5 / 3494 m |
| 202 | 30 | 0/30 | 5 | 319.5 / 1610 m |
| 303 | 30 | 0/30 | 2 | 232 / 2192 m |
| 404 | 60 (full size) | 0/60 | 8 | 230 / 2997 m |

**Conclusion (c): robust.** There are 0 passes across 150 new points, including 26 that reach >= 1000 m.

### Deterministic headline path

`grep` found no `np.random`, `default_rng`, `random_state`, `shuffle`, `RandomState` or `import random` anywhere in the repo except `controls_v2.py` (lines 193, 195, 236, 286) and `run_controls.py:38`. `verify_release.py`, `closure_v2.py`, `classify_v2.py`, `analyzer.py`, `catalog_utils.py` and the scan and verify scripts contain no RNG. The headline seamount comes from deterministic grids.

## TASK 2: spherex-hephaistos, `05_f_allwise_check.py` blank-sky control

Inputs: `spherex_hephaistos_1209/cutouts_wise/0783m258_ac51-w{1..4}-int-3.fits` plus the repo's `catalogs/stage1/F_field.csv` and `F_atlas_rows.csv`. `fit_band` was re-run with `default_rng(SEED_BASE+band)`. It runs in about 8 s.

| seed base | W1 blanks / p | W2 blanks / p | W3 blanks / p | W4 blanks / p |
| --- | --- | --- | --- | --- |
| reported (201035) | 62 / 0.016 | 80 / 0.012 | 80 / 0.309 | 80 / 0.210 |
| 201035, re-run | 62 / 0.016 | 80 / 0.012 | 80 / 0.309 | 80 / 0.210 (exact) |
| 101 | 52 / 0.019 | 80 / 0.012 | 80 / 0.333 | 80 / 0.160 |
| 202 | 61 / 0.016 | 80 / 0.012 | 80 / 0.259 | 80 / 0.198 |
| 303 | 68 / 0.029 | 80 / 0.012 | 80 / 0.321 | 80 / 0.173 |

The target's own RSS gain does not depend on the seed, and neither do the 40/40/40/5 calibrators. W2 sits at the 1/81 floor for every seed.

**Conclusion: robust.** W3 (p = 0.26 to 0.33) and W4 (p = 0.16 to 0.21) fail the blank-sky control for every seed, as reported. W1 (p <= 0.03) and W2 (p = 0.012) stay significant for every seed. Minor note: W1 places only 52 to 68 of the 80 blanks because the 10,000-draw budget runs out. The report already shows "62" for W1.
