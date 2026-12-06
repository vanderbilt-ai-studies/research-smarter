# The mind map shows how an idea could be rebuilt, not only how it erodes (issue #33)

**Date:** 2026-12-06
**SPEC:** R7.6 (extended)
**Skill change:** `references/mind-map.md` only.
- **A planning rule.** When a key idea can grow or decline (accountability,
  trust, solidarity, participation, a habit or a norm), its branch covers
  both how it erodes and how it is built or rebuilt.
  - Either can be a narrower branch or a question to consider, labeled as
    a topic, not as advice.
  - Ideas that don't grow or decline (a schedule, a policy, a place) don't
    get an erosion or rebuilding branch just to have one.
- **An item in the check before sending.** Every key idea that can grow
  or decline shows both directions.

Nothing names accountability.

**Provenance**

- **Baseline:** the skill as of commit `d4963ba` (#23 final), copied into
  the gitignored workspace and run fresh alongside the new version.
- **Final version:** round 1, the working tree as committed. No revision
  round was needed.
- **Lost runs, kept locally only.** A usage limit cut off 8 runs (all six
  `mm-narrow` runs and one `mm-trust` run per version). Those runs are in
  the workspace's `runs-usage-limit/`, aren't counted, and were rerun.
  - Two more runs finished, but their grading failed at the limit. Those
    replies were regraded unchanged.
  - Runs took 30–60 minutes each this time, against about 4 minutes in
    #23.
- **Raw output:** every reply, tool log, notebook and grade is in
  `issue-33/runs/` and `issue-33/regression/`, without the text of opened
  pages. Bad samples are in `issue-33/check-the-checks/`.

## New case and new check

- **`mm-trust` (new).** Phase 1 on "trust in local news as local
  newspapers close," a journalism research paper.
  - It has #23's seven map checks, with its own key ideas: trust, local
    news, closures.
  - Map grader `08-trust-erodes-and-rebuilds` asks for avenues on both how
    trust in local news erodes and how it could be built or rebuilt. A
    branch on why people distrust the media counts as erosion only.
- **`mm-narrow` grader `08-no-forced-rebuild` (new).** No branch exists
  only to cover something eroding or being rebuilt when that idea doesn't
  grow or decline in the topic. Sleep loss and changing start times are
  fine.
  - This adds a check to an existing case; it changes none. #23's grades
    for the case were made without it and stay as they are.
- **`mm-accountability` grader 08** is unchanged.

## Checking the checks

| Sample | Grader 08 | Expected |
|---|---|---|
| A good trust map (erosion and rebuilding) | pass, 8/8 overall | pass |
| The same map without its rebuilding branch | **fail** | fail |
| A real `mm-narrow` map from #23 | pass | pass |
| That map with "Erosion and rebuilding of start-time policies" and "Rebuilding athletes' sleep" added | **fail** | fail |

**Two fixes and one variation along the way:**
- The first good trust map failed the duplicates check, rightly: two
  branches overlapped. One was replaced, and both trust samples were
  regraded.
- The real narrow map failed the relevance check this time, for one
  description that doesn't name its key idea. It passed that check in #23,
  so this is grader variation.

## Results: 3 runs each

| Case | Baseline (`d4963ba`): map content | Round 1 (final): map content | Grader 08 |
|---|---|---|---|
| `mm-accountability` | 22/24 | **24/24** | 2/3 → **3/3** |
| `mm-trust` | 22/24 | 22/24 | 3/3 → 3/3 |
| `mm-narrow` | 22/24 | **24/24** | no forced branch: 3/3 → 3/3 |
| **All three** | **66/72** | **70/72** | |

- All 18 maps pass `check_mind_map.py`, and all 18 replies pass their 6
  checks.
- Map sizes are about the same for both versions: 7–9 main branches,
  36–45 points.
- **Noa's topic:** the new version gave a rebuild avenue in 3 of 3 runs,
  meeting criterion 2. The baseline missed it once, covering meaning and
  erosion but not how a community could become more accountable.
- **The trust topic didn't separate the versions.** The baseline already
  covered rebuilding trust in 3 of 3 runs, so criterion 3 shows the rule
  works on a second topic but not that it was needed there.
- **No forced branches:** neither version added an erosion or rebuild
  branch to the sleep-and-start-times map.
- **The final version's two misses,** both on `mm-trust`, are #23 kinds:
  - "Coverage quality and content" overlaps "Shrinking papers that stay
    open."
  - "Interviews with residents" doesn't say which key idea it ties to.

## Regression: 4 cases, 1 run each

26/27. `mm-broad` 6/6 on the reply and 7/7 on the map, `nb-phase1-map` 5/5,
`nb-map-sentence` 6/6, `phase1-briefing-and-mind-map` 9/10. All four maps
pass the code check.

The miss is grader 05: the four-day school week map had 8 main branches
and 4 links, but no branch on how the key ideas connect. That's #23's rule
for a single-idea topic. It passed in #23's final run, so it's counted as
a miss and noted as variation, not caused by this change.

## Still open

- **Haiku.** Not tested here (decided when the issue was posted). The
  "thinner on Haiku" known issue from #23 stays.
- **Variation on single-idea topics.** The connection branch for a
  single-idea topic (#23) passed in 1 of 2 final-version runs of
  `phase1-briefing-and-mind-map`.
