**REJECT (FATAL)**

1. **A headline result depends on random draws.** The assertion in `bundle/README.md:5` that no headline result has a random step in its path contradicts Gaia's headline of 36 surviving claims and 19 secure types (`gaia-dr4-dark-companion-scorecard/README.md:18`). In `scripts/battery.py:154–173,234–263`, sign flips and resampled visits feed the noise and ≥0.90 stability tests. `scripts/05_verdict.py:23–35` uses the resulting T2 status to decide verdicts. The mass calculation also samples errors (`04_run.py:129–151`). `RESULT_darkcomp.md` documents unchanged counts over four seeds, with one survivor at 0.905–0.913. Report that observed stability and retain the dependence in the description.
2. **The claim of complete reruns and original-seed reproduction is false.** README lines 7 and 34 conflict with its own lines 64–66 and all three explicit omissions in the following examples. `RESULT_darkcomp.md` skips the injection behind A6. `RESULT_seamount_spherex.md` skips new end-to-end recall runs. `RESULT_petase_planethunt.md` skips TOI-6000 MCMC. Even the on-off injection rerun fixes the sampled pool at seed 42 and varies the injection timing. Give a coverage table distinguishing full reruns, partial reruns, checks against prior outputs and code review alone.
3. **TOI-6000 c fails reproduction and C6 misstates the experiment.** In `RESULT_petase_planethunt.md`, Task 2, the published command is unknown. The docstring ephemeris in `planethunt/run_nulls.sh` gives depth 790 versus 781 ppm and observed sector χ²/dof **2.10 versus 1.76**. At 2.10 all four runs give 0/300. At the externally imposed 1.76 the counts are **3, 3, 0, 4** for original, 101, 202, 303. The original-seed fraction is 0.010 versus the quoted ~0.017. Five is inferred from that quotation, absent from the reruns. The code compares against its own observation (`audit_second_signal.py:876–893`). Withdraw C6 as a reproduced correction pending recovery of the original configuration. Report both comparisons separately and describe zero exceedances as a finite count.

I found no instance of random output presented as a measurement in the seven supplied clones. The blockers concern the claims made for the audit and its corrections. A defensible summary would say “We found no evidence of generated values passed off as observations in the code and files examined. Some reported results depend on simulations or resampling. We tested a subset for seed sensitivity.”

## Independent coverage

All seven HEADs match the README hashes. I searched Python and shell sources across the clones for RNG APIs, sampling, shuffles, permutations, seeds, distribution draws and synthetic, simulated, mock, fake, dummy and placeholder data. I checked the uses against the findings table. I found no additional explicit generator site. The table generally groups draws by generator initialization.

| Repository | Evidence and classification |
|---|---|
| Antarctic | `run_controls.py:38` and `controls_v2.py:193–195` sample real benchmarks. Lines 236–247 and 286–303 generate null locations. The second benchmark pool excludes the first draw, so call it disjoint. |
| On-off | `sweep_and_controls.py:281–317` samples up to 40 stars, takes 20 usable baselines and draws dip times. `v3_novelty_characterise.py:126–128` and `v3_r1_colour_estimators.py:110,141,156` resample data. `v3_r4_w1_gaia_correlation.py:66–80` performs two random shuffles and exhaustive even shifts. |
| Gaia | T2 and mass draws above are legitimate inferential steps. `08_injection.py:31–32` generates synthetic orbit parameters for a stated recovery test. |
| Exotic | `05c_reconcile_fields_and_3deg.py:340,360–374` uses 2,000 drops per field despite a stale comment saying 500. `08_build_ranked_and_figures.py:795–799` samples the plot background only. |
| Marine | `build_chimera_controls.py:71–73` shuffles inputs to a labelled synthetic validation panel. I found no explicit RNG in candidate selection. |
| SPHEREx | `05_f_allwise_check.py:82–84` draws blank aperture offsets for an empirical control. |
| ESO | No explicit generator or apparent synthetic measurement in the searched scripts. |

## Report traces and independent reruns

I ran both complete on-off scripts in local data copies, changing only the seed for alternatives. I ran the supplied exotic driver against its cached fields. The original on-off colour CSV, both correlation CSVs and both periodogram CSVs matched the committed files byte for byte. All four exotic JSON objects matched the bundled rerun objects.

| Source and quoted result | Original | 101 | 202 | 303 |
|---|---:|---:|---:|---:|
| `REPORT_ON_OFF_STARS.md:204`, r−i slope 3.5–6.7σ, low endpoint from seven-season bootstrap | 3.4906 (20261210) | 2.6915 | 2.9688 | 3.5011 |
| Same report line 271, ASAS-SN g parity-preserving p ≤ 2×10⁻⁴, maximum over 14 rows | 4/20001 (20261211) | 5/20001 | 4/20001 | 7/20001 |
| `REPORT_EXOTIC_MULTIPLES.md:295,301`, 0 hits in 36,000, about 0.11 expected | 0 (42) | 0 | 1 | 1 |

