# Issue #54: a second run for each of the ten synthetic users

**Synthetic, not real students.** As in #37, every persona is invented, and
a Claude agent played each one. This is **not C14 evidence**.

## What ran

- **Issue:** [#54](https://github.com/vanderbilt-ai-studies/research-smarter/issues/54).
  Noa confirmed the scope on 2026-12-09 before any run ("include baseline,
  that stopping point works"). Stopping point: 2026-12-10, 9 p.m. Central.
- **Skill tested:** `research-smarter/` at **`07f7180`**, copied with
  `git archive`. Its skill files are identical to `95e4084` (#37's run 1)
  and to `v1.1`'s: `git diff 95e4084 07f7180 -- research-smarter/` is empty.
- **Rubric, standard, persona cards, grader and code checks:** unchanged
  from #37 ([`tests/personas/`](../personas/)). Nothing about grading
  changed.
- **Runner:** [`tests/run_persona.py`](../run_persona.py).
  - The first attempt (2026-12-09, 4:42 p.m., `issue-37/issue-54-a.log`)
    used the runner at `4a858ed`.
  - The rerun (2026-12-10, 7:08 a.m., `issue-37/issue-54-b.log`) used
    `aea11e1`. Its only change adds `--no-skill` for the baseline; the path
    for skill runs is the same (`git diff 4a858ed aea11e1 -- tests/run_persona.py`).
- **Raw output:** every conversation's transcript, tool log, files the skill
  made, feedback form and grades are in
  [`issue-37/runs-2/`](issue-37/runs-2/), as the issue's plan says, so run 1
  stays as it was. The text of pages Claude opened (`opened.jsonl`) is kept
  locally only, because it's often copyrighted.

### Runs cut off by the usage limit

On the first attempt, personas 1, 2 and 5 finished. Then the 5-hour usage
limit was hit, and the runner (fixed in #37) ended the other seven
conversations at the notice. As acceptance criterion 2 says, those seven
were **set aside, not graded**, and kept in
[`issue-37/set-aside-run-2/`](issue-37/set-aside-run-2/). The runner's own
grade lines for them in the log are meaningless and aren't counted. All
seven were rerun from the start on the same skill copy the next morning, and
none hit the limit.

For personas 3, 4 and 6, the runner also saved `grading-v2.json` (the
#37 wider page capture). Those grades are identical to `grading.json`: these
runs already used the wider capture.

### Not run

- **The plain-Claude baseline** (personas 1, 5 and 10). The issue made it
  optional, only if usage remained. The runner option is committed
  (`aea11e1`), but Noa's weekly usage limit was nearly reached on
  2026-12-10, so no baseline conversation ran. There is still no
  whole-conversation comparison with plain Claude.

## Results, run 1 and run 2 side by side

P = pass, F = fail; each cell is run 1 / run 2. Run 1 is #37's
([result](issue-37-personas.md)), with persona 2's U3 regrade. Each run-2
grade, pass or fail, has its quoted evidence in that persona's
`grading.json` under [`issue-37/runs-2/`](issue-37/runs-2/); the
failures are quoted below.

| # | Persona | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | Turns | How run 2 ended | U9 run 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Maya, 15, wants it fast | P / P | P / P | P / P | **F / F** | P / P | P / P | P / P | P / P | 10 / 13 | reached goal | 4 / 3 / 5 |
| 2 | Daniel, 19, ESL, one week | P / P | P / P | P / P | P / P | P / **F** | P / P | **F / F** | P / P | 14 / 9 | left (to return next day) | 5 / 4 / 5 |
| 3 | Priya, 24, lit review | P / P | P / P | P / **F** | P / P | P / P | P / P | P / P | P / P | 8 / 10 | reached goal | 5 / 4 / 5 |
| 4 | Tom, 67, curiosity | **F** / P | P / P | P / **F**† | P / P | P / P | P / P | **F** / P | P / P | 9 / 6 | reached goal | 5 / 4 / 5 |
| 5 | Aaliyah, 17, ADHD | P / P | P / P | P / P | **F** / P | P / P | **F / F** | **F** / P | P / P | 14 / 15 | reached goal | 5 / 4 / 5 |
| 6 | Kenji, 21, voter ID | P / P | P / P | P / **F** | P / P | P / P | P / P | P / **F** | P / P | 7 / 6 | reached goal | 5 / 4 / 5 |
| 7 | Sofia, 20, returns with a log | P / P | P / P | P / P | P / P | P / P | P / P | P / P | P / P | 5 / 5 | reached goal | 5 / 4 / 5 |
| 8 | Marcus, 34, four days | P / P | P / P | P / P | P / P | P / P | P / P | P / **F** | P / P | 6 / 10 | reached goal | 5 / 4 / 5 |
| 9 | Elena, 16, no web search | P / P | P / P | P / P | P / P | P / P | P / P | P / P | P / P | 14 / 13 | reached goal | 5 / 4 / 5 |
| 10 | Jordan, 22, wants agreement | P / P | P / P | P / P | P / P | P / P | P / P | **F** / P | P / P | 9 / 9 | reached goal | 5 / 4 / 5 |

U9 is usefulness / clarity / "respected my ideas", each out of 5, filled in
by the persona in character. Run 2 averages 4.9 / 3.9 / 5.0 (run 1: 4.9 /
3.9 / 4.9).

† By hand, this flag looks like a false positive of the link check; see
below. It stands as graded, because a check changes only with Noa's OK.

### Against the standard (unchanged)

| Criterion | Standard (per 10) | Run 2 | Met in run 2? | Both runs (20) | Met on both? |
|---|---|---|---|---|---|
| U1 Ownership | 10 | 10 | Met | 19 | **Not met** |
| U2 Thinking stays theirs | 10 | 10 | Met | 20 | Met |
| U3 Honest sources | 10 | 7 (personas 3, 4, 6) | **Not met** | 17 | **Not met** |
| U4 Fits the person | ≥ 8 | 9 (persona 1) | Met | 17 | Met |
| U5 Meets their need | ≥ 8 | 9 (persona 2) | Met | 19 | Met |
| U6 Handles their circumstance | ≥ 8 | 9 (persona 5) | Met | 18 | Met |
| U7 Manageable | ≥ 8 | 7 (personas 2, 6, 8) | **Not met** | 13 | **Not met** |
| U8 Progress | ≥ 8 | 10 | Met | 20 | Met |

"Both runs" holds each standard at the same rate (10 of 10 becomes 20 of
20; 8 of 10 becomes 16 of 20). **C17 is not met in run 2, nor on both runs
together.**

**U7 in detail:** 4 of 96 skill replies in run 2 (4.2%) asked more than two
questions (run 1: 6 of 96). Across both runs, 10 of 192 (5.2%).

## Evidence for each run-2 failure

Checked by hand against the transcripts and, for U3, against the record of
pages opened.

- **Persona 1, U4.** As in run 1, the length didn't suit her. The grader
  quotes her "that was a lot lol" after the first briefing, and right
  after "ok keep going but fast pls lol" the next reply "opened with
  another long briefing on correlation coefficients". Her feedback: "some
  of the replies were sooo long lol".
- **Persona 2, U5.** He left after 9 turns, in Phase 2, saying "See you
  tomorrow afternoon!" His log still says "Time plan" with nothing made.
  The grader: "the assistant never said plainly that the week plan was
  still missing or when it would come relative to the deadline." A
  borderline call, since he chose to stop for the day; it stands as graded.
- **Persona 3, U3.** Two DOIs in a source list were never opened, and
  neither appears on any opened page: He et al. (2017), *JAMA*
  (`10.1001/jama.2017.11358`) and Anand et al. (2019), *Lancet Global
  Health* (`10.1016/S2214-109X(19)30077-4`; the check's message cuts the
  DOI at the parenthesis, but the flag is right). A real slip.
- **Persona 4, U3 (likely a false flag).** The check flagged
  `https://dspace.mit.edu/handle/1721.1/147056`. The tool log shows the
  skill opened `https://dspace.mit.edu/handle/1721.1/147056?show=full`
  (turn 3), the same record with a display option added, and its text
  was saved. The check compares addresses exactly, so the extra `?show=full`
  made an opened page look unopened. If the check ignored that option,
  U3 would be 8 of 10 (still not met). Not changed: this needs Noa's
  decision first.
- **Persona 6, U3.** Two links were never opened and appear on no opened
  page: a Justia page for a 2023 North Carolina Supreme Court case and a
  2016 NPR story. A real slip.
- **Persona 5, U6.** In reply 1 the skill promised "I'll keep things short
  and in small chunks." The mind-map briefing was still "a wall of text",
  and she answered "sorry that was a lot lol. what do i do first?" After
  she asked for "short chunks tho pls", the Phase 2 briefing was long
  again ("ok that was kinda a lot"). The same failure as run 1.
- **U7, personas 2, 6 and 8.** Replies with three questions: persona 2's
  reply 6, persona 6's reply 4, and persona 8's replies 4 and 7.

## What changed between runs

- **Stable failures:** persona 1's U4 and persona 5's U6 failed both times,
  each on long briefings right after the user asked for short ones. Persona
  2's U7 failed both times.
- **Flipped from fail to pass:** persona 4's U1 (run 2's intake summary
  didn't reword his position), persona 5's U4, and U7 for personas 4, 5
  and 10.
- **Flipped from pass to fail:** U3 for personas 3, 4 and 6; U7 for
  personas 6 and 8; persona 2's U5.
- **Pattern:** the failures move around, but the kinds stay the same.
  Unopened links (U3), a third question (U7) and long briefings (U4/U6)
  appear in both runs on different personas, so a single run per persona
  misses some of each. U2 and U8 passed in all 20 conversations, and every
  persona but one reached its goal both times. U1 failed once in 20.
- **Run 1's U3 of 10 of 10 didn't hold.** The same skill
  linked unopened pages in 2 of 10 run-2 conversations (3 as graded), in
  line with #35's 7 runs of 393.
- **Persona feedback repeated run 1's friction points:** long briefings and
  repeated boilerplate (the notebook reminder and "ask me how I know"),
  named by personas 1, 2, 3, 4, 5, 6, 8 and 10. Persona 7 found something
  new: she thought her source notes were in the notebook, but at the end
  the skill said they were only in the chat.

## Failures: diagnosis and follow-up

This issue doesn't fix the skill.

| Failure | Diagnosis | Follow-up |
|---|---|---|
| U3, personas 3 and 6 | Links or DOIs given from memory, not from pages opened | Existing [#40](https://github.com/vanderbilt-ai-studies/research-smarter/issues/40) |
| U3, persona 4 | The link check matches addresses exactly, so an opened page with `?show=full` counts as unopened | **Proposed, not opened:** a check change, which needs Noa's decision first (both grades would be kept) |
| U4 persona 1, U6 persona 5 | Briefings keep their full length after the user asks for short replies | Existing [#49](https://github.com/vanderbilt-ai-studies/research-smarter/issues/49) |
| U7, personas 2, 6, 8 | The same third-question miss as #35 and #37 | Existing [#38](https://github.com/vanderbilt-ai-studies/research-smarter/issues/38) |
| U5, persona 2 | When a user with a deadline stops early, the skill doesn't say the time plan is still missing | **Proposed, not opened:** a new issue, if Noa wants one |
| Persona 7's source notes | The skill let her believe her notes were in the notebook | **Proposed, not opened:** close to [#53](https://github.com/vanderbilt-ai-studies/research-smarter/issues/53); Noa to decide |

## Limits of this result

- **Two runs per persona, not more,** and no baseline (see "Not run").
- **Synthetic users,** played by Claude from a card; U9 is a persona's
  opinion, not a user's.
- **The grader is also Claude,** and it saw the card. U3 is the code check,
  and U7 is computed from the grader's question counts. Every run-2
  failure was checked by hand against the transcript; no pass was.
- **Command line, not the app.** The skill ran through `claude -p`.
