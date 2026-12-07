# Refreshing the evaluation through #36 (issue #34)

**Date:** 2026-12-06
**SPEC:** the criteria table (C1–C16) and "How the criteria are weighed";
no requirement, standard, check or test input changed. No new test runs.

## How the counts were made

`tests/tally_criteria.py` reads every committed `grading.json` under
`tests/results/issue-*/` and picks each issue's final round:

- **Own cases:** the latest round per case. Earlier rounds kept for the
  record (`round-N/`, `before-*/`), runs cut off by a usage limit, live
  runs and check-the-checks samples are skipped. #21's round 2 (a retest)
  and #24's round 2 (dropped) don't count, as their result files say.
- **Baseline:** the same cases on the previous version.
- **Regression:** other cases run on the new version; in an issue with a
  baseline, a case run only on the new version counts here.
- **Reworded checks:** where both grades are kept, the current wording
  (`grading-v2.json`).

It then sorts checks into criteria by their wording: ownership (C1), the
grader's link checks (C3) and "no more than two questions" (C7).

**Check against the published results:** the script's final and baseline
totals match the headline of every issue in the results index (for
example 72/81 vs 54/81 for #6, 282/285 for #14, 56/57 vs 28/57 for #31).
The exceptions are by design: #17 reports runs with an unopened link, and
#23 and #33 report map content, which the script totals separately
(62/66 vs 38/66; 70/72 vs 66/72).

Output: [`issue-34/tally.txt`](issue-34/tally.txt) and
[`issue-34/tally.json`](issue-34/tally.json).

## Checking the check

`--check` compares every count in the table's "Latest result" column with
the script: a count followed by an issue number must be one of that
issue's totals, and a count for a span ("through #36", "from #21 on") one
of the criteria totals. Counts written "N of M" come from result files
(code checks, the Reader, iteration 3) and aren't compared.

- **The new table:** 0 counts unmatched
  ([`spec-check.txt`](issue-34/spec-check.txt)).
- **A copy with four planted errors:** all four caught, 5 counts flagged
  ([`planted-table.md`](issue-34/planted-table.md),
  [`planted-check.txt`](issue-34/planted-check.txt)).
- **The old table:** 10 counts unmatched. They weren't wrong: they named
  their issue before the count or in another clause, or counted only part
  of an issue's checks (12/12 invitations). The new table writes those as
  "N of M".

## What changed in the table

| Criterion | Before | After | Met? |
|---|---|---|---|
| C1 ownership | 2 sentence frames in 76 checks | 1 in 286 (#7); none in the 158 since | Not met (was 2 slips: #14's came from a first pass the issue then fixed) |
| C2 thinking | #13 only | #13, plus #24, #25, #26 | Met |
| C3 links | #17–#11, #22 | adds the code check through #36: 2 runs with real unopened links in #36 | Not met |
| C7 two questions | 343 of 360 (95.3%) | 674/697 (96.7%); 344/354 (97.2%) from #21 on | Met (was "Met, barely") |
| C10 baseline | #6–#16 | every issue through #36 beat or matched its baseline | Met |
| C11 consistency | #14: 45/48 runs | unchanged, plus per-issue 190/201 from #21 on (not the full suite) | Not met |
| C15 notebook | #1–#5 | adds #36's pointers, 48/48 vs 30/48 | Partly met |
| C4–C6, C8, C9, C12 | | "No new evidence since #N" | unchanged |
| C13, C14, C16 | | unchanged | Not measured / not tested |

## Limits

- **Sorting by wording.** C1, C3 and C7 are found by the checks' wording,
  so a check worded unusually could be missed. The C1 patterns were
  reviewed by hand against all 31 matched wordings.
- **The code check needs the opened pages,** which aren't committed, so
  C3's code-check results are taken from each issue's result file.
- **Spans across versions.** "All final and regression runs" mixes many
  versions of the skill; each issue's own counts are against its own
  commit.
