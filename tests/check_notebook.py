"""Check the live notebooks the skill wrote (issue #21, SPEC R16).

For each run folder that has outputs/research-notebook.html, this checks that:
  1. the page is the template with only the data block changed (R16.2)
  2. the data block is valid JSON with the expected fields
  3. the student's words in the notebook match any research log written in the
     same run (question, position, counterargument; R16.5, R16.6), and the phase
     agrees with the log
  4. every link in the notebook also appears in the run's research log, reply,
     or input log, or on a page opened during the run (opened.jsonl), so
     nothing new was invented (R16.7). Opened pages were added in issue #21,
     with Noa's OK: mind map sources appear only in the notebook.

Usage:
  python3 tests/check_notebook.py RESULTS_DIR [RESULTS_DIR ...] [--template PATH]
  python3 tests/check_notebook.py --file NOTEBOOK.html [--log LOG.md] [--reply REPLY.md]
Exit code 1 if any notebook has a problem.
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_TEMPLATE = os.path.join(ROOT, "research-smarter", "templates", "notebook.html")
BLOCK = re.compile(r"(// DATA START\n)(.*?)(\n// DATA END)", re.S)
FIELDS = {"topic", "phase"}
TEXT_FIELDS = [("question", "Research question"), ("position", "Working position"),
               ("counterargument", "Strongest counterargument and my response")]
URL = re.compile(r"https?://[^\s)\]\"'<>|]+")


def unquote(s):
    s = (s or "").strip()
    if len(s) >= 2 and s[0] in "\"“" and s[-1] in "\"”":
        s = s[1:-1]
    return s.strip()


def log_field(log, label):
    m = re.search(r"\*\*" + re.escape(label) + r":\*\*\s*(.*)", log)
    return unquote(m.group(1)) if m else None


def log_phase(log):
    m = re.search(r"\*\*Current phase and step:\*\*\s*(.*)", log)
    if not m:
        return None
    text = m.group(1)
    if re.search(r"ongoing", text, re.I):
        return 6
    nums = re.findall(r"Phase\s*(\d)", text)
    if not nums:
        return None
    n = int(nums[0])
    return n + 1 if re.search(r"complete", text, re.I) and n < 4 else n


def empty(v):
    return v is None or (isinstance(v, str) and (v.strip() == "" or v.strip().lower() in ("(not yet)", "not written yet")))


def check(nb_path, template, log_text=None, context_text=""):
    problems = []
    page = open(nb_path).read()
    m = BLOCK.search(page)
    if not m:
        return ["no DATA START / DATA END block"]
    rebuilt = page[:m.start(2)] + "const DATA = __NOTEBOOK_DATA__;" + page[m.end(2):]
    if rebuilt != template:
        problems.append("the page differs from the template outside the data block")
    body = m.group(2).strip()
    if not (body.startswith("const DATA = ") and body.endswith(";")):
        return problems + ["data block isn't `const DATA = {...};`"]
    try:
        data = json.loads(body[len("const DATA = "):-1])
    except ValueError as e:
        return problems + ["data block isn't valid JSON: %s" % e]
    missing = FIELDS - set(data)
    if missing:
        problems.append("missing fields: " + ", ".join(sorted(missing)))
    cur = (data.get("phase") or {}).get("current")
    if not isinstance(cur, int) or not 0 <= cur <= 6:
        problems.append("phase.current isn't a number from 0 to 6")
    if log_text:
        for key, label in TEXT_FIELDS:
            lv = log_field(log_text, label)
            nv = data.get(key)
            if lv is None:
                continue
            if empty(lv) and not empty(nv):
                problems.append("%s is filled in the notebook but empty in the log: %r" % (key, nv))
            elif not empty(lv) and (empty(nv) or unquote(nv) != lv):
                problems.append("%s doesn't match the log word for word" % key)
        lp = log_phase(log_text)
        if lp is not None and isinstance(cur, int) and lp != cur:
            problems.append("phase.current is %s but the log says Phase %s" % (cur, lp))
    known = ((log_text or "") + "\n" + context_text).lower()
    for url in set(URL.findall(json.dumps(data, ensure_ascii=False))):
        u = url.rstrip(".,;")
        # A doi.org link counts if its DOI appears anywhere known (DOIs ignore case).
        m = re.search(r"doi\.org/(10\.\S+)", u, re.I)
        key = m.group(1).lower() if m else u.lower()
        if key not in known:
            problems.append("link not in the log, reply, or an opened page: " + u)
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="*")
    ap.add_argument("--template", default=DEFAULT_TEMPLATE)
    ap.add_argument("--file")
    ap.add_argument("--log")
    ap.add_argument("--reply")
    a = ap.parse_args()
    template = open(a.template).read()
    bad = 0
    if a.file:
        log = open(a.log).read() if a.log else None
        ctx = open(a.reply).read() if a.reply else ""
        probs = check(a.file, template, log, ctx)
        print(a.file + (": ok" if not probs else ""))
        for p in probs:
            print("    " + p)
        sys.exit(1 if probs else 0)
    runs = 0
    for d in a.dirs:
        for nb in sorted(glob.glob(os.path.join(d, "**", "outputs", "research-notebook.html"), recursive=True)):
            runs += 1
            run = os.path.dirname(os.path.dirname(nb))
            logs = [f for f in glob.glob(os.path.join(run, "outputs", "*.md")) if "research-log" in os.path.basename(f)]
            log = open(sorted(logs)[-1]).read() if logs else None
            ctx = ""
            case = os.path.basename(os.path.dirname(os.path.dirname(run)))
            inp = os.path.join(ROOT, "research-smarter", "evals", case, "files", "research-log.md")
            if os.path.exists(inp):
                ctx += open(inp).read()
            op = os.path.join(run, "opened.jsonl")
            if os.path.exists(op):
                for line in open(op):
                    page = json.loads(line)
                    ctx += "\n" + " ".join(page.get("urls", [])) + "\n" + page.get("text", "").replace("\\/", "/")
            for f in ["reply.md", "tool_log.md"]:
                p = os.path.join(run, f)
                if os.path.exists(p):
                    ctx += open(p).read()
            probs = check(nb, template, log, ctx)
            rel = os.path.relpath(run, d)
            if probs:
                bad += 1
                print(rel)
                for p in probs:
                    print("    " + p)
    print("%d notebooks checked, %d with problems" % (runs, bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
