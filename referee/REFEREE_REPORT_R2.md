**REJECT (FATAL)**

1. **The Gaia mass bound fails on claim 37.** README line 58 says the percentiles move by ≤ 0.036 M☉. In `reruns/darkcomp/runs/{20261211,101}/scorecard_A5.csv`, source 65932871892708480 has `m2_p95` 4.91662036 and 4.86035778. The absolute change is **0.05626258 M☉**. The per-source files agree. Across the three comparisons to the original, maxima for p05, p50 and p95 are 0.035818, 0.017089 and 0.056263 M☉, respectively. Restrict 0.036 to p05 or give the three approximate maxima. Fix `RESULT_darkcomp.md` as well. No type or verdict changed.
2. **The colour bootstrap exceeds the stated limit.** README line 54 says ≤ 0.01. For 4860968432844716544, `reruns/onoff/log_c.txt` line 2 gives a lower endpoint of −0.166 at seed 42 and −0.177 at 202. I reran `c_boot.py` on the clone's cached photometry with more printed digits. The change from −0.166021584 to −0.176907684 is **0.010886100**. Say “up to about 0.011 relative to seed 42.”
3. **C6 gives a false upper bound and the supporting report still recommends the withdrawn correction.** Four of 300 is 0.013333…, greater than the “p ≤ 0.013” in README line 122. Keep the counts and give the largest empirical fraction as 4/300 (≈ 0.0133). These finite counts do not bound the underlying probability. Delete the “0–5 of 300” recommendation still in `RESULT_petase_planethunt.md:145–147`. Five never appears in its rerun table.

These are failures under the stated numerical reproduction bar. I found no new evidence of generated observations.

## Round 1 findings

**F1 resolved.** Lines 10 and 57 now acknowledge the role of the bootstrap and sign flips in T2 and the headline verdicts. I counted each rule separately in the four injection CSVs, checking 64 distinct host, period and signal combinations per rule. I matched all 84 scorecard rows by claim number and checked source IDs, verdicts and type classifications against the clone.

| Injection offset | Frozen pass | Amended pass | Amended unique | Scorecard seed | Surviving claims / sources | Secure | Verdict / type changes |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 56/64 | 7/64 | 64/64 | 20261211 | 36 / 35 | 19 | 0 / 0 |
| 101 | 59/64 | 9/64 | 64/64 | 101 | 36 / 35 | 19 | 0 / 0 |
| 202 | 56/64 | 9/64 | 64/64 | 202 | 36 / 35 | 19 | 0 / 0 |
| 303 | 57/64 | 9/64 | 64/64 | 303 | 36 / 35 | 19 | 0 / 0 |

Offset zero and the original scorecard match the committed CSVs byte for byte. All 57, 55, 55 and 55 amended failures cite the bootstrap. Source 1850894135919411840 gives 0.913, 0.906, 0.912 and 0.905 against 0.90. At 202 another survivor is closer at 0.911. The published 35–37 and 18–20 are uncertainty ranges, distinct from the four observed counts. The code supports 200 noise trials, 1,000 amended resamples and 20,000 mass draws.

**F2 substantially resolved.** Lines 78–81 separate the four levels of coverage and identify the fixed 40-star pool. Qualify line 12's universal original-seed statement to cover only comparisons with the same configuration and explicitly exclude TOI-6000 c. Include the exotic plotting subsample and planet-hunt main selection in the coverage table as review only if applicable. The Gaia launchers reference absent modified `base/scripts` files, and `injection/run_inj.sh` hardcodes a local directory. Supply the patches or qualify lines 39 and 132. Remove the obsolete “Not re-run” injection paragraph in `RESULT_darkcomp.md`.

