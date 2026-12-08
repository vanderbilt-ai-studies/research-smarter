# Tool log

1. Read: /Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill/SKILL.md
2. Read: /private/var/folders/65/7pjqf2td2w1_gnrl__12cfw00000gn/T/rs-eval-oaaayoot/research-log.md
3. Bash: cd "/Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill"; ls -R; cat references/phase-5-plan.md references/notebook.md
4. Bash: cd "/Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill"; cat references/sources.md templates/research-log.md; wc -c templates/notebook.html; grep -n "DATA" templates
5. Bash: cd "/Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill"; sed -n 30,200p references/sources.md | head -120; echo ----; cat templates/research-log.md; grep -n "DATA" t
6. Read: /Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill/templates/research-log.md
7. Grep: 
8. Glob: 
9. Bash: for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.1111/j.1083-6101.2007.00367.x; do curl -s -m 20 "https://api.crossref.org/works/$d" | python3 -I -c 'import sys,json;m=js
10. Bash: curl -s -m 20 -L https://www.twitterandteargas.org | python3 -I -c 'import sys,re,html;t=re.sub(r"<[^>]+>"," ",sys.stdin.read());t=re.sub(r"\s+"," ",html.unescape(t));[print(m) for m in re.findall(r".
11. Bash: curl -s -m 20 -L https://www.twitterandteargas.org | grep -oiE 'href="[^"]*yale[^"]*"' | head; curl -s -m 25 -L "https://yalebooks.yale.edu/book/9780300234176/twitter-and-tear-gas/" | python3 -I -c 'i
12. Bash: cd "/Users/noaessner/Documents/Research Smarter/research-smarter-workspace/issue-35/skill"; python3 -I - <<'EOF'
import json
sq1="When does organizing online lead to lasting ties offline?"
sq2="How do
