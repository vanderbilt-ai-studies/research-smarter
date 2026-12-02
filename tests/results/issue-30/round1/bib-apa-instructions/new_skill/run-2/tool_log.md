# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/templates/research-log.md
6. Bash: cd "<tmp>" 2>/dev/null || mkdir -p "<tmp>
7. Bash: curl -sL -A "Mozilla/5.0" -o /dev/null -w "%{http_code} %{url_effective}\n" https://www.twitterandteargas.org
curl -sL -A "Mozilla/5.0" https://www.twitterandteargas.org | python3 -I -c 'import sys,re
8. Bash: curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://doi.org/10.12987/9780300228175
curl -s -A "research-client/1.0" "https://api.crossref.org/works/10.12987/9780300228175" | python3 -I
