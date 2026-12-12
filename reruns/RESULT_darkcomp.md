# Seed-sensitivity re-run: gaia-dr4-dark-companion-scorecard (v1.0.1, R3 amended battery)

Date: 2026-12-12. Work copy: `reruns/darkcomp/` (the public clone and the lane folder were not touched).
Env: uv venv, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2. Run with `nice -n 10`, 9 workers (18 cores), about 14-17 min per seed.
Only change to the copied code: `battery.py` reads `RNG_SEED` and the work dir `W` from env vars. This matters because
`t2_refit(seed=RNG_SEED)` binds its default seed when the module is imported, so it has to be set before import.
The base seed feeds both T2 (sign-flip noise trials and the 1000-resample visit bootstrap) and T5 (`RNG_SEED + sid % 100000`).

## Reported value (README/REPORT v1.0.1)
- R3: **36 claims survive (35 sources), 19 with the type secure.** Verdicts: 36 SURVIVES / 33 UNDECIDED / 9 DOES NOT PASS / 1 NOT SUPPORTED / 5 NOT TESTED.
- Stated bootstrap-noise range (06_report.py: sources within 2 SE of the 0.90 bar): **35-37 claims, 18-20 type secure.**
  Borderline sources: 1850894135919411840 (survivor, 0.913), 407317999522242944 (0.880, would survive), 180549365585406848 (0.914, verdict not bootstrap-driven).

## Original seed (20261211)
- Exact reproduction. `scorecard_A5.csv` is byte-identical to the committed file.
- `per_source_A5.csv` matches in every value. The only text difference is the `hip` column format (37406.0 vs 37406).
- Controls match: C1 3/3, C2 19/21, C3 2/2, C4 13/14 (category 7/14).

## Alternative seeds

| seed | survive (claims / sources) | type secure | verdict flips | type flips | controls / C4 |
|---|---|---|---|---|---|
| 20261211 (orig) | 36 / 35 | 19 | - | - | unchanged |
| 101 | 36 / 35 | 19 | 0 | 0 | unchanged, C4 13 (7) |
| 202 | 36 / 35 | 19 | 0 | 0 | unchanged, C4 13 (7) |
| 303 | 36 / 35 | 19 | 0 | 0 | unchanged, C4 13 (7) |

**Flipped sources: none.** Bootstrap fractions near the bar (orig / 101 / 202 / 303):
- 1850894135919411840 (survives): 0.913 / 0.906 / 0.912 / 0.905. This is the closest call. It stays above 0.90 in all 4 seeds, by at most 0.013.
- 407317999522242944 (UNDECIDED via A6): 0.880 / 0.872 / 0.877 / 0.881.
- 180549365585406848: 0.914 / 0.925 / 0.938 / 0.940 (UNDECIDED for light reasons anyway).
- 1544909842430404480: 0.927 / 0.932 / 0.911 / 0.918. 5964984862850305920 (HR 6266): 0.865 / 0.865 / 0.883 / 0.865.
- Largest boot_stable change across all sources: 0.045.

p_noise did not change for any source under any seed. All 100 refit sources are at the floor 1/201 = 0.0050, so no noise trial
reaches the observed statistic. T2's noise test is therefore not seed-sensitive.

T5 Monte Carlo: maximum absolute shifts of the m2 percentiles relative to seed 20261211 were approximately 0.036 (p05), 0.017 (p50) and 0.056 Msun (p95; source 65932871892708480). No type-check class changed.

## Injection test (08_injection.py)
Run afterwards; see the last section.

## Conclusion
The headline (36 survive, 19 type secure) is seed-robust. Three alternative base seeds reproduce it exactly, with no
verdict or type flips. The repo's stated 35-37 / 18-20 range is honest and somewhat conservative: the one surviving
borderline source (1850894135919411840) is the realistic flip risk. It sits at 0.905-0.913 against a 0.90 bar, so a
larger seed sweep would likely show it flipping occasionally (giving 35 / 18). No source flipped in this sample of 4.

## Injection test (08_injection.py), run afterwards
Seed offset added to every job seed (`run_inj.sh`). Offset 0 reproduces the committed out/injection.csv exactly (identical T2 and boot_stable). T2 pass counts, R1 frozen / R3 amended: offset 0 56/64, 7/64; 101 59/64, 9/64; 202 56/64, 9/64; 303 57/64, 9/64. Uniqueness passes 64/64 under R3 at every offset, so every amended failure is the bootstrap, as amendment A6 states. Outputs in `injection/`.
