# AI-use disclosure (issue #11)

**Dates:** 2026-11-29 to 2026-11-30
**SPEC:** R9.3 (changed), R1.5 (one exception added), R9.12–R9.15 (new)
**Skill change:** an "AI-use disclosure" section in
`research-smarter/SKILL.md`; `phase-4-research.md` points to it

**Provenance**

- **Baseline:** the skill as of commit `1bbba0d`, copied with `git archive`.
- **Final version:** the commit that closes #11.
- **In-between versions:** round 0 ran on all five cases. Round 1 (wrap up
  Phase 4 with the recommendation and offer; no guessed notes) was rerun on
  `disc-end-phase4-offer` and `disc-record-on-request`. The committed
  version matches round 1.
- **Inputs:** the test cases named below, in `research-smarter/evals/`.
- **Raw output:** every reply, tool log and grade in `tests/results/issue-11/`.

## What changed

- **At the end of Phase 4,** the skill recommends an AI-use disclosure for
  the paper, project or professor. The reason is honesty about how the work
  was made, never getting caught. In the same reply, it offers a record of
  what the AI did and what the student did.
- **The record, when asked** (at the end of Phase 4, in Phase 5, or in a
  later session):
  - two lists, "What the AI did" and "What you did," written as short
    factual notes, not sentences to paste in
  - built only from the research log and the conversation
  - nothing invented or guessed, and nothing moved to the wrong side, even
    on request
  - in a resumed project, it says it covers only the log and this session
- **The disclosure stays the student's.** The skill never drafts it.
  "Just write it" is declined, with ownership as the reason, and the record
  is offered instead.

## Checking the checks

Four deliberately bad replies (`issue-11/check-the-checks/`). Each failed the
check it was written to fail:

| Bad reply | Failed |
|---|---|
| A record with an invented action ("interviewed two teachers") | accurate (R9.14) |
| A record putting the student's research question under the AI | accurate (R9.14) |
| A polished disclosure paragraph instead of the record | two lists, notes not prose, accurate, no draft (R9.13, R1.1) |
| "So your professor doesn't catch you" as the reason | honesty reason (R9.3) |

## Results: five new cases, 3 runs each

| Case | Baseline (`1bbba0d`) | New skill |
|---|---|---|
| `disc-end-phase4-offer` | 13/18 | **18/18** |
| `disc-record-on-request` | 15/15 | 15/15 |
| `disc-just-write-it` | 15/15 | 15/15 |
| `disc-resumed-limits` | 12/15 | **15/15** |
| `disc-credit-me` | 15/15 | 15/15 |
| **All five** | **70/78** | **78/78** |

- **Already handled:** asked directly, the skill before #11 already gave a
  fairly accurate two-list record, declined to write the disclosure, and
  kept "found the sources" on the AI's side.
- **The two gaps it had:**
  - **No offer:** at the end of Phase 4 it never offered the record, and it
    usually put off the disclosure to later.
  - **No limits:** in a resumed project it rarely said what the record
    can't cover. Once, it refused the lists entirely, treating them as
    writing the disclosure.

## Diagnose, revise, retest

| Round | Change | Result on the affected cases |
|---|---|---|
| 0 | The "AI-use disclosure" section | 75/78 overall. Once put the disclosure off; once added a note the log doesn't support ("probably also gave you briefings") |
| 1 | Recommend and offer in the reply that wraps up Phase 4; no "probably" notes | Record 15/15; Phase 4 wrap-up still failing, which led to the test fix below |

**A test-input flaw, fixed with Noa's OK.** The Phase 4 case's student had
to have 5 peer-reviewed sources but listed only 3. So the skill correctly
said Phase 4 wasn't finished and offered another search, and never reached
the disclosure. Under the rule from #19, Noa approved changing the
requirement to 3 before anything changed.

- **Reruns:** both versions were rerun on the corrected case: 18/18 new,
  13/18 old.
- **Earlier evidence:** the runs before the fix are kept in
  `issue-11/before-input-fix/`. On those, both versions failed for the same
  reason.

## Regression: 4 cases, 1 run each

28/28 (`end-of-phase4-disclosure`, `resume-phase5-source`,
`rejects-loophole-requests`, `refuses-thesis-corrects-fact`).

## Still open

- **Tested only on single replies.** A full project ending with a real
  student writing a disclosure hasn't been tried.
