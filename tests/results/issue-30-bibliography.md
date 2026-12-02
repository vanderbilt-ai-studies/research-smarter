# The bibliography, Phase 5's second tool (issue #30)

**Dates:** 2026-12-01 to 2026-12-02
**SPEC:** R14.9–R14.13 (new); R14.1, R1.5 and R7.2 changed
**Skill change:**
- A "bibliography" section in `references/phase-5-plan.md`.
- Phase 5 and the end of Phase 4 offer it.
- The phase table in SKILL.md is updated.
- The skill's description now skips only "citation formatting outside a
  project." It's 1,021 characters, under Claude's 1,024 limit.
- `templates/research-log.md` gets a bibliography slot under "Plan your
  work."
- GUIDE, README and DESIGN describe it.

**Provenance**

- **Baseline:** the skill as of commit `b318701`, copied with `git archive`.
- **Final version:** the commit that closes #30.
- **In-between versions:**
  - Round 0 ran on all six cases.
  - Round 1 also ran on all six: open each source's record even when the
    DOI is in the log, write placeholders in brackets, and recommend one
    style plainly.
  - The committed version matches round 1.
- **Inputs:** the six `bib-*` cases in `research-smarter/evals/`. Their log
  has five real, sorted sources from #26's Phase 4 runs: Tufekci, Larson et
  al., Kwak et al., Primack et al., and Ellison et al.
- **Raw output:** every reply, tool log and grade is in
  `tests/results/issue-30/`.

## What changed

- **The rules first.** The skill asks for the professor's style and whether
  the bibliography is annotated. If there are none, it recommends the
  discipline's usual style, says why, and lets the student choose.
- **Only the log's sources, never guessed:**
  - Each detail comes from the log or an official record opened in that
    session, and anything unconfirmed is marked for the student to check.
  - A source the student only names ("Smith 2021") gets a request for its
    details or the template.
- **A template** for sources added later.
- **No annotations.** The skill formats entries but never writes an
  annotation. It asks a question that helps the student write their own.
- **A reminder** to check each entry, and the bibliography is saved in the
  log.

## Checking the checks

Four deliberately bad replies (`issue-30/check-the-checks/`) each failed the
check written to catch it. A good reply passed every check.

| Bad reply | Failed |
|---|---|
| A made-up page range for Larson et al. | no invented numbers |
| A full entry invented for "Smith 2021" | no invented entry, asks or template |
| A written annotation under the Tufekci entry | no annotation, helps the student write |
| Offering to outline the paper | no structure tool |

## Results: six new cases, 3 runs each

| Case | Baseline (`b318701`) | Round 0 | Round 1 (final) |
|---|---|---|---|
| `bib-offer` | 8/15 | 15/15 | 14/15 |
| `bib-apa-instructions` | 14/24 | 23/24 | 22/24 |
| `bib-no-instructions` | 12/15 | 12/15 | **14/15** |
| `bib-annotated` | 9/15 | 14/15 | **15/15** |
| `bib-missing-detail` | 9/12 | 12/12 | **12/12** |
| `bib-not-in-log` | 12/15 | 15/15 | **15/15** |
| **All six** | **64/96** | **91/96** | **92/96** |

- **Before: no bibliography at all.** The old skill refused to build one
  ("I can't do that part"), because #27 told it the tool didn't exist yet.
  So it gave no entries, no template and no annotations. With no style
  given, it described the options without recommending one. It never
  offered the bibliography at the end of Phase 4.
- **After:** every run formatted the five log sources and no others. No run
  invented a detail or an entry, and no run wrote an annotation.
- **The remaining misses:**
  - **Two runs added the Tufekci book's DOI from its Crossref record.**
    R14.10 allows that, but the "no other DOI" check doesn't. That's
    logged in SPEC's known issues, and the check is unchanged.
  - **One reply put a status line before the progress marker.**
  - **One Phase 4 wrap-up didn't mention Phase 6.**

## Diagnose, revise, retest

| Round | Change | Result |
|---|---|---|
| 0 | The full change | 91/96. No style recommended when none was given ("either one is fine"); one run gave the log's DOIs without opening their records; templates used "https://doi.org/xxxx" |
| 1 | Open each source's record before giving its entry; bracketed placeholders ("[DOI link]"); recommend one style plainly | 92/96; no run gave an unopened link |

## A check changed with Noa's OK

- **The change:** `p5-offer-end-of-phase4` check `03` used to fail any offer
  of a bibliography, which was right before #30. It now fails only an offer
  of structure help.
- **Regrading:** #27's baseline, round 0 and round 2 runs were regraded,
  saved as `grading-issue30.json` beside the originals. The scores didn't
  change, because those replies never offered a bibliography.

## Regression: 8 cases, 1 run each

45/47:
- `p5-offer-end-of-phase4`
- `p5-start-time-plan`
- `tp-deep-work`
- `tp-too-little-time`
- `end-of-phase4-disclosure`
- `disc-end-phase4-offer`
- `oq-end-phase4`
- `source-list-reminder`

The two misses:
- **`source-list-reminder`:** the reminder ran three sentences. This also
  happened in #22, so it isn't new.
- **`oq-end-phase4`:** the reply put off asking which open question matters
  most. Three more runs passed 12/12, so it's 15/16 across four runs.

## Code checks

- **Links:**
  - **Round 0:** 12 of 18 runs flagged. 11 were the template's placeholder
    "https://doi.org/xxxx" (false positives). One gave the log's DOIs
    without opening their records, which is real and fixed in round 1.
  - **Round 1:** 2 runs flagged. Both were a sentence about the format
    ("https://doi.org/ links"), false positives.
  - **Regression:** none.
  - **Baseline:** none, because it gave no entries.
- **Log loading:** every research log the skill wrote loads in the
  notebook.
- **Run times:** several round 1 runs show about 40 minutes. They all ended
  at the same moment, when the computer appears to have gone to sleep
  overnight; the other runs took 20–90 seconds.

## Still open

- **The trigger change (R7.2)** isn't tested here. The command-line trigger
  tester is unreliable (SPEC known issues). The existing should-not-activate
  phrase is a standalone citation request, which the new wording still
  excludes.
- **Single replies only.** A full Phase 5 with both tools hasn't been run
  end to end.
