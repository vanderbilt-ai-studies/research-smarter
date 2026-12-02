# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-5-plan.md
4. Bash: cd "<tmp>" && for d in 10.1111/ajps.12436 10.1093/hcr/hqx008
5. Bash: curl -s "https://api.crossref.org/works/10.12987/9780300228175" | python3 -I -c 'import json,sys; m=json.load(sys.stdin)["message"]; print({k:m.get(k) for k in ["title","subtitle","author","editor","p
