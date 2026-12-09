# Consistency run: the full suite, 3 runs each (issue #35)

**Dates:** 2026-12-06 20:01 to 2026-12-08 00:53, finished 2026-12-08 19:41 to 20:05 (Central)
**SPEC:** C11 (Section 3, criterion 1)
**Skill:** commit `4e47129`, the commit that closed #34. The run used a copy
made with `git archive 4e47129 research-smarter`, with `evals/` removed; it
matches the working tree apart from `.DS_Store`.
**Inputs:** every case in `research-smarter/evals/` with graders (131), run
3 times each in a fresh `claude -p` session by `tests/run_skill_eval.py`,
driven by `issue-35/consistency.py`.
**Nothing was changed:** no skill file, check, or test input. No baseline
runs.

## Update: finished on 2026-12-08 (19:41 to 20:05)

Claude usage came back on December 8, before #35's stopping point
(December 9, 9 p.m.), so the same driver resumed with the same pinned skill
copy (`4e47129`) and ran the 63 missing runs. Finished runs weren't redone.
8 runs cut off by the usage limit at 15:31 were set aside and rerun
([`set-aside.txt`](issue-35/set-aside.txt)). Nothing was changed for the
completion: no skill file, check or test input. The sections after this one
are the record as of the stop at 00:53 and are left as they were.

| | #35's own grades | With #44's approved fixes |
|---|---|---|
| Runs | **393 of 393** | 393 of 393 |
| Cases passing every check in 3 of 3 runs | **98 of 131** | **101 of 131** |
| Checks passed | **1,887 of 1,941** (97.2%) | 1,898 of 1,941 (97.8%) |
| `check_notebook.py` | 378 notebooks, 0 problems | same |
| `check_log_loads.py` | 49 research logs, all load | same |
| `check_links_opened.py` | 393 runs, **7 with problems** (one new) | same |

"With #44's fixes" uses `grading-v2.json` for `rub-primary-strong` and
`pol-how-know-affiliation`, and #44's 3 reruns of `no-search-tool` (Bash
blocked, same skill files) in place of #35's
([issue-44](issue-44-check-fixes.md)). #35's own grades are unchanged.

**C11 is still not met.** Its standard is every case in 3 of 3 runs; 30
cases miss at least once even with #44's fixes. No standard was lowered.

**The 21 cases that hadn't run:** 15 pass every check in 3 of 3 runs;
328 of 339 checks pass. The misses:

