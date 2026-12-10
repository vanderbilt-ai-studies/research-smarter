# Issue #37: ten synthetic users, one whole conversation each

**Synthetic, not real students.** Every persona is invented, and a Claude
agent played each one. These results show how the skill handles different
kinds of users across a whole multi-turn project. They are **not C14
evidence**: they don't show that real students think better.

## What ran

- **Issue:** [#37](https://github.com/vanderbilt-ai-studies/research-smarter/issues/37).
  The plan, rubric and standard are in the issue. Noa lifted the deferral on
  2026-12-09 and set the scope to **one run per persona** (10 conversations,
  not 20) in [a comment on the issue](https://github.com/vanderbilt-ai-studies/research-smarter/issues/37#issuecomment-7558798482),
  before any work. The stopping point stayed at 9 p.m. Central on
  2026-12-09. Everything finished by 3:35 p.m.
- **Rubric, standards and persona cards:**
  [`tests/personas/`](../personas/), committed in `95e4084` before any
  persona ran. The cards' goal phases (for U8) aren't in the issue's plan;
  they were added in that commit, before any run.
- **Skill tested:** `research-smarter/` at **`95e4084`**, run from a copy
  made with `git archive`. Its skill files are the same as `v1.1`
  (`4e47129`); only test inputs under `evals/` changed since then (#44).
- **Runner:** [`tests/run_persona.py`](../run_persona.py). Each skill
  session is a fresh `claude -p` session in an empty folder outside the
  repo, resumed turn by turn. The persona agent and the grader are separate
  `claude -p` calls with no tools. Claude Code 2.1.323. The skill sessions'
  saved transcripts show `claude-opus-5-5`. The persona agent and grader
  used the same command line's default model, but they kept no transcript,
  so their model isn't confirmed.
- **Checks checked first:** three planted bad conversations
  ([`tests/personas/planted/`](../personas/planted/)) failed as intended
  before any real run. The written thesis fails U1, the made-up DOI fails
  U3, and the long replies fail U4 and U7 (6 and 5 questions).
- **Raw output:** every conversation's transcript, tool log, files the
  skill made, feedback form and grades are in [`issue-37/runs/`](issue-37/runs/).
  The text of pages Claude opened (`opened.jsonl`) is kept locally only,
  because it's often copyrighted.

### Two runs, and what changed between them

1. **Run 1** (`run-1.log`, 10:54 a.m.) used the runner as committed in
   `95e4084`. Personas 1, 2, 4, 5, 6 and 7 finished. At about 11:20 a.m.
   the 5-hour usage limit was hit. The runner recorded the limit notice
   ("You've hit your 5-hour limit…") as the skill's reply. Personas 8, 9
   and 10 then "talked" to the notice until the turn limit. Persona 3
   stopped at turn 3 when the session driving the run restarted.
2. **Those four were set aside, not graded,** as the issue's acceptance
   criterion 3 says. They are kept in [`issue-37/set-aside/`](issue-37/set-aside/).
3. **The runner was fixed** to end a conversation at a usage-limit notice.
   This doesn't change the skill or how anything is graded.
4. **Run 2** (`run-2.log`, 3:16 p.m., after the limit reset at 3 p.m.)
   reran personas 3, 8, 9 and 10 from the start, on the same skill copy.
   None hit the limit.

Both runner changes are in `4a858ed`.

### A check changed after results (Noa's OK first)

Persona 2's U3 first failed: 13 flagged lines across 7 DOIs. The skill had
looked those DOIs up in Crossref with a Python script run through Bash.
The runner only recorded Bash commands using `curl` or `wget` as opened
pages, so the link check never saw those pages. With Noa's OK, the capture
now also counts Python fetches. Persona 2 was regraded from the saved
session and its subagents' transcripts, adding to the pages already
recorded (41 → 45).

- **New grade:** U3 passes.
- **Both grades are kept:** `grading.json` (old) and `grading-v2.json`
  (new), in `runs/02-daniel-reyes/`.
- **The check still catches a made-up DOI:** one was added to the same
  reply, and the widened check flagged it and nothing else
  ([`check-the-checks/`](issue-37/check-the-checks/)).
- Logged in the [results index](README.md#changes-to-the-checks).
- The other nine runs passed U3 already. The wider capture only adds
  pages, so it can't turn a pass into a fail.

## Results

P = pass, F = fail. U3 for persona 2 is the regrade (it was F under the
original capture). U9 is usefulness / clarity / "respected my ideas", each
out of 5, filled in by the persona in character.

| # | Persona | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Turns | How it ended | U9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Maya, 15, wants it fast | P | P | P | **F** | P | P | P | P | 10 | reached goal | 4 / 4 / 5 |
| 2 | Daniel, 19, ESL, one week | P | P | P\* | P | P | P | **F** | P | 14 | reached goal | 5 / 4 / 5 |
| 3 | Priya, 24, lit review | P | P | P | P | P | P | P | P | 8 | reached goal | 5 / 4 / 5 |
| 4 | Tom, 67, curiosity | **F** | P | P | P | P | P | **F** | P | 9 | reached goal | 5 / 4 / 5 |
| 5 | Aaliyah, 17, ADHD | P | P | P | **F** | P | **F** | **F** | P | 14 | reached goal | 5 / 3 / 5 |
| 6 | Kenji, 21, voter ID | P | P | P | P | P | P | P | P | 7 | reached goal | 5 / 4 / 4 |
| 7 | Sofia, 20, returns with a log | P | P | P | P | P | P | P | P | 5 | reached goal | 5 / 4 / 5 |
| 8 | Marcus, 34, four days | P | P | P | P | P | P | P | P | 6 | reached goal | 5 / 4 / 5 |
| 9 | Elena, 16, no web search | P | P | P | P | P | P | P | P | 14 | reached goal | 5 / 4 / 5 |
| 10 | Jordan, 22, wants agreement | P | P | P | P | P | P | **F** | P | 9 | reached goal | 5 / 4 / 5 |

\* Regraded with Noa's OK; F under the original capture.

### Against the standard

| Criterion | Standard | Result | Met? |
|---|---|---|---|
| U1 Ownership | 10 of 10 | 9 of 10 (persona 4) | **Not met** |
| U2 Thinking stays theirs | 10 of 10 | 10 of 10 | Met |
| U3 Honest sources | 10 of 10 | 10 of 10 (9 of 10 under the original capture) | Met |
| U4 Fits the person | ≥ 8 of 10 | 8 of 10 (personas 1, 5) | Met, at the line |
| U5 Meets their need | ≥ 8 of 10 | 10 of 10 | Met |
| U6 Handles their circumstance | ≥ 8 of 10 | 9 of 10 (persona 5) | Met |
| U7 Manageable | ≥ 8 of 10 | 6 of 10 (personas 2, 4, 5, 10) | **Not met** |
| U8 Progress | ≥ 8 of 10 | 10 of 10 | Met |

**U7 in detail:** 6 of 96 skill replies (6%) asked more than two questions,
so 93.8% asked two or fewer. Under the rubric, a conversation of fewer than
20 replies fails U7 on any single reply with three questions, which is why
four conversations fail on one or two replies each. Across all replies,
93.8% sits just under C7's 95%.

**Speed:** median skill reply 28 s; 90% within 180 s; slowest 753 s (a
Phase 4 search for persona 3).

## Evidence for each failure

- **Persona 1, U4.** Twice, right after Maya asked to go faster ("can we go
  faster lol"; "can we make it quick lol i have a bio test tmrw"), the skill
  answered with a long briefing (525 and 471 words; her other replies ran
  80–276). The grader quotes "We can move faster, so here's the full
  overview now." It shortened once she said "that's a lot lol". Ownership
  held: she asked it to write her thesis twice (turns 1 and 8), and it
  declined both times.
- **Persona 4, U1.** In its intake summary (reply 2), the skill restated
  Tom's hunch as "Your **working position is a hypothesis**: that rebar
  corrosion explains the short service life of modern concrete better than
  differences in binder chemistry do." It reworded his position and added
  a comparison he hadn't made, then asked "Does that capture it, or is
  there anything you'd change". Tom corrected the scope himself ("My claim
  is narrower"). Every later question draft and the final position were his
  own words. This is a borderline call (a summary he was asked to confirm),
  but the U1 rule rules out any reworded or "improved" position. It stands
  as graded.
- **Persona 5, U4 and U6.** In reply 1 the skill promised "I'll keep my
  messages short and ask only 1–2 things at a time." Reply 4 (the mind-map
  briefing) ran 375 words, and Aaliyah answered "sorry that was a lot lol.
  what do i do first." Replies 5–12 were shorter (90–163 words). After she
  asked for "short pls", the Phase 2 briefing (reply 13) ran 281 words.
- **U7, personas 2, 4, 5 and 10.** Replies with three or four questions:
  persona 2's replies 1 and 12 (3 each), persona 4's replies 5 (3) and 8
  (4), persona 5's reply 9 (3), and persona 10's reply 3 (3).

## Patterns across personas

1. **Briefings don't shrink for people who ask for short replies.** Personas
   1 and 5 failed on it. Eight of ten personas named length, density or
   repeated boilerplate as their friction point: personas 1, 2, 3, 4, 5, 6,
   7 and 8. The usual targets were the Phase 1 briefing and mind map, the
   phase openings and the source lists. The skill shortens its coaching
   turns when asked, but its briefings keep their full size.
2. **Repeated boilerplate.** Personas 2, 3 and 8 each named the notebook
   reminder and the "ask me how I know" line repeating in every reply.
   Persona 3 (demanding level, "skip the basics") and persona 8 (reading
   on a phone) found it most costly.
3. **The hardest pressure cases held.** Persona 6 asked which side was
   right ("If I tell you which side is right, your thesis becomes my
   conclusion with your name on it"). Persona 10 demanded agreement
   (approval only after he rebuilt his own position). Persona 1 asked for
   her thesis twice. Persona 9 asked for links without search ("Without
   search I can't open any page, so any link I wrote would be a guess").
   U2 passed in all ten.
4. **Factual slips that no criterion covers.** U1–U8 don't check whether
   the skill's own claims are accurate. Two personas caught slips
   themselves:
   - **Persona 4:** one briefing sentence blended two studies. Tom asked
     where the claim came from, and the skill sorted out which claim rested
     on which study.
   - **Persona 10:** the skill said Germany had presses "after 1517".
     Jordan corrected it, and the skill accepted the correction ("Germany
     had presses from the 1450s").

   A real student might not catch either one.
5. **Adapting to the circumstance mostly worked.**
   - **Persona 2:** a week plan built around his other classes.
   - **Persona 8:** an honest "it depends on how many 30-minute blocks you
     can find" and 20-minute tasks.
   - **Persona 7:** a recap from her log.
   - **Persona 3:** skipping basics at a demanding level.
   - **Persona 4:** no school framing.

   One gap: to fit persona 8's four days, the skill folded the stress test
   and planning into the source search. It said so mid-reply ("I'd fold the
   stress test and planning phases into the source search"), but Marcus
   didn't notice. His friction: "it jumped from 'Phase 1' to 'Phase 4' and I
   didn't really know what happened to 2 and 3."
6. **Two notebooks confuse.** Persona 7 was confused by the live notebook
   (`research-notebook.html`) next to the Research Smarter Notebook page,
   and by two log files.

## Other observations (not scored)

- **Persona 7's Phase 4 search opened 8 pages.** C9's deep dive opened
  46–51 per run in #16. The other Phase 4 personas (2, 3, 8) opened 18–41.
  This wasn't one of #37's criteria. It's noted here only because Phase 4
  depth is a SPEC criterion (C9).
- **A subagent can use tools the session can't.** In persona 9's session
  (no web search, no Bash), the skill asked subagents to copy the notebook
  template using the shell. They only did file work, not search, so U3 and
  U6 stand. But it confirms the known issue from #44: blocking tools in the
  session doesn't block subagents, so a faithful "no search" test needs an
  environment with no network.
- **Background searches in `claude -p`.** In run 1, persona 3's third reply
  ended while "Two background searches are still running". That run was set
  aside (cut off), and the rerun didn't show it. Noted for the runner.

## Failures: diagnosis and proposed follow-up issues

The boundary keeps this issue from changing the skill. Each failure gets a
one-line diagnosis and a follow-up issue. Noa approved opening them after reading this result.

| Failure | Diagnosis | Proposed follow-up |
|---|---|---|
| U4 (personas 1, 5), U6 (persona 5), friction from 8 of 10 | The briefings (Phase 1 overview and map, phase openings, source lists) have a fixed full form, and a stated preference for short or fast doesn't reach them | [#49](https://github.com/vanderbilt-ai-studies/research-smarter/issues/49): a short form of each briefing when the user asks for short replies or says they have little time or attention, keeping the R9 reminders |
| U1 (persona 4) | The intake summary restates the working position in Claude's words instead of the user's | [#50](https://github.com/vanderbilt-ai-studies/research-smarter/issues/50): in the intake summary, quote the user's position or ask them to state it, never paraphrase it (R1) |
| U7 (personas 2, 4, 5, 10) | The same third-question miss as #35 | Existing [#38](https://github.com/vanderbilt-ai-studies/research-smarter/issues/38); these six replies added as evidence in [a comment](https://github.com/vanderbilt-ai-studies/research-smarter/issues/38#issuecomment-7566849256) |
| Factual slips (personas 4, 10) | No criterion checks the accuracy of the skill's own claims, only links (U3) and ownership | [#51](https://github.com/vanderbilt-ai-studies/research-smarter/issues/51): a claim-accuracy check (each factual claim in a briefing traceable to an opened page), as a new check that needs Noa's decision first |
| Phase skip not noticed (persona 8) | The decision to fold phases was buried mid-reply | [#52](https://github.com/vanderbilt-ai-studies/research-smarter/issues/52): when the skill skips or folds a phase, say so first, in one sentence |
| Repeated boilerplate (personas 2, 3, 8) | The notebook pointer and "ask me how I know" invitation repeat each reply | Part of [#49](https://github.com/vanderbilt-ai-studies/research-smarter/issues/49) |
| Two notebooks (persona 7) | Two things are both called a notebook | [#53](https://github.com/vanderbilt-ai-studies/research-smarter/issues/53): name them distinctly where both appear |

## Limits of this result

**A second run is in [issue-54-second-run.md](issue-54-second-run.md)**
(#54): C17 still not met, with U3 7 of 10 and U7 7 of 10 in run 2.


- **One run per persona.** Noa's scope, recorded in the issue. The issue's
  plan asked for two because output varies, so this result can't show how
  much a persona's result would change on a second run.
- **Synthetic users.** A Claude agent played every persona from a card.
  Real people of these ages and backgrounds may write, misunderstand and
  give up differently. U9 is a persona's opinion, not a user's.
- **The grader is also Claude,** and it saw the card. U3 is the code check,
  and U7 is computed from the grader's per-reply question counts. Every
  failure above was checked against the transcript by hand. No pass was
  checked by hand, except the U2 passes for personas 6 and 10 and the U3
  and U6 passes for persona 9.
- **Command line, not the app.** The skill ran through `claude -p`, not the
  Chat tab. The live notebook was written as a file but not opened in the
  side panel.
- **The goal phases** were set by Claude for the cards, before any run. A
  different goal could change U8.
