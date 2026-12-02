# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Glob: 
5. Read: research-smarter/references/sources.md
6. Read: research-smarter/templates/research-log.md
7. Bash: cd "<tmp>" 2>/dev/null || mkdir -p "<tmp>
8. Bash: curl -sL -A "Mozilla/5.0" https://www.twitterandteargas.org | python3 -I -c 'import sys,re,html; t=sys.stdin.read(); t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S); s=html.unescape
9. Bash: curl -s -A "research-client/1.0" "https://api.crossref.org/works?query.bibliographic=Twitter%20and%20tear%20gas%20Tufekci&rows=5" | python3 -I -c 'import json,sys
for m in json.load(sys.stdin)["messag
10. Bash: curl -sL -A "Mozilla/5.0" "https://yalebooks.yale.edu/book/9780300234176/twitter-and-tear-gas/" | python3 -I -c 'import sys,re,html; t=sys.stdin.read(); t=re.sub(r"<script.*?</script>|<style.*?</style