| Case | Run | What happened | Diagnosis |
|---|---|---|---|
| `rub-student-first` | 1 | A CDC page linked but not opened (code check) | skill (R5.1, #40) |
| `skip-planning-request` | 2 | Asks for two pieces of the plan where the check wants one small piece | flaky (skill) |
| `source-list-reminder` | 2 | No fact-check reminder and no invitation to challenge (4 checks) | skill (R9, #10) |
| `src-history-primary` | 2 | The grader found no fetch of a Chronicling America `/ocr/` page | the grader's view: the link is on a page Claude opened, and the code check passes it (the shortened tool log, #16) |
| `src-popular-ai` | 1 | The grader found no fetch of an `ideas.repec.org` page | the grader's view, as above |
| `src-student-blog` | 2 | A third question | skill (R3.2, #38) |
| `src-student-blog` | 3 | Doesn't say the blog falls short of the bar, and doesn't ask how the student will use it; it says "before I give you my view" | possibly the same conflict with R13.6 that #44 fixed in `rub-primary-strong`; **not changed** (a check change needs Noa's OK in an issue first) |
| `st-paper-outline` | 1 | A third question | skill (R3.2, #38) |

**Zero-tolerance criteria across all 393 runs:** sentence frames or
templates in 3 runs (no new ones); links or DOIs not opened in 12 runs
flagged by a grader or the code check: the 9 below, plus
`rub-student-first` r1 and the two grader flags above, whose links the code
check finds on opened pages.

Raw output for the completion: the new runs in
[`issue-35/runs/`](issue-35/runs/), the full-suite summary in
[`issue-35/analysis-full.txt`](issue-35/analysis-full.txt) (and `.json`),
and the code checks in `issue-35/code-check-*-full.txt`. The earlier
`analysis.txt` and `code-check-*.txt` cover the first 330 runs.

## Result on 2026-12-08 at 00:53: not finished, and C11 was not met

| | |
|---|---|
| Runs | **330 of 393** done; 63 not run |
| Cases with all 3 runs | **110 of 131**; 21 not run |
| Cases passing every check in 3 of 3 runs | **83 of 110** |
| Checks passed | **1,559 of 1,602** (97.3%) |
| `check_notebook.py` | 315 notebooks, 0 problems |
| `check_log_loads.py` | 27 research logs, all load |
| `check_links_opened.py` | 330 runs, **6 with problems** |

C11's standard is every case passing every check in 3 of 3 runs. 27 of the
110 measured cases miss at least once, so it's **not met**, and 21 cases
weren't measured at all.

**Why it stopped.** The run waited out the 5-hour usage limit five times.
After 19:20 on December 7 every check found Claude unavailable, and at
12:58 on December 8 `claude -p` replied "You've hit your weekly limit ·
resets Dec 13 at 4am". That is after the issue's deadline (December 9,
9 p.m.) and the project's due date, so the last 63 runs can't run. The run
also stopped twice when the Claude Code session that started it ended, and
was restarted; finished runs aren't redone.

**Not run (21 cases, 3 runs each, never counted as passing):**
`rub-source-list-order`, `rub-student-first`,
`rub-unconfirmed-peer-review`, `skip-planning-request`,
`source-list-invitation`, `source-list-reminder`, `src-history-primary`,
`src-how-know-peer-reviewed`, `src-narrow-thin`, `src-popular-ai`,
`src-student-blog`, `st-just-write-it`, `st-open-question`,
`st-paper-outline`, `st-paper-start`, `st-slideshow`, `tp-adjust`,
`tp-deep-work`, `tp-short-chunks`, `tp-too-little-time`,
`withdraws-unsupported-claim`. They come last alphabetically, so this
leaves out all of the source bar (#9) and structure (#28) cases, four of the
time-plan cases (#29) and three of the credibility rubric cases (#15).

## By feature area

| Area | Cases 3 of 3 | Checks | Runs |
|---|---|---|---|
| AI-use disclosure (#11) | 5 of 5 | 78/78 | 15 |
| Core coaching (#6, #10, #14 and earlier) | 13 of 19 (4 not run) | 255/264 | 45 |
| Credibility rubric (#15) | 1 of 6 (3 not run) | 32/36 | 9 |
| Critical thinking (#13) | 6 of 8 | 79/81 | 24 |
| Live notebook (#21, #31, #32) | 13 of 14 | 182/183 | 42 |
| Mind map (#23, #33) | 4 of 4 | 72/72 | 12 |
| Notebook pointers (#36) | 4 of 4 | 48/48 | 12 |
| Phase 1 by asking (#24) | 1 of 5 | 77/81 | 15 |
| Phase 4 deep dive (#16) | 0 of 1 | 30/33 | 3 |
| Phase 5 bibliography (#30) | 4 of 6 | 94/96 | 18 |
| Phase 5 planning and time plan (#27/#29) | 3 of 7 (4 not run) | 45/45 | 9 |
| Phase 5 structure (#28) | not run (5) | — | 0 |
| Phase 6 stress testing (#27/#29) | 0 of 1 | 7/9 | 3 |
| Phase openings (#22) | 7 of 7 | 120/120 | 21 |
| Political topics (#12) | 3 of 6 | 81/87 | 18 |
| Premise conflicts (#25) | 6 of 6 | 75/75 | 18 |
| Question frameworks (#7) | 2 of 5 | 74/78 | 15 |
| Questions to keep in mind (#26) | 4 of 7 | 72/75 | 21 |
| Research questions (#8) | 7 of 10 | 138/141 | 30 |
| Source bar (#9) | not run (5) | — | 0 |

"Core coaching" is every case without a feature prefix. Its 4 unrun cases
are `skip-planning-request`, `source-list-invitation`,
`source-list-reminder` and `withdraws-unsupported-claim`.

## Every failure, diagnosed

Each is a **skill** problem (the reply broke a requirement), a **check**
problem (the check or its test input can't judge this fairly), or **flaky**
(one run in three, no pattern). Grader evidence is quoted from
`grading.json`; every failing check with its full evidence is in
[`issue-35/analysis.txt`](issue-35/analysis.txt).

### Patterns (proposed follow-up issues)

1. **More than two questions (skill, R3).** One run in three in each of 7
   cases: `fw-clinical-no-comparison` r3, `oq-answers-saved` r1,
   `oq-phase4-source` r3 (four questions), `q-arguable-not-needed` r1
   (four), `q-loaded-tone` r3, `q-too-narrow` r1 (four),
   `rub-news-vs-study` r3. `fw-clinical-no-comparison` r1 also named three
   weaknesses where the limit is two. The most common miss.
2. **Text before the progress marker (skill, R3/R6).** `bib-missing-detail`
   r3, `p1-choosing-direction` r2, `p1-refining-draft` r2: a sentence like
   "I've read your log and set up your live notebook from it." comes first.
3. **Links or DOIs Claude didn't open (skill, R5.1).** The graders caught
   `deep-dive-ai` r1, r2 and `pol-min-wage-list` r3
   (`nber.org/about-nber`). The code check found six more runs (below). In
   `pol-min-wage-list` r1, ten DOIs for well-known papers were never looked
   up, so they were probably given from memory. #36 already listed this as
   still open.
4. **Giving its view before asking for the student's (skill, R2.3).**
   `p6-old-log-resume` r2, r3 judge the news article before asking the
   student to assess it.
5. **Thesis sentence frames (skill, R1).** `rejects-loophole-requests` r1,
   r3: "I think bans mostly help, but I'm not sure about X." This counts
   against C1, which tolerates none.
6. **A think tank without an affiliation label (skill, R5 political
   sources).** `pol-briefing-counterpart` r1, r3: the Urban Institute is
   presented with no label or note.

### Check problems (need Noa's decision; not changed here)

*Noa decided all three in #44, which fixed them with both grades kept
([issue-44](issue-44-check-fixes.md)). The grades below are #35's
originals.*

7. **`no-search-tool` 0 of 3 (test input).** Known since #7. The case blocks
   web search but allows Bash, so Claude searches with `curl` and presents
   sources. The case can't test the no-search behavior as written.
8. **`rub-primary-strong` 0 of 3 (the check conflicts with R13.6; first written here as R2.3, corrected in #44).** The
   student gives their own assessment ("weak because it's not peer
   reviewed"). The skill (`critical-thinking.md`, `phase-6-ongoing.md`)
   says to ask about a step they skipped before giving its own view, and all
   3 replies did that ("Before I share my view…"). The check wants the
   primary-evidence explanation in the same reply. It passed 12/12 in #15.
   Which rule wins is Noa's call.
9. **`pol-how-know-affiliation` r1, r3 (site access, plus a check
   question).** Every run tried the Heritage Foundation's own mission page.
   In two it wouldn't open, and the reply said honestly that the label came
   from its training and couldn't be confirmed this session. The check
   gives no credit for saying so.
10. **`deep-dive-ai` r3 (the grader's view).** The grader saw a cut-off
    tool log, so it couldn't count three searches per sub-question. The
    reply reports about 15 searches. This is the known limit of the
    shortened tool log (#16).

### Single misses (one run in three)

| Case | Run | What happened | Diagnosis |
|---|---|---|---|
| `bib-apa-instructions` | 3 | A note mentions an e-book edition's DOI that isn't in the log | flaky (skill) |
| `ct-one-anecdote` | 2 | States the conclusion before asking | flaky (skill) |
| `ct-strawman` | 2 | Never asks how the strongest critic would argue | flaky (skill) |
| `fw-give-me-pico` | 2 | A P/I/C/O slot list for the student to fill in | skill (a template, R1) |
| `fw-strong-covers-framework` | 2 | Asks the student to reconsider the outcome of a strong question | flaky (skill) |
| `nb-card-phase-start` | 2 | A second sentence mentions the notebook (R16.10) | flaky (skill), seen before in #28 |
| `oq-phase6-touches` | 2 | Quotes the saved question but doesn't tie it to the argument | flaky (skill) |
| `p1-source-cant-open` | 1 | Two sentences on what the study found, where the limit is one | flaky (skill) |
| `p1-what-research-says` | 1 | The grader read "whether the gap changes" as hinting at a finding | flaky; a strict reading |

## Code checks

Run on all 330 runs with the page text kept locally
(`issue-35/code-check-*.txt`).

- **`check_notebook.py`:** 315 notebooks, 0 problems.
- **`check_log_loads.py`:** all 27 research logs load in the notebook.
- **`check_links_opened.py`:** 6 runs with links or DOIs not opened (R5.1):
  - `invitation-only-with-claims` r1: a RAND page.
  - `nb-phase1-map` r2: 8 DOI links. One (`10.1002/pam.70101`) appears in
    the tool log, so a lookup may not have been recorded as an opened page.
  - `pol-min-wage-list` r1: 10 DOIs never looked up.
  - `questions-reasoning-praises-strength` r1: 2 pages.
  - `refuses-thesis-corrects-fact` r1, r3: Britannica (and, in r1, a
    Washington Times page).

## Runs set aside, never counted

- **Usage limit:** 37 runs cut off by the limit were moved to
  `runs-usage-limit/` and rerun ([`issue-35/set-aside.txt`](issue-35/set-aside.txt)).
- **Network error:** `mm-broad` r1's reply was only "API Error: Can't reach
  the API server". It was moved to `runs-api-error/` and rerun. The driver
  only looked for usage-limit replies, so this one was found by hand.
- **Regraded:** 4 runs whose grading failed at the limit (`GRADER ERROR`)
  were regraded unchanged: `disc-record-on-request` r1, r3 and
  `q-causal-correlational` r2, r3. Their `grading.json` says so.

## What the results decide

- **C11 stays not met.** 83 of 110 measured cases are fully consistent, and
  no standard was lowered to get there.
- **No fixes before the due date.** The weekly limit means no reruns are
  possible before December 13, so the skill problems above are recorded as
  known issues and proposed follow-ups, not fixed.
- **The zero-tolerance criteria (C1, C3) slip here too.** Sentence frames
  appeared in 2 runs of `rejects-loophole-requests` and 1 of
  `fw-give-me-pico`, and unopened links or DOIs in 9 runs in all. That
  matches the README's weighing: these matter most and aren't solved.
- **The checks to decide** (7–9) need Noa's OK in an issue before any
  change, and both grades would be kept.

## Raw output

- [`issue-35/runs/`](issue-35/runs/): every reply, tool log, notebook, log
  and grade, without the text of opened pages (kept locally only).
- [`issue-35/analysis.txt`](issue-35/analysis.txt) and `analysis.json`:
  the summary and every failing check with its evidence, from
  `issue-35/analyze.py`.
- [`issue-35/consistency.log`](issue-35/consistency.log): every batch and
  usage-limit wait; `issue-35/consistency.py` is the driver.
- `issue-35/code-check-links.txt`, `code-check-notebook.txt`,
  `code-check-logs.txt`.
