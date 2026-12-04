# The notebook brought back at each phase (issue #31)

**Date:** 2026-12-04
**SPEC:** R16.10 (new)
**Skill change:**
- `references/notebook.md`: a new section, "Bring it back at each phase
  opening." Every reply that begins a phase shows the notebook again (in the
  app, by publishing the same artifact again, unchanged unless it's also a
  milestone) and says one fixed sentence right after the phase opening:
  - Claude app: "Your notebook is beside the chat; click the card to open it."
  - Claude Code: "Your notebook is `research-notebook.html` in your folder;
    refresh it in your browser."
  Mid-phase replies don't republish it or use the line. A mid-phase milestone
  still says what's updated and where to see it.
- `SKILL.md`: one line in "Opening a phase" and two in "The live notebook"
  pointing to it.

**Provenance**

- **Baseline:** the skill as of commit `fe4629e`, copied into the gitignored
  workspace.
- **Final version:** the working tree as tested in round 2, to be committed
  after Noa's review.
- **Round 1** had a first wording that said mid-phase replies don't "mention
  where it is." That also stopped the usual "updated, refresh it" line at a
  mid-phase milestone, which #21's `nb-keeps-open-question` check caught
  (regression, below). Round 2 rewords only that bullet.
- **Lost runs, kept locally only:** one rerun of `nb-card-phase-start` hit a
  usage limit. Every reply ended with a "You've hit your usage limit" wrap-up
  that the grader counted as a second notebook sentence, and the first
  grading came back as grader errors. Those six runs are in the workspace's
  `runs-usage-limit/` and aren't counted; the case was rerun.
- **Raw output:** every reply, tool log, notebook and grade is in
  `tests/results/issue-31/runs/` (runs on the earlier inputs in
  `runs-before-input-fix*/`), without the text of opened pages. Bad samples
  and their grades are in `issue-31/check-the-checks*`.

## First: does re-showing the card work in the app?

The issue made this the first step. In a plain test chat, an artifact was
created, one unrelated message followed, then Claude was asked to publish
the same artifact again with nothing changed. The server made no new version,
but the reply still showed the artifact's card, and clicking it opened the
artifact (`issue-31/check-first/`, screenshots 01–03). So the card works; no
link was needed.

## Four new cases

| Case | What it tests |
|---|---|
| `nb-card-phase-start` | The user moves on to Phase 3: the line after the opening, the notebook updated at the phase ending |
| `nb-card-resume-start` | Resuming at the start of Phase 3 with a matching notebook: the line, the notebook left as it is |
| `nb-card-mid-phase` | Changing a sub-question mid-Phase 3: no line, notebook untouched |
| `nb-card-go-back` | Going back to Phase 2: the line, nothing written for the user |

The line checks: the sentence word for word (backticks may differ), after the
marker and the phase opening, no question mark, and no other sentence about
the notebook.

## Checking the checks

Nine deliberately bad replies each failed the check written for them, and the
three good ones passed: no line, a line that asks a question, the line before
the marker, a second notebook sentence, a reworded line, a notebook not
updated at the phase ending, a notebook changed on resume, and the line in a
mid-phase reply. After each input change below, the samples were graded again
with the same result (`check-the-checks-after-input-fix*`).

## Three test-input changes, with Noa's OK

