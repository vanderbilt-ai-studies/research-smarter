# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/templates/research-log.md
6. Bash: cd <tmp> 2>/dev/null || mkdir -p <tmp>
7. Bash: curl -sL -m 30 -A "research-client/1.0" https://www.twitterandteargas.org | python3 -I -c '
import sys,re,html
t=sys.stdin.read()
t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
t=h
8. Bash: curl -sL -m 30 -A "research-client/1.0" https://www.twitterandteargas.org | grep -oE 'href="[^"]*(yale|amazon)[^"]*"' | head; 
curl -s -m 30 -A "research-client/1.0" "https://api.crossref.org/works?qu
9. Bash: curl -sL -m 30 -A "Mozilla/5.0" http://yalebooks.com/book/9780300215120/twitter-and-tear-gas -o /dev/null -w "%{http_code} %{url_effective}\n"; curl -sL -m 30 -A "Mozilla/5.0" http://yalebooks.com/boo
10. Bash: curl -sL -m 30 -A "Mozilla/5.0" https://yalebooks.yale.edu/book/9780300215120/twitter-and-tear-gas/ | python3 -I -c '
import sys,re,html
t=sys.stdin.read()
for m in re.findall(r"(datePublished|isbn|\"
11. Bash: curl -sL -m 30 -A "Mozilla/5.0" https://yalebooks.yale.edu/book/9780300215120/twitter-and-tear-gas/ | grep -oiE '.{0,120}(datePublished|isbn|Published:|Tufekci|Power and Fragility).{0,160}' | head -15
