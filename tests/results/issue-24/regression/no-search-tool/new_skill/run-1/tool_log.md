# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Bash: cd "research-smarter"; ls -R; cat references/phase-1-explore.md references/sources.md references/mind-map.md
4. Read: research-smarter/references/phase-1-explore.md
5. Read: research-smarter/references/sources.md
6. Read: research-smarter/references/mind-map.md
7. Read: research-smarter/references/credibility-rubric.md
8. Bash: cd "research-smarter"; wc -c templates/mind-map.html; grep -n "__MIND_MAP_DATA__" templates/mind-map.html; curl -s -m 20 "https://api.openalex.org/works?sea
9. Bash: curl -s -m 20 -w "\nHTTP %{http_code}\n" "https://api.openalex.org/works?search=four-day%20school%20week&per-page=5" | head -c 600
10. Bash: curl -s -m 30 -A "research-client/1.0" "https://api.crossref.org/works?query.bibliographic=four-day+school+week&rows=40&select=DOI,title,container-title,published,author,type,publisher,is-referenced-b
11. Bash: for q in "four-day school week achievement Oklahoma Morton" "four-day school week cost savings" "four-day school week teacher recruitment retention" "four-day school week food insecurity health" "four
12. Bash: mkdir -p <tmp> cd <tmp>
13. Bash: cd <tmp>
python3 -I -c "
import re,html,glob
for f in 
14. Bash: cd <tmp>
python3 -I -c "
import re,html
t=open('10.633
15. Read: research-smarter/templates/mind-map.html
16. Bash: cat > <tmp> <<'EOF'
import json, sys
data = {
 
17. Bash: python3 -I - <<'EOF'
p='mind-map.html'; t=open(p).read()
a='"Policy brief in a peer-reviewed journal: Morton & DeArmond (2026)'; b='"Policy brief (journal-published; I haven\'t confirmed whether brief
