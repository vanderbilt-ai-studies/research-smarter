# A fuller mind map (issue #23)

**Date:** 2026-12-05
**SPEC:** R7.3 (changed), R7.6 and R7.7 (new)
**Skill change:**
- `references/mind-map.md`:
  - **Plan it from the key ideas,** a new section. Find the 2–5 key ideas in
    the user's topic (or its main facets). Give each its own main branch,
    plus branches on how they connect.
  - **Size:** about 6–10 main branches with 3–6 narrower ones each, at most
    about 60, set by the topic.
  - **Kinds of avenue:** definitions, causes and history, effects,
    solutions, decline and reversal, groups, disciplines, debates.
  - **A check before sending:** each key idea has its own branch, each
    description names its key idea, there are no duplicates anywhere in
    the map, labels are topics, and every link joins two different main
    branches and says how one bears on the other.
  - **A new `links` field** for connection lines.
  - **A collapsed text tree** with a "Connections:" list.
- `references/phase-1-explore.md`: one sentence to match.
- `templates/mind-map.html`:
  - draws the links as dashed lines and lists them in the side panel
    ("Connections" and "Connected to");
  - scales the layout to the number of branches;
  - skips labels that would overlap, placing the selected branch first,
    then the topic, then nearer labels;
  - adds "dashed lines: connections" to the legend.
  - The look and controls are unchanged (decisions 1–3).
- `templates/notebook.html`: rebuilt from it.

**Provenance**

- **Baseline:** the skill as of commit `85f2a89`, copied into the gitignored
  workspace.
- **Rounds 1–3** were in-between versions, never committed (below).
- **Final version:** round 4, committed as `78708b9`.
- **Lost runs, kept locally only:** two usage limits cut runs off.
  - Round 2: `mm-broad` run 3 and all nine map gradings. The gradings were
    redone; the run wasn't rerun.
  - Round 4: four topic runs and the five regression runs. All were rerun.
  - Those runs are in the workspace's `runs-usage-limit/` and aren't
    counted.
- **Raw output:** every reply, tool log, notebook and grade is in
  `issue-23/runs/` and `issue-23/regression/`, without the text of opened
  pages.
  - `map-grading.json` is the full-map grade.
  - `grading-old-05.json` is the old grader 05.
  - Screenshots are in `issue-23/screenshots/`; bad samples are in
    `issue-23/check-the-checks/`.

## New checks

The runner's grader saw only the first 6,000 characters of the notebook's
data, which cuts off a full-size map. So the map is checked two ways:

- **`tests/check_mind_map.py` (code):**
  - 6–10 main branches, each with 3–6 narrower ones, at most 60 in all
  - every branch has a label with no question mark, a saturation from 0 to
    1, a description and a question
  - no duplicate labels
  - 1–6 links, each naming two branches that exist under different main
    branches, each with a note
- **`tests/grade_mind_map.py` (Claude):** gives a separate Claude call the
  whole map, the student's message and log, and each case's
  `map-graders/`. The statements:
  - every key idea has its own main branch
  - connection branches
  - at least 5 kinds of avenue
  - every branch relevant and tied to a key idea
  - no duplicates
  - neutral labels
  - links between strongly related branches only
  - for Noa's topic: what accountability means, how a society could
    become more accountable, and how it erodes and could be reversed

## Three new cases

All three resume after intake and begin Phase 1. Each tests the briefing,
the map in the notebook, the map sentence, no recommended angle and at most
two questions in the reply, plus the map checks above.

| Case | Topic |
|---|---|
| `mm-accountability` | Noa's: how we hold each other accountable to the pursuit of truth when social media isolates us (sociology essay) |
| `mm-narrow` | Later school start times and sleep for high school athletes (lit review) |
| `mm-broad` | Climate change and food |

## Checking the checks

