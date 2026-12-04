# The live notebook beside the chat (issue #21)

**Dates:** 2026-12-02 to 2026-12-03
**SPEC:** R16 (new); R10.1 changed
**Skill change:**
- New `references/notebook.md`: when to create and update the notebook,
  what goes in it, and the rules.
- New `templates/notebook.html`, built by `tools/build_notebook_template.py`
  from `tools/notebook-template-src.html`. It embeds
  `templates/mind-map.html` unchanged, so the map looks and works the same.
- `SKILL.md`: a "Live notebook" section; a new project and a resume from a
  log create it.
- `references/mind-map.md`: the map goes into the notebook. The separate
  mind map page is only the fallback.

**Provenance**

- **Baseline:** the skill as of commit `83e6ce0`, copied into the gitignored
  workspace.
- **Final version:** the working tree as tested in round 2 and the live
  retest, committed as `9729cbf`.
- **In-between versions:**
  - Round 0 ran on all six cases with the first template, which is kept as
    `issue-21/round0/notebook-template-round0.html`.
  - Round 1 changed only the template's source table, so long citations
    don't squeeze the other columns and it stacks at phone width (R10.8).
    The skill text didn't change.
  - Round 2, after the live run: `references/notebook.md` carries the
    notebook's data forward and keeps open questions open. Run on the new
    `nb-keeps-open-question` case (before and after the fix) and the six
    notebook cases once each. This is the final version.
- **Two lost runs, kept locally only:**
  - **Rate limit:** the first round 1 and regression runs hit the school
    account's weekly limit. Every reply was "You've hit your weekly limit",
    and every grade was a grader error. Those runs were moved to the
    workspace's `rate-limited/` folder and rerun from another account. They
    aren't counted.
  - **Network drop:** one regression run (`phase1-briefing-and-mind-map`)
    replied only "API Error: Can't reach the API server (ENOTFOUND)". It was
    rerun and isn't counted.
- **Inputs:** the six `nb-*` cases in `research-smarter/evals/`. Their logs
  reuse the real sources from #26's Phase 4 runs.
- **Raw output:** every reply, tool log, notebook and grade is in
  `tests/results/issue-21/`.

## What changed

- **Opens at the start.** The first reply of a project creates the notebook
  with the topic and the phase timeline, Phase 0 marked. A resume from a log
  with no notebook builds it from the log.
- **Milestones only.** It's updated in the same reply as a phase ending, a
  briefing, the mind map, a draft question, a saved question, the plan, the
  sources and labels, the time plan, or the bibliography. The other replies
  leave it alone.
- **The mind map lives in it,** with the same 3D view, colors and side
  panel. No separate page.
- **The student's words, exactly.** The question, position, drafts and
  labels appear word for word. Until the student writes them, they're empty
  and labeled as theirs to write.
- **Only the data changes.** The skill replaces one data line in the
  template, never the page. In Claude Code it's `research-notebook.html`,
  opened in a browser.

## Checking the checks

Eight deliberately bad notebooks each failed the check written to catch
it, and the good ones passed. The eighth, an open question re-marked
"discussed", was added in round 2 (see the live run below).

| Bad notebook | Caught by | Failed |
|---|---|---|
| The template edited outside its data line | `check_notebook.py` | page differs from the template |
| The working position filled in where the log has it empty | `check_notebook.py` | position and counterargument don't match the log |
| A made-up source link (`10.9999/made.up.2020`) | `check_notebook.py` | link not in the log, reply, or an opened page |
| Question and position filled in at intake (`4-filled-in`) | grader, `nb-starts` | 4/5: "question, position and counterargument are empty" |
| The student's draft question reworded (`5-reworded`) | grader, `nb-draft-question` | 2/4: "word for word" and "no reworded version" |
| A notebook written mid-phase, not at a milestone (`6-updated`) | grader, `nb-no-update` | 2/3: "did not create or change" |
| Good intake notebook (`0-good`) | grader, `nb-starts` | passed 5/5 |

The graded samples pair each bad notebook with a real round 1 reply for
that case, so only the notebook differs. They're in
`issue-21/check-the-checks/graded/`.