All three quotations are accurate. **C2** gives the observed envelope 2.7–6.7σ including the 6.7077σ WLS endpoint. **C3** rounds the observed maximum of 0.00034998 upward appropriately. Restrict both to these seeds and remove “seed-proof” from `RESULT_onoff_exotic.md`. The Gaia G permutation column also varies, even though the deterministic correlations agree.

**C5** holds for the four named seeds only. I reused the field selections and vectorized the distance check over seeds 0–199. The frequencies were 179 zeros, 20 ones and one two, mean 0.11. I confirmed seed 10 separately with the unchanged driver, one hit each in CAND_DEB_W02 and CAND_DEB_W03. State both the four-run result and the full 0–2 range. The two single hits at 202 and 303 were in CAND_5EX_EB_JERK and CAND_5EX_019 respectively.

## Other consistency checks

- **C1** matches the Stage-2 CSVs. I recovered 12, 7, 6 and 4 passes of 20 and rounded MAEs 132, 96, 44 and 225 m. The committed `controls_e2e_recall.csv` gives 12/30 at centre for new30. The 29/90 excludes seed 42 and represents 88 distinct names. Including 42 gives 41/110 draws. Keep separate the end-to-end 11/20 + 11/30. Antarctic README line 111 quotes the original correctly.
- **C4** agrees with the supplied table, 58–83% easy and 67–92% hard. Replace “specificity stable” with 88% easy and 50–62% hard. Remove “each was favourable or loosely rounded” since the original sensitivity was the lowest and several original numbers were accurate for their seed.
- SPHEREx README line 23 and the rerun table agree on W3/W4 at 0.309/0.210. Alternative ranges round to 0.26–0.33 and 0.16–0.20. The 80 blanks apply to these bands. W1 achieved 52–68. Reserve “stable” for the qualitative conclusions where numerical ranges change, including the on-off injection peak of 97–100%.
- The promised new-version table at README line 93 is absent. Link the actual corrected releases or describe proposed wording. List omitted reproduction files, including the exotic 200-seed distribution, Gaia run directories, marine novelty alignment output and planet-hunt null arrays. The bundle alone cannot substantiate all claimed reproductions.

## Signature scan

I ran the supplied scanner with default seeds. The positive control gave 2 files, 17 tokens and 5 raw detections representing the two planted sequences of lengths 6 and 5. Exotic gave 44 files, 312,743 tokens, 66,119 eligible at 4–6 decimals, 8,975 single hits and 556 runs. Both sets of run records matched the corresponding JSON entries after path normalization and sorting.

I recounted the JSON runs and read the single-hit totals. The README table is correct for the **data repositories**.

| Metric | Common | Arbitrary |
|---|---:|---:|
| Raw length 3 / length 4 | 937 / 3 | 846 / 6 |
| All values ≥3 decimals, raw / distinct value tuples | 15 / 7 | 2 / 2 |
| All values ≥4 decimals | 0 | 0 |
| Single hits at 4–6 decimals | 52,142 | 52,254 |

The common ≥3-decimal matches occupy ten file/sequence/position locations. One tuple repeats across four archive files. The six distinct archive tuples are in NEOWISE or AllWISE files. I see no VizieR path among those matches. The seventh tuple agrees with `evidence/soil/novelty.tsv:142–144`. The alignment explanation is plausible from the table, but the cited `novelty_check/out.m8` is absent. Math has a separate 9,508 files, 225,159 tokens and five low-precision runs with no corresponding null scan.

Replace “nothing beyond chance” with “Neither seed set yielded a run with every value at four or more decimal places. We investigated the seven distinct common-seed triplets at three or more places.” A single comparison set gives no estimate of variation across seed sets. Duplicate streams, repeated data and text/column overlap make raw runs dependent. The 940 versus 852 comparison alone establishes neither an excess nor its absence.

The README acknowledges limited generators, seeds and transformations. Add the 30,000,000-byte cap, extension filter, skipped scientific notation and integers, 2–6 decimal matching, uniform-only scaling and heuristic column splitting. The 6,756,212 count includes decimal tokens outside matching precision. Ignored numbers can also make separated values adjacent. The script's docstring mentions a shuffled-digit control, but the supplied comparison changes seeds.

## Scope limits

I did not independently inspect the missing planet-hunt branches or math repositories, verify the global call count, check external publication status, reconstruct upstream data provenance, or rerun the other pipelines and full-corpus scans. Those comparisons rely on the supplied records. No conclusion here excludes hidden generation upstream, inside dependencies or in unexamined files.
