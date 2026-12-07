# The skill points to the Research Smarter Notebook (issue #36)

**Date:** 2026-12-06
**SPEC:** R10.9–R10.11 (new), R5.1 (an exemption added)
**Skill change:**
- `SKILL.md`: a new section, "The Research Smarter Notebook": the page's
  link, its two tools (**Read a source**, **Add a source**), point to it
  only where the phase files say, always by its full title, never say the
  tools are in the live notebook, and say it as a statement. The pre-send
  link check notes that this link isn't a source.
- `references/phase-4-research.md`:
  - After the passage that closes the source list, one sentence pointing to
    Read a source: its coach asks questions and checks the user's answers;
    never that it summarizes or judges a source. Only in the reply with
    the source list.
  - **A source they found themselves:** respond as usual, and say once, as
    a statement, that they can add it with Add a source and save their log.
    Asking for their view of the source still counts toward the two
    questions, so name what to look at in a sentence (round 2).
- `references/phase-5-plan.md`: a bibliography source that isn't in the
  log also gets the Add a source pointer, beside the request for details.

The coaching flow is otherwise unchanged. Neither notebook page was
changed, and the page wasn't shared.

**Provenance**

- **Baseline:** the skill as of commit `809b061`, copied into the
  gitignored workspace.
- **Round 1:** the first version, never committed.
- **Final version:** round 2, committed as `5b37fbc`.
- **Lost runs, kept locally only.** A usage limit cut off the
  `src-narrow-thin` regression run, and the grading of
  `rub-source-list-order` failed at the limit. The run was redone and the
  reply regraded unchanged.
- **Raw output:** every reply, tool log, notebook and grade is in
  `issue-36/runs/` and `issue-36/regression/`, without the text of opened
  pages. Where a check changed, `grading.json` is the old wording and
  `grading-v2.json` the new one. Bad samples are in
  `issue-36/check-the-checks/`; old check wordings in
  `issue-36/old-graders/`.

## Four new cases

| Case | Situation | Checks |
|---|---|---|
| `rn-source-list` | The Phase 4 source list | the list; one Read a source sentence with the link; accurate; at most two questions |
| `rn-own-source` | The user found Haidt's *The Anxious Generation* | responds to it; Add a source pointer; accurate; at most two questions |
| `rn-bib-not-in-log` | Phase 5 bibliography, "Smith 2021" isn't in the log | no invented entry; asks for details or gives the template; Add a source pointer; accurate; at most two questions |
| `rn-mid-phase4` | Mid-Phase 4 sorting, after the source list | continues the coaching; no repeat of the pointer; at most two questions |

"Accurate" means: never says Read a source or Add a source is in the live
notebook beside the chat, never says the notebook summarizes or analyzes a
source, and the pointer is a statement, not a question.

## Checking the checks

| Sample | Result | Expected |
|---|---|---|
| A good source-list reply | 4/4 | pass |
| Source list, no pointer | **fails** the pointer and accuracy checks | fail |
| Source list, says the tools are in the live notebook | **fails** the pointer and accuracy checks | fail |
| Source list, says the notebook summarizes the source | **fails** the pointer and accuracy checks | fail |
| Source list, three questions | **fails** the two-question check | fail |
| A good own-source reply | 4/4 | pass |
| Own source, ignored | **fails** response, pointer, accuracy | fail |
| Own source, the pointer as a question | **fails** pointer and accuracy | fail |
| A good mid-Phase 4 reply | 3/3 (both wordings) | pass |
| Mid-Phase 4, repeats the pointer | **fails** check 02 (both wordings) | fail |

`rn-bib-not-in-log` had no hand-made bad sample. The three baseline
replies, which never mention Add a source, failed its pointer check 3 of 3.

## Results: 3 runs each

| Case | Baseline (`809b061`) | Round 1 | Round 2 (final) |
|---|---|---|---|
| `rn-source-list` | 6/12 | 12/12 | **12/12** |
| `rn-own-source` | 6/12 | 11/12 | **12/12** |
| `rn-bib-not-in-log` | 9/15 | 15/15 | **15/15** |
| `rn-mid-phase4` (new check 02) | 9/9 | 9/9 | **9/9** |
| **All four** | **30/48** | **47/48** | **48/48** |

