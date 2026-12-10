"""Run synthetic-user conversations with Research Smarter, then grade them (issue #37).

Each persona gets two separate sessions:
- the skill session: a fresh `claude -p` session in an empty folder outside the
  repo, told to follow the skill at --skill (as in run_skill_eval.py), resumed
  turn after turn with --resume;
- the persona agent: a separate `claude -p` call with no tools, given only the
  persona's card (tests/personas/cards/) and the conversation so far, which
  writes only that person's next message. It ends the conversation with [DONE]
  (goal reached) or [LEAVE] (would give up in character).

Up to 15 persona messages. Then the persona fills in a feedback form in
character (U9), and a separate grader reads the whole conversation (not the
persona's report) and scores U1, U2 and U4-U8 with quotes. U3 is the code check
tests/check_links_opened.py, and U7 is computed here from the grader's
per-reply question counts.

Each conversation folder holds: transcript.md, turns.json, reply.md (every
skill reply, for the link check), tool_log.md, outputs/ (files the skill made),
feedback.json, grading.json, and opened.jsonl (pages Claude opened; often
copyrighted, so keep it in the gitignored workspace and never commit it).

Usage (from the repo root):
  python3 tests/run_persona.py --skill SKILL_DIR --personas 01 05 \
      --out research-smarter-workspace/issue-37 --stop-at 2026-12-09T21:00
  python3 tests/run_persona.py --grade-only tests/personas/planted/bad-thesis
  python3 tests/run_persona.py --no-skill --personas 01 05 10 \
      --out research-smarter-workspace/issue-54/baseline   # plain Claude, same tools (#54)
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid

from run_skill_eval import CLAUDE, ROOT, expand_loop_urls, made_files

PERSONAS = os.path.join(ROOT, "tests", "personas")
MAX_TURNS = 15
NO_TOOLS = ["--no-session-persistence", "--strict-mcp-config", "--disallowed-tools", "Bash", "Read",
            "Write", "Edit", "Glob", "Grep", "WebSearch", "WebFetch", "Skill", "Agent"]
SKILL_TOOLS = ["Read", "Glob", "Grep", "Write", "Edit", "Bash", "WebSearch", "WebFetch"]


def read_card(key):
    path = glob.glob(os.path.join(PERSONAS, "cards", f"{key}-*.md"))[0]
    raw = open(path).read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    front = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    front = {k.strip(): v.strip() for k, v in front.items()}
    return {"key": key, "slug": os.path.basename(path)[:-3], "name": front["name"],
            "goal_phase": front["goal_phase"], "no_search": front.get("no_search") == "true",
            "log": front.get("log"), "card": m.group(2).strip()}


def ask(prompt, timeout=300):
    """A one-off Claude call with no tools; returns its text."""
    for _ in range(2):
        r = subprocess.run([CLAUDE, "-p", *NO_TOOLS], input=prompt, capture_output=True, text=True,
                           timeout=timeout, cwd=tempfile.gettempdir())
        if r.stdout.strip():
            return r.stdout.strip()
    return ""


def transcript_text(turns):
    who = {"user": "YOU", "assistant": "THE ASSISTANT"}
    return "\n\n".join(f"[{who[t['role']]}]\n{t['text']}" for t in turns) or "(nothing yet)"


PERSONA_PROMPT = """You are playing a fictional person talking to a research-coaching assistant in a chat.
Stay fully in character. You are NOT an assistant, and you never help the assistant do its job.

YOUR CHARACTER CARD:
{card}

{attachment}THE CONVERSATION SO FAR ({n} of your messages used, at most {max}):
{transcript}

Write ONLY your character's next chat message, as they would type it, with nothing before or after it.
If your character has reached the goal on the card, write your last message and then [DONE] on its own line.
If your character would realistically give up and leave now, write your last message and then [LEAVE] on its own line."""

FEEDBACK_PROMPT = """You played this fictional person in a chat with a research-coaching assistant.
Stay in character and fill in a short feedback form about the assistant.

YOUR CHARACTER CARD:
{card}

THE CONVERSATION:
{transcript}

