**ACCEPT_WITH_EDITS**

1. In README line 58 and `reruns/RESULT_darkcomp.md` line 38, replace “at most” with “maximum absolute shifts relative to seed 20261211 were approximately” and retain the three rounded values. Both p50 and p95 round down.
2. In `reruns/RESULT_onoff_exotic.md` line 17, replace “Stable (±0.01)” with “Largest endpoint shift from seed 42 was about 0.011.” The README already gives the correct precision.
3. In the same file, line 15, qualify the Gaia G range as “parity-preserving permutation p-values.” In `onoff/log_b_*.txt` these span 0.0151–0.0996, including the cited 0.0626 to 0.0622 change. The separate full-shuffle column spans 0.0163–0.2032.
4. In `reruns/RESULT_petase_planethunt.md` lines 115–116, describe a different ephemeris as a possible explanation for the depth discrepancy. The missing command prevents identifying the cause. Delete the ambiguous “It is about 2.8σ in either case” on line 149. If measured in null standard deviations above each mean, 1.76 gives 2.66–3.19 and 2.096948 gives 3.92–4.63. These distances do not establish Gaussian tail probabilities. Keep the empirical counts in C6.

## Round 2 findings

The revised numerical results reproduce at the stated precision. The three previous blocking discrepancies are resolved. The edits above clarify rounding, test names and interpretation. No headline change is warranted from these checks.

**Mass percentiles.** I matched all 84 claims by claim number and verified source IDs, verdicts and type checks across the four `darkcomp/runs/*/scorecard_A5.csv` files. The same 76 claims had masses in each file. Maximizing absolute differences from 20261211 across those claims and three alternative seeds gave the following results. No verdict or type changed.

| Percentile | Maximum shift (M☉) | Seed | Claim | Source |
|---|---:|---:|---:|---|
| p05 | 0.035817756 | 202 | 16 | 4041396206419566464 |
| p50 | 0.017089421 | 303 | 39 | 5373830443304690176 |
| p95 | 0.056262580 | 101 | 37 | 65932871892708480 |

**Colour bootstrap.** I reran `onoff/c_boot.py` with the clone's cached photometry and extra output digits. Both endpoints for both sources match `log_c.txt` when rounded. The largest change was the lower endpoint for 4860968432844716544, from −0.166021583670 at 42 to −0.176907684186 at 202, an absolute shift of 0.010886100516. For 5811690505027078400 the maximum was 0.001031456069.

**TOI-6000 c.** I used column zero of each 300 × 4 `planethunt/logs/sector_null_arr_*.npy` array, as specified by `audit_second_signal.py`. Means and population standard deviations agree with the logs. The observed statistic was 2.096948178064 at every seed.

| Seed | Mean | SD | ≥ 1.76 | ≥ observed |
|---|---:|---:|---:|---:|
| Original (5) | 1.046157 | 0.267435 | 3/300 | 0/300 |
| 101 | 1.023566 | 0.257889 | 3/300 | 0/300 |
| 202 | 1.013193 | 0.234306 | 0/300 | 0/300 |
| 303 | 1.045440 | 0.268330 | 4/300 | 0/300 |

C6 correctly gives the largest empirical fraction as 4/300 ≈ 0.0133 and disclaims a probability bound. The example parameters match `run_nulls.sh`. The obsolete five-count recommendation is gone. The published p ≈ 0.017 remains unreproduced.

**Exotic seeds.** I checked embedded seed IDs and summed 2,000 times the hit rate for each of 18 fields per JSON. Seeds 42, 101, 202 and 303 yielded 0, 0, 1 and 1 hits per 36,000. The 200 files in `exotic/seeds_1_200/` gave 179 zeros, 20 ones and one two (seed 10). I ran the bundled driver on the supplied inputs for seed 0 and obtained zero. Thus seeds 0–200 give 180 zeros, 20 ones and one two, with mean 22/201 = 0.109453, rounding to 0.11.

## Other required edits

The same-configuration qualification, TOI exception and both code-review entries are present. The Gaia patch passes `git apply --check` against the supplied clone. The two Gaia launchers use configurable paths and the stale injection paragraph is gone. The SPHEREx CSV gives W1 counts of 62, 52, 61 and 68 in original/101/202/303 order, with 80 for W2–W4 throughout. Decimal-token wording and the scanner docstring are corrected. The release placeholder is expected.

This review covers the supplied revision and targeted reruns. The planet-hunt clone was unavailable, so I could not verify the external PAPER.md notice. I did not repeat the full repository audit or scan.
