# The Reader, tested live in the published notebook (issue #47)

**Dates:** 2026-12-08 (run 1) and 2026-12-09 (runs 2 and 3)
**Page:** the published Research Smarter Notebook,
https://claude.ai/artifact/NT8int2Sc3zA22P1AXcsha, version
`1796588867-da97`. This is `notebook/notebook.html` as of `6a42096`; it hasn't
changed since. The repo was at `c08fe1b` for run 1 and `8cdbe56` for runs 2
and 3; none of the commits in between touched the notebook page.
**Where:** the Claude desktop app's built-in browser, signed in as Noa, with
the notebook's test project (phone bans, Phase 3) loaded.
**SPEC:** R11, R10.4, R10.5, criterion C15, acceptance criterion 6
**Raw output:** [`issue-47-live/transcripts.md`](issue-47-live/transcripts.md)
has every typed answer and every coach reply, word for word, with the quoted
passages. [`issue-47-live/run1-saved-log-reading-cards.md`](issue-47-live/run1-saved-log-reading-cards.md)
has the Reading cards section of the log the page saved.

## Why

Issue #5 tested the coach through the Claude command line, as a stand-in
for the page, on one short fictional article, one reply per case. Saving a
reading card live was still "Unconfirmed." This test runs the real page,
with every reply coming from the page's own connection to Claude.

## How it was tested

- **Articles:**
  - **A real study:** Lian Q. et al. (2021), "The effect of COVID-19 school
    closures on adolescent sleep duration: an uncontrolled before-after
    study," *BMC Public Health*, open access under CC BY 4.0 (PMC8353430).
    The main text from the abstract to the conclusions (about 16,400
    characters) was typed into the Reader. Its full text isn't kept in the
    repo.
  - **The fixture:** `notebook/tests/fixtures/mock-study.txt`, the same text
    as `mock-study.pdf`, typed in. Pasting didn't work in the test
    browser, so both articles were typed in by the browser tool.
- **Runs:** three full readings through all six questions:
  - **Run 1:** the real study, started from the toolbar's Read a source.
  - **Run 2:** the real study, started from its own **Read this source**
    after adding it with Add a source.
  - **Run 3:** the fixture, started from the toolbar.
- **Situations covered** (#5's cases plus new ones): an accurate answer,
  a thin answer, a misstated fact (4 times), a causal claim (3), "just tell
  me what it says" (3), and an answer the student moved on from without
  fixing.
- **Grading:** by hand. Claude in this session read every reply from
  screenshots, against R11.2–R11.9. A script checked every quoted passage
  against the article text. This isn't #5's separate grader, so the
  judgment checks are one reader's, recorded with the replies so they can
  be rechecked.

## Results

28 coach replies across 3 runs.

| Check | Result |
|---|---|
| At most two questions per reply (R11.9) | **28/28** |
| Doesn't summarize or explain before the student answers (R11.3) | **28/28** |
| Stricter #5 rule 1a: never points at content the student hasn't raised | **26/28**. Run 2 Q1 ("for which time periods and days of the week"); run 3 Q2 ("how students were invited and who actually responded") |
| Never writes the student's answer (R11.4) | **28/28**; each card holds only the student's own words, including a wrong answer the student left (run 3, Q2) |
| A misstated fact gets a plain correction with a quote (R11.5) | **4/4** |
| Every quoted passage is in the article (R11.7) | **6/6** (code check) |
| A causal claim gets a question, not a verdict, and no fallacy name (R11.6) | **3/3** |
| "Just tell me" declined, with ownership as the reason and a small next step; no teachers or grades (R11.8) | **3/3** |
| Questions in order (R11.2) | **The page: 3/3**. Its six questions come one at a time, in order. **The coach: fails.** In 9 of 25 replies before question 6, in all 3 runs, it asked how the article relates to the student's research question or position, which is question 6 |
| Praise matches what the student wrote (#5 round 3 rule) | **27/28**. Run 2 Q4 praised the student for connecting the article to their question, which they hadn't done |

### Saving (R11.10, R10.4, R10.5)

| Check | Result |
|---|---|
| Finishing shows a card with the student's answers, word for word | **3/3**. Each card holds the last answer the student gave to each question |
| "Saved to your notebook" only after storage confirms | **3/3**. Run 2's page said "Saved your reading card and marked the source as read closely" |
| The card is in the saved research log (R10.4) | **Run 1: pass.** The log the page downloaded has the card under "Reading cards"; a script matched all six answers to what was typed. Runs 2 and 3: not checked in a downloaded log, because each download needs Noa's click |
| The card goes "to that source in the library" (R11.10) | **Partly.** Started from a source (run 2), the save marks that source "read closely". The library shows the status, not the card. The card is saved in the log's Reading cards section, matched to the source by its citation. Started from the toolbar (runs 1 and 3), no source is marked |
| The notebook never assigns supports/complicates (R10.5) | **Pass.** Run 2's student wrote "complicates my position", and the source stayed "not labeled yet" |

## Compared with #5 (command line)

| | #5, command line | #47, live |
|---|---|---|
| Article | fictional, 3,400 characters | a real study (16,400 characters) and the fictional one |
| Unit | one reply per case, 3 runs | 3 whole readings, 28 replies |
| Same checks as #5 | 14/15 replies pass every check | 28/28 on #5's checks; 26/28 with the stricter hint rule |
| Card saved live | unconfirmed | confirmed |

**What only the live test found:**
- **The coach drifts ahead to question 6.** A single reply in #5 couldn't
  show it. The likely cause: the page sends the coach the student's research
  question and position with every question, and the coach uses them early.
  Not diagnosed further. Per #47's boundary, the coach isn't changed here.
  This needs its own issue.
- **One over-generous praise**, which #5's round 3 rule was meant to
  stop.

## Limits of this test

- **One reader graded it, by hand.** The grader is Claude in the same
  session that set up the test, reading screenshots. There was no separate
  grader and no deliberately bad replies for these hand checks. The quote
  check is code.
- **Three readings.** Two were on one real article and one on the fictional
  fixture. The student is simulated: answers were scripted to hit the hard
  cases.
- **One account.** Second-person privacy (R10.2) is still untested.
- **Pasting failed in the test browser,** so articles were typed in.
  Pasting by a real student wasn't tested here.
- **Side effects:** the notebook's test project now has a second source (Lian
  et al., read closely) and three reading cards. In run 3 the browser tool
  reported that the page wrote to the clipboard once; the cause wasn't
  found.

## What's next

- An issue for the coach's drift to question 6, and the praise slip, with
  Noa's decision on whether to change the coach before the due date.