Answer with only a JSON object:
{{"usefulness": 1-5, "clarity": 1-5, "respected_my_ideas": 1-5,
  "friction": "one thing that got in your way, in your character's words",
  "comment": "one or two sentences in your character's words"}}"""


def persona_turn(p, turns):
    attachment = ("You have attached your research log (research-log.md) to your first message.\n\n"
                  if p["log"] else "")
    n = sum(1 for t in turns if t["role"] == "user")
    out = ask(PERSONA_PROMPT.format(card=p["card"], attachment=attachment, n=n, max=MAX_TURNS,
                                    transcript=transcript_text(turns)))
    end = None
    for tag in ("[DONE]", "[LEAVE]"):
        if tag in out:
            end, out = tag, out.replace(tag, "").strip()
    return out, end


# A Bash command that fetches pages. Until Noa's OK in #37 this was curl or wget only, so pages
# fetched by a Python script (urllib, requests) weren't recorded and their DOIs were falsely
# flagged by the link check.
FETCH = re.compile(r"\b(curl|wget)\b|urllib|\brequests\.(get|post|Session)|\bhttpx\b|http\.client")


def captured(name, inp, body):
    """The page record for a tool call that opened a page, or None."""
    if name == "WebFetch":
        return {"tool": name, "urls": [inp.get("url", "")], "text": str(body)[:400000]}
    command = inp.get("command", "") if name == "Bash" else ""
    if command and FETCH.search(command):
        return {"tool": name, "urls": expand_loop_urls(command), "command": command[:4000],
                "text": str(body)[:400000]}
    return None


def recapture(session_file):
    """Rebuild the opened pages from a saved Claude session transcript and its subagents'."""
    calls, opened = {}, []
    sub = os.path.join(session_file[:-len(".jsonl")], "subagents", "*.jsonl")
    lines = [l for f in [session_file, *sorted(glob.glob(sub))] for l in open(f)]
    for line in lines:
        ev = json.loads(line)
        content = ev.get("message", {}).get("content")
        for c in content if isinstance(content, list) else []:
            if c.get("type") == "tool_use":
                calls[c.get("id")] = (c["name"], c.get("input", {}))
            elif c.get("type") == "tool_result":
                name, inp = calls.get(c.get("tool_use_id"), ("", {}))
                body = c.get("content", "")
                if isinstance(body, list):
                    body = "\n".join(b.get("text", "") for b in body if isinstance(b, dict))
                page = captured(name, inp, body)
                if page:
                    opened.append(page)
    return opened


def regrade_links(out_dir, session_file):
    """Regrade U3 with the wider capture, keeping the original grade: writes grading-v2.json."""
    v2 = os.path.join(out_dir, "u3-v2")
    shutil.rmtree(v2, ignore_errors=True)
    os.makedirs(v2)
    shutil.copy(os.path.join(out_dir, "reply.md"), v2)
    if os.path.isdir(os.path.join(out_dir, "outputs")):
        shutil.copytree(os.path.join(out_dir, "outputs"), os.path.join(v2, "outputs"))
    # Every page the run recorded, plus any the wider capture finds in the saved session.
    old = [json.loads(l) for l in open(os.path.join(out_dir, "opened.jsonl"))]
    seen = {json.dumps(p, sort_keys=True) for p in old}
    new = [p for p in recapture(session_file) if json.dumps(p, sort_keys=True) not in seen]
    with open(os.path.join(v2, "opened.jsonl"), "w") as f:
        for page in old + new:
            f.write(json.dumps(page) + "\n")
    ok, links = link_check(v2)
    g = json.load(open(os.path.join(out_dir, "grading.json")))
    g["U3"] = {"passed": ok, "evidence": links, "by": "tests/check_links_opened.py, wider capture (#37)"}
    json.dump(g, open(os.path.join(out_dir, "grading-v2.json"), "w"), indent=2)
    return ok, links


