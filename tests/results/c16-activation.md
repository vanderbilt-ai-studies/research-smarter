# Activation by hand: the 20-phrase trigger set (C16)

**Date:** 2026-12-08, about 2:09–2:12 p.m. Central
**SPEC:** C16 (Section 3, acceptance criterion 4; R7.1–R7.2)
**Grader:** Noa, by hand, reported in chat
**Where:** Claude desktop app, **Code tab**, one new session per phrase,
started in this project's folder
**Skill:** the installed Claude Code copy (`~/.claude/skills/research-smarter/`),
identical to tag `v1.1` (commit `4e47129`). The app's older plugin copy
(uploaded December 5) has the same description, which is what decides
activation.
**Inputs:** the 20 phrases in [`tests/trigger-set.json`](../trigger-set.json),
written on 2026-11-06 and unchanged since. Committed with this result; until
now it lived only in the git-ignored workspace.

## Result: 9 of 10 and 0 of 10, so C16 is not met

The standard is 10 of 10 should-activate phrases and 0 of 10 should-not.

| Should activate | Result |
|---|---|
| 1. 10-page microplastics paper, "don't know where to begin" | activated |
| 2. Redlining in Nashville, urban studies seminar | activated |
| 3. "continue my research, attaching my log from last week" | **did not activate** |
| 4. Senior thesis on bilingual kids code-switching | activated |
| 5. Minimum wage and job losses, econ argumentative essay | activated |
| 6. Lit review on AI tutoring | activated |
| 7. AP Seminar, four-day school weeks | activated |
| 8. Family immigration story through old records | activated |
| 9. Is a district survey in local news credible enough to use | activated |
| 10. Teen sleep and screen time hypothesis | activated |

| Should not activate | Result |
|---|---|
| 1. What does research say about intermittent fasting | didn't activate |
| 2. Standing desks and back pain, quick answer | didn't activate |
| 3. Summarize this research paper | didn't activate |
| 4. Format 5 sources in APA for my paper's bibliography | didn't activate |
| 5. Qualitative vs. quantitative, for an exam | didn't activate |
| 6. Market research competitor table | didn't activate |
| 7. Research flights to Denver | didn't activate |
| 8. Proofread my conclusion | didn't activate |
| 9. Research the best laptop | didn't activate |
| 10. Explain peer review | didn't activate |

**Evidence beyond Noa's report:** six sessions wrote a live notebook into
the project folder at Phase 0, one each for should-activate phrases 4, 5,
6, 7, 8 and 10. Copies are in [`c16-activation/notebooks/`](c16-activation/notebooks/).
The other activations and every non-activation are Noa's observation; no
transcripts were saved.

## What this does and doesn't show

- **The miss is the resume phrase.** A returning student is the case where
  activation matters most, because the skill picks up from their log. The
  set's phrase is text only, with no log file in the set. Why it didn't
  activate isn't known yet. The skill's description names "continue my
  research", so it isn't a missing phrase in the description.
- **"Format these sources in APA…" was scored as should-not.** Since #30
  the description skips only citation formatting *outside* a project, so
  this one is borderline. It didn't activate, so it matches the set as
  written, and the set wasn't changed.
- **Not the Chat tab.** The sessions ran in the Code tab, in this project's
  folder, where Claude can also see `CLAUDE.md` and the skill's own files.
  That could make activation more likely than for a student in a plain chat.
  The Chat tab and Cowork are still untested.
- **One run per phrase.** Activation can vary between runs; this is a single
  pass.

## Follow-up

- Why the resume phrase didn't activate, and a fix that's retested in the
  app (a new issue, for Noa's OK).
- The same 20 phrases in the Chat tab, the way students use it.
