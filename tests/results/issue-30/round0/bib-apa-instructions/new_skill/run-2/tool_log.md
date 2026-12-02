# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/templates/research-log.md
5. Bash: cd "<tmp>" 2>/dev/null || mkdir -p "<tmp>
6. Bash: curl -sL -A "research-citation-check/1.0" https://www.twitterandteargas.org | python3 -I -c '
import sys,re,html
t=sys.stdin.read()
t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
t
7. Bash: curl -sL -A "Mozilla/5.0" "https://yalebooks.yale.edu/book/9780300234176/twitter-and-tear-gas/" | python3 -I -c '
import sys,re,html
t=sys.stdin.read()
t=re.sub(r"<script.*?</script>|<style.*?</style>
