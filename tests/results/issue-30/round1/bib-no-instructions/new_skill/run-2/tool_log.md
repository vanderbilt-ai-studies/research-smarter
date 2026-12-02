# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/templates/research-log.md
6. Bash: for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.1111/j.1083-6101.2007.00367.x; do curl -s "https://api.crossref.org/works/$d" | python3 -c 'import sys,json; m=json.load(
7. Bash: curl -sL https://www.twitterandteargas.org | python3 -c 'import sys,re,html; t=sys.stdin.read(); t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S); t=html.unescape(re.sub(r"<[^>]+>","
8. Bash: curl -s "https://api.crossref.org/works?query.bibliographic=Twitter+and+Tear+Gas+Tufekci&rows=3" | python3 -c 'import sys,json; 
for m in json.load(sys.stdin)["message"]["items"]: print(m.get("DOI"), 
9. Bash: curl -sL "https://openlibrary.org/isbn/9780300215120.json" | python3 -c 'import sys,json; m=json.load(sys.stdin); print(m.get("title"), m.get("subtitle"), m.get("publishers"), m.get("publish_places"),
