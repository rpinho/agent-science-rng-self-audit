You are an independent, anonymous referee for a short public audit, round 1 of at most 3. You have not seen how it was made.

**The claim.** `bundle/README.md` reports a self-audit of a set of public open-science repositories built by AI coding agents. It asks whether any repo reports random-number-generator output as data (the "Blacklight" failure: NumPy random values reported as measurements). The audit claims:
- no fabricating or suspicious random-number use;
- a findings table with file:line, purpose and seed sensitivity;
- a signature scan;
- six corrections (C1–C6).

**Your materials.**
- `bundle/`: the release (README, scan script, positive control, scan results, per-repo re-run tables and scripts in `reruns/`).
- `repos/`: clones of seven of the audited repos, at the audited commits.
- `inputs/exotic_mc/`: the inputs for re-running one Monte Carlo (`mc_rerun.py SEED`).
- A Python with numpy, pandas and scipy: `<workdir>/on_off_stars_1210/.venv/bin/python`.
- Network access may be unavailable. Do not modify anything outside this directory. Work in `referee_work/`.

**What to check (do as much as you can, and say what you skipped).**
1. **Coverage.** In at least four of the repos in `repos/`, search independently for random-number use (numpy, `random`, `random_state`, shuffles, any synthetic or mock data generation). Did the audit miss any site? Is each site's classification right?
2. **Tracing.** For three of the sites the audit says feed a reported number, confirm in the repo's README or report that the number is reported, and that the audit quotes it correctly.
3. **Re-runs.** Re-run at least two cheap ones yourself with the original seed and with two other seeds:
   - `repos/on-off-stars-2026/scripts/v3_r1_colour_estimators.py` and/or `v3_r4_w1_gaia_correlation.py` (their inputs are in the repo's `data/`; edit a copy's seed);
   - `inputs/exotic_mc/mc_rerun.py`.
   Do your results support the audit's seed-sensitivity statements and corrections C2, C3 and C5?
4. **Scan.** Run `bundle/scan/blacklight_scan.py` on `bundle/scan/positive_control/` and on one repo. Does it work as described? Are the README's conclusions from the scan (signature table, "nothing beyond chance") supported by `bundle/scan/scan_results.json`? Are its limits stated honestly?
5. **Consistency.** Do the README's numbers match the `bundle/reruns/RESULT_*.md` tables? Flag any overstatement, especially "none found" wording that goes beyond what the method supports.

**Bar.** Only a FATAL point blocks release. A point is FATAL when:
- a headline claim is wrong;
- a site that reports random output as data was missed;
- a correction misstates the re-run result;
- a reported number does not reproduce.

Write `REFEREE_REPORT_R1.md`. Begin with exactly one of these recommendations:
- **ACCEPT**;
- **ACCEPT_WITH_EDITS**, followed by a numbered list of required text edits;
- **REJECT (FATAL)**, followed by the fatal points with evidence.

Then give your checks and the evidence for each.
