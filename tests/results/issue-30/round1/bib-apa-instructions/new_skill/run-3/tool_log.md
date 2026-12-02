# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Read: research-smarter/references/sources.md
5. Bash: cd "<tmp>" && for d in 10.1111/ajps.12436 10.1093/hcr/hqx008
6. Bash: curl -sL -A "research-helper/1.0" https://www.twitterandteargas.org | python3 -I -c 'import sys,re; t=sys.stdin.read(); print(re.sub(r"<[^>]+>"," ",t)[:1500])'; echo; echo ===; curl -s -A "research-he
7. Bash: curl -s -A "research-helper/1.0" "https://openlibrary.org/search.json?title=twitter+and+tear+gas&author=tufekci" | python3 -I -c 'import json,sys; d=json.load(sys.stdin); [print(x.get("title"),x.get("
