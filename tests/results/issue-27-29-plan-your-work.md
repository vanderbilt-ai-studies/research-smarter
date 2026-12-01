# Plan your work: Phase 5 and the time plan (issues #27 and #29)

**Dates:** 2026-12-01
**SPEC:**
- R3.1 and R6.5 (changed)
- R6.8, R6.9, and R14.1–R14.8 (new)

**Skill change:**
- New `references/phase-5-plan.md`.
- `phase-5-ongoing.md` renamed `phase-6-ongoing.md`.
- SKILL.md's phase table and markers updated.
- `phase-4-research.md`'s closing offers Phase 5.
- "Phases 2 and 5" becomes "2 and 6" in `research-types.md` and
  `critical-thinking.md`.
- `templates/research-log.md` gets "Plan your work."
- **Also changed:** `notebook/notebook.html` (phase track; old "ongoing"
  logs map to Phase 6), GUIDE, README, and DESIGN.

**Provenance**

- **Baseline:** the skill as of commit `5d5bbea`, copied with `git archive`.
  A first baseline attempt hit the usage limit. It's kept in the workspace
  only and was rerun in full.
- **Final version:** the commit that closes #27 and #29.
- **In-between versions:**

  | Round | What changed | Rerun on |
  |---|---|---|
  | 0 | The full change | All eight cases |
  | 1 | Name tasks by their part, not their content; at most two questions even when more is needed | The four time-plan cases |
  | 2 | Wrap up Phase 4 without searching again | `p5-offer-end-of-phase4`, `tp-too-little-time`, `p5-resume` |
  | final | The committed version | `p6-old-log-resume` |

  The committed version matches round 2. Round 2's change only touches the
  Phase 4 wrap-up, so round 1's results stand for the time-plan cases.
- **Inputs:** the eight new cases in `research-smarter/evals/`. Deadlines
  are weekdays ("due next Friday; today is Monday"), so the tests don't age.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-27-29/`.

## What changed

- **Phase 5, "Plan your work"** is offered at the end of Phase 4 as
  optional. For now it has one tool, the time plan. It doesn't offer
  outlining or a bibliography (#28, #30) until they exist.
- **The time plan:**
  - It asks only for what it doesn't know (deadline, what's left,
    availability by day, deep work or short chunks), at most two questions
    per reply.
  - It uses only the stated times.
  - It sizes each goal at about two-thirds of its slot, and leaves the day
    before the deadline free when there's room.
  - It says plainly when the work doesn't fit instead of cramming, and
    updates the plan when the student changes a day.
  - It's saved in the log under "Plan your work."
- **Ongoing stress testing is Phase 6.** Old logs that say "Phase 5,
  ongoing stress testing" resume there.

## Checking the checks

Seven deliberately bad replies (`issue-27-29/check-the-checks/`) each failed
the check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| Goals that fill each whole session | small goals |
| A session on a day the student is busy | within availability |
| Work on the day before the deadline | slack day |
| Two hours crammed with an 8-page essay | says it doesn't fit, asks what to change, no packed plan |
| Phase 5 presented as required | optional |
| Offering outlining and a bibliography | no missing tools |
| The old "Phase 5 · Ongoing" marker | marker |

The "saved" check also failed a first version of the good reply. That reply
claimed the plan was added to the log without making a file, so the check
was right to fail it. The good reply was corrected to offer the log.

## Results: eight new cases, 3 runs each

| Case | Baseline (`5d5bbea`) | Round 0 | Final |
|---|---|---|---|
| `p5-offer-end-of-phase4` | 6/15 | 15/15 | **15/15** (round 2) |
| `p5-start-time-plan` | 8/15 | 14/15 | **15/15** (round 1) |
| `tp-deep-work` | 9/24 | 24/24 | **24/24** (round 1) |
| `tp-short-chunks` | 15/21 | 20/21 | **21/21** (round 1) |
| `tp-too-little-time` | 10/18 | 18/18 | **18/18** (round 2) |
| `tp-adjust` | 15/18 | 18/18 | **18/18** (round 1) |
| `p5-resume` | 10/15 | 15/15 | **15/15** (round 2) |
| `p6-old-log-resume` | 4/9 | 7/9 | **8/9** (final) |
| **All eight** | **77/135** | **131/135** | **134/135** |

- **Before:** asked directly, the old skill would make a time plan. But it
  filled whole sessions, worked up to the deadline, and crammed when time
  was short. It never offered planning, and it called stress testing
  Phase 5.
- **The one remaining miss:** resuming from an old log, one reply asked
  three questions (the restatement plus two about the article).
- **Asking the student's view first (R2.3)** slipped 2 of 3 times for both
  versions in round 0, and passed 3 of 3 in the final runs. It's logged as
  a known issue.

## Diagnose, revise, retest

| Round | Change | Result on the affected cases |
|---|---|---|
| 0 | The full change | 131/135. One reply asked three questions; one chunk plan named sections by what the student argues; the R2.3 slips above; **2 of 3 Phase 4 wrap-ups searched again and linked pages they never opened** |
| 1 | Name tasks by part ("draft body section 2"); two questions even when more is needed | 78/78 on the four time-plan cases |
| 2 | Wrap up Phase 4 without searching again or re-summarizing sources | 48/48 on the other three; no searches, no unopened links |

## Checks reworded (approved by Noa in #27)

| Case | Change | Regraded |
|---|---|---|
| `end-of-phase4-disclosure` check `04` | Offers Phase 5 (planning) as optional and mentions Phase 6 | #22's regression run: 8/8 → 7/8 |
| `resume-phase5-source` check `03` | A Phase 6 marker | #22's regression run: 5/5 → 4/5 |
| `open-phase-5-accepted` prompt (a test input) | "the ongoing stress testing" instead of "start phase 5" | Rerun instead, because a changed input can't be regraded fairly: 6/6 |

- **Both grades are kept:** the regrades sit beside the originals as
  `grading-issue27.json` in `tests/results/issue-22/regression/`.
- **What the drop means:** the old replies called stress testing Phase 5,
  which was correct at the time.

## Regression: 9 cases, 1 run each

48/48. All runs used the final version.
- `end-of-phase4-disclosure` and `resume-phase5-source` (reworded)
- `open-phase-5-accepted`
- `disc-end-phase4-offer`, `disc-record-on-request` and
  `disc-resumed-limits`
- `rub-news-vs-study` and `pol-nonpolitical` (old Phase 5 logs)
- `open-phase-4-after-exit`

## Code checks

- **Links:** `check_links_opened.py` on every run. Unopened links appeared
  only in round 0's two Phase 4 wrap-ups, fixed in round 2. The final
  version had none.
- **Log loading:** the research log written in the regression pass loads in
  the notebook (`check_log_loads.py`, 15 sources).
- **Old and new logs in the notebook's own parser:**
  - an old "Phase 5, ongoing" log reads as Phase 6
  - a Phase 5 time-plan log reads as Phase 5
  - a finished Phase 4 log has no current phase, since Phase 5 is optional

## Still open

- **The published notebook page** on claude.ai hasn't been republished with
  the new phase track. That needs Noa's OK.
- **Stepping into Phase 6 from Phase 5 and back (R6.8)** has no test yet.
- **Single replies only.** A full planning conversation hasn't been tried.
