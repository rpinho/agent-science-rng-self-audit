# Response to referee round 1

**F1 (a headline depends on random draws).** Agreed. The README no longer says that no headline has a random step. It now says no reported measurement or candidate is produced by a random step, and that some verdicts rest on resampling tests. The largest case is the dark-companion survivor count, which depends on the T2 bootstrap and noise trials; it is unchanged at four seeds, with the closest source at 0.905–0.913 against the 0.90 bar. The findings row says the T2 draws feed the headline verdicts.

**F2 (coverage overstated).** Agreed. "Every random step was re-run" is gone. A new "Re-run coverage" table separates full re-runs, partial re-runs, checks against committed outputs only, and code review only. The on-off injection row says only the injection times were re-seeded. The dark-companion injection test has now been run at seed offsets 0, 101, 202 and 303 (offset 0 reproduces the committed file exactly; amended 7/64 → 9/64 ×3; frozen 56/64 → 59, 56, 57/64; uniqueness 64/64 every time). Outputs are in `reruns/darkcomp/injection/`.

**F3 (TOI-6000 c, C6).** Agreed. C6 is now stated as not reproduced: the published ephemeris is not recorded. Both comparisons are given separately: at the default ephemeris, observed 2.10 and 0/300 at each seed; at the published 1.76, 3, 3, 0 and 4 of 300. The "0–5" figure is gone. We no longer plan a corrected version of the published TOI-6000 c note. The repo gets a note saying the test does not reproduce as published.

**Other points.**
- C5 gives both the four-seed result and the 0–199 distribution.
- C2 and C3 are restricted to the four seeds tested, and "seed-proof" was removed from RESULT_onoff_exotic.md.
- C4 gives specificity as 88% easy and 50–62% hard. "Each was favourable or loosely rounded" was removed.
- C1 notes 88 distinct benchmarks and the disjoint draw.
- "Stable" is now used only for qualitative conclusions.
- The scan section:
  - drops "nothing beyond chance" and the VizieR attribution;
  - gives raw length-3/4 counts;
  - says one comparison set cannot establish an excess or its absence;
  - lists the 30 MB cap, extensions, 2–6 decimals, skipped integers and scientific notation, uniform-only scaling and heuristic column splitting;
  - notes the math scan has no comparison set.
- Added to `reruns/`: exotic seeds 0–199, dark-companion per-seed scorecards, the petase novelty alignment (`out.m8`), and the TOI-6000 c null logs.
- The new-version table will be filled with the actual DOIs after release.