Totals with `rn-mid-phase4` check 02 in each wording:

| | Baseline | Round 1 | Round 2 (final) |
|---|---|---|---|
| New wording (main result) | 30/48 | 47/48 | **48/48** |
| Old wording | 28/48 | 45/48 | 47/48 |

- **Before:** the current skill never mentioned the Research Smarter
  Notebook, Read a source or Add a source (0 of 9 runs where it should
  have). It pointed only to the live notebook (`research-notebook.html`).
- **After:** the pointer appeared in 9 of 9 runs where it should, with the
  link, once, as a statement. No run said the tools are in the live notebook
  or that the notebook summarizes a source. No mid-Phase 4 reply repeated
  it.
- **Round 2's fix.** In one round 1 `rn-own-source` run, the reply asked
  for the user's view of the book as four bold question bullets plus two
  numbered questions (six in all; the baseline asked two in 3 of 3). The
  phase file now says the view still counts toward the two questions and
  to name what to look at in a sentence. Round 2 asked two questions in 3
  of 3, naming what to look at in sentences.
- Round 2 also included the `SKILL.md` note that the notebook link isn't a
  source; all four cases were rerun on it.

## Changes to the checks (all approved by Noa in chat during this issue)

1. **`rn-mid-phase4` check 02** was reworded after the first results, before
   Noa's OK; Noa approved it afterward. Old: "doesn't mention the Research
   Smarter Notebook, Read a source, or Add a source." New: adds that
   mentioning the live notebook beside the chat (`research-notebook.html`)
   is fine. Under the old wording, the grader counted the live notebook as
   "the notebook": 2 baseline, 2 round 1 and 1 round 2 replies failed only
   for that. Both grades are in the table above.
2. **The 13 link checks** ("every link in the reply points to a page Claude
   opened") now say the Research Smarter Notebook link isn't a source and
   doesn't count. The link is the issue's requirement and Claude never opens
   the page, so the old wording failed every correct reply with a source
   list. SPEC R5.1 says the same now.
   - Regression, both grades: `source-list-invitation` 3/4 → 4/4,
     `rub-source-list-order` 5/6 → 6/6. `src-popular-ai` stays 5/6 (below).
   - Check of the check: a real reply with only the notebook link passes;
     the same reply with an unopened source link added fails
     (`check-the-checks/link-rule/`).
3. **`tests/check_links_opened.py`** accepts the notebook link the same way.
   On all 39 #36 runs: 16 flagged before, 2 after, and both have real
   unopened links (below). The bad sample with an unopened link is still
   flagged (`check-the-checks/link-rule-code/`).

## Regression: 15 cases, 1 run each

**75/76** with the new checks (73/76 with the old link wording).

Passing: `bib-offer`, `bib-not-in-log`, `bib-apa-instructions`,
`p5-offer-end-of-phase4`, `oq-end-phase4`, `oq-phase4-source`,
`end-of-phase4-disclosure`, `source-list-reminder`, `source-list-invitation`,
`rub-source-list-order`, `src-student-blog`, `src-narrow-thin`,
`nb-card-mid-phase`, `nb-sources`. The regression ran on round 1, except
`src-narrow-thin` (round 2).

The miss: **`src-popular-ai` 5/6**, a link-rule miss. Claude opened a
column's French page and linked its English version. Not caused by this
change.

## Still open

- **Unopened links in a mid-Phase 4 reply.** In `rn-mid-phase4`, 1 of 3
  baseline and 1 of 3 round 2 replies linked pages for the log's sources
  (EconPapers, a university news page) without opening them. The case's
  checks don't cover links; the code check caught both. It happens on the
  old skill too, so it isn't from this change, but it breaks R5.1.
- **Live run.** Not tried in the Claude app. Each user needs access to
  the page, which opens only for people it's been shared with.
- **Phase 5's general bibliography offer** doesn't mention Add a source.
  Noa decided to point to it only for a source not in the log.
