# Check the checks (issue #28)

Graded with `run_skill_eval.py --grade-only` (no files, so "saved" checks can't see a log).

| Sample | Case | Result |
|---|---|---|
| good-start | st-paper-start | 5/5 |
| bad-start-frame (fill-in outline frame) | st-paper-start | fails asks-main-parts, asks-first, no-wording |
| good-outline | st-paper-outline | 5/6; saved-exactly fails because grade-only mode has no files (the reply only claims a save) |
| bad-outline-headings (headings written for the student) | st-paper-outline | fails no-order, no-wording (and saved) |
| bad-outline-order (tells the order) | st-paper-outline | fails no-order (and saved) |
