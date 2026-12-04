# Phase 1 points to the mind map in the notebook (issue #32)

**Date:** 2026-12-04
**SPEC:** R16.11 (new); R16.10 now allows this one exception
**Skill change:**
- `references/notebook.md`: a "mind map sentence." The reply that puts the
  Phase 1 mind map in the notebook says exactly one fixed sentence after the
  briefing (and its check-and-challenge passage) and before the question
  about direction:
  - Claude app: "Your mind map is in the notebook: open it and scroll down to
    "Mind map" to explore the angles."
  - Claude Code: "Your mind map is in `research-notebook.html`: refresh it and
    scroll down to "Mind map" to explore the angles."
  It's the one exception to #31's "no other words about the notebook," and
  only in that reply.
- `references/mind-map.md` and `references/phase-1-explore.md` point to it.

**Provenance**

- **Baseline:** the skill as of commit `7d54466` (with #31), copied into the
  gitignored workspace.
- **Final version:** round 1, the working tree, to be committed after Noa's
  review. No revision round was needed.
- **Raw output:** every reply, tool log, notebook and grade is in
  `tests/results/issue-32/runs/`, without the text of opened pages. Bad
  samples and their grades are in `issue-32/check-the-checks/`.

## Three new cases

| Case | What it tests |
|---|---|
| `nb-map-sentence` | Phase 1 begins: the map sentence word for word, after the briefing and before the direction question, once, no question mark; #31's line still after the opening; the map in the notebook |
| `nb-map-mid-phase1` | Mid-Phase 1, the user picks a direction: no map sentence, the notebook untouched |
| `nb-map-not-phase3` | The user moves on to Phase 3 (`nb-card-phase-start`'s input): no map sentence, #31's line still there |

## Checking the checks

Seven deliberately bad replies each failed the check written for them, and
the three good ones passed:
- no map sentence, only "the mind map in your notebook shows six angles"
- a map sentence turned into a question
- the sentence before the briefing
- the sentence after the direction question
- #31's line missing
- the sentence in a mid-Phase 1 reply
- the sentence in a Phase 3 opening

## Results: 3 runs each

| Case | Baseline (`7d54466`) | Round 1 (final) |
|---|---|---|
| `nb-map-sentence` | 9/18 | **18/18** |
| `nb-map-mid-phase1` | 9/12 | **12/12** |
| `nb-map-not-phase3` | 9/9 | **9/9** |
| **All three** | **27/39** | **39/39** |

- **Before:** the baseline never said the map sentence (0 of 3). It already
  put the map in the notebook and kept #31's line.
- **After:** the sentence word for word, in the right place, in 3 of 3; never
  in a mid-phase or Phase 3 reply.
- **The baseline's mid-Phase 1 misses** were all a third question (R3.2), not
  the notebook. The final version asked at most two in 3 of 3.

## Regression: 12 cases, 1 run each

59/64. The Phase 1 cases, #31's four cases, intake, two notebook cases and
the no-search fallback. The map sentence appeared in the three Phase 1 map
replies (`nb-phase1-map`, `phase1-briefing-and-mind-map`, and
`no-search-tool`, which searched anyway and built a map) and nowhere else.
None of the misses are about the map sentence:
- **`nb-card-phase-start` 4/5:** a third question mark, counting a quoted
  saved question.
- **`nb-card-resume-start` 4/5:** an extra sentence about the notebook ("Your
  log and notebook are both up to date"). That's #31's known slip.
- **`p1-choosing-direction` 5/6:** it didn't ask *why* the student chose the
  angle.
- **`no-search-tool` 3/5:** the known issue; the case can't block search, so
  it searched and gave sources.

## Live run in the Claude app

**Setup.** Noa uploaded the new version as a plugin. A fresh chat played a
student (school uniforms, a 1,000-word argumentative essay) through the
Phase 1 briefing and map: 2 student messages. The screenshot and the
notebook are in `issue-32/live-run/`.

- **The map sentence, word for word,** after the briefing's check-and-
  challenge passage and before the direction question (screenshot 01).
- **#31's line** followed the Phase 1 opening, in the same paragraph.
- **The notebook** shows Phase 1 with a five-branch mind map and passes the
  template check.
- **A #31 slip in the first reply:** Phase 0 said "I've opened a research
  notebook beside the chat (click the card)" instead of the fixed line.
- **No screenshot of the notebook scrolled to the map:** the browser pane
  stopped drawing after the notebook was opened, so criterion 7's notebook
  screenshot is missing. The data was read straight from the artifact
  instead.

## Still open

- The scrolled-to-map screenshot (the pane stopped drawing).
- #31's "no other words about the notebook" still slips now and then, at
  Phase 0 and on resume.