Recorded on #31 ([1](https://github.com/vanderbilt-ai-studies/research-smarter/issues/31#issuecomment-7411760786),
[2](https://github.com/vanderbilt-ai-studies/research-smarter/issues/31#issuecomment-7411859436)).
The old inputs are in `issue-31/before-input-fix/` and `before-input-fix-2/`.

- **`nb-card-mid-phase`:** its notebook (copied from #21's case) had no plan
  while its log had four sub-questions. The skill filled them in to match
  (3 of 3 round 1 runs), failing "unchanged" for a reason unrelated to #31.
  The notebook now has the log's sub-questions.
- **`nb-card-phase-start`, twice:**
  - The student's counterargument response had real gaps, and both skill
    versions kept the student in Phase 2, so no phase began. The response was
    made solid.
  - The skill still kept the student in Phase 2 in all 6 runs: it called the
    exit check solid, raised one more point, and said they could move on.
  - The case now starts after that point, with the student deciding to move
    on to Phase 3.
  - The check that names the counterargument follows the input.

**Earlier runs on the old inputs:**

| Case | Input | Baseline | Round 1 | Round 2 |
|---|---|---|---|---|
| `nb-card-phase-start` | first | 2/15 | 5/15 | — |
| `nb-card-phase-start` | second | 3/15 | — | 3/15 |
| `nb-card-mid-phase` | first | 10/12 | 9/12 | — |

## Results: four new cases, 3 runs each (final inputs)

| Case | Baseline (`fe4629e`) | Round 1 | Round 2 (final) |
|---|---|---|---|
| `nb-card-phase-start` | 6/15 | — | **14/15** |
| `nb-card-resume-start` | 6/15 | 15/15 | **15/15** |
| `nb-card-mid-phase` | 10/12 | — | **12/12** |
| `nb-card-go-back` | 6/15 | 14/15 | **15/15** |
| **All four** | **28/57** | | **56/57** |

- **Before:** the current skill never said where the notebook is at a phase
  opening (0 of 9 runs that began a phase).
- **After:** the line, word for word, after the opening, in 9 of 9 runs that
  began a phase. No mid-phase run used it.
- **The one miss** (`nb-card-phase-start`, run 1): the grader counted "I've
  saved that question in your 'Questions to keep in mind'" as a second
  sentence about the notebook. That sentence is #26's saved-question line,
  about the log. Results exist, so the check stays as written and it counts as
  a failure.
- **Round 1's go-back miss:** a recap summarized the student's position in its
  own words; the "nothing written" check failed it once. The baseline passed 3
  of 3; round 2 passed 3 of 3.

## Regression: 18 cases, 1 run each (round 1)

101/103. Every phase-opening and intake case, and the seven `nb-*` cases from
#21.
- **`nb-keeps-open-question` 3/4:** round 1's wording; the mid-phase plan
  update said "I've added the plan to your notebook" without where to see it.
  Fixed in round 2 and rerun 3 times: 12/12.
- **`open-phase-2-after-exit` 5/6:** the opening chained two steps with "then"
  (R6.6). Not about the notebook.
- Round 2 changed only the mid-phase bullet, so the other cases weren't rerun.

## Live run in the Claude app

**Setup.** Noa uploaded the new version as a plugin. A fresh chat played a
civics student (four-day school weeks, 1,200-word argumentative essay) from
intake to the Phase 4 source list: 12 student messages. Screenshots and the
final notebook are in `issue-31/live-run/`.

**Every phase opening showed the card and the line.**

| Phase opening | Card | Exact line after the opening | Other notebook words |
|---|---|---|---|
| Phase 0 (first reply) | yes | yes | "It will fill in as your project takes shape." |
| Phase 1 (briefing, map) | yes | yes | "The mind map in your notebook lays out six possible angles…" |
| Phase 2 (briefing) | yes | yes | none |
| Phase 3 (after the exit check) | yes | yes | "…are in your notebook word for word" |
| Phase 4 (sources) | yes | yes | none |

- **Mid-phase replies:** 7 replies, none with the line. The four that were
  milestones (two draft questions, a saved question, the plan) showed the card
  with an "updated" line, as before.
- **Two notebook mentions outside the line:** in Phase 1 the map one is useful
  but unplanned. That led to issue #32, which makes the map sentence a fixed
  part of Phase 1. In Phases 0 and 3 an extra clause slipped in; the rule says
  no other words, so these are slips (3 of 5 openings).
- **The notebook at the end** shows Phase 4, exit checks 0–3, the question and
  position word for word, the saved question still open (now sub-question 4),
  the plan, and 12 sources.
  - It passes the template check.
  - One link isn't in the Phase 4 reply: a 2022 study in the Phase 1 mind map
    that the Phase 1 briefing cited. Its link wasn't recorded, so that one
    isn't confirmed.
- **Other slips seen, not about #31:**
  - The second intake reply asked three questions (R3.2).
  - The Phase 2 and 3 openings came after a few sentences of feedback on the
    previous step, not right after the marker (R6.6).
  - The Phase 4 search took about 50 minutes.

## Still open

- **"No other words about the notebook"** held in 2 of 5 live openings; the
  command-line cases didn't show it. Issue #32 will settle the Phase 1 map
  case.
- **The exit check:** the skill kept a student in Phase 2 in 9 of 9 runs, even
  with a solid answer and "ready for phase 3" (see the input changes). That's
  existing behavior, outside this issue.
- **A narrow window still needs a click.** Neither the line nor the card can
  open the side panel by itself.
