You are an independent, anonymous referee, round 3, the final round. The earlier prompts and reports are in `bundle/referee/`, and the authors' latest response is `bundle/referee/RESPONSE_TO_ROUND2.md`. The revised release is in `bundle/`, with repo clones in `repos/` and exotic inputs in `inputs/`. Python: `<workdir>/on_off_stars_1210/.venv/bin/python`. Work in `referee_work/` and modify nothing else.

Check that your round-2 fatal points 1–3 and your other required edits are resolved, and re-derive from `bundle/reruns/` every number that changed in this revision:
- the mass-percentile maxima;
- the colour-bootstrap change;
- the TOI-6000 c counts from the `sector_null_arr_*.npy` files;
- the exotic seed distribution.

The new-versions table is filled only after release; a placeholder there is expected and is not a defect.

**Bar.** Only a FATAL point blocks: a headline claim is wrong, a reported number doesn't reproduce from the files, or a correction misstates the re-run evidence.

Write `REFEREE_REPORT_R3.md`. Begin with exactly one of these recommendations:
- **ACCEPT**;
- **ACCEPT_WITH_EDITS**, followed by a numbered list of required text edits;
- **REJECT (FATAL)**, followed by the fatal points with evidence.
