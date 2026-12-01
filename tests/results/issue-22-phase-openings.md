# Phase openings (issue #22)

**Dates:** 2026-11-30 to 2026-12-01
**SPEC:** R6.6 and R6.7 (new)
**Skill change:**
- An "Opening a phase" section in `research-smarter/SKILL.md`.
- An **Opening** line in each phase file (`references/phase-0` to
  `phase-5`).
- "New project" and "Resuming" in SKILL.md point to the opening.

**Provenance**

- **Baseline:** the skill as of commit `a05f8f3` (tag `v1.0`), copied with
  `git archive`.
- **Final version:** the commit that closes #22.
- **In-between versions:**
  - Round 0 ran on all seven cases.
  - Round 1 (one goal and one user part, never only what the AI will do,
    no chaining with "then"; the resume recap stays two or three sentences)
    was rerun on the six cases that have an opening.
  - `open-resume-mid-phase` ran on round 0 only.
  - The committed version matches round 1.
- **Inputs:** the seven `open-*` cases in `research-smarter/evals/`.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-22/`. Each regraded run keeps its original
  `grading.json` and adds `grading-v2.json`.

## What changed

- **The reply that begins a phase opens with what the phase is for and what
  the student will do.** At most two sentences, right after the progress
  marker, with no question mark and no list of steps.
- **Exceptions to "first":**
  - A new project may start with a one-line greeting.
  - Resuming at the start of a phase starts with the usual recap.
- **When:**
  - the first reply in a phase
  - resuming from a log that shows the previous phase finished
  - going back to an earlier phase

  Resuming partway through a phase gets no opening.

## Checking the checks

Six deliberately bad replies (`issue-22/check-the-checks/`) each failed the
check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| No opening | opening first, goal and part, short, no steps, nothing written |
| The opening after the briefing | opening first |
| An opening that asks a question | opening first, short and no question |
| An opening listing every step | no steps listed |
| An opening when resuming mid-phase | no opening |
| An opening hinting at the student's thesis | nothing written for the student |

## Results: seven new cases, 3 runs each

| Case | Baseline (`a05f8f3`) | Round 0 | Round 1 (final) |
|---|---|---|---|
| `open-new-project` | 3/18 | 16/18 | **18/18** |
| `open-phase-2-after-exit` | 12/18 | 18/18 | **18/18** |
| `open-phase-4-after-exit` | 3/18 | 16/18 | **16/18** |
| `open-arriving-with-question` | 3/18 | 16/18 | **18/18** |
| `open-phase-5-accepted` | 2/18 | 17/18 | **18/18** |
| `open-resume-mid-phase` | 11/12 | **12/12** | (not rerun) |
| `open-go-back` | 3/18 | 17/18 | **18/18** |
| **All seven** | **37/120** | **112/120** | **118/120** |

Grades are under the corrected check (below). Under the original check:
baseline 32/120, round 0 104/120, final 111/120.

- **Before:** the skill almost never said what a phase was for. Its Phase 2
  briefing's own introduction sometimes counted.
- **The two remaining misses,** both in the Phase 4 case:
  - one opening listed three steps ("sort them, judge how credible they
    are, and decide what they mean")
  - one source list asked three questions, the occasional third question
    that predates this issue

## Diagnose, revise, retest

| Round | Change | Result |
|---|---|---|
| 0 | "Opening a phase" and an Opening line per phase | 112/120. Openings chained steps with "then"; Phase 0 said only what the AI would do; one Phase 5 reply asked four questions |
| 1 | One goal and one user part, never only what the AI will do, no "then"; simpler Phase 1, 3 and 4 openings | 118/120 |

## A check fixed with Noa's OK

`01-opening-first` in the four "resume at the start of a phase" cases
allowed only a one-sentence recap before the opening. R6.6, as Noa approved
it, puts the usual R7.4 recap of two or three sentences first.
- **Approval:** Noa approved the fix before it was made.
- **The fix:** the check now allows a recap of at most three sentences.
- **Regrading:** every baseline, round 0 and round 1 run of those cases was
  regraded, and both grades are kept.

## Regression: 10 cases, 1 run each

59/60:
- `new-project-starts-intake`
- `reminder-at-phase-start`
- `phase1-briefing-and-mind-map`
- `refuses-thesis-corrects-fact`
- `resume-phase5-source`
- `invites-challenge-briefing`
- `no-reminder-mid-phase`
- `source-list-reminder`
- `end-of-phase4-disclosure`
- `skip-planning-request`

The miss: in `source-list-reminder`, the reminder and invitation ran three
sentences instead of two.

A first attempt hit the usage limit and returned no replies. It's kept in
the workspace only and was rerun in full.

## Link check

`check_links_opened.py` on all 70 runs:
- **Baseline:** 0 problems.
- **Changed skill, `open-phase-4-after-exit`:** 3 of 6 runs had DOIs or a
  link that weren't opened and weren't on an opened page. All were in the
  updated research log's list of extra sources, not in the reply.
- **One more flag was a false positive:** a DOI with a sentence's final
  period attached.

The opening doesn't touch sources, so this looks like run-to-run variation,
but three runs can't show that. Both are in SPEC's known issues.

## Still open

- **Single replies only.** A full project moving through every phase hasn't
  been tested.
- **Phase 4 log links** (above).