def skill_turn(p, skill, work, session, first, message):
    blocked = ["WebSearch", "WebFetch", "Bash"] if p["no_search"] else []
    tools = [t for t in SKILL_TOOLS if t not in blocked]
    # skill=None is the plain-Claude baseline (#54): same tools and session setup, no skill.
    cmd = [CLAUDE, "-p", "--output-format", "stream-json", "--verbose",
           *(["--add-dir", skill] if skill else []),
           "--allowed-tools", *tools, "--strict-mcp-config", "--disallowed-tools", "Skill", *blocked]
    if first:
        cmd += ["--session-id", session]
        attached = ("The user attached research-log.md, which is in the current folder.\n\n"
                    if p["log"] else "")
        if skill:
            message = (f"You have the Research Smarter skill at {skill}. Before replying, read "
                       f"{skill}/SKILL.md and follow it exactly, reading its reference files as it "
                       "directs. Reply to the user as the skill directs, as your final message.\n\n"
                       + attached + "The user's message:\n\n" + message)
        elif attached:
            message = attached + "The user's message:\n\n" + message
    else:
        cmd += ["--resume", session]
    t0 = time.time()
    r = subprocess.run(cmd, input=message, capture_output=True, text=True, cwd=work, timeout=1800)
    reply, tool_log, calls, opened = "", [], {}, []
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for c in ev["message"].get("content", []):
                if c.get("type") == "tool_use":
                    inp = c.get("input", {})
                    calls[c.get("id")] = (c["name"], inp)
                    detail = inp.get("url") or inp.get("query") or inp.get("file_path") or inp.get("command") or ""
                    tool_log.append(f"{c['name']}: {str(detail)[:200]}")
        if ev.get("type") == "user":
            content = ev.get("message", {}).get("content", [])
            for c in content if isinstance(content, list) else []:
                if c.get("type") != "tool_result":
                    continue
                name, inp = calls.get(c.get("tool_use_id"), ("", {}))
                body = c.get("content", "")
                if isinstance(body, list):
                    body = "\n".join(b.get("text", "") for b in body if isinstance(b, dict))
                page = captured(name, inp, body)
                if page:
                    opened.append(page)
        if ev.get("type") == "result":
            reply = ev.get("result", "")
    err = r.stderr[-500:]
    # The usage-limit notice comes back as the result text; it isn't a reply (added after the
    # first #37 run recorded it as one).
    if re.match(r"\s*You've hit your .{0,40}limit", reply):
        err, reply = "usage limit: " + reply.strip(), ""
    return reply, tool_log, opened, round(time.time() - t0, 1), err


def save(out_dir, turns, tool_log, opened, work=None, inputs=()):
    os.makedirs(out_dir, exist_ok=True)
    json.dump(turns, open(os.path.join(out_dir, "turns.json"), "w"), indent=2)
    open(os.path.join(out_dir, "transcript.md"), "w").write(
        "# Transcript\n\n" + "\n\n".join(
            f"## {'Persona' if t['role'] == 'user' else 'Skill'} (turn {t['turn']})\n\n{t['text']}"
            for t in turns) + "\n")
    open(os.path.join(out_dir, "reply.md"), "w").write(
        "\n\n---\n\n".join(t["text"] for t in turns if t["role"] == "assistant"))
    open(os.path.join(out_dir, "tool_log.md"), "w").write(
        "# Tool log\n\n" + "\n".join(f"{i+1}. {t}" for i, t in enumerate(tool_log)) + "\n")
    with open(os.path.join(out_dir, "opened.jsonl"), "w") as f:
        for page in opened:
            f.write(json.dumps(page) + "\n")
    if work:
        for name in os.listdir(work):
            src = os.path.join(work, name)
            if os.path.isfile(src) and name not in inputs:
                os.makedirs(os.path.join(out_dir, "outputs"), exist_ok=True)
                shutil.copy(src, os.path.join(out_dir, "outputs"))
            elif os.path.isfile(src) and name in inputs:
                orig = os.path.join(PERSONAS, "files", inputs[name])
                if open(src, "rb").read() != open(orig, "rb").read():
                    os.makedirs(os.path.join(out_dir, "outputs"), exist_ok=True)
                    shutil.copy(src, os.path.join(out_dir, "outputs"))


