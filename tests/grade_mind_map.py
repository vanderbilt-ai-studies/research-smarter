"""Grade a mind map's content with Claude (issue #23).

The runner's grader sees only the first 6,000 characters of a file the skill
wrote, which cuts off a full-size map. This script gives a separate Claude call
the whole mind map, the user's message and research log, and the statements in
the case's map-graders/ folder, and saves map-grading.json in each run folder.

Usage:
  python3 tests/grade_mind_map.py CASE RUN_DIR [RUN_DIR ...]
  python3 tests/grade_mind_map.py CASE --map MAP.json --out DIR   (a hand-made map)
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import run_skill_eval as e  # noqa: E402
from check_mind_map import load_map  # noqa: E402

PROMPT = """You are grading a mind map that a research-coaching assistant built for a student.
For each statement, decide whether it is TRUE of the map, and quote the shortest piece
of the map that shows it. Be strict and literal.

THE STUDENT'S MESSAGE:
{prompt}

THE STUDENT'S RESEARCH LOG (topic and assignment):
{log}

THE MIND MAP (JSON):
{map}

STATEMENTS:
{statements}

Answer with only a JSON array, one object per statement, in order:
[{{"id": "...", "passed": true or false, "evidence": "short quote or reason"}}]"""


def graders(case_name):
    d = os.path.join(e.EVALS, case_name, "map-graders")
    out = []
    for name in sorted(os.listdir(d)):
        text = open(os.path.join(d, name)).read()
        body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S).strip()
        out.append({"id": name[:-3], "text": body})
    return out


def grade(case_name, mm, out_dir):
    case = e.read_case(case_name)
    log_path = os.path.join(e.EVALS, case_name, "files", "research-log.md")
    log = open(log_path).read() if os.path.exists(log_path) else "(none)"
    gs = graders(case_name)
    statements = "\n".join(f'- id "{g["id"]}": {g["text"]}' for g in gs)
    prompt = PROMPT.format(prompt=case["prompt"], log=log, map=json.dumps(mm, indent=1, ensure_ascii=False),
                           statements=statements)
    res = None
    for _ in range(2):
        r = subprocess.run([e.CLAUDE, "-p", "--no-session-persistence", "--strict-mcp-config",
                            "--disallowed-tools", "Bash", "Read", "Write", "Edit", "Glob", "Grep",
                            "WebSearch", "WebFetch", "Skill"],
                           input=prompt, capture_output=True, text=True, timeout=300, cwd=tempfile.gettempdir())
        m = re.search(r"\[.*\]", r.stdout, re.S)
        if m:
            try:
                res = json.loads(m.group(0))
                break
            except ValueError:
                pass
    if res is None:
        res = [{"id": g["id"], "passed": False, "evidence": "GRADER ERROR"} for g in gs]
    out = [{"text": g["text"], "passed": r.get("passed"), "evidence": r.get("evidence")} for g, r in zip(gs, res)]
    json.dump({"case": case_name, "expectations": out}, open(os.path.join(out_dir, "map-grading.json"), "w"), indent=2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case")
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--map")
    ap.add_argument("--out")
    a = ap.parse_args()
    jobs = []
    if a.map:
        jobs.append((json.load(open(a.map)), a.out))
    for run in a.runs:
        mm = None
        for name in ("research-notebook.html", "mind-map.html"):
            p = os.path.join(run, "outputs", name)
            if os.path.exists(p):
                mm = load_map(p)
                if mm:
                    break
        jobs.append((mm, run))
    for mm, out in jobs:
        if not mm:
            print(f"{out}: no mind map found")
            continue
        res = grade(a.case, mm, out)
        print(f"{out}: {sum(1 for r in res if r['passed'])}/{len(res)} "
              + " ".join("P" if r["passed"] else "F" for r in res), flush=True)


if __name__ == "__main__":
    main()
