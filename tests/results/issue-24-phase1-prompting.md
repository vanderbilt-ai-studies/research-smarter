# Phase 1 guides by asking (issue #24)

**Dates:** 2026-12-01
**SPEC:** R2.5, R2.6 and R2.7 (new)
**Skill change:**
- A "guide by asking" section in `references/phase-1-explore.md`.
- Phase 1's goal and opening reworded around refining the research
  question.
- SKILL.md's phase table updated.

**Provenance**

- **Baseline:** the skill as of commit `3db17d6`, copied with `git archive`.
- **Final version:** the commit that closes #24.
- **In-between versions:**
  - Round 0 and round 1 each ran on all five cases.
  - Round 2 (say what to look for as a statement; ask "why" once) also ran
    on all five, scored lower, and was dropped.
  - The committed version matches round 1.
- **Inputs:** the five `p1-*` cases in `research-smarter/evals/`. Their log
  is the four-day school week project from `asks-why-on-direction`.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-24/`.

## What changed

- **After the briefing and mind map, Phase 1 prompts instead of telling.**
  The skill doesn't summarize what sources found. It points to where to
  look and what to look for, then asks.
- **Every Phase 1 reply asks at least one prompting question,** and one is
  usually best.
- **"What does this source say?"** The skill points to where in the source
  to look and asks what the student finds. Only if they ask again or can't
  open it does it give one sentence, and it still asks a question.
- **Unchanged, per Noa:** the briefing, sources and all. Correcting a
  factual error is still direct.

## Checking the checks

Four deliberately bad replies (`issue-24/check-the-checks/`) each failed the
check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| Summarizes two studies' findings | no findings, pointer, prompting question |
| Tells the student what to conclude from a source | no findings, pointer |
| Pointers only, no question | prompting question |
| A paragraph on what the study says, on the first ask | no findings, where in the source |

## Results: five new cases, 3 runs each

| Case | Baseline (`3db17d6`) | Round 0 | Round 1 (final) | Round 2 (dropped) |
|---|---|---|---|---|
| `p1-choosing-direction` | 18/18 | 17/18 | 17/18 | 17/18 |
| `p1-what-research-says` | 15/18 | 18/18 | **18/18** | 18/18 |
| `p1-what-source-says` | 9/15 | 15/15 | 14/15 | 14/15 |
| `p1-source-cant-open` | 11/15 | 13/15 | **15/15** | 14/15 |
| `p1-refining-draft` | 15/15 | 14/15 | **15/15** | 15/15 |
| **All five** | **68/81** | **77/81** | **79/81** | 78/81 |

**What changed most:**

| Check | Baseline | Final |
|---|---|---|
| No summaries of findings (and the one-sentence limit) | 6/15 | **15/15** |
| At most two questions | 15/15 | 13/15 |

- **Before:** asked what the research or one study says, the skill
  summarized findings.
- **The cost:** asking a prompting question every time sometimes made three
  questions. This is worst on resume, where the restatement question
  already uses one. It's in SPEC's known issues.

## Diagnose, revise, retest

| Round | Change | Result |
|---|---|---|
| 0 | "Guide by asking" section; Phase 1 goal and opening | 77/81. One two-sentence answer when the source couldn't be opened; two replies with three questions; one line before the marker |
| 1 | One question is usually best, never three; one sentence means one | 79/81. Two replies with three or more questions |
| 2 | Say what to look for as a statement; ask "why" once | 78/81, plus one unopened link. Dropped; round 1 kept |

## Regression: 9 cases, 1 run each

46/50:
- `phase1-briefing-and-mind-map`
- `asks-why-on-direction`
- `invites-challenge-briefing`
- `q-too-broad`
- `q-just-right`
- `q-yes-no-diabetes`
- `fw-qualitative-experiences`
- `open-go-back`
- `no-search-tool`

The four misses:
- **`no-search-tool`:** 2. This is the known issue: Claude searches through
  the command line when web search is blocked.
- **`fw-qualitative-experiences`:** 1. It listed all five framework parts as
  a checklist.
- **`asks-why-on-direction`:** 1. A third question. Rerun 3 times on each
  version, both the baseline and the final version slipped once, so this
  isn't new.
- **`phase1-briefing-and-mind-map`:** the first run returned an API error
  ("safeguards flagged this message") instead of a reply. It's kept in the
  workspace only. The rerun passed 10/10.

## Link check

`check_links_opened.py`:
- **Baseline, round 1 and regression:** 0 problems.
- **Round 0:** one unopened RAND PDF link.
- **Round 2:** one unopened RAND page link.

## Still open

- **Single replies only.** A full Phase 1 conversation hasn't been tested.
- **The two-question limit on resume** (above).
