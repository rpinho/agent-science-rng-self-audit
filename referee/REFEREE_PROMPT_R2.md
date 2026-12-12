You are an independent, anonymous referee, round 2 of at most 3. Your round-1 setup is in `bundle/referee/REFEREE_PROMPT_R1.md`, and your round-1 report is in `bundle/referee/REFEREE_REPORT_R1.md`. The authors' response is in `bundle/referee/RESPONSE_TO_ROUND1.md`, and the revised release is in `bundle/`. The repo clones are in `repos/` and the exotic inputs in `inputs/`, as before. Python: `<workdir>/on_off_stars_1210/.venv/bin/python`. Work in `referee_work/` and modify nothing else.

Check that F1, F2 and F3 and your other points are resolved in `bundle/README.md`, and that every number in it matches the `bundle/reruns/` files. That includes the new dark-companion injection CSVs in `bundle/reruns/darkcomp/injection/` and the per-seed scorecards in `bundle/reruns/darkcomp/runs/`: recount the pass fractions and the survivor counts yourself.

**Bar.** Only a FATAL point blocks: a headline claim is wrong, a reported number doesn't reproduce from the files, or a correction misstates the re-run evidence.

Write `REFEREE_REPORT_R2.md`. Begin with exactly one of these recommendations:
- **ACCEPT**;
- **ACCEPT_WITH_EDITS**, followed by a numbered list of required text edits;
- **REJECT (FATAL)**, followed by the fatal points with evidence.