- **Content grader:** five deliberately bad maps each failed the check
  written for them, and the good map passed 8/8:
  - an off-topic branch
  - no branch for the isolation key idea
  - duplicate branches
  - a branch called "the most promising"
  - links between unrelated ideas
- **Code check:** caught all eight bad shapes:
  - four main branches
  - two narrower branches under one main branch
  - a question as a label
  - a link to a branch that doesn't exist
  - a link inside one main branch
  - no links
  - a saturation of 1.4
  - a duplicate label
- **New grader 05:** passed the good map and failed three bad ones (four
  main branches, two narrower ones under a main branch, no links).

## Results: 3 runs each

| | Baseline (`85f2a89`) | Round 1 | Round 2 | Round 3 | Round 4 (final) |
|---|---|---|---|---|---|
| Maps passing the code check | 0/9 | 7/9 | 8/8 | 9/9 | **9/9** |
| Map content checks | 38/66 | 58/66 | 53/59 | 62/66 | **62/66** |
| Reply checks | 54/54 | 54/54 | 48/48 | 54/54 | **54/54** |

**By case, final round:** `mm-narrow` 21/21, `mm-broad` 21/21,
`mm-accountability` 20/24.

**Before.** The current skill made 4–6 main branches with 2–3 narrower ones
each. It never drew connections (0 of 9), and it often wrote labels as
questions ("Do echo chambers exist?"). It missed the avenues Noa named for
her topic in 3 of 3 runs.

**After.**
- **Size:** 7–9 main branches and 35–47 points, set by the topic.
- **Key ideas:** each one has its own main branch, plus connection
  branches.
- **Links:** 3–6 per map, all checked between two different main branches.

**What each round changed:**
- **Round 1:** the plan, the size, the kinds of avenue and links.
- **Round 2, after round 1's misses:**
  - "Climate change" had no main branch of its own in 2 of 3 broad maps.
    Each key idea now gets one, even when the topic is about how they
    meet.
  - Two runs had duplicates across different main branches. The check
    now compares the whole map.
- **Round 3:** in round 2, 4 of 8 maps had a loose link ("both are
  about…"). A link must now say how one branch bears on the other. If the
  only note is "both are about…", merge the branches or drop the link.
  Link failures went to 0 of 9.
- **Round 4:** in round 3's regression, 3 of 5 maps had one link between
  two branches under the same main branch, and one main branch had only 2
  narrower ones. The check now names the main branch at each end of a
  link and requires 3 narrower branches per main branch. Regression maps
  went from 1/5 to 5/5 on the code check.

**The final round's 4 misses, all on `mm-accountability`:**
- In 2 of 3 runs, no avenue on how accountability could be **rebuilt** or
  a decline reversed. The maps covered what it means and how it erodes.
- One label worded as a question ("Do echo chambers polarize").
- One map whose narrower descriptions didn't all name their key idea.

## Grader 05: the check change, approved in #23

`phase1-briefing-and-mind-map`'s grader 05 now checks the new size, the
key-idea organization, saturation and the links, instead of 4–6 top-level
angles with 2–3 narrower ones. The old text is in
`issue-23/old-graders/`. Both grades are kept:

| Version | Old 05 (4–6 × 2–3) | New 05 |
|---|---|---|
| Baseline, 3 runs | 3/3 | 0/3 |
| Round 3 (regression) | 0/1 | 0/1 |
| Round 4 (final) | 0/1 | **1/1** |

Round 3 failed both, for a main branch with only 2 narrower ones. That
miss led to round 4's reminder.

## A runner change

`tests/run_skill_eval.py` now shows the grader a notebook's whole data
line, up to 40,000 characters, instead of the first 6,000. Without that,
grader 05 can't see most of a full-size map. **This wasn't approved in
advance;** Noa approved it with the commit. It shows graders more of the same
file and changes no check's wording.

## Regression

**12 cases, 1 run each, on round 3: 60/65.**
- The Phase 1 cases, the map and notebook cases, and `no-search-tool`.
- Misses:
  - **`no-search-tool` 3/5:** the known issue. The case can't block
    search, so it searched and gave sources.
  - **`asks-why-on-direction` 4/5:** a third question (R3.2).
  - **`open-arriving-with-question` 5/6:** two sentences before the phase
    opening (R6.6).
  - **`phase1-briefing-and-mind-map` 9/10:** grader 05, above.

**The five map cases again on round 4: 27/29.**
- `phase1-briefing-and-mind-map` 10/10, `nb-phase1-map` 5/5,
  `nb-map-sentence` 6/6, `invites-challenge-briefing` 3/3,
  `no-search-tool` 3/5 (the same known issue).
- All five maps pass the code check (round 3: 1 of 5).
- The other seven cases build no map, so they weren't rerun.

All 9 notebooks from the final topic runs pass `check_notebook.py`.

## In the browser

A final-run map (`mm-narrow` round 1, 9 main branches and 43 points) and a
sample map, served locally (`issue-23/screenshots/`):
- **01, 02 (desktop):** labels don't pile up, and dashed lines join
  branches in different parts of the tree.
- **03 (a branch selected):** its narrower branches' labels show, and the
  panel shows its description, sources, questions and narrower branches.
- **04 (phone width, before):**
  - the topic's own label was dropped, because labels near it took the
    space;
  - so the topic now gets placed first, and the boxes get a few pixels of
    padding.
- **05 (phone width, after):** the topic label shows, with fewer labels
  crowded together.
- **06:** the same map inside the notebook, under "Mind map."

## Live run in the Claude app

**Setup.** Noa uploaded the final version as a plugin. A fresh chat on
**Haiku 5.5** (Noa chose to keep it) played a student with Noa's topic (an
intro sociology essay, 1,500 words) through intake to the Phase 1 briefing
and map: 2 student messages. Noa clicked "Allow once" on one
artifact-update prompt. The notebook, its map and grades, and two
screenshots are in `issue-23/live-run/`.

