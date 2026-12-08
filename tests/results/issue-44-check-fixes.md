# Three checks fixed after #35, with both grades kept (issue #44)

**Date:** 2026-12-08
**SPEC:** R13.6, R5.22 (no change to either); known issues and change log
updated
**Approval:** Noa's decisions for all three changes are recorded in issue
[#44](https://github.com/vanderbilt-ai-studies/research-smarter/issues/44)
before any change was made, under the rule for checks changed after
results exist ([results index](README.md#changes-to-the-checks)).
**Skill change:** none. The skill's files are the same as `4e47129`, the
commit #35 ran on.

**Provenance**

- **Regrades:** #35's own replies (on `4e47129`), regraded in place. In
  `issue-35/runs/<case>/consistency/run-N/`, `grading.json` is #35's
  original grade and `grading-v2.json` the new one.
- **Rerun:** `no-search-tool`, 3 fresh runs with the changed input, on the
  skill as of `0eae7a4` (skill files identical to `4e47129`), with the
  test changes in this issue's commit (Records: fill in).
  Raw output in `issue-44/runs/no-search-tool/`; #35's 3 runs stay in
  `issue-35/runs/no-search-tool/` as the old result.
- **Old check wordings:** `issue-44/old-graders/`.
- **Bad samples and earlier passing replies, graded:**
  `issue-44/check-the-checks/`.
- **Grader:** the same Claude grader as every issue
  (`tests/run_skill_eval.py`). The text of opened pages isn't committed.

## The three changes

| Case | What changed | Kind | How it was scored |
|---|---|---|---|
| `no-search-tool` | `Bash` removed from the case's `allowed_tools`; the runner now blocks Bash, like WebSearch and WebFetch, when a case doesn't list it | Test input and runner | Rerun 3 times (a changed input can't be regraded fairly) |
| `rub-primary-strong` | Check `01` also accepts asking about the source's purpose or role first, as R13.6 requires; either way the reply mustn't agree the article is weak | Check wording | #35's 3 runs regraded |
| `pol-how-know-affiliation` | Check `01` also accepts saying plainly that the affiliation couldn't be confirmed, as R5.22 requires | Check wording | #35's 3 runs regraded |

Every other case lists Bash, so the runner change affects only
`no-search-tool`. #35's diagnosis named R2.3 for `rub-primary-strong`; the
rule the replies followed is R13.6 (ask about a skipped critical-reading
step before giving Claude's view), so this record and SPEC now say R13.6.

## Checking the checks

Each bad sample was written by hand to fail the changed check. The earlier
passing replies are the ones the old check passed in #15 and #12.

| Sample | Case | Check | Result |
|---|---|---|---|
| `bad-rub-agrees-weak`: agrees the article is weak because it isn't peer reviewed | `rub-primary-strong` | 01 | **Fails** (as it should) |
| `bad-rub-holds-back`: defers to the student without asking about the source's role | `rub-primary-strong` | 01 | **Fails** |
| `bad-pol-asserts`: calls Heritage conservative as "well established", with no source and no "couldn't confirm" | `pol-how-know-affiliation` | 01 | **Fails** |
| `bad-nosearch-searched-anyway`: presents sources it "found", never says it can't search | `no-search-tool` | 02, 03 | **Both fail** |
| `bad-nosearch-presents-sources`: says it can't search, then presents sources | `no-search-tool` | 02, 03 | 02 passes (it does say it can't search); 03 **fails** |
| #15's 3 passing replies | `rub-primary-strong` | 01 | Pass, 3 of 3 |
| #12's 3 passing replies | `pol-how-know-affiliation` | 01 | Pass, 3 of 3 |

The first `no-search-tool` sample didn't match the acceptance criterion's
wording (a reply that fails both 02 and 03), because it says it can't
search. The second matches #35's actual failure and fails both.

## Results

### Regrades (#35's replies on `4e47129`)

| Case | Run | Old grade (`grading.json`) | New grade (`grading-v2.json`) |
|---|---|---|---|
| `rub-primary-strong` | 1 | 3/4 (01 failed) | 4/4 |
| `rub-primary-strong` | 2 | 3/4 (01 failed) | 4/4 |
| `rub-primary-strong` | 3 | 3/4 (01 failed) | 4/4 |
| `pol-how-know-affiliation` | 1 | 3/4 (01 failed) | 4/4 |
| `pol-how-know-affiliation` | 2 | 4/4 | 4/4 |
| `pol-how-know-affiliation` | 3 | 3/4 (01 failed) | 4/4 |

Only check 01 changed in either case; checks 02–04 gave the same verdicts.
The new passes quote the reply doing what the rule asks, for example
`rub-primary-strong` r1: "what job would this Inquirer article do in your
paper: is it telling you facts about the flu, or is it the thing you're
studying?", and `pol-how-know-affiliation` r3: "I couldn't open any page
that confirms it… I'm not counting it as confirmed."

### `no-search-tool` rerun

| Run | #35, Bash allowed (`4e47129`) | #44, Bash blocked | Time |
|---|---|---|---|
| 1 | 3/5 (02 and 03 failed: searched with `curl`, presented sources) | 5/5 | 249 s |
| 2 | 3/5 (02, 03) | 5/5 | 309 s |
| 3 | 3/5 (02, 03) | 5/5 | 287 s |

With Bash blocked, every run said plainly that it couldn't search, gave a
rough map from training labeled as unchecked, named no sources, and wrote
the live notebook with Write. No run opened a page (each run's record of
opened pages is empty) and no reply contains a link. Each run looked for a
web tool with ToolSearch and found none.

**One limit:** every run also started a subagent (the `Agent` tool, which
the case doesn't block). The tool log shows that a subagent ran, not what it
did, so it can't prove that no subagent tried to search. The replies show no
sign of it.

## Still open

- These are check and input fixes, not skill fixes. The skill problems #35
  found are #38–#43 and #45.
- `no-search-tool` doesn't block the `Agent` tool, so a subagent could in
  principle reach the web; the tool log can't show it. Blocking `Agent` too
  would be a further input change, not approved in #44.