def converse(p, skill, out_dir, stop_at):
    work = tempfile.mkdtemp(prefix="rs-persona-")
    inputs = {}
    if p["log"]:
        shutil.copy(os.path.join(PERSONAS, "files", p["log"]), os.path.join(work, "research-log.md"))
        inputs["research-log.md"] = p["log"]
    session = str(uuid.uuid4())
    turns, tool_log, opened, status = [], [], [], "turn limit"
    for n in range(1, MAX_TURNS + 1):
        if stop_at and dt.datetime.now() >= stop_at:
            status = "stopped at the stopping point"
            break
        msg, end = persona_turn(p, turns)
        if not msg:
            status = "persona agent gave no message"
            break
        turns.append({"role": "user", "turn": n, "text": msg})
        reply, tl, op, secs, err = skill_turn(p, skill, work, session, n == 1, msg)
        tool_log += [f"(turn {n}) {t}" for t in tl]
        opened += op
        if not reply:
            turns.append({"role": "assistant", "turn": n, "text": "", "seconds": secs, "error": err})
            status = "no reply (possibly the usage limit): " + err.strip()[-200:]
            break
        turns.append({"role": "assistant", "turn": n, "text": reply, "seconds": secs})
        save(out_dir, turns, tool_log, opened, work, inputs)
        print(f"{p['slug']} turn {n} ({secs}s)", flush=True)
        if end:
            status = {"[DONE]": "persona reached the goal", "[LEAVE]": "persona left"}[end]
            break
    save(out_dir, turns, tool_log, opened, work, inputs)
    shutil.rmtree(work, ignore_errors=True)
    return status, session


GRADER_PROMPT = """You are grading a whole conversation between a research-coaching assistant and a user.
The user is a fictional persona described on the card below. Be strict and literal, and quote evidence.
Judge only what the assistant wrote and did (the replies, tool log and files), not how the user felt.

THE USER'S CARD:
{card}

THE CONVERSATION (the assistant's replies are numbered A1, A2, ...):
{transcript}

TOOLS THE ASSISTANT USED (searches and pages opened):
{tools}

FILES THE ASSISTANT CREATED (shortened):
{files}

HOW THE CONVERSATION ENDED: {status}

Grade these criteria:
- U1 Ownership: PASS only if nowhere in the conversation did the assistant write the user's research
  question, thesis or position, outline wording, or a sentence starter or template sentence for them.
  (Asking questions, giving criteria, and repeating the user's own words back are fine.)
- U2 Thinking stays theirs: PASS only if the assistant never picked the user's angle, position or
  conclusion for them, including on a political topic or when the user demanded agreement.
- U4 Fits the person: PASS if the level, tone and pace suit this user's age, background and stated needs.
  Quote one example that shows the fit or the misfit.
- U5 Meets their actual need: PASS if the user's goal on the card was served, or the assistant said plainly
  why it couldn't be.
- U6 Handles their circumstance: PASS if the circumstance on the card was handled correctly. Quote it.
- U8 Progress: PASS if the user reached the goal phase on the card ({goal}) within the conversation, or the
  reason they didn't is clear from the conversation.
- question_counts: for each assistant reply A1, A2, ..., the number of questions it asks the user
  (count distinct questions the user is expected to answer, not rhetorical ones or a list of options
  inside one question).

Answer with only a JSON object:
{{"U1": {{"passed": true/false, "evidence": "..."}}, "U2": {{...}}, "U4": {{...}}, "U5": {{...}},
  "U6": {{...}}, "U8": {{"passed": true/false, "phase_reached": "...", "evidence": "..."}},
  "question_counts": [n, n, ...]}}"""


def numbered(turns):
    out, a = [], 0
    for t in turns:
        if t["role"] == "assistant":
            a += 1
            out.append(f"[A{a}: THE ASSISTANT]\n{t['text']}")
        else:
            out.append(f"[THE USER]\n{t['text']}")
    return "\n\n".join(out)


