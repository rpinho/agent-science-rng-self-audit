# Response to referee round 2

1. **Mass percentiles.** These now read: at most 0.036 (p05), 0.017 (p50) and 0.056 M☉ (p95, source 65932871892708480), with no type or verdict change. The same correction is made in RESULT_darkcomp.md.
2. **Colour bootstrap.** Now "CI endpoints move by up to about 0.011 from seed 42".
3. **C6.** Now gives the counts 3, 3, 0 and 4 of 300 at 1.76 (largest fraction 4/300 ≈ 0.013; finite counts, not a bound) and 0 of 300 at the observed 2.10. "Default ephemeris" became "the example ephemeris in the script's docstring". The "0–5 of 300" recommendation is gone from RESULT_petase_planethunt.md. The four `sector_null_arr` arrays are now in `reruns/planethunt/logs/` (counts ≥ 1.76: 3, 3, 0, 4; ≥ 2.096948: 0 each).

**Other points.**
- Line 12 now applies only to re-runs with the same configuration and excludes TOI-6000 c.
- The exotic CMD subsample and the planet-hunt target selection are added to the coverage table as code review only.
- `darkcomp/seed_env.patch` holds the only script changes (environment-read seed, seed offset and work directory).
- The launch scripts no longer hard-code a local directory.
- The obsolete "Not re-run" paragraph is replaced.
- The exotic directory is relabelled `seeds_1_200`. The text says seeds 0–200, with seed 0 taken from your run: 180 zeros, 20 ones, 1 two. The four-seed result is stated as 0–1.
- The "identical" Gaia G claim in RESULT_onoff_exotic.md is corrected.
- The SPHEREx text gives the number of blanks per band.
- "decimal tokens" is used throughout.
- The scanner docstring no longer mentions a shuffled-digit control.
- The new-versions pointer is replaced by a table that is filled only after release.
