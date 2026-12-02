# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/templates/research-log.md
6. Bash: cd "<tmp>"; for d in 10.1111/ajps.12436 10.1093/hcr/hqx008 1
7. Bash: curl -s -m 30 -A "research-client/1.0" "https://api.crossref.org/works?query.bibliographic=Twitter+and+Tear+Gas+Tufekci&rows=3" | python3 -I -c 'import sys,json
for m in json.load(sys.stdin)["message"
8. Bash: curl -s -o /dev/null -m 30 -w "%{http_code} -> %{redirect_url}\n" "https://doi.org/10.12987/9780300228175"; curl -s -m 30 -A "research-client/1.0" "https://api.crossref.org/works/10.12987/978030022817