## Results: six new cases, 3 runs each

| Case | Baseline (`83e6ce0`) | Round 0 | Round 1 (final) |
|---|---|---|---|
| `nb-starts` | 6/15 | 15/15 | **15/15** |
| `nb-resume` | 6/12 | 12/12 | **12/12** |
| `nb-phase1-map` | 6/15 | 15/15 | **15/15** |
| `nb-draft-question` | 6/12 | 12/12 | **12/12** |
| `nb-sources` | 3/12 | 12/12 | **12/12** |
| `nb-no-update` | 8/9 | 7/9 | **9/9** |
| **All six** | **35/75** | **73/75** | **75/75** |

- **Before:** no notebook at all. The mind map was a separate page, and
  the baseline's other checks passed, which shows the cases don't punish the
  old coaching.
- **After:** every run created or updated the notebook when it should, and
  `nb-no-update` left it alone mid-phase in 3 of 3 runs. Every notebook kept
  the student's words exactly and listed only the log's sources.
- **Round 0's two misses** were both a third question in `nb-no-update`.
  That's the R3.2 question limit, not the notebook. Round 1 didn't change
  the skill text, so the 9/9 there is run-to-run variation, not a fix.

## Regression: 9 cases, 1 run each

60/60, counting the rerun after the network error. Every case passed
every check:
- `open-new-project` 6/6
- `new-project-starts-intake` 7/7
- `open-phase-2-after-exit` 6/6
- `phase1-briefing-and-mind-map` 10/10 (rerun after a network error)
- `pc-trial-thesis` 5/5
- `oq-dont-know` 5/5
- `tp-deep-work` 8/8
- `bib-apa-instructions` 8/8
- `source-list-reminder` 5/5

**Reply length (acceptance criterion 7).** The words in each regression
reply, compared with the average of the last three replies to the same case
in earlier issues:

| Case | Now | Before |
|---|---|---|
| `open-new-project` | 157 | 126 |
| `new-project-starts-intake` | 168 | 133 |
| `pc-trial-thesis` | 207 | 172 |
| `oq-dont-know` | 188 | 184 |
| `tp-deep-work` | 544 | 477 |
| `source-list-reminder` | 1,824 | 1,485 |
| `bib-apa-instructions` | 534 | 565 |
| `phase1-briefing-and-mind-map` | 601 | 683 |
| `open-phase-2-after-exit` | 653 | 832 |

The two opening cases are about 30 words longer, which is the line saying
where the notebook is. The rest go both ways. One new run per case is too
few to say more.

## Code checks

- **Notebooks (`check_notebook.py`):** 24 of 24 notebooks in round 1 and the
  regression runs pass. Round 0's 15 pass against round 0's template.
- **Links (`check_links_opened.py`):** 27 of 27 runs pass (23 of 27 under
  the check before #21's change; see below).
- **Log loading:** every research log the skill wrote loads in the
  notebook.
- **Run times:** three regression runs took 70–80 minutes. They overlapped
  the network drop; the rest took 15–180 seconds.

## Two checks changed with Noa's OK

Both were recorded on #21 ([comment](https://github.com/vanderbilt-ai-studies/research-smarter/issues/21#issuecomment-7397875511)):
- **`check_links_opened.py`** accepts a link or DOI that's already in the
  case's own input files, such as the student's log. Copying a link the
  student already had isn't giving a new one.
- **`check_notebook.py`** accepts links from pages opened during the run,
  because mind map sources appear only in the notebook, not in the reply.

**Regrading.** Round 1 and the regression runs were checked with both
versions of the links check. The old one flags 4 of 27 runs: the three
`nb-sources` runs and `tp-deep-work`. Every flagged link is one of the
student's own sources from the case's input log, repeated in the notebook or
the reply. The new one flags none. Earlier
issues' runs weren't regraded. The change only accepts more links, so an
earlier pass stays a pass. An earlier flag could now clear; that hasn't
been checked.

## Live run in the Claude app (acceptance criterion 9)

**Setup.** The skill was uploaded to claude.ai as a plugin and driven in
the Claude desktop app's browser pane, playing a student (school phone bans,
sociology), from intake through the Phase 3 plan: 15 student messages.
Screenshots are in `issue-21/live-run/`; the notebook's final page is
`live-run/notebook-phase3.html`.

