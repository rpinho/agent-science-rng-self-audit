# Seed-sensitivity re-runs: marine-sediment-petase-candidates and planet-hunt (TOI-6000 c)

2026-12-12. All work in copies under `reruns/petase/` and `reruns/planethunt/`. Nothing in the public
repos or the lane folders was modified. The lane `.venv` and the lane mmseqs databases
(`bio_dark_matter_petase_1211/work/mmdb/{uniprot_ref,family_ref,pazy_all}`) were only read.

## Task 1: marine-sediment-petase-candidates

### Chimera control (README: "58–67% sensitivity, 54–88% specificity")

How it is scored: `build_chimera_controls.py` builds the panel. The frozen `orf_chimera_screen.py`
(with `--gffdir` set to an empty dir and the `uniprot_ref` and `family_ref` dbs) screens it.
The scoring snippet from the original session (an inline python block, not a repo script)
counts a row as flagged iff `chimera_suspect == "yes"`. The **easy** panel uses
`--unrelated refs/negative_controls.faa`; only 4 of its 5 proteins pass the 200–800 aa
filter. The **hard** panel uses `--unrelated refs/decoys.faa`. Both use `--n 12`. My
re-implementation of the scorer is `reruns/petase/score.py`.

**Reproduction with the original seed 20261211:** `easy.faa` and `hard.faa` are
byte-identical to the lane's `work/chimera_control/`. The screen flag columns are
identical, and the scores match exactly.

| seed | easy sens | easy spec | hard sens | hard spec |
|---|---|---|---|---|
| reported | 7/12 = 58% | 14/16 = 88% | 8/12 = 67% | 13/24 = 54% |
| 20261211 (repro) | 7/12 = 58% | 14/16 = 88% | 8/12 = 67% | 13/24 = 54% |
| 101 | 9/12 = 75% | 14/16 = 88% | 9/12 = 75% | 12/24 = 50% |
| 202 | 8/12 = 67% | 14/16 = 88% | 9/12 = 75% | 15/24 = 62% |
| 303 | 10/12 = 83% | 14/16 = 88% | 11/12 = 92% | 14/24 = 58% |

Across seeds, sensitivity is 58–83% on the easy panel and 67–92% on the hard panel. Hard
specificity is 50–62%. Easy specificity is 88% for every seed: the same two Swiss-Prot
negatives, P22643 and P00772, are always the false positives.

Both located defects show up at every seed:
- Every false positive in every panel fires on `halves_family_disagree` alone. That is
  2/2 easy FPs at every seed, and 11, 12, 9 and 10 hard FPs for seeds 20261211, 101, 202
  and 303.
- The low-coverage "fall-through" case explains most of the missed positives: 3+3, 2+3,
  2+2 and 1+0 (easy+hard) per seed.

**Conclusion.** The specificity finding is robust to the seed (hard panel 50–62%). The
sensitivity figure is seed-dependent. The published 58% and 67% are the **lowest** of the
four seeds; the other seeds give 67–83% and 75–92%. One seed (303) even passes the
pre-registered ≥85% sensitivity bar on the hard panel. So "58–67% sensitivity" overstates
how precisely the sensitivity is known, though the README is correct that n=12 gives a
wide interval. A fairer statement is "~58–92% depending on which proteins are fused,
median ~75%". The headline verdict, "unreliable", still stands on specificity and on the
two deterministic defects.

### Headline candidates: no RNG in the pipeline

A grep for `random|np.random|shuffle|seed|sample(` across `scripts/` finds RNG **only** in
`build_chimera_controls.py`. The candidates are chosen by these steps, none of which uses
an RNG:
- `run_search.sh`: hmmsearch with fixed `-Z/--domZ`, then `hmm_filter.py` thresholds.
- mmseqs `easy-cluster` at 0.9/0.8.
- mmseqs novelty searches, then `novelty_filter.py` with fixed identity and coverage
  ceilings.
- The fold, triad, pLDDT, ORF and chimera screens: `fold_triad_check*.py`,
  `rank_candidates.py`, `orf_chimera_screen.py`.

This is a code read; I did not re-run the full search. The chimera panel is a validation
control, and it changes no candidate.

### Decoys

The decoys are real sequences, not generated ones. The lane's `refs/decoys.faa` holds
1,332 Swiss-Prot entries (`sp|...` headers, e.g. ABHD6_HUMAN, MEST_HUMAN). Its SHA-256,
f898d3d6…3173153, matches the hash recorded in the public `refs/decoys_accessions.txt`,
which lists 1,332 accessions. The pre-amendment file (1,334 entries) also matches its
recorded hash, f06f0cb2…318cae1. The FASTA is not shipped, only accession lists.

Minor: those accession files tell users to "Rebuild with scripts/build_controls.sh", but
there is no such script in the public repo's `scripts/`.

### Extra check (coordinator): soil novelty identities 0.405 / 0.755 / 0.407

I re-ran the pipeline's own novelty step for the three representatives. It is mmseqs 18-8cc5c
`search -s 7.5 --max-seqs 1000 -e 1e-3` against `work/mmdb/pazy_all`, then `convertalis`
with fident. Sequences came from the lane's `work/soil_v1.0/clu_rep_seq.fasta`. Selection
followed `novelty_filter.py`: the best fident among hits with coverage ≥ 0.70 of the
shorter sequence. Output is in `reruns/petase/novelty_check/out.m8`.