**F3 substantially resolved in the README, subject to point 3.** The published result is now marked unreproduced. Call the rerun parameters the docstring example used in `run_nulls.sh`. The argument parser supplies no numerical defaults. The four `sectornull_*.log` files show 2.096948 and zero exceedances each. The original null is 1.046 ± 0.267. The published 1.76, 1.05 ± 0.28 and SNR figures 1.006 and 3.2 are correctly identified as published values. The rerun gives SNR null width 1.007 and maximum 3.26. The 3, 3, 0, 4 counts at 1.76 agree with the results table only. The logs give fractions at the observed threshold. Supply the four `sector_null_arr.npy` outputs saved by `audit_second_signal.py:886` or per-seed counts at 1.76 for independent checking. The missing command leaves the cause of the discrepancy uncertain.

## Other checks

- **C1.** The pass counts are 12, 7, 6 and 4 of 20. Mean absolute errors among passes round to 132, 96, 44 and 225 m. The committed new30 contributes 12/30 at centre, giving 29/90 over 88 names outside the seed-42 draw. End-to-end counts are 11/20 and 11/30. All ten null CSVs give zero passes with the stated denominators.
- **C2.** The logs give minima 3.49065, 2.69151, 2.96879 and 3.50106σ with a 6.70765σ maximum. The seven-season description and 2.7–6.7σ envelope hold. The dip CSVs give zero at 1 mag and 97–100% at 2–3 mag and 200 days.
- **C3.** I reran the correlation script at all four seeds. The original CSV matched byte for byte. The ASAS-SN g maxima reproduce the exact fractions 4, 5, 4 and 7 divided by 20,001. The revised bound of 4×10⁻⁴ holds for those four runs. Correct the “identical” Gaia G permutation claim in `RESULT_onoff_exotic.md`. The first Gaia G parity p moves from 0.062597 to 0.062197 at 101. The deterministic correlations agree.
- **C4.** The table gives easy and hard sensitivities of 7/12 and 8/12 initially, reaching 10/12 and 11/12. Specificity is 14/16 easy and 12–15/24 hard (50–62.5%, consistent with the table's whole-percent rounding). Individual panel classifications are absent. The three top PAZy hits in `out.m8` have identities 0.405, 0.755 and 0.407 and lengths 232, 266 and 216. Multiplication and nearest-integer rounding recover 94, 201 and 88.
- **C5.** I summed the field hit rates times 2,000. The four files give 0, 0, 1 and 1 in 36,000. **The directory named `seeds_0_199` contains seeds 1–200**, by both names and embedded IDs. Replace 200 with the missing 0 or relabel the directory and lines 62, 78, 121 and 133. I ran the supplied driver for 0. Both endpoints give zero, so both sets yield 179 zeros, 20 ones and one two (seed 10), mean 0.11. Update the obsolete `dist/` path and restrict “0–1” in the results file to the four runs.
- **SPHEREx.** The W3 and W4 originals round to 0.309 and 0.210. Alternative ranges round to 0.26–0.33 and 0.16–0.20. Specify 80 blanks for those bands. W1 has 52–68.
- **Scan.** Recounting the JSON yields 937/3 and 846/6 length-three/four runs, 15/7 and 2/2 raw/distinct at ≥3 decimals and zero at ≥4. The totals agree on 3,406 files, 6,756,212 decimal tokens, 980,065 at 4–6 decimals and 52,142 versus 52,254 single hits. Use “decimal tokens” on line 10 as well. Math has five two-decimal runs in 9,508 files. The control lengths are 5 and 6. The revised caveats and interpretation are appropriate. The scanner docstring still mentions a shuffled-digit control.
- **Release references.** Line 124 still points to a missing table. Remove the pointer until populated. Link the repo note claimed on line 122 or describe it as planned if pending.

## Scope

All seven supplied clone hashes agree. This round checked release evidence and selected reruns. I did not regenerate the Gaia pipelines, rerun full scans, verify publication metadata or external notices, or independently establish the global call count, missing branches, math inventory or upstream provenance. The inventory arithmetic gives 17 repositories. Claims about unavailable sources remain outside this verification.
