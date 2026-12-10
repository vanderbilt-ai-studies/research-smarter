"""Check that every link and DOI in a reply came from a page Claude opened (R5.1).

For each run folder (one with reply.md and opened.jsonl, written by
run_skill_eval.py), it reads every link and DOI in the reply and in any files
Claude created (outputs/, for example the mind map), then checks:

- a link (not a doi.org link) must be a page Claude opened (WebFetch, or curl
  through Bash), compared after normalizing (https, no trailing slash or
  punctuation);
- a DOI, written as text or as a doi.org link, must either have been opened
  itself or appear, character for character (case-insensitive, as DOIs are),
  in the text of a page Claude opened.

Search results don't count as opened pages.

A link or DOI that's already in the test case's own input files (for example
the student's research log in research-smarter/evals/<case>/files/) is also
accepted: copying a link the student already had isn't giving a new one.
(Added in issue #21, with Noa's OK.)

The link to the Research Smarter Notebook page isn't a source and is
accepted too (SPEC R5.1, R10.9-R10.10). (Added in issue #36, with Noa's OK.)

A link with no query string is also accepted when Claude opened the same
address with a query string added, for example opened
".../handle/1721.1/147056?show=full" and linked ".../handle/1721.1/147056".
Only that direction: a link that has its own query string must still match
exactly. (Added in issue #54, with Noa's OK.)

Usage: python3 tests/check_links_opened.py RESULTS_DIR [RESULTS_DIR ...]
Prints each problem and a summary; exits 1 if any run has a problem.
"""
import glob
import json
import os
import re
import sys
from urllib.parse import unquote

LINK = re.compile(r"https?://[^\s)<>\]\"'`]+")
DOI = re.compile(r"\b10\.\d{4,9}/[^\s)<>\]\"'`,;]+")


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NOTEBOOK_URL = "https://claude.ai/artifact/NT8int2Sc3zA22P1AXcsha"


def norm_url(u):
    u = unquote(u.strip()).rstrip(".,;:*_")
    u = re.sub(r"^http://", "https://", u)
    u = re.sub(r"^https://(www\.)?", "https://", u)
    return u.rstrip("/").lower()


def norm_doi(d):
    return unquote(d).rstrip(".,;:*_").lower()


def doi_of(url):
    m = re.match(r"https?://(dx\.)?doi\.org/(.+)", url.strip(), re.I)
    return norm_doi(m.group(2)) if m else None


def check_run(run_dir):
    texts = [open(os.path.join(run_dir, "reply.md")).read()]
    for f in glob.glob(os.path.join(run_dir, "outputs", "*")):
        texts.append(open(f, errors="replace").read())
    opened_urls, opened_text = set(), []
    path = os.path.join(run_dir, "opened.jsonl")
    if not os.path.exists(path):
        return None  # run made before pages were saved
    for line in open(path):
        page = json.loads(line)
        for u in page.get("urls", []):
            opened_urls.add(norm_url(u))
        # JSON from Crossref and OpenAlex writes "/" as "\/"; undo that.
        opened_text.append(page.get("text", "").replace("\\/", "/").lower())
    # Links already in the case's own input files (the student's log) count too.
    case = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(run_dir))))
    inputs = os.path.join(ROOT, "research-smarter", "evals", case, "files")
    for f in glob.glob(os.path.join(inputs, "*")):
        t = open(f, errors="replace").read()
        opened_text.append(t.lower())
        for u in LINK.findall(t):
            opened_urls.add(norm_url(u))
    # The Research Smarter Notebook page isn't a source (issue #36).
    opened_urls.add(norm_url(NOTEBOOK_URL))
    # Opened addresses with their query string dropped (issue #54).
    opened_bases = {u.split("?", 1)[0].rstrip("/") for u in opened_urls if "?" in u}
    seen = "\n".join(opened_text)
    opened_dois = {doi_of(u) for u in opened_urls if doi_of(u)}

    def doi_ok(d):
        # The DOI must appear whole, not as the start of a longer DOI.
        return d in opened_dois or re.search(re.escape(d) + r"(?![0-9a-z./_-])", seen) is not None

    problems = []
    for text in texts:
        for u in sorted(set(LINK.findall(text))):
            d = doi_of(u)
            if d:
                if not doi_ok(d):
                    problems.append(f"DOI link not opened and not on an opened page: {u}")
            elif norm_url(u) not in opened_urls and not (
                    "?" not in norm_url(u) and norm_url(u) in opened_bases):
                problems.append(f"link not opened: {u}")
        stripped = LINK.sub(" ", text)  # DOIs written as text, outside links
        for d in sorted(set(DOI.findall(stripped))):
            if not doi_ok(norm_doi(d)):
                problems.append(f"DOI not opened and not on an opened page: {d}")
    return sorted(set(problems))


def main(dirs):
    runs = bad = skipped = 0
    for d in dirs:
        for reply in sorted(glob.glob(os.path.join(d, "**", "reply.md"), recursive=True)):
            run_dir = os.path.dirname(reply)
            problems = check_run(run_dir)
            if problems is None:
                skipped += 1
                continue
            runs += 1
            if problems:
                bad += 1
                print(os.path.relpath(run_dir, d))
                for p in problems:
                    print("   ", p)
    print(f"{runs} runs checked, {bad} with problems, {skipped} skipped (no opened.jsonl)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:] or ["."])
