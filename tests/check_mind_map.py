"""Check the shape of a mind map the skill wrote (issue #23, SPEC R7.3 and R7.7).

Finds the map in a run's outputs: the live notebook's mind_map field
(research-notebook.html) or a separate mind-map.html. For each map it checks:
  1. 6 to 10 main branches, each with 3 to 6 narrower ones, at most 60 in all
  2. every branch has a label (a topic: no question mark), a saturation from 0
     to 1, a description, and at least one question to consider
  3. no two branches share a label
  4. 1 to 6 connection links, each naming two different branches that exist,
     in different main branches (not a branch and its own parent or sibling
     under the same main branch), each with a short note

Usage:
  python3 tests/check_mind_map.py RESULTS_DIR [RESULTS_DIR ...]
  python3 tests/check_mind_map.py --file NOTEBOOK_OR_MAP.html
Exit code 1 if any map has a problem.
"""
import argparse
import glob
import json
import os
import re
import sys

NB = re.compile(r"// DATA START\n(.*?)\n// DATA END", re.S)
MM = re.compile(r"const DATA = (\{.*?\});\n", re.S)


def load_map(path):
    text = open(path, errors="replace").read()
    m = NB.search(text)
    if m:
        data = json.loads(m.group(1).strip()[len("const DATA = "):].rstrip(";"))
        return data.get("mind_map")
    m = MM.search(text)
    return json.loads(m.group(1)) if m else None


def check(mm):
    problems = []
    if not mm or not isinstance(mm.get("branches"), list):
        return ["no mind map with branches"]
    mains = mm["branches"]
    if not 6 <= len(mains) <= 10:
        problems.append(f"{len(mains)} main branches (want 6-10)")
    owner, labels, total = {}, [], 0
    for b in mains:
        kids = b.get("children") or []
        if not 3 <= len(kids) <= 6:
            problems.append(f"'{b.get('label')}' has {len(kids)} narrower branches (want 3-6)")
        for nd in [b] + kids:
            total += 1
            lab = (nd.get("label") or "").strip()
            labels.append(lab.lower())
            owner[lab.lower()] = b.get("label", "").lower()
            if not lab:
                problems.append("a branch has no label")
            if "?" in lab:
                problems.append(f"label is a question: '{lab}'")
            s = nd.get("saturation")
            if not isinstance(s, (int, float)) or not 0 <= s <= 1:
                problems.append(f"'{lab}' saturation {s!r} not between 0 and 1")
            if not (nd.get("description") or "").strip():
                problems.append(f"'{lab}' has no description")
            if not nd.get("questions"):
                problems.append(f"'{lab}' has no questions to consider")
    if total > 60:
        problems.append(f"{total} branches in all (want at most about 60)")
    dups = sorted({l for l in labels if labels.count(l) > 1})
    if dups:
        problems.append("duplicate labels: " + ", ".join(dups))
    links = mm.get("links") or []
    if not 1 <= len(links) <= 6:
        problems.append(f"{len(links)} connection links (want 1-6)")
    for ln in links:
        a, b = (ln.get("from") or "").strip().lower(), (ln.get("to") or "").strip().lower()
        if a not in owner or b not in owner:
            problems.append(f"link names a branch that isn't in the map: {ln.get('from')!r} -> {ln.get('to')!r}")
        elif a == b or owner[a] == owner[b]:
            problems.append(f"link stays inside one main branch: {ln.get('from')!r} -> {ln.get('to')!r}")
        if not (ln.get("note") or "").strip():
            problems.append(f"link {ln.get('from')!r} -> {ln.get('to')!r} has no note")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="*")
    ap.add_argument("--file")
    a = ap.parse_args()
    files = [a.file] if a.file else []
    for d in a.dirs:
        files += sorted(glob.glob(os.path.join(d, "**", "outputs", "research-notebook.html"), recursive=True))
        files += sorted(glob.glob(os.path.join(d, "**", "outputs", "mind-map.html"), recursive=True))
    bad = 0
    for f in files:
        try:
            probs = check(load_map(f))
        except (ValueError, KeyError) as e:
            probs = [f"can't read the map: {e}"]
        print(f"{f}: {'ok' if not probs else 'PROBLEMS'}")
        for p in probs:
            print("    " + p)
        bad += bool(probs)
    if not files:
        print("no maps found")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
