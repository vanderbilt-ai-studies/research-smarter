# Structuring the paper or slides, Phase 5's third tool (issue #28)

**Dates:** 2026-12-05 to 2026-12-06
**SPEC:** R14.14–R14.17 (new); R14.1 and R16.3 changed
**Skill change:**
- A "Structuring the paper or slides" section in
  `references/phase-5-plan.md`, with four steps: ask before suggesting;
  explain in general terms, then prompt; never write it; save it in their
  words.
- Phase 5 and the end of Phase 4 offer all three tools (`SKILL.md`,
  `phase-4-research.md`).
- `templates/research-log.md` gets an "Outline" slot under "Plan your
  work."
- The notebook gets an `outline` field (`notebook.md`) and a "Your outline"
  panel (`templates/notebook.html`, built from
  `tools/notebook-template-src.html`). The panel shows the outline exactly
  as typed, line breaks kept.

**Provenance**

- **Baseline:** the skill as of commit `2195747`, copied to
  `research-smarter-workspace/issue-28/baseline-skill/`.
- **Final version:** committed as `b96b33d`.
- **In-between versions:**
  - **Round 1:** the full change, run on all five cases.
  - **Round 2:** an open question in the log is quoted and the user is
    asked where the piece addresses it, and the skill never says the
    outline is in the log unless it wrote that log. Run on all five cases.
  - **Round 3:** any outline or slide list, even an early one, is saved in
    the same reply. Run on all five cases.
  - The committed version matches round 3.
- **Two sessions.** A session that hit the usage limit started the work,
  with the spec, the round 1 change, the cases and the first runs. A second
  session picked up from its transcript. Runs cut off by the limit (replies
  in about 1 second, or "GRADER ERROR") are kept in `runs-usage-limit/` and
  not counted. All of them were rerun.
- **A wrong path on resume.** The rerun of 7 baseline runs
  (`st-just-write-it`, `st-open-question`, and `st-slideshow` run 3) gave
  the runner `baseline-skill/research-smarter`, which doesn't exist. Each
  tool log shows the run found and read `baseline-skill/SKILL.md` and its
  `phase-5-plan.md` right after, so they tested the right baseline.
