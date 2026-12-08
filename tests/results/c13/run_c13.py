"""C13: one full project through Phase 4 in one conversation, recording usage per turn.
A fixed student script (no persona agent), so nearly all usage is the skill session."""
import json, subprocess, time, os, re, tempfile, sys
ROOT="/Users/noaessner/Documents/Research Smarter"; SKILL=ROOT+"/research-smarter"
OUT=os.path.dirname(os.path.abspath(__file__)); work=tempfile.mkdtemp(prefix="c13-")
MSGS=[
 "I want to research how school phone bans affect students. It's for my sociology class: an 8-page argumentative essay, due in two weeks, at least 5 peer-reviewed sources, APA. Moderate challenge is fine.",
 "Yes, that's all right. I'm ready to explore the topic.",
 "The angle about in-person interaction interests me most, because my school just started a ban.",
 "My draft question: How have school-day phone bans changed how high school students interact with each other in person?",
 "My position: phone bans increase face-to-face interaction during the school day, but conflict just moves to after school.",
 "The strongest counterargument is that students might just be talking more because they're bored. I'd answer that even bored conversation builds social skills.",
 "I think my question and position are solid now. Can we move on to planning the research?",
 "My sub-questions: 1) Do students talk to each other more in person when phones are banned? 2) Does bullying go down or just move after school? I'd look in education and psychology journals and government data, with keywords like phone ban, face-to-face interaction, cyberbullying. Education and bullying researchers would know.",
 "Support would be studies showing more in-person talk but no drop in cyberbullying; it would be complicated by bullying dropping overall. I'm ready for you to search.",
 "Sorting: the studies about talking and wellbeing go with sub-question 1, the bullying and conflict ones with sub-question 2. For now I'd say the ones showing more interaction support me and any showing less bullying complicate me.",
 "On credibility: the first one is peer-reviewed, recent, in a well-known journal, but it's from one country so it might not generalize to US high schools.",
 "What's missing is long-term data and anything from US high schools specifically. A big US study would make it stronger. I think I'm done with the research.",
 "Yes, please wrap up Phase 4 and give me my updated research log.",
]
pre=("You have the Research Smarter skill at %s. Before replying, read %s/SKILL.md and follow it exactly, "
     "reading its reference files as it directs. Reply to the user as the skill directs, as your final message.\n\nThe user's message:\n\n") % (SKILL,SKILL)
tools=["Read","Glob","Grep","Write","Edit","Bash","WebSearch","WebFetch"]
sid=None; turns=[]; t_all=time.time()
for i,m in enumerate(MSGS,1):
    cmd=["claude","-p","--output-format","json","--add-dir",SKILL,"--allowed-tools",*tools]
    if sid: cmd+=["--resume",sid]
    t0=time.time()
    r=subprocess.run(cmd,input=(pre+m) if i==1 else m,capture_output=True,text=True,cwd=work,timeout=1800)
    dt=round(time.time()-t0,1)
    try: j=json.loads(r.stdout)
    except ValueError: j={"result":r.stdout[-500:]+r.stderr[-500:],"is_error":True}
    sid=j.get("session_id",sid); reply=j.get("result","") or ""
    u=j.get("usage",{}); mark=re.search(r"Phase (\d) of \d",reply)
    rec={"turn":i,"seconds":dt,"phase_marker":mark.group(0) if mark else None,"cost_usd":j.get("total_cost_usd"),
         "input":u.get("input_tokens"),"output":u.get("output_tokens"),"cache_read":u.get("cache_read_input_tokens"),
         "cache_write":u.get("cache_creation_input_tokens"),"num_turns":j.get("num_turns"),"models":list((j.get("modelUsage") or {}).keys()),
         "limit_hit":bool(re.search(r"hit your|usage limit",reply,re.I)) and dt<15,"error":j.get("is_error")}
    turns.append(rec); open(f"{OUT}/reply-{i:02d}.md","w").write(reply)
    print(json.dumps(rec),flush=True)
    if rec["limit_hit"]: break
json.dump({"session_id":sid,"total_seconds":round(time.time()-t_all,1),"turns":turns},open(f"{OUT}/usage.json","w"),indent=2)
for f in os.listdir(work):
    if f.endswith((".md",".html")): subprocess.run(["cp",os.path.join(work,f),OUT+"/out-"+f])
print("done", sid)
