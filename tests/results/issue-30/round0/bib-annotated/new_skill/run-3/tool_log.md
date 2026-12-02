# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Bash: for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.1111/j.1083-6101.2007.00367.x; do curl -s "https://api.crossref.org/works/$d" | python3 -c "import sys,json;m=json.load(s
5. Bash: curl -s "https://api.crossref.org/works?query.bibliographic=Twitter+and+tear+gas+Tufekci&rows=3" | python3 -c "import sys,json;[print(i.get('DOI'),i.get('title'),i.get('type'),i.get('publisher'),i.get
6. Bash: curl -s "https://api.crossref.org/works/10.12987/9780300228175" | python3 -c "import sys,json;m=json.load(sys.stdin)['message'];print({k:m.get(k) for k in ['title','subtitle','author','editor','publis