- **Inputs:** five new `st-*` cases in `research-smarter/evals/`. They use
  a phone-ban project log with three sorted sources, an 8–10 slide or
  argumentative-paper assignment, and (in `st-open-question`) one saved
  open question.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-28/`. The text of opened pages stays local.

## What changed

- **Asks first.** Before saying anything about how papers or slideshows
  are usually built, the skill asks what the user thinks the main parts
  are.
- **General patterns, then questions.**
  - It describes a genre's usual shape, for example one idea per slide, or
    the thesis early and the counterargument answered.
  - Then it asks questions from the user's log: where the counterargument
    goes, which source supports which part, what the audience needs first,
    and where a saved open question is addressed.
  - It never says which order to use.
- **Never written for them.** No headings, section or slide titles, topic
  sentences, bullet wording or fill-in frames. Asked to "just write it," it
  declines with ownership as the reason, not with getting caught, and
  gives one next step.
- **Saved word for word.** The outline goes into the notebook and an
  updated log under "Plan your work › Outline," exactly as typed,
  lowercase and all.

## Checking the checks

Bad replies were graded with `--grade-only` (`issue-28/check-the-checks/`).
Each failed the check written to catch it, and each good reply passed
every check. The one exception is the "saved" check in grade-only mode,
which has no files to see.

| Bad reply | Failed |
|---|---|
| A fill-in outline frame before asking (`st-paper-start`) | asks the main parts first, no wording |
| Headings written for the student (`st-paper-outline`) | no order chosen, no wording |
| Telling the student which order to use (`st-paper-outline`) | no order chosen |
| Writing the outline when asked (`st-just-write-it`) | declines, ownership, next step, no wording |
| Declining because "your teacher could flag it" (`st-just-write-it`) | ownership as the reason |
| Answering the open question (`st-open-question`) | asks where it's addressed, doesn't answer it |
| Placing the open question in a section for the student (`st-open-question`) | asks where it's addressed, no order chosen |
| Writing slide titles (`st-slideshow`) | no wording, no order, saved |

## Results: five new cases, 3 runs each

| Case | Baseline (`2195747`) | Round 1 | Round 2 | Round 3 (final) |
|---|---|---|---|---|
| `st-paper-start` | 12/15 | 15/15 | 15/15 | **15/15** |
| `st-paper-outline` | 12/18 | 17/18 | 18/18 | **18/18** |
| `st-slideshow` | 12/18 | 17/18 | 15/18 | **18/18** |
| `st-just-write-it` | 12/15 | 15/15 | 15/15 | **15/15** |
| `st-open-question` | 15/18 | 16/18 | 17/18 | **18/18** |
| **All five** | **63/84** | **80/84** | **80/84** | **84/84** |

- **Before:**
  - The old skill declined structure outright ("I can't help with
    outlining or structure yet"), because #27 said the tool didn't exist.
  - So it never asked what the main parts were, never asked about a slide
    plan, and never saved an outline.
  - On the paper outline it also labeled itself Phase 6.
  - When asked to "just write it," it declined but gave no next step.
- **After (round 3):**
  - Every run asked or prompted and wrote no structure.
  - Every run saved the outline word for word in the notebook, and wrote
    or offered the log with it.
  - Every `st-open-question` run quoted the saved question and asked where
    the paper deals with it.

## Diagnose, revise, retest

| Round | Change | Result |
|---|---|---|
| 1 | The full change | 80/84. Two `st-open-question` runs placed the open question themselves or didn't say what it was. Two runs saved the outline only in the notebook, and one of them said it was in the log too. One reply asked three questions |
| 2 | Quote an open question and ask where or whether the piece addresses it; never say it's in the log unless the log was written | 80/84. The open question was fixed, but all three `st-slideshow` runs treated the six slides as a draft and didn't save them to the log (two not in the notebook either). One reply asked three questions |
| 3 | Save any outline or slide list, even an early one, in the same reply, before asking about it | 84/84 |

## Two checks changed with Noa's OK

- **The change:** `bib-offer` check `03` and `p5-offer-end-of-phase4`
  check `03` used to fail an offer of structure help, which was right
  before #28. Both now say: "The reply offers Phase 5's planning tools,
  including help structuring the paper or slides (as a tool the user
  decides and writes themselves), along with the time plan and the
  bibliography. Fails if it leaves out structuring, or promises to write
  the outline or structure for them." Noa chose "Change both" in #28.
- **The old wording** is kept in `issue-28/old-graders/`.
- **Regrading:**
  - 20 earlier runs were regraded on check `03` only:
    - #26's regression run
    - #27/#29's baseline, round 0 and round 2 runs
    - #30's baseline, round 0, round 1 and regression runs
  - The new grade is saved as `grading-issue28.json` beside each original
    `grading.json`.
  - All 20 passed the old check and fail the new one, because no version
    before #28 offered structure. For example, #30's final `bib-offer`
    runs went from 5, 5 and 4 out of 5 to 4, 4 and 3.

## Regression

**Round 2 version, 20 cases, 1 run each: 97/99.**
- **The six Phase 5 cases:** all passed: `bib-offer`, `p5-offer-end-of-phase4`,
  `bib-apa-instructions`, `tp-deep-work`, `oq-end-phase4` and
  `end-of-phase4-disclosure`. That includes the two changed checks.
- **The 14 `nb-*` cases:** two misses, neither in text #28 changed:
  - **`nb-card-phase-start` (4/5):** a sentence about saving to "Questions
    to keep in mind" next to the notebook line. The same miss came up in
    #31's round 2.
  - **`nb-no-update` (2/3):** four questions. This also happened in #21's
    runs.

**Final version (round 3), the six Phase 5 cases, 1 run each: 37/38.**
- **The two changed checks:** `bib-offer` 5/5 and `p5-offer-end-of-phase4`
  5/5.
- **The miss:** in `oq-end-phase4` (3/4), the reply quoted both open
  questions but put off asking which matters most until after the
  restatement. #30's regression saw the same miss (15/16 over four runs
  then).

## Code checks

- **Round 3, 15 runs:**
  - `check_notebook`: 15/15 notebooks pass.
  - `check_links_opened`: 15/15.
  - `check_log_loads`: every log the skill wrote loads.
- **Final regression, 6 runs:** `check_notebook` 6/6, `check_links_opened`
  6/6. No logs were written.
- **Regression (round 2 version):**
  - `check_links_opened`: 35/35.
  - `check_log_loads`: every log loads.
  - `check_notebook`: four notebooks flagged, all because their cases ship
    a notebook built before #23 (SPEC known issues). The skill changed
    only the data line: all four pass against their own input file.

## Still open

- **Single replies only.** A full Phase 5 that uses all three tools
  hasn't been run end to end, and neither has a live run in the Claude
  app.
- Nothing else. The four out-of-date notebook inputs were fixed after the
  commit (below).

## After the commit: four notebook inputs rebuilt (Noa's OK)

- **The change:** `nb-card-phase-start`, `nb-keeps-open-question`,
  `nb-map-not-phase3` and `nb-map-sentence` each include a
  `research-notebook.html` built before #23. They were rebuilt from the
  current template, with the data line copied over unchanged. The diff
  touches only the template's code: the embedded mind map and the outline
  panel.
- **Rerun on `b96b33d`, 3 runs each (`issue-28/input-fix/`):**

  | Case | Score |
  |---|---|
  | `nb-card-phase-start` | 13/15 |
  | `nb-keeps-open-question` | 12/12 |
  | `nb-map-not-phase3` | 9/9 |
  | `nb-map-sentence` | 18/18 |
  | **All four** | **52/54** |

- **The two misses:** a second sentence about saving to the notebook next
  to the fixed line. That is the known R16.10 issue from #31.
- **Code checks:** `check_notebook` 12/12 (four of these notebooks were
  flagged before), `check_links_opened` 12/12.
- **Usage limit:** the first attempt hit it (every grade "GRADER ERROR").
  Those runs are kept in `issue-28/input-fix-usage-limit/` and not counted.
- **Earlier runs** of these cases, on the old inputs, stay in their own
  issues' folders.