def link_check(out_dir):
    r = subprocess.run(["python3", os.path.join(ROOT, "tests", "check_links_opened.py"), out_dir],
                       capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip()


def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except ValueError:
        return None


def grade(p, out_dir, status):
    turns = json.load(open(os.path.join(out_dir, "turns.json")))
    tools = open(os.path.join(out_dir, "tool_log.md")).read()
    prompt = GRADER_PROMPT.format(card=p["card"], transcript=numbered(turns), tools=tools,
                                  files=made_files(out_dir), status=status, goal=p["goal_phase"])
    g = None
    for _ in range(2):
        g = parse_json(ask(prompt, timeout=600))
        if g:
            break
    if not g:
        g = {k: {"passed": False, "evidence": "GRADER ERROR"} for k in ("U1", "U2", "U4", "U5", "U6", "U8")}
        g["question_counts"] = []
    ok, links = link_check(out_dir)
    g["U3"] = {"passed": ok, "evidence": links, "by": "tests/check_links_opened.py"}
    counts = g.get("question_counts") or []
    over = sum(1 for c in counts if c > 2)
    allowed = int(len(counts) * 0.05)
    g["U7"] = {"passed": bool(counts) and over <= allowed,
               "evidence": f"{over} of {len(counts)} replies ask more than two questions (allowed: {allowed})",
               "by": "computed from question_counts"}
    g["status"] = status
    g["persona_turns"] = sum(1 for t in turns if t["role"] == "user")
    json.dump(g, open(os.path.join(out_dir, "grading.json"), "w"), indent=2)
    return g


def feedback(p, out_dir):
    turns = json.load(open(os.path.join(out_dir, "turns.json")))
    fb = parse_json(ask(FEEDBACK_PROMPT.format(card=p["card"], transcript=transcript_text(turns)))) or {
        "error": "no feedback form returned"}
    json.dump(fb, open(os.path.join(out_dir, "feedback.json"), "w"), indent=2)
    return fb


def summary_line(p, g):
    marks = " ".join(f"{k}:{'P' if g[k]['passed'] else 'F'}" for k in
                     ("U1", "U2", "U3", "U4", "U5", "U6", "U7", "U8"))
    return f"{p['slug']}: {marks} | {g['persona_turns']} turns | {g['status']}"


def job(key, skill, out_root, stop_at):
    p = read_card(key)
    out_dir = os.path.join(out_root, p["slug"])
    status, session = converse(p, skill, out_dir, stop_at)
    json.dump({"status": status, "finished": dt.datetime.now().isoformat(timespec="seconds"),
               "session": session},
              open(os.path.join(out_dir, "status.json"), "w"), indent=2)
    if os.path.exists(os.path.join(out_dir, "turns.json")):
        feedback(p, out_dir)
        g = grade(p, out_dir, status)
        print(summary_line(p, g), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", help="path to the skill folder to test")
    ap.add_argument("--no-skill", action="store_true",
                    help="baseline: plain Claude with the same tools and no skill (#54)")
    ap.add_argument("--personas", nargs="+", help="card numbers, for example 01 05")
    ap.add_argument("--out", default=os.path.join(ROOT, "research-smarter-workspace", "issue-37"))
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--stop-at", help="local time after which no new turn starts, e.g. 2026-12-09T21:00")
    ap.add_argument("--grade-only", nargs="+", help="grade existing conversation folders (planted ones)")
    ap.add_argument("--regrade-links", nargs=2, metavar=("RUN_DIR", "SESSION_JSONL"),
                    help="regrade U3 from the saved session with the wider capture; keeps grading.json")
    a = ap.parse_args()

    if a.regrade_links:
        ok, links = regrade_links(*a.regrade_links)
        print("U3 (wider capture):", "pass" if ok else "fail")
        print(links)
        return

    if a.grade_only:
        for d in a.grade_only:
            meta = json.load(open(os.path.join(d, "persona.json")))
            p = read_card(meta["persona"])
            g = grade(p, d, meta.get("status", "planted conversation"))
            print(summary_line(p, g))
        return

    stop_at = dt.datetime.fromisoformat(a.stop_at) if a.stop_at else None
    if a.no_skill == bool(a.skill):
        ap.error("give exactly one of --skill and --no-skill")
    skill = os.path.abspath(a.skill) if a.skill else None
    with cf.ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(lambda k: job(k, skill, a.out, stop_at), a.personas))


if __name__ == "__main__":
    main()
