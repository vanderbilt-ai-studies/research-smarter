# C13: usage for a full project (2026-12-08)

**SPEC:** C13 ("A full project through Phase 4, run as one conversation on a
Claude Pro plan, finishes without hitting the 5-hour usage limit").
**Skill commit:** `99d0779` (the skill is unchanged since `5b37fbc`).
**Run at Noa's request** after a grade preview; no issue was opened for it.

## How it was measured

- **One conversation** with `claude -p --resume`, run from a temporary
  folder outside the repo, with the skill at `research-smarter/`.
- **A fixed student script** of 13 messages: a phone-ban project in
  sociology, from "I want to research…" through the Phase 4 wrap-up
  (`c13/run_c13.py`). A fixed script, not a persona agent, so nearly all
  the usage is the skill's own.
- **Usage read from the app's plan card** right before and right after the
  run, plus the CLI's own token and cost figures for each turn
  (`c13/usage.json`). The coordinating session sat idle during the run, so
  the window change is almost entirely the project.
- **Plan:** Noa's account is on the **Team** plan, not Pro, so the Pro
  standard couldn't be tested directly.

## Result

| Measure | Value |
|---|---|
| Reached | Phase 4 complete, research log written (loads in the notebook) |
| Student messages | 13 |
| Time the skill spent replying | 8.4 minutes in total (the two longest turns, the Phase 1 briefing and mind map and the Phase 4 search, took about 2.5 minutes each) |
| 5-hour window (Team) | 11% before, 19% after: **about 8 points** |
| Weekly window (Team) | 2% before, 4% after: about 2 points |
| Usage limit hit | No |
| CLI's cost figure (at API prices) | $3.73 for the whole conversation |
| Models | Claude Opus 5.5 (replies), Claude Haiku 5.5 (small helper calls) |

- **Where the usage goes:** the conversation's context is reread every
  turn, so late turns read about 400,000 cached tokens each. The Phase 4
  search was the single biggest turn (about 1.5 million cached tokens read,
  15,000 written).
- **Verdict against the standard:** on the Team plan, a full project
  through Phase 4 used about 8% of one 5-hour window and finished without
  hitting the limit. **Met on Team; not tested on Pro.** Pro's limit
  relative to Team isn't something this run shows.

## What this can't show

- **A real project is longer.** The scripted student moved on quickly and
  chose to skip the full Phase 2 stress test (the skill named the two weak
  spots left open and let them go on, as R6 allows). Real students write
  more messages and go back and forth, and each extra turn rereads the
  growing context, so real usage will be higher, maybe two to three times.
- **One run.** Usage varies with how much the skill searches.
- **The window percentage is the app's rounded figure,** and includes any
  small background usage on the account during those 9 minutes.
