# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/templates/research-log.md
6. Bash: cd <tmp> 2>/dev/null || cd /tmp; for d in 10.1111/ajps.12436
7. Bash: curl -sL -m 30 -A "research-client/1.0" https://www.twitterandteargas.org | python3 -I -c 'import sys,re,html; t=sys.stdin.read(); t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S); t
8. Bash: curl -s -m 30 -A "research-client/1.0" "https://openlibrary.org/search.json?q=twitter+and+tear+gas+tufekci&fields=title,subtitle,author_name,publisher,first_publish_year&limit=2"
