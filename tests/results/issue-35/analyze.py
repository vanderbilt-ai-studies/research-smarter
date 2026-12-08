"""Summarize issue #35's consistency run: cases passing 3 of 3, every failing
check with its evidence, totals by feature area, and what wasn't run."""
import collections
import glob
import json
import os
import sys

W = os.path.dirname(os.path.abspath(__file__))  # issue-35 folder (workspace or tests/results)
R = W
while not os.path.isdir(os.path.join(R, "research-smarter", "evals")):
    R = os.path.dirname(R)  # the repo root, from the workspace or tests/results
EVALS = os.path.join(R, "research-smarter", "evals")
RUNS = 3

# Feature area by case-name prefix (the prefixes the issues used).
AREAS = [
    ("bib-", "Phase 5 bibliography (#30)"), ("st-", "Phase 5 structure (#28)"),
    ("p5-", "Phase 5 planning (#27/#29)"), ("plan-", "Phase 5 planning (#27/#29)"),
    ("tp-", "Phase 5 planning (#27/#29)"), ("p6-", "Phase 6 stress testing (#27/#29)"), ("disc-", "AI-use disclosure (#11)"),
    ("ct-", "Critical thinking (#13)"), ("pol-", "Political topics (#12)"),
    ("rub-", "Credibility rubric (#15)"), ("src-", "Source bar (#9)"),
    ("q-", "Research questions (#8)"), ("fw-", "Question frameworks (#7)"),
    ("open-", "Phase openings (#22)"), ("oq-", "Questions to keep in mind (#26)"),
    ("pc-", "Premise conflicts (#25)"), ("prem-", "Premise conflicts (#25)"),
    ("p1-", "Phase 1 by asking (#24)"), ("nb-", "Live notebook (#21, #31, #32)"),
    ("mm-", "Mind map (#23, #33)"), ("rn-", "Notebook pointers (#36)"),
    ("deep-", "Phase 4 deep dive (#16)"),
]


def area(case):
    for p, a in AREAS:
        if case.startswith(p):
            return a
    return "Core coaching (#6, #10, #14 and earlier)"


def main():
    cases = sorted(c for c in os.listdir(EVALS) if os.path.isdir(os.path.join(EVALS, c, "graders")))
    full, partial, unrun, fails = [], [], [], []
    by_area = collections.defaultdict(lambda: [0, 0, 0, 0, 0])  # cases, 3of3, checks passed, checks, runs
    checks = [0, 0]
    for c in cases:
        runs = []
        for r in range(1, RUNS + 1):
            g = os.path.join(W, "runs", c, "consistency", f"run-{r}", "grading.json")
            if os.path.exists(g):
                runs.append((r, json.load(open(g))["expectations"]))
        a = by_area[area(c)]
        a[0] += 1
        if len(runs) < RUNS:
            unrun.append((c, RUNS - len(runs)))
        ok = [all(x["passed"] for x in ex) for _, ex in runs]
        if len(runs) == RUNS and all(ok):
            full.append(c)
            a[1] += 1
        elif runs:
            partial.append((c, sum(ok), len(runs)))
        for r, ex in runs:
            a[4] += 1
            for x in ex:
                a[3] += 1
                checks[1] += 1
                if x["passed"]:
                    a[2] += 1
                    checks[0] += 1
                else:
                    fails.append((c, r, x["text"], x.get("evidence", "")))
    out = {"cases": len(cases), "pass_3_of_3": len(full), "partial": partial, "unrun": unrun,
           "checks": checks, "by_area": dict(by_area), "fails": fails}
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1))
        return
    print(f"{len(full)}/{len(cases)} cases pass every check in 3 of 3 runs; "
          f"checks {checks[0]}/{checks[1]}; unrun: {unrun or 'none'}")
    print("\nBy area (cases 3/3, checks):")
    for k, (n, f, p, t, nr) in sorted(by_area.items()):
        print(f"  {k}: {f}/{n} cases, {p}/{t} checks, {nr} runs")
    print("\nCases not passing 3 of 3:")
    for c, k, n in partial:
        print(f"  {c}: {k}/{n} runs pass every check")
    print("\nFailing checks:")
    for c, r, t, ev in fails:
        print(f"- {c} run {r}: {t[:110]}\n    {str(ev)[:300]}")


if __name__ == "__main__":
    main()