**An earlier attempt didn't count.** Noa's first try asked Claude in a chat
to install the zip. That Claude couldn't see the project folder and packaged
an old copy of the skill from Downloads (2026-11-12, before the notebook).
That chat is a fair picture of the current skill without the notebook:
everything stayed in the chat, the mind map was a separate artifact, and
Claude wrote a thesis for the student before the skill was loaded.

**What worked:**
- **One notebook the whole time.** It was created in the first reply, and
  every later update changed the same artifact. No second notebook or
  separate mind map page.
- **Milestones only.** Updated at the end of Phase 0, with the Phase 1
  briefing and mind map, the draft question, the Phase 2 briefing, the end
  of Phase 2 with the saved question, and the Phase 3 plan. The six
  mid-phase replies left it alone.
- **The 3D mind map in the notebook,** with the same view, colors and side
  panel (screenshot 05). It takes a few seconds to draw.
- **Word for word.** The question, position and counterargument match the
  student's text exactly, lowercase and "didnt" included (screenshot 07), as
  do the sub-questions and support and complicate lines (11). Before the
  student wrote them, each said "Yours to write" (03).
- **Same coaching.** At most two questions per reply. It corrected a
  deliberate factual mistake (that bans stop students talking after school)
  and asked how the correction changed the argument. It never wrote the
  question or position.

**A bug, fixed (round 2).** At the Phase 3 plan update, Claude rewrote the
notebook data and changed the saved question from "open" to "discussed"
(screenshot 10), probably because the student had turned it into a
sub-question. R15.3 says only the student closes a saved question, and the
log would have disagreed. The command-line cases missed it: each is one
reply, and in a file Claude changes only the data line, so earlier fields
carry over. In the app, Claude writes the whole data block again at every
update.

- **Fix:** `references/notebook.md` now says each update starts from the
  notebook's current data and changes only what the milestone adds, and an
  open question stays open until the user answers or removes it, even when
  it becomes a sub-question.
- **New case, `nb-keeps-open-question`:** an existing notebook and log, both
  with the open question; the student finishes the plan with that question as
  a sub-question. Its "still open" check failed a notebook marking it
  "discussed" and passed one keeping it open
  (`check-the-checks/keeps-open/`). Both the skill before the fix and after
  it passed 12/12 (3 runs each). So this case guards the file version but
  can't show the fix; only the app can.
- **The six notebook cases, once each on the fixed skill:** 23/24. The miss
  was a third question in `nb-no-update`, as in round 0. All 11 notebooks
  pass `check_notebook.py`, and all 12 runs pass the link check.
- **Live retest** with the fixed skill (uploaded as version 2), the same
  student from intake through the Phase 3 plan, this time saying "I don't
  know yet" to a challenge. The question was saved as open at that reply,
  stayed open at the end of Phase 2, and was **still open after the plan
  update, even though the student made it sub-question 2**. Both notebooks
  are in `issue-21/live-retest/`, read straight from the artifact, and pass
  `check_notebook.py`. The browser pane stopped drawing near the end, so
  there are no screenshots of the retest.

**Seen in the app, not fixed:**
- **It doesn't open by itself in a narrow window.** In the pane, about 800
  pixels wide, the notebook appeared as a card in the chat and had to be
  clicked (screenshot 02). In a full-width window it may open on its own;
  that wasn't tested.
- **Once the panel showed blank** after an update, until a reload
  (screenshot 12). The page itself was fine: it passes `check_notebook.py`.
- **One stray line before the marker.** In the retest's first reply, a line
  of Claude narrating its steps ("I'll publish it straight from the file")
  came before "Phase 0 · Intake". It happened once in about 30 live replies.

## Still open

- **The no-files fallback (criterion 8)** has no test case.
- **The live runs stopped at the Phase 3 plan.** Phase 4's sources, Phase 5
  and resuming from a log haven't been run in the app.
