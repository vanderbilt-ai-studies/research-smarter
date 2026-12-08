"""Issue #35: run every case 3 times on one pinned commit, surviving usage limits.

- skill: issue-35/skill (git archive of 4e47129, evals removed)
- results: issue-35/runs/<case>/consistency/run-N/
- a run cut off by a usage limit (reply says "hit your"/"usage limit", or no
  reply) is moved to issue-35/runs-usage-limit/ and run again
- a run whose reply is fine but whose grading failed (GRADER ERROR) is regraded
- before each batch, waits until `claude -p` answers
- stops at the deadline (Dec 9, 21:00 Central), leaving the rest unrun
"""
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time

R = "/Users/noaessner/Documents/Research Smarter"
W = os.path.join(R, "research-smarter-workspace", "issue-35")
sys.path.insert(0, os.path.join(R, "tests"))
import run_skill_eval as e  # noqa: E402

SKILL = os.path.join(W, "skill")
OUT = os.path.join(W, "runs")
LIMIT_DIR = os.path.join(W, "runs-usage-limit")
LABEL, RUNS, WORKERS, BATCH = "consistency", 3, 4, 12
DEADLINE = dt.datetime(2026, 12, 9, 21, 0)  # local time is Central
LIMIT_RE = re.compile(r"hit your|usage limit|rate limit", re.I)


def log(msg):
    line = f"{dt.datetime.now():%m-%d %H:%M} {msg}"
    print(line, flush=True)
    open(os.path.join(W, "consistency.log"), "a").write(line + "\n")


def run_dir(case, run):
    return os.path.join(OUT, case, LABEL, f"run-{run}")


def state(case, run):
    d = run_dir(case, run)
    g, rp = os.path.join(d, "grading.json"), os.path.join(d, "reply.md")
    if not os.path.exists(g):
        return "todo"
    reply = open(rp).read() if os.path.exists(rp) else ""
    if not reply.strip() or (LIMIT_RE.search(reply) and len(reply) < 400):
        return "limit"
    if any(x.get("evidence") == "GRADER ERROR" for x in json.load(open(g))["expectations"]):
        return "regrade"
    return "done"


def set_aside(case, run):
    d = run_dir(case, run)
    dest = os.path.join(LIMIT_DIR, case, f"run-{run}-{dt.datetime.now():%m%d-%H%M%S}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.move(d, dest)


def regrade(case, run):
    d = run_dir(case, run)
    c = e.read_case(case)
    reply = open(os.path.join(d, "reply.md")).read()
    tl = [re.sub(r"^\d+\. ", "", l) for l in open(os.path.join(d, "tool_log.md")).read().splitlines()[2:] if l.strip()]
    res = e.grade(c, reply, tl, d)
    g = json.load(open(os.path.join(d, "grading.json")))
    g["expectations"] = [{"text": x["text"], "passed": r.get("passed"), "evidence": r.get("evidence")}
                         for x, r in zip(c["graders"], res)]
    g["note"] = "regraded: the first grading failed at a usage limit (GRADER ERROR)"
    json.dump(g, open(os.path.join(d, "grading.json"), "w"), indent=2)


def available():
    r = subprocess.run([e.CLAUDE, "-p", "--no-session-persistence", "Reply with OK"],
                       capture_output=True, text=True, timeout=300)
    return r.stdout.strip().startswith("OK")


ATTEMPTS = {}
MAX_ATTEMPTS = 4  # a run that keeps failing for another reason is left unrun and reported


def do(item):
    case, run, kind = item
    ATTEMPTS[(case, run)] = ATTEMPTS.get((case, run), 0) + 1
    try:
        if kind == "regrade":
            regrade(case, run)
        else:
            c = e.read_case(case)
            os.makedirs(os.path.join(OUT, case), exist_ok=True)
            e.job(c, SKILL, LABEL, run, OUT)
    except Exception as ex:  # keep going; the run stays todo
        log(f"ERROR {case} run {run}: {ex!r}")


def main():
    cases = sorted(c for c in os.listdir(e.EVALS) if os.path.isdir(os.path.join(e.EVALS, c, "graders")))
    log(f"start: {len(cases)} cases x {RUNS} runs on {SKILL}")
    while True:
        pending = []
        for c in cases:
            for r in range(1, RUNS + 1):
                s = state(c, r)
                if s == "limit":
                    set_aside(c, r)
                    s = "todo"
                if s != "done" and ATTEMPTS.get((c, r), 0) < MAX_ATTEMPTS:
                    pending.append((c, r, s))
        done = len(cases) * RUNS - len(pending)
        if not pending:
            stuck = [k for k, v in ATTEMPTS.items() if v >= MAX_ATTEMPTS and state(*k) != "done"]
            log(f"finished: {done} runs done; gave up after {MAX_ATTEMPTS} tries on {stuck}")
            return
        if dt.datetime.now() >= DEADLINE:
            log(f"deadline reached: {done} done, {len(pending)} not run")
            return
        if not available():
            log(f"usage limit; {done} done, {len(pending)} pending; waiting")
            time.sleep(600)
            continue
        batch = pending[:BATCH]
        log(f"batch of {len(batch)} ({done} done, {len(pending)} pending): "
            + ", ".join(f"{c}#{r}{'(regrade)' if k == 'regrade' else ''}" for c, r, k in batch))
        with cf.ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(do, batch))


if __name__ == "__main__":
    main()
