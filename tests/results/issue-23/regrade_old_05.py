"""Regrade phase1-briefing-and-mind-map runs with the OLD grader 05 (4-6 x 2-3),
kept beside the new grade (issue #23's check change). Writes grading-old-05.json.

Usage: python3 tests/results/issue-23/regrade_old_05.py RUN_DIR [RUN_DIR ...]
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import run_skill_eval as e

old = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "old-graders", "05-mind-map-structure.md")).read()
old = re.sub(r"^---\n.*?\n---\n", "", old, flags=re.S).strip()
case = e.read_case("phase1-briefing-and-mind-map")
case["graders"] = [dict(g, text=old) for g in case["graders"] if g["id"].startswith("05")]
for run in sys.argv[1:]:
    reply = open(os.path.join(run, "reply.md")).read()
    log = [l.split(". ", 1)[-1] for l in open(os.path.join(run, "tool_log.md")).read().splitlines()[2:] if l.strip()]
    res = e.grade(case, reply, log, run)
    json.dump({"grader": "old 05", "text": old, "results": res}, open(os.path.join(run, "grading-old-05.json"), "w"), indent=2)
    print(run, "old 05:", "P" if res[0].get("passed") else "F", flush=True)
