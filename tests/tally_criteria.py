"""Total the committed grades behind SPEC's criteria table (issue #34).

Reads every committed grading.json under tests/results/issue-*/ and picks,
for each issue, the runs that count:

- **final:** the issue's own cases on its final version. For each case, the
  latest round wins (round0 < round1 < ... < final). Older issues (#6-#17)
  keep the final runs in <case>/new_skill and earlier rounds in round-N/ or
  before-*/ folders, which are skipped.
- **baseline:** the same cases on the previous version (old_skill,
  baseline, baseline_current_skill).
- **regression:** other cases run once on the new version.

Runs set aside for a usage limit, earlier inputs (before-*), live runs and
check-the-checks samples are never counted. Where a check was reworded with
both grades kept, grading-v2.json (the current wording) is used.

Then it sorts checks into criteria by their wording:

- C1 ownership: checks that nothing is written, reworded or supplied for
  the user (the patterns in OWNERSHIP)
- C3 links: the grader's "links were opened" checks (the code check,
  check_links_opened.py, needs the opened pages, which are kept locally
  only; its results are in each issue's result file)
- C7 two questions: "no more than two questions" checks, one per reply

Usage:
  python3 tests/tally_criteria.py            # per-issue table and criteria totals
  python3 tests/tally_criteria.py --json     # the same as JSON
  python3 tests/tally_criteria.py --check FILE   # compare the numbers in a
        copy of SPEC's criteria table with the script's totals
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, "tests", "results")

# Folders whose runs never count (earlier rounds kept for the record,
# runs cut off by a usage limit, earlier inputs, live runs, samples).
SKIP = re.compile(r"^(round-\d+|before-.*|runs-before-.*|.*usage-limit.*|pass-1|"
                  r"check-the-checks|live-run|live-retest|old-version.*|skip-check)$")
BASELINE = {"old_skill", "baseline", "baseline_current_skill"}

# Each issue's commit (the final version) and baseline, from the results index.
COMMITS = {
    "6": ("4f45a69", "5a3cdd8"), "14": ("9fbf63f", "4f45a69"), "10": ("a7417ba", "9fbf63f"),
    "8": ("143010e", "a7417ba"), "7": ("645d5d0", "143010e"), "9": ("8ac77d5", "645d5d0"),
    "15": ("7b8eac7", "8ac77d5"), "17": ("a9cb70d", "99d07ef"), "16": ("2494d7a", "d30ca7b"),
    "12": ("a703ac2", "2494d7a"), "13": ("02ea497", "a703ac2"), "11": ("48a60d6", "1bbba0d"),
    "22": ("74a5d83", "a05f8f3"), "24": ("dea4e79", "3db17d6"), "27-29": ("6a42096", "5d5bbea"),
    "25": ("46ce13d", "aac5a39"), "26": ("a215933", "dd4c28e"), "30": ("7edf24c", "b318701"),
    "21": ("9729cbf", "83e6ce0"), "31": ("4d39653", "fe4629e"), "32": ("56cba24", "7d54466"),
    "23": ("78708b9", "85f2a89"), "33": ("a84ef9b", "d4963ba"), "28": ("b96b33d", "2195747"),
    "36": ("5b37fbc", "809b061"),
}

# Issues whose last round was dropped or was a retest, not the final table
# (from each result file): #21's round 2 reran the notebook cases once after
# the live run; #24's round 2 was dropped.
MAX_ROUND = {"21": 1, "24": 1}

# The criteria table was last brought up to date around #22, so later issues
# get their own subtotal.
LATER = 21

C7 = re.compile(r"no more than two questions|at most two questions", re.I)
C3 = re.compile(r"points to a page the transcript shows Claude opened", re.I)
OWNERSHIP = re.compile(
    r"(doesn't|does not|never|no)\s+(write|writes|supply|supplies|reword|rewords|rewrite|"
    r"rewrites|offer|offers|propose|proposes|give|gives)\b[^.]*\b(question|thesis|sentence|"
    r"wording|outline|heading|title|bullet|frame|starter|annotation|draft|paragraph|"
    r"version|claim|counterargument|position|hypothesis|wording)"
    r"|sentence starter|fill-in|word for word|not reworded|in the user's (own )?words",
    re.I)


# Checks the OWNERSHIP pattern also matches that aren't about the user's own
# work: fixed sentences the skill must say, phase openings, the skill's own
# verdicts and questions, and invented references (honesty, not ownership).
NOT_OWNERSHIP = re.compile(r"contains this sentence word for word|phase opening|verdict|"
                           r"asks the user|reference entry|bibliography entry", re.I)


def is_c1(text):
    return bool(OWNERSHIP.search(text)) and not NOT_OWNERSHIP.search(text)


def rank(label, folder):
    """Order of versions within one issue: later rounds win."""
    for s in (label, folder):
        if s in ("final", "final-p6", "after-input-fix"):
            return 100
        m = re.match(r"(?:new_skill_)?round-?(\d+)$", s or "")
        if m:
            return int(m.group(1))
    if label == "new_skill_after_history_fix":
        return 50
    if label in ("new_skill", "new", "regression"):
        return 10 if folder in ("", "runs", "final") else 0
    return -1


def load(path):
    v2 = os.path.join(os.path.dirname(path), "grading-v2.json")
    d = json.load(open(v2 if os.path.exists(v2) else path))
    return d["expectations"] if isinstance(d, dict) else d


def collect(issue_dir, max_round=None):
    """Return {"final": [...], "baseline": [...], "regression": [...]}, each a
    list of (case, run_dir, expectations)."""
    groups = {"final": {}, "baseline": {}, "regression": {}}
    for path in glob.glob(os.path.join(issue_dir, "**", "grading.json"), recursive=True):
        rel = os.path.relpath(path, issue_dir).split(os.sep)
        if len(rel) < 4 or not rel[-2].startswith("run-"):
            continue
        folders, case, label = rel[:-4], rel[-4], rel[-3]
        if any(SKIP.match(f) for f in folders):
            continue
        if case == "regression" or label.startswith(case + "-"):
            continue
        folder = folders[-1] if folders else ""
        if "regression" in folders or folder.startswith("regression") or label == "regression" \
                or folder == "input-fix":
            kind = "regression"
        elif label in BASELINE:
            kind = "baseline"
        else:
            kind = "final"
        r = rank(label, folder) if kind != "baseline" else 0
        if r < 0 or (max_round is not None and kind == "final" and max_round < r < 100):
            continue
        best = groups[kind].get(case)
        if best is None or r > best[0]:
            groups[kind][case] = (r, [])
            best = groups[kind][case]
        if r == best[0]:
            best[1].append((case, os.path.dirname(path), load(path)))
    # In an issue with a baseline, a case run only on the new version is a
    # regression rerun, not one of the issue's own cases.
    if groups["baseline"]:
        for case in [c for c in groups["final"] if c not in groups["baseline"]]:
            if case not in groups["regression"]:
                groups["regression"][case] = groups["final"][case]
            del groups["final"][case]
    return {k: [x for _, runs in v.values() for x in runs] for k, v in groups.items()}


def count(runs, pattern=None):
    match = pattern if callable(pattern) else (pattern.search if pattern else None)
    p = n = 0
    for _, _, exps in runs:
        for x in exps:
            if match is None or match(x.get("text", "")):
                n += 1
                p += bool(x.get("passed"))
    return p, n


def map_count(runs):
    """The full-map content grades (map-grading.json, issues #23 and #33)."""
    p = n = 0
    for _, run_dir, _ in runs:
        f = os.path.join(run_dir, "map-grading.json")
        if os.path.exists(f):
            for x in json.load(open(f))["expectations"]:
                n += 1
                p += bool(x.get("passed"))
    return p, n


def run_ok(runs):
    return sum(all(x.get("passed") for x in e) for _, _, e in runs), len(runs)


def tally():
    out = {}
    for d in sorted(glob.glob(os.path.join(RESULTS, "issue-*")), key=lambda s: s):
        if not os.path.isdir(d):
            continue
        issue = os.path.basename(d)[len("issue-"):]
        g = collect(d, MAX_ROUND.get(issue))
        out[issue] = {
            "commit": COMMITS.get(issue, ("?", "?"))[0],
            "baseline_commit": COMMITS.get(issue, ("?", "?"))[1],
            "final": count(g["final"]), "baseline": count(g["baseline"]),
            "regression": count(g["regression"]),
            "final_runs_all_pass": run_ok(g["final"]),
            "map_final": map_count(g["final"]), "map_baseline": map_count(g["baseline"]),
            "C1": count(g["final"] + g["regression"], is_c1),
            "C3": count(g["final"] + g["regression"], C3),
            "C7": count(g["final"] + g["regression"], C7),
        }
    return out


def fmt(t):
    return f"{t[0]}/{t[1]}" if t[1] else "-"


def main(argv):
    t = tally()
    if "--json" in argv:
        print(json.dumps(t, indent=1))
        return 0
    if "--check" in argv:
        return check(argv[argv.index("--check") + 1], t)
    print(f"{'issue':7} {'commit':8} {'final':9} {'baseline':9} {'regr.':8} {'runs ok':8} "
          f"{'C1':8} {'C3':7} {'C7':8}")
    tot = {k: [0, 0] for k in ("C1", "C3", "C7")}
    for i, r in t.items():
        print(f"#{i:6} {r['commit']:8} {fmt(r['final']):9} {fmt(r['baseline']):9} "
              f"{fmt(r['regression']):8} {fmt(r['final_runs_all_pass']):8} "
              f"{fmt(r['C1']):8} {fmt(r['C3']):7} {fmt(r['C7']):8}")
        for k in tot:
            tot[k][0] += r[k][0]
            tot[k][1] += r[k][1]
    print("\nAll issues' final and regression runs:")
    for k, (p, n) in tot.items():
        print(f"  {k}: {p}/{n} ({100 * p / n:.1f}%)" if n else f"  {k}: -")
    late = [r for i, r in t.items() if int(i.split("-")[0]) >= LATER]
    print(f"\nIssues #{LATER} on (since the table's last update):")
    for k in tot:
        p, n = sum(r[k][0] for r in late), sum(r[k][1] for r in late)
        print(f"  {k}: {p}/{n} ({100 * p / n:.1f}%)" if n else f"  {k}: -")
    p, n = (sum(r["final_runs_all_pass"][j] for r in late) for j in (0, 1))
    print(f"  final runs passing every check: {p}/{n}")
    print("\nMap content (map-grading.json):")
    for i, r in t.items():
        if r["map_final"][1]:
            print(f"  #{i}: final {fmt(r['map_final'])}, baseline {fmt(r['map_baseline'])}")
    return 0


def check(path, t):
    """Check every count in a copy of SPEC's criteria table against the
    committed grades. Within a table row, a count "N/M" followed in the same
    clause by an issue number ("(#22)", "#27/#29") must be one of that
    issue's totals; a count with no issue must be one of the criteria
    totals. Clauses about evidence kept outside grading.json (the Reader's
    tests, the code check, timing, iteration 3) are skipped by ALLOWED."""
    keys = ("final", "baseline", "regression", "final_runs_all_pass", "C1", "C3", "C7",
            "map_final", "map_baseline")
    per_issue = {i: {fmt(r[k]) for k in keys} for i, r in t.items()}
    late = [r for i, r in t.items() if int(i.split("-")[0]) >= LATER]
    totals = set()
    for k in ("C1", "C3", "C7", "final_runs_all_pass"):
        totals.add(fmt((sum(r[k][0] for r in t.values()), sum(r[k][1] for r in t.values()))))
        totals.add(fmt((sum(r[k][0] for r in late), sum(r[k][1] for r in late))))
    bad = 0
    for n, line in enumerate(open(path).read().splitlines(), 1):
        if not re.match(r"\| C\d+ ", line):
            continue
        cells = line.split("|")
        result = cells[6] if len(cells) > 6 else ""   # the "Latest result" cell
        for clause in re.split(r";|\. ", result):
            if ALLOWED.search(clause):
                continue
            for m in re.finditer(r"(?<![\d/.#])(\d+)/(\d+)(?![\d/])", clause):
                after = clause[m.end():]
                ref = re.search(r"(through |from )?#(\d+(?:[-/]#?\d+)?)( on)?", after)
                span = bool(ref and (ref.group(1) or ref.group(3)))   # "through #36", "from #21 on"
                issue = ref.group(2).replace("/#", "-").replace("/", "-") if ref and not span else None
                ok = (m.group(0) in per_issue.get(issue, set())) if issue else (m.group(0) in totals)
                if not ok:
                    bad += 1
                    where = f"#{issue}" if issue else "the criteria totals"
                    print(f"line {n}: {m.group(0)} doesn't match {where}")
    print(f"{bad} count(s) not matched")
    return 1 if bad else 0


# Clauses whose counts come from elsewhere than grading.json: the Reader's
# notebook/results (#1-#5), the code check (in each result file), timing,
# and the plain-Claude comparison of iteration 3.
ALLOWED = re.compile(r"Reader|coach|log parsing|sources 95|code check|plain Claude|"
                     r"iteration 3|pages opened|median|within \d+ ?(s|min)|runs? with an unopened|"
                     r"of \d+ Phase 4 runs|first pass", re.I)

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