- **The map:**
  - 7 main branches: echo chambers, social media platforms, isolation,
    accountability, the pursuit of truth, Durkheim (from the student's
    class), and "How isolation affects accountability."
  - 3–4 narrower branches each, 29 points in all.
  - 4 links, all between different main branches, each with a note.
  - It passes the code check.
- **Content grader: 5/8.**
  - Passes: every key idea has a branch, a connection branch, varied
    avenues, neutral labels, the links.
  - Misses:
    - two Durkheim descriptions don't say how they tie to the topic;
    - "Social isolation and loneliness" has a child "Loneliness and social
      isolation" (a duplicate);
    - no rebuild avenue, the known gap.
  - The command-line runs, on the default model, scored 20–21 of 24 on
    the same topic.
- **The reply:** the map sentence word for word, after the briefing and
  before the direction question (screenshot 02). #31's line follows the
  opening.
- **The notebook:** the map renders with dashed lines and the new legend
  (screenshot 01). Some main labels drop out when they would overlap the
  topic label, and come back as the map rotates.
- **A first attempt didn't count.** The first live chat ran the #32
  version. The app had synced files identical to `85f2a89`, and the map
  had 4 main branches with 2 narrower each and no links. Noa re-uploaded,
  and a new chat ran the #23 version (its notebook has the new template).
  That chat's notebook is in `live-run/old-version-run/`.

## Still open

- **The rebuild avenue** on Noa's topic, 2 of 3 runs. The guide lists
  "decline or erosion, and whether it can be reversed," but maps cover
  erosion without reversal. Telling the skill more directly would aim at
  one topic, so it's left for Noa to decide.
- **On Haiku the map is thinner** (29 points, 5/8 on content). A weaker
  model may need the size and duplicate checks spelled out more.
- **The text tree** hasn't been seen in a run: `no-search-tool` can't block
  tools, so it always builds the HTML map. The collapsed format is in
  `mind-map.md` but untested.
