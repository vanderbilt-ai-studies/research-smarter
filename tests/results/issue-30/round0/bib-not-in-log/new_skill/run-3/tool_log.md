# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Bash: for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.1111/j.1083-6101.2007.00367.x; do curl -s "https://api.crossref.org/works/$d" | python3 -c "import sys,json;m=json.load(s
6. Bash: curl -s "https://api.crossref.org/works?query.bibliographic=Twitter+and+tear+gas+power+fragility+networked+protest+Tufekci&rows=3" | python3 -c "import sys,json;[print(m.get('DOI'),'|',m.get('type'),'
7. Bash: curl -sIL "https://doi.org/10.12987/9780300228175" | grep -iE "^(HTTP|location)" | head