| query | target | fident | alnlen | ~identities | cov_short |
|---|---|---|---|---|---|
| MGYG000506817_03282 | PAZy38 PET27 | **0.405** | 232 | 94/232 | 0.79 |
| MGYG000509323_00625 | PAZy471 TEP114 | **0.755** | 266 | 201/266 | 0.71 |
| MGYG000498845_00498 | PAZy543 MhCulp3 | **0.407** | 216 | 88/216 | 0.98 |

All three are reproduced exactly. They are identical to the lane's original
`nov_pazy_all.m8` rows, including the e-values and bit scores, and each is an
integer-identity ratio from a real alignment.

For 00625, the best hit overall is ESM043 at 0.780, but its coverage is 0.64, below the
0.70 floor. So TEP114 at 0.755 is correctly the counting hit.

The match with `default_rng(7)` outputs is coincidence.

## Task 2: planet-hunt, TOI-6000 c (branch round4-tic259233660, `second_signal.py`)

**Data.** The 33 SPOC 2-min light curves for TIC 259233660 are cached in
the lane's local MAST cache; I copied them into
`reruns/planethunt/src/cache/mast`. The code is a `git archive` of the branch.

**Wrapper.** `reruns/planethunt/run_seeded.py` makes no change to the computation. It
remaps `np.random.default_rng(<seed>)` through a `SEEDMAP` and makes `_lc_path` read only
from the cache, so there are no network calls.

**Ephemeris.** The exact command for the verdict run is not recorded. I used the
ephemeris in the script docstring: P = 4.213463, t0 = 1686.714262, dur = 1.68 h, with
known planet 0.448956:1684.47826:0.734.
- It reproduces 105/149 positive transits, sign z 5.0 (4.90 calibrated), 169 transits
  with 1 near a momentum dump, and null std 1.007 / max 3.26.
- Fold depth is 790 ± 88 ppm, against the reported 781 ± 88. A different ephemeris in the published run is one
  possible explanation; without the original command the cause cannot be identified.
- Other candidate ephemerides give 773–819 ppm and SNR 8.7–9.2. The ephemeris matters
  more than any seed.

| quantity (seeded RNG) | reported | orig seed (7 / 5 / 3) | seed 101 | seed 202 | seed 303 |
|---|---|---|---|---|---|
| null B SNR std (3000 random ephemerides, rng 7) | 1.006 | 1.007 | 1.024 | 1.007 | 1.026 |
| null B SNR max | 3.2 | 3.26 | 3.23 | 3.74 | 3.64 |
| calibrated SNR (obs 8.946) | 8.8 | 8.88 | 8.75 | 8.92 | 8.72 |
| calibrated sign z (600 nulls) | 4.9 | 4.90 | 5.13 | 5.28 | 4.58 |
| calibrated Student-t SNR | 6.8 | 6.92 | 6.98 | 7.48 | 6.80 |
| sector χ²/dof null mean ± std (300, rng 5) | 1.05 ± 0.28 | 1.046 ± 0.267 | 1.024 ± 0.258 | 1.013 ± 0.234 | 1.045 ± 0.268 |
| p(null ≥ 1.76) | ~0.017 | 0.010 (3/300) | 0.010 (3/300) | 0.000 (0/300) | 0.013 (4/300) |
| momentum-dump expected (200 draws, rng 3) | 4 | 3.98 | 3.87 | 4.16 | 4.01 |

**Observed sector χ²/dof.** At the docstring ephemeris it is 2.10 rather than the reported
1.76, and p = 0/300 for every seed. The table evaluates p at the reported 1.76, against
each seed's null distribution.

**Detection SNR (8.8 / 8.946) does not depend on any seed.** In the code, the fold SNR is
`_depth()`, a weighted box mean divided by its error, using red-noise β from
`ms.red_noise_beta`. Neither `stitch` nor `red_noise_beta` touches an RNG. The only RNG in
`lcvet` is the MCMC density fit, which these stages do not call. Empirically, `snr_red` =
8.9456 is identical in all four twomin runs (seed 3 → orig, 101, 202, 303). The
**calibrated** SNR, (obs − null mean)/null std, does depend on the seed, but only from
8.72 to 8.92.

**Conclusions.**
- The SNR null is seed-robust: std 1.007–1.026 and max 3.2–3.7, never near 8.9.
- The sector-scatter test is seed-robust in its conclusion. The null is 1.01–1.05 ±
  0.23–0.27, and 3, 3, 0 and 4 of 300 draws reach 1.76 across seeds (largest fraction
  4/300 ≈ 0.013), against ~0.017 reported. The published run's ephemeris is not recorded,
  so the published value is not reproduced; see the audit README, C6.
- The robust-statistic calibrations move by ±0.3–0.4σ between seeds, because the null
  uses only 600 draws. That is worth noting next to the quoted 4.9 and 6.8.
- Not re-run: the `mcmc` stage (rng 11 drives the MCMC proposals and the R★ error draws
  for Rp). It is seed-dependent Monte Carlo, but its outputs are posterior summaries, and
  6000 steps × 32 walkers should make them stable. It is a code-path item only.

**round7-rnaas, TIC 144439305 (`round7/revet.py`).** The null ephemerides there use
`default_rng(tic % 2**32)` at line 359, with 300 nulls, and `default_rng(7)` for
injections at line 433. No light curves for TIC 144439305 are cached locally (0 files in
the mast cache), so I did not re-run it.
