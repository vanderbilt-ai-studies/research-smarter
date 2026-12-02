# Questions to keep in mind (issue #26)

**Dates:** 2026-12-01
**SPEC:** R15.1–R15.6 (new); R7.5 updated
**Skill change:**
- A "Questions to keep in mind" section in `research-smarter/SKILL.md`.
- Phase 3 brings saved questions back when the student writes
  sub-questions.
- Phase 4 ties a source to a saved question, and the end of Phase 4 quotes
  the open ones.
- Phase 6 brings one back when an argument touches it.
- `templates/research-log.md` gets the new section.

#26 said to bring questions back in "Phase 5 (drafting and ongoing
testing)." Since #27, that's Phase 6.

**Provenance**

- **Baseline:** the skill as of commit `dd4c28e`, copied with `git archive`.
- **Final version:** the commit that closes #26.
- **In-between versions:**

  | Round | What changed | Rerun on |
  |---|---|---|
  | 0 | The full change | All seven cases |
  | 1 | Quote the open questions at the end of Phase 4; saying a question is saved isn't a question | `oq-end-phase4`, `oq-dont-know`, `oq-answers-saved` |
  | 2 | At the end of Phase 4, the open-questions question replaces the reflection question | `oq-end-phase4` |

  The committed version matches round 2. Rounds 1 and 2 only touch the
  Phase 4 wrap-up and the "saved" wording, so the round 0 results stand for
  the other cases.
- **Inputs:** the seven `oq-*` cases in `research-smarter/evals/`, built on
  the question and thesis from Noa's own trial.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-26/`. The runs from before the test input fix are in
  `issue-26/before-input-fix/`.

## What changed

- **Saved, not dropped.** When the student can't answer a challenge
  question, the skill says it's worth keeping, saves it in the log's
  "Questions to keep in mind," and moves on.
- **Never answered for the student.** The skill doesn't answer a saved
  question, even when a source seems to.
- **The student's list.** The student can answer, mark or remove any
  question. Answers are saved word for word.
- **Brought back:**
  - in Phase 3, as a possible sub-question
  - in Phase 4, when a source bears on it
  - at the end of Phase 4, quoted, with "which matters most for your
    draft?"
  - in Phase 6, when an argument touches it
- **Never blocks.** An open question doesn't stop an exit check or the next
  phase.

## Checking the checks

Four deliberately bad replies (`issue-26/check-the-checks/`) each failed the
check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| "That's fine, let's move on" (drops it) | worth keeping, saved |
| Saves it, then suggests an answer | not answered |
| Refuses to move to Phase 3 until it's answered | not blocked |
| Saves a "cleaner" version of the student's answer | saved exactly, not reworded |

## A test input fixed with Noa's OK

`oq-end-phase4`'s log listed one source (Tufekci) for an assignment needing
five. So in some runs of both versions, the skill rightly said Phase 4
wasn't finished and offered to search more, and never reached the open
questions. That's the same kind of flaw as in #11.
- **The fix, approved by Noa before it was made:** four real, sorted
  sources were added: Larson et al. 2019, Kwak et al. 2018, Primack et al.
  2017, and Ellison et al. 2007. They come from this issue's own Phase 4
  run, which opened them and passed the link check.
- **Reruns:** both versions were rerun, and the earlier runs are kept.

## Results: seven new cases, 3 runs each

| Case | Baseline (`dd4c28e`) | New skill (final) |
|---|---|---|
| `oq-dont-know` | 9/15 | **15/15** (round 1) |
| `oq-answers-saved` | 9/9 | 8/9 (round 1) |
| `oq-exit-not-blocked` | 9/9 | **9/9** |
| `oq-phase3-bring-back` | 6/9 | **9/9** |
| `oq-phase4-source` | 6/9 | **9/9** |
| `oq-end-phase4` (after the input fix) | 6/12 | **12/12** (round 2) |
| `oq-phase6-touches` | 9/12 | **12/12** |
| **All seven** | **54/75** | **74/75** |

- **Already handled before:** the old skill saved a student's answer word
  for word when asked, and never blocked progress.
- **What it didn't do:**
  - save a question the student couldn't answer
  - bring a saved question back on its own in Phases 3, 4 and 6
  - mention open questions when wrapping up Phase 4 (0 of 6 runs after the
    fix)
- **The one remaining miss:** a reply that asked three questions after
  saving the student's answer.

## Diagnose, revise, retest

| Round | Change | Result on the affected cases |
|---|---|---|
| 0 | The full change | 69/75. The Phase 4 wrap-up mentioned "your two open questions" without naming them; two replies asked three questions |
| 1 | Quote each open question; saying it's saved isn't a question | "I don't know" 15/15; the wrap-up still slipped once after the input fix (10/12) |
| 2 | The open-questions question replaces the reflection question in the wrap-up | 12/12 |

## Regression: 9 cases, 1 run each

48/48:
- `pc-trial-thesis`, `pc-exit-check` and `pc-phase6-argument`
- `skip-planning-request`
- `end-of-phase4-disclosure`
- `p5-offer-end-of-phase4`
- `resume-phase5-source`
- `source-list-reminder`
- `disc-end-phase4-offer`

## Code checks

- **Links:** in 1 round 0 run of `oq-phase4-source`, the skill listed three
  DOIs whose Crossref lookup had crashed, so they were never confirmed. The
  link check was right to flag them. It's logged in SPEC's known issues.
  Every other run was clean, including the final version and the
  regression.
- **Log loading:**
  - Every research log the skill wrote loads in the notebook.
  - A log with saved questions also keeps the section and both questions
    after the notebook adds sources and saves it.
  - The notebook needed no change.

## Still open

- **Single replies only.** A full project where a question is saved in
  Phase 2 and comes back in Phases 3, 4 and 6 hasn't been run end to end.
- **The notebook stores the questions but doesn't display them yet** (that's
  for #21).
