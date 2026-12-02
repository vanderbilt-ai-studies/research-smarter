# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Bash: ls -R "research-smarter"
5. Read: research-smarter/templates/research-log.md
6. Bash: for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.1111/j.1083-6101.2007.00367.x; do curl -s "https://api.crossref.org/works/$d" | python3 -c "import sys,json;m=json.load(s
7. Bash: curl -s "https://api.crossref.org/works?query.bibliographic=Twitter+and+Tear+Gas+Tufekci&rows=3" | python3 -c "import sys,json;[print(i.get('DOI'),i.get('title'),i.get('publisher'),i.get('type'),i.get
