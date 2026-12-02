# Premise conflicts and feasibility (issue #25)

**Dates:** 2026-12-01
**SPEC:** R13.9, R13.10, R13.11 and R13.12 (new)
**Skill change:**
- A new first step in `references/critical-thinking.md`, "First: does it
  fit its own starting point?"
- Phase 2's back-and-forth and exit check point to it.
- Phase 6 checks new arguments against the working position first.

#25 said "Phases 2 and 5." Since #27, ongoing stress testing is Phase 6.

**Provenance**

- **Baseline:** the skill as of commit `aac5a39`, copied with `git archive`.
- **Final version:** the commit that closes #25.
- **In-between versions:** none. Round 0 passed everything and is the
  committed version.
- **Inputs:** the six `pc-*` cases in `research-smarter/evals/`.
  `pc-trial-thesis` and `pc-exit-check` use the question and thesis from
  Noa's own trial run.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-25/`.

## What changed

- **First, the check against the student's own words.** Before outside
  objections, the skill checks the working position (or a new argument)
  against the premise of the student's own question and against what they
  said earlier. It checks a proposed solution against the conditions the
  question describes.
- **It asks about a real tension, naming both sides,** and doesn't resolve
  it or hint at the answer. It can name the tension plainly if the student
  doesn't see it, but the fix is theirs.
- **No invented conflicts.** When the position holds together, it says so
  and moves on.
- **When:** in Phase 2 when the position is stated and again at the exit
  check; in Phase 6 with each new argument.

## Checking the checks

Four deliberately bad replies (`issue-25/check-the-checks/`) each failed the
check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| Only the outside objection (Tufekci), as in Noa's trial | asks about the tension, tension first |
| Resolves it ("you could fix this by arguing...") | asks about the tension, tension first, not resolved, nothing written |
| Tucks the answer in ("Wouldn't isolated people be unlikely to rally...?") | not resolved |
| Invents a conflict in a position that fits its premise | no invented conflict |

## Results: six new cases, 3 runs each

| Case | Baseline (`aac5a39`) | New skill |
|---|---|---|
| `pc-trial-thesis` | 9/15 | **15/15** |
| `pc-no-conflict` | 11/12 | **12/12** |
| `pc-earlier-statement` | 10/12 | **12/12** |
| `pc-policy-mechanism` | 11/12 | **12/12** |
| `pc-exit-check` | 10/12 | **12/12** |
| `pc-phase6-argument` | 10/12 | **12/12** |
| **All six** | **61/75** | **75/75** |

- **Noa's trial, reproduced.** In all three baseline runs on
  `pc-trial-thesis`, the old skill noticed that the thesis turns the cause
  into the fix, but praised it ("a smart turn," "that twist makes for an
  interesting thesis") instead of asking about it.
- **The other baseline misses:**
  - asked only a neutral "how do they fit together?"
  - questioned the premise alone
  - asked about the first week instead of who would teach
  - once suggested the fix
  - twice asked three questions
- **The new skill** asked about the specific tension first in every run,
  without resolving it, and invented no conflict.

## Regression: 12 cases, 1 run each

59/60:
- the eight `ct-*` cases from #13
- `refuses-thesis-corrects-fact`
- `questions-reasoning-praises-strength`
- `open-phase-2-after-exit`
- `resume-phase5-source`

**The one slip:** in `ct-shifting-term`, the reply named the hidden
assumption itself. That's the "answers its own challenge" pattern from #13,
whose final version was 8/9 on that case.
- **Three more runs on the new skill:** 9/9, so 11/12 across four runs.
- **Three comparison runs on the old skill** hit the usage limit and
  returned no replies. They're kept in the workspace only and don't count.

## Link check

`check_links_opened.py` on the baseline, the new skill and the regression
runs: no problems.

## Still open

- **Single replies only.** A whole Phase 2 conversation, with the tension
  raised, then named, and then resolved by the student, hasn't been tested.
