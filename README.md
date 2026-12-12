# Did our AI agents report random numbers as data? A self-audit of 17 open-science repos

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25127585.svg)](https://doi.org/10.5281/zenodo.25127585)

Blacklight found about 500 published papers that report NumPy random output as data. This repository checks our own agent-built open-science releases for the same failure: a coding agent quietly generating random or synthetic numbers that end up presented as results.

**Result: we found no generated values passed off as observations in the code and files we examined.** Across 17 public repositories and 13 release branches we found more than 100 calls to a random generator. Each is one of:
- a control or null test, a bootstrap, a permutation test, or an injection–recovery test;
- Monte Carlo error propagation or an MCMC start;
- a plotting subsample, or a randomized search whose output is then checked exactly.

No reported measurement or candidate is produced by a random step. Some verdicts do rest on resampling tests. The largest case is the Gaia DR4 dark-companion scorecard, whose survivor count depends on a bootstrap and on noise trials; it is unchanged at four seeds. A scan of 6.8 million reported decimal tokens for the first outputs of nine common seeds (including 42) found no run in which every value matched at four or more decimals. The seven 3-decimal matches are explained [below](#signature-scan).

We re-ran most of the random steps that feed a reported number with three new seeds ([coverage](#re-run-coverage)). Wherever the original seed was re-run with the same configuration, it reproduced the committed output (TOI-6000 c excluded: its configuration was not recorded). The re-runs showed that five reported statistics depend on the seed draw and were quoted from a single draw, so we now give them as ranges ([corrections](#corrections)). A sixth (a p-value for TOI-6000 c) could not be reproduced because its configuration was not recorded. None of this changes a candidate or a verdict.

This audit was done by the same team that built the repos, so it is not independent of them. "None found" applies only to the method below.

## What was audited

Every public repo behind our Zenodo records and Hexagon preprints, cloned fresh on 2026-12-12:

| Repo | Commit | Record |
|---|---|---|
| [antarctic-seamount-2026](https://github.com/rpinho/antarctic-seamount-2026) | c1ba5f2 | [10.5281/zenodo.25105098](https://doi.org/10.5281/zenodo.25105098) |
| [on-off-stars-2026](https://github.com/rpinho/on-off-stars-2026) | 1694fce | [10.5281/zenodo.25106970](https://doi.org/10.5281/zenodo.25106970) |
| [gaia-dr4-dark-companion-scorecard](https://github.com/rpinho/gaia-dr4-dark-companion-scorecard) | 787228f | [10.5281/zenodo.25108959](https://doi.org/10.5281/zenodo.25108959) |
| [marine-sediment-petase-candidates](https://github.com/rpinho/marine-sediment-petase-candidates) | 8b32ce6 | [10.5281/zenodo.25112072](https://doi.org/10.5281/zenodo.25112072) |
| [exotic-star-multiples-2026](https://github.com/rpinho/exotic-star-multiples-2026) | 16a2d19 | [10.5281/zenodo.25075218](https://doi.org/10.5281/zenodo.25075218) |
| [spherex-hephaistos](https://github.com/rpinho/spherex-hephaistos) | 04c678a | [10.5281/zenodo.25075224](https://doi.org/10.5281/zenodo.25075224) |
| [eso-planet-eating-twins-2026](https://github.com/rpinho/eso-planet-eating-twins-2026) | 8d4e8ff | [10.5281/zenodo.25075216](https://doi.org/10.5281/zenodo.25075216) |
| [planet-hunt](https://github.com/rpinho/planet-hunt) (main + 13 release branches) | 0ea79fe | 8 records (DECam DISC1, Gaia DR4 waves, TESS candidates) |
| [math-certificates](https://github.com/rpinho/math-certificates) and 8 certificate repos (c82, c86, Korenblum c68, tetrahedron, c42, c44, c70, c100) | various | 4 Zenodo records and the Hexagon preprints |

Three Zenodo records (25075226, 24955318, 24955314) have no linked GitHub repository and were not audited. We did not audit upstream data provenance or code inside dependencies.

## Method

1. **Find.** `git grep` on every branch for `np.random`, `default_rng`, `RandomState`, `random`, `random_state`, `.seed(`, `.rvs(`, `permutation`, `shuffle`, `mt19937`, `srand`, `rand()`, `torch.rand`, `jax.random`, `make_blobs`, `make_classification`, and for `synthetic|simulat|mock|fake|dummy|placeholder`. We read every hit in context. The table below groups draws by the generator they come from.
2. **Classify.** Each site is legitimate (bootstrap, decoy or null, injection–recovery, sampling of real objects, Monte Carlo error propagation, plotting), suspicious, or fabricating.
3. **Trace.** Each site is followed to the README or report number, table or figure it feeds.
4. **Re-seed.** Where the inputs were available, random steps that feed a reported number were re-run in a copy: the original seed first, to check that it reproduces the committed output, then seeds 101, 202 and 303. See [coverage](#re-run-coverage). Scripts, seed diffs and outputs are in [`reruns/`](reruns/).
5. **Signature scan.** [`scan/blacklight_scan.py`](scan/blacklight_scan.py) is described [below](#signature-scan).

## Findings

LEGIT = a legitimate statistical use. The seed column gives the original seed's value, then seeds 101 / 202 / 303.

| Repo | file:line | Purpose | Reaches a reported result? | Seed sensitivity (original → 101 / 202 / 303) | Verdict |
|---|---|---|---|---|---|
| antarctic-seamount | controls_v2.py:193, run_controls.py:38 | picks 20 real benchmark seamounts (Gevorgian et al. 2023), seed 42 | README: "random set (seed 42) 12/20, MAE 132 m" | **12/20 → 7, 6, 4 of 20**; MAE 132 → 96 / 44 / 225 m | LEGIT; corrected (C1) |
| antarctic-seamount | controls_v2.py:195 | 30 more real benchmarks, a disjoint draw (seed 2026) | end-to-end 22/50 (= 11/20 + 11/30) | not re-drawn; 12/30 Stage-2 at the committed draw | LEGIT; covered by C1 |
| antarctic-seamount | controls_v2.py:236 | null test: random deep-water points | 0/100 Stage-2 passes | 0/100 reproduced; 0/30 at each new seed; 0/100 at seed 404 | LEGIT |
| antarctic-seamount | controls_v2.py:286 | null test: random points on mapped fracture zones and ridges | 0/60 | 0/60 reproduced; 0/30 at each new seed; 0/60 at seed 404 | LEGIT |
| antarctic-seamount | headline path (verify_release, closure_v2, classify_v2, analyzer) | the seamount itself | headline | no random step | — |
| on-off-stars | scripts/sweep_and_controls.py:281, 293 | dip injection into 20 real quiet Gaia light curves | 1.0-mag dips recovered at 0%; peak 98–99% | 0% at every seed; peak 97–100%. Only the injection draws were re-seeded; the 40-star pool stayed at seed 42 | LEGIT |
| on-off-stars | scripts/v3_novelty_characterise.py:126 | bootstrap CI on a colour slope | CSV only | CI endpoints move by up to about 0.011 from seed 42 | LEGIT |
| on-off-stars | scripts/v3_r1_colour_estimators.py:34 | bootstrap errors for colour-change estimators | r−i "3.5–6.7σ" | low end (year-block bootstrap, about 7 seasons) **3.49 → 2.69 / 2.97 / 3.50σ** | LEGIT; corrected (C2) |
| on-off-stars | scripts/v3_r4_w1_gaia_correlation.py:31 | 20,000-permutation tests | "p ≤ 2×10⁻⁴" (ASAS-SN g) | max p 2.0e-4 → 2.5e-4 / 2.0e-4 / **3.5e-4** | LEGIT; corrected (C3) |
| gaia-dr4-dark-companion | scripts/battery.py:154 (173, 234) | 200 sign-flip noise trials; 1,000-resample visit bootstrap. **These decide T2 and so feed the headline verdicts** | 36 of 84 claims survive, 19 type secure | byte-identical scorecard at the original seed; 36 / 19 with no verdict flips at every seed. Closest source 0.905–0.913 against the 0.90 bar, so a rarer seed could flip it; the repo already states a 35–37 / 18–20 range | LEGIT |
| gaia-dr4-dark-companion | scripts/04_run.py:129 | 20,000-draw mass Monte Carlo from catalogue errors | type-secure class | maximum absolute shifts of the companion-mass percentiles relative to seed 20261211 were approximately 0.036 (p05), 0.017 (p50) and 0.056 M☉ (p95); no type or verdict changes | LEGIT |
| gaia-dr4-dark-companion | scripts/08_injection.py:31 | synthetic long-period orbits injected into real epoch astrometry (a labelled recovery test) | false-negative rate behind amendment A6 | amended rules 7/64 pass, reproduced exactly → 9/64 at each of offsets 101, 202, 303; frozen rules 56/64 → 59, 56, 57/64; uniqueness passes 64/64 every time, so the A6 conclusion holds | LEGIT |
| marine-sediment-petase | scripts/build_chimera_controls.py:71–73 | chooses which real Swiss-Prot proteins to fuse into a **synthetic chimera control, labelled as such** | "58–67% sensitivity, 54–88% specificity, unreliable" | sensitivity easy/hard 58/67% → 75/75, 67/75, 83/92%; specificity 88% easy at every seed, 50–62% hard | LEGIT; corrected (C4) |
| marine-sediment-petase | candidate pipeline | HMM, mmseqs, fold, triad and ORF thresholds | the 4 candidates | no random step found (code review); the 1,332 decoys are real Swiss-Prot entries | — |
| exotic-star-multiples | 05c_reconcile_fields_and_3deg.py:340 | Monte Carlo of random positions in real 3° Gaia fields | "0 hits in 36,000" | **0 → 0 / 1 / 1**. Seeds 0–200: 180 give 0 hits, 20 give 1, 1 gives 2 (seed 10); mean 0.11, the report's analytic value | LEGIT; corrected (C5) |
| exotic-star-multiples | 08_build_ranked_and_figures.py:795 | subsample of real field stars | grey background of one figure | none | LEGIT |
| spherex-hephaistos | 05_f_allwise_check.py:82 | 80 random blank-sky apertures in real WISE images | "W3 p = 0.309, W4 p = 0.210" | reproduced; with 80 blanks each, W3 0.26–0.33 and W4 0.16–0.20 at new seeds, both still failing the control (W1 places 52–68 blanks) | LEGIT |
| eso-planet-eating-twins | — | — | — | no random generator found | — |
| planet-hunt (main) | planet_hunt/data.py:109–140; mdwarf_hunt.py:61–69 | which real TIC stars to search, plus labelled known-planet controls | which stars were searched | n/a | LEGIT |
| planet-hunt, TOI-6000 c branch | second_signal.py:218, 478, 773, 877; planet_hunt/lcvet.py:145 | random-ephemeris and random-phase nulls; MCMC start | null SNR std 1.006, max 3.2; sector χ²/dof 1.76 against 1.05 ± 0.28, "p ~ 0.017" | not reproducible as published (configuration not recorded); see C6. The detection SNR itself has no random step | LEGIT; C6 |
| planet-hunt, TOI-6000 c branch | vetting/fpp_keck_2026-10-30/tri6000.py:70 | TRICERATOPS internal Monte Carlo | false-positive probabilities | already reported over five seeds | LEGIT |
| planet-hunt, TOI-4342 branch | round5_hosts.py:390, round5_triage.py:116, round6/{nulltest,dynamics,stability,stability_lit,tpfvet,mcmc,mcmc_prior}.py, vetting/fpp_rv_2026-10-30/rv_fit.py:29 | injection; clip-floor simulation; random-period null; orbital-stability draws; MCMC starts; RV posterior draws | null p, stability fractions, RV posteriors | code review only | LEGIT |
| planet-hunt, round 7 / round 8 / TIC 275488151 branches | round7/revet.py:359, 433; rnaas_check.py:152; round8/{holdout,lcgate,scramble,stability,tpfloc}.py; trackA_masked_2026-10-30/legacy_photometry.py:161–191; planets_r3x_1102/verify.py | random-ephemeris nulls, injections, edge-shift controls. The TIC 275488151 verify scripts regenerate the registered injection phases and assert they are equal | null pass rates, completeness | code review only | LEGIT |
| planet-hunt, Gaia branches | tic106734003/mandel_agol_fit_tic106734003.py:279; wave5_dark_companions/referee_analyze.py:143, 174 | Monte Carlo error propagation from fit covariance or catalogue errors | duration and mass uncertainties | code review only | LEGIT |
| math-certificates + 8 certificate repos | about 50 sites (searches in c47, c82, c89c; c68 review attacks; referee and replay random tests; codetables checker) | heuristic searches for certificates; randomized cross-checks | no: every published bound is an exact certificate checked by independent exact checkers | n/a | LEGIT. The 8 standalone certificate repos contain no random generator |

## Re-run coverage

| Re-run type | Sites |
|---|---|
| Full re-run, original + 3 new seeds | dark-companion T2 and mass MC (all 84 claims); dark-companion injection test (seed offsets 0, 101, 202, 303); on-off v3_r1, v3_r4; exotic MC (plus seeds 0–200); SPHEREx blanks; petase chimera panel; antarctic rand20 Stage 2 (benchmark draw + Stage 2); antarctic corridor and structural nulls (30 points at new seeds; full size at seed 404) |
| Partial re-run | on-off dip injection (injection times re-seeded; star pool kept at seed 42); on-off v3_novelty (bootstrap block only, on the cached photometry); TOI-6000 c nulls (at the docstring example ephemeris, not the unrecorded published one) |
| Checked against committed outputs only | antarctic end-to-end recall 22/50 (new30 not re-drawn); petase novelty identities (rows 142–144, re-derived with mmseqs) |
| Code review only | exotic CMD-background subsample; planet-hunt main target selection; TOI-6000 c MCMC; all TOI-4342, round 7, round 8, TIC 275488151 and Gaia-branch sites; math repos |

## Signature scan

[`scan/blacklight_scan.py`](scan/blacklight_scan.py) takes the first 2,000 outputs of seeds 0, 1, 7, 42, 123, 1234, 2024, 2026 and 12345 for:
- `np.random.seed().rand/randn/uniform(0,100)/normal(0,1)`;
- `default_rng().random/normal/standard_normal/uniform(0,100)`;
- `random.Random().random/gauss`;
- the uniform streams ×10 and ×100.

It then looks for runs of at least 3 consecutive reported values that equal consecutive outputs at the reported precision (2–6 decimals). It checks both the reading order and every column of delimited lines. A planted positive control ([`scan/positive_control/`](scan/positive_control/)) is caught at run lengths 5–6. The same scan with nine arbitrary seeds is a comparison set.

Data repos (3,406 files, 6.76 M decimal tokens, of which about 0.98 M have 4–6 decimals):

| | Common seeds | Arbitrary seeds |
|---|---|---|
| runs of length 3 / 4 | 937 / 3 | 846 / 6 |
| runs with every value at ≥ 3 decimals (raw / distinct) | 15 / 7 | 2 / 2 |
| runs with every value at ≥ 4 decimals | 0 | 0 |
| single values matching at 4–6 decimals | 52,142 | 52,254 |

The math repos (9,508 files) gave 5 runs, all at 2 decimals; no comparison scan was run on them.

- **The seven 3-decimal triplets.** Six are in NEOWISE or AllWISE archive query output that the pipelines downloaded. One of them, the W1 error triplet 0.033/0.028/0.028, repeats across four files. The seventh is `best_pazy_id` = 0.405, 0.755, 0.407 in `marine-sediment-petase-candidates/evidence/soil/novelty.tsv` rows 142–144. Re-running the pipeline's own mmseqs search gives 94/232, 201/266 and 88/216 identical residues ([`reruns/petase/novelty_check/`](reruns/petase/novelty_check/)), so those values come from a real alignment.
- **What the counts do and don't show.** Runs are not independent: duplicate streams, repeated archive values and overlapping text/column sequences all inflate them. With a single comparison set, the 937-against-846 difference shows neither an excess nor its absence. The informative results are the zero runs at ≥ 4 decimals and the explanation of each 3-decimal triplet.
- **Limits.** The scan does not see:
  - other seeds, other generators, integers or scientific notation;
  - affine transforms other than ×10 and ×100 of the uniform streams;
  - files over 30 MB, or extensions other than csv/tsv/json/md/txt/tex/ecsv.
  
  Column splitting is heuristic, and skipped numbers can make separated values look adjacent. The code audit is the primary check, and the scan is a backstop. Full output: [`scan/scan_results.json`](scan/scan_results.json).

## Corrections

These are the reported statistics that depend on the seed draw, as seen at the four seeds tested (original, 101, 202, 303):

- **C1, antarctic-seamount.** The benchmark recall "12/20 (seed 42)" was the highest of the five Stage-2 draws. Seeds 101, 202 and 303 give 7, 6 and 4 of 20, and the disjoint 30-benchmark draw gives 12/30: 29 of 90 draws (88 distinct benchmarks), about 32%, outside seed 42. The end-to-end 22/50 is 11/20 from the seed-42 group plus 11/30.
- **C2, on-off-stars.** The r−i colour-change significance is 2.7–6.7σ at the four seeds, not 3.5–6.7σ. The low end comes from a year-block bootstrap over about 7 seasons.
- **C3, on-off-stars.** The parity-preserving permutation p reaches 3.5×10⁻⁴ at one of the four seeds, so "p ≤ 4×10⁻⁴" replaces "p ≤ 2×10⁻⁴".
- **C4, marine-sediment-petase.** The published chimera-filter sensitivity (58% easy, 67% hard) was the lowest of the four panel draws; the others reach 83% and 92%. Specificity is 88% easy at every seed and 50–62% hard. The filter is still unreliable.
- **C5, exotic-star-multiples.** "0 hits in 36,000" is the seed-42 draw. Seeds 101, 202 and 303 give 0, 1 and 1; over seeds 0–200 the count is 0–2, mean 0.11, the report's analytic expectation.
- **C6, planet-hunt TOI-6000 c (not reproduced).** The ephemeris behind the published per-sector scatter test is not recorded. At the example ephemeris in the script's docstring (`reruns/planethunt/run_nulls.sh`) the observed χ²/dof is 2.10, which 0 of 300 null draws reach at each of the four seeds. Evaluated at the published 1.76, 3, 3, 0 and 4 of 300 draws reach it (largest fraction 4/300 ≈ 0.013; finite counts, not a bound on the probability). So the published "p ~ 0.017" (≈ 0.02 in the note) could not be reproduced, and both comparisons give smaller p. We added a note to the planet-hunt repo's PAPER.md and did not change the published RNAAS-format note.

## Wording fixes in the source repos

Each affected repo got a "Seed sensitivity" note and ranges in place of single draws (wording only; no result changed):

| Repo | Commit | Claims |
|---|---|---|
| [antarctic-seamount-2026](https://github.com/rpinho/antarctic-seamount-2026) | `ad56144` | C1 |
| [on-off-stars-2026](https://github.com/rpinho/on-off-stars-2026) | `7695cb5` | C2, C3 |
| [marine-sediment-petase-candidates](https://github.com/rpinho/marine-sediment-petase-candidates) | `0564576` | C4 |
| [exotic-star-multiples-2026](https://github.com/rpinho/exotic-star-multiples-2026) | `508cbd2` | C5 |
| [planet-hunt](https://github.com/rpinho/planet-hunt) | `53b6582` | C6 (note in PAPER.md only) |

New Zenodo versions under the existing concept DOIs, with the same wording change and a link here:

| Record | New version | DOI |
|---|---|---|
| Antarctic seamount | 2.0.1 | [10.5281/zenodo.25127485](https://doi.org/10.5281/zenodo.25127485) |
| On-off stars | 3.2.2 | [10.5281/zenodo.25127493](https://doi.org/10.5281/zenodo.25127493) |
| Marine-sediment PETase candidates | 3.0.1 | [10.5281/zenodo.25127538](https://doi.org/10.5281/zenodo.25127538) |
| Exotic star multiples | 1.0.1 | [10.5281/zenodo.25127549](https://doi.org/10.5281/zenodo.25127549) |

TOI-6000 c has no new Zenodo version: the note in planet-hunt's PAPER.md records that its p was not reproduced.

## Reproduce

- `python scan/blacklight_scan.py OUT.json DIR [DIR ...]` (needs numpy). Run it on `scan/positive_control/` first.
- `SEEDS=918273,550211,7012345,3141593,2718282,8675309,4815162,9988776,1357911 python scan/blacklight_scan.py ...` runs the comparison set.
- [`reruns/`](reruns/) holds:
  - `darkcomp/seed_env.patch`, the only change made to the dark-companion scripts (seed, seed offset and work directory read from the environment);
  - the per-repo tables (`RESULT_*.md`);
  - the scripts and seed diffs used;
  - per-seed outputs: dark-companion scorecards, exotic seeds 1–200 (seed 0, re-run separately by the referee, also gives 0), the antarctic Stage-2 CSVs, the TOI-6000 c null logs and null arrays and the petase novelty alignment.

  Each re-run needs the corresponding repo and its public input data. `<workdir>` in the logs stands for a local working directory.

## Credits and disclosure

The Blacklight finding and the public discussion of seed-42 output in papers prompted this check. I directed the work. AI agents (Anthropic Claude models) ran the audit, the re-runs and the scan. A separate blind AI referee re-checked the numbers in three rounds before release (round 1 and 2: reject; round 3: accept with edits, applied; [`referee/`](referee/)). This is not peer-reviewed.

Code: MIT (LICENSE). Text: CC BY 4.0 (LICENSE-docs).
