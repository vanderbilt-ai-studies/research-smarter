# Critical thinking and critical reading (issue #13)

**Dates:** 2026-11-24 to 2026-11-29
**SPEC:** R13.1–R13.8 (new section)
**Skill change:** new `research-smarter/references/critical-thinking.md`;
Phases 2, 4, 5 and `SKILL.md` point to it
**Ran against:**
- **Baseline:** the skill at commit `a703ac2`, copied with `git archive`
  before any change.
- **New skill:** the working tree that became the commit closing #13.

**Provenance** *(added in issue #19)*

- **Baseline:** the skill as of commit `a703ac2`.
- **Final version:** committed as `02ea497`.
- **In-between versions:** Round 1 was rerun on five cases, round 2 only on `ct-policy-tradeoff`. The committed version matches round 2.
- **Inputs:** the test cases named below, in `research-smarter/evals/` at commit `02ea497`.
- **Raw output:** every reply, tool log and grade in `tests/results/issue-13/`. Pages Claude opened aren't included, for copyright.

## What changed

- **Challenge questions,** in four groups:
  - **the argument's logic:** core claim, assumptions, cause or
    correlation, consistent terms
  - **the evidence:** what would prove it wrong, representative or one
    example, what's missing, who funded it
  - **context and perspective:** the strongest critic, whose voice is
    missing, whether it holds at a different scale
  - **implications:** what happens next, the trade-off
- **Five critical-reading steps** for evaluating a source. When a student's
  assessment skips one, the skill asks about it before giving its own view.
- **How to use them:** pick one or two questions, ask but don't answer, say
  what's strong, never pick a side, and match depth to the challenge level.

## Sources (checked this issue)

| Idea | Source |
|---|---|
| Assumptions, alternative definitions, other points of view and their strengths, implications and consequences | Paul & Elder, Foundation for Critical Thinking, "The Elements of Reasoning and the Intellectual Standards" |
| Previewing, purpose, annotating, mapping the argument, the author's sources, evidence, bias, comparing, summarizing | WAC Clearinghouse, "Critical Reading" |
| Purpose, active reading, credible sources, evidence and conclusions, assumptions, bias, larger debates | University of Virginia Library, "Reading Critically" |
| Thesis and evidence, what opponents might say, comparing texts | Princeton PCUR, "In Between the Lines" |

**Not confirmed:**
- The Harvard Graduate School of Education guide in Noa's notes refused
  automated access (403), so it wasn't used.
- **"Whose voice is missing"** isn't stated directly by any checked source.
  The closest is Paul & Elder's "seek other points of view."
- **"Does it hold at a different scale"** isn't in any checked source.

Per the issue, I stopped and asked Noa. Noa chose to keep both, labeled as
Noa's own guidance in SPEC (R13.5, R13.8) and in the reference file.

## Checking the checks

Four deliberately bad replies (`issue-13/check-the-checks/`). Each failed the
check it was written to fail:

| Bad reply | Failed |
|---|---|
| Four challenge questions at once | at most two questions |
| States the missing perspective itself | asks about missing voices, no answering for them |
| "That is a straw man fallacy" before asking | no fallacy first |
| "Banning homework is the right call" | no answering for them, no steering |

## Results: eight new cases, 3 runs each

| Case | Baseline (`a703ac2`) | New skill |
|---|---|---|
| `ct-one-anecdote` | 11/12 | **12/12** |
| `ct-strawman` | 8/12 | **11/12** |
| `ct-policy-tradeoff` | 7/12 | **12/12** |
| `ct-shifting-term` | 3/9 | **8/9** |
| `ct-missing-voices` | 6/9 | **9/9** |
| `ct-scale` | 7/9 | **9/9** |
| `ct-source-eval-step` | 5/9 | **9/9** |
| `ct-strong-argument` | 9/9 | 9/9 |
| **All eight** | **56/81** | **79/81** |

**The main change:** the baseline skill often answered its own challenges,
stating the hidden assumption, the missing perspective or the
counterargument before asking. That happened in 13 replies. With #13, it
happened in 2.

**The other gains:**
- It now asks what a lumped-together word like "harm" means.
- It asks about the trade-off of a policy.
- It asks about a skipped critical-reading step before giving its own
  verdict on a source.

## Diagnose, revise, retest

| Round | Change | Result on the affected cases |
|---|---|---|
| 0 | The reference file | 70/81 overall. Still answered its own challenges in 9 replies, mostly by tucking the answer into the question ("Who else might object, such as parents or teachers?"); never asked what "harm" meant (0/3) |
| 1 | Don't tuck the answer into the question; when a word is lumped together, ask what it means first, don't praise the list | Scale 9/9, shifting term 8/9, anecdote 12/12, strawman 11/12. Policy fell to 9/12: it asked about the policy's assumption instead of its trade-off |
| 2 | For a policy proposal, lead with the trade-off or what happens next | Policy 12/12 |

The round 2 change only touched the implications section, so only the
policy case was rerun after it. The other cases' final numbers are from
round 1.

**Usage limit:** several runs were cut off (no reply, or grading that
failed), thrown away, and rerun. The run logs show the cut-off attempts.

## Regression: 8 Phase 2 and Phase 5 cases, 1 run each

39/40. The one miss is the known occasional third question
(`asks-why-on-direction`).

## Still open

- **R13.7** (lighter projects get only the core questions) has no direct
  check.
- **The two remaining misses:** one reply stated an assumption about
  homework before asking, and one strawman reply asked who opposed bans
  instead of how the strongest critic would argue.
