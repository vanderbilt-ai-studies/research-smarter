# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Read: research-smarter/references/phase-4-research.md
4. Read: research-smarter/references/sources.md
5. Read: research-smarter/references/credibility-rubric.md
6. Read: research-smarter/templates/research-log.md
7. ToolSearch: select:WebSearch
8. Bash: cd "<tmp>" 2>/dev/null || mkdir -p "<tmp>
9. Bash: q() { curl -s --max-time 30 "https://api.openalex.org/works?filter=title_and_abstract.search:$1&per_page=10&select=id,doi,display_name,publication_year,cited_by_count,primary_location,authorships,type
10. Bash: q() { curl -s --max-time 30 "https://api.openalex.org/works?filter=$1&per_page=6&sort=cited_by_count:desc&select=id,doi,display_name,publication_year,cited_by_count,primary_location,authorships,type,b
11. Bash: curl -s --max-time 30 "https://api.openalex.org/works?filter=title.search:connective%20action&per_page=3" | head -c 600; echo; curl -s --max-time 30 "https://api.openalex.org/works?search=twitter%20an
12. Bash: q() { curl -s --max-time 30 -A "research-helper/1.0" "https://api.crossref.org/works?query.bibliographic=$1&rows=3&select=DOI,title,author,container-title,issued,type,volume,issue,page,publisher" | py
13. Bash: q() { sleep 3; curl -s --max-time 40 -A "research-helper/1.0" "https://api.crossref.org/works?query.bibliographic=$1&rows=3&select=DOI,title,author,container-title,issued,type,volume,issue,page,publis
14. Bash: for d in 10.12987/9780300228175 10.1017/cbo9781139198752 10.1111/ajps.12436 10.1177/0002764213479375 10.1177/0093650218808186 10.1093/poq/nfaa017 10.1093/hcr/hqx008 10.1016/j.amepre.2017.01.010 10.152
15. WebSearch: Primack 2017 "Social Media Use and Perceived Social Isolation Among Young Adults" PubMed
16. WebSearch: Surgeon General advisory "Our Epidemic of Loneliness and Isolation" 2023 hhs.gov pdf
17. WebSearch: study online mobilization lasting local organizations offline ties Indivisible Women's March sustained groups sociology journal
18. WebSearch: Twitter and Tear Gas Tufekci Yale University Press book page power and fragility of networked protest
19. WebSearch: Indivisible groups coalition survival Facebook pages interviews article "more likely to survive" journal
20. WebSearch: Larson Women's March size formation local Indivisible groups "Turning protest into power" journal article
21. Bash: q() { sleep 3; curl -s --max-time 40 -A "research-helper/1.0" "https://api.crossref.org/works?query.bibliographic=$1&rows=3&select=DOI,title,author,container-title,issued,type,volume,issue,page,publis
22. Agent: 
23. WebFetch: https://mobilization.kglmeridian.com/view/journals/maiq/26/2/article-p157.xml
24. WebFetch: https://muse.jhu.edu/book/118599
25. WebFetch: https://doi.org/10.17813/1086-671x-26-2-157
26. Agent: 
27. WebFetch: https://pmc.ncbi.nlm.nih.gov/articles/PMC5722463
28. WebFetch: https://www.hhs.gov/sites/default/files/surgeon-general-social-connection-advisory.pdf
29. Agent: 
30. WebFetch: https://doi.org/10.1093/hcr/hqx008
31. WebFetch: https://doi.org/10.1111/j.1083-6101.2007.00367.x
32. WebFetch: https://yalebooks.yale.edu/book/9780300228175
33. WebFetch: https://doi.org/10.1177/0093650218808186
34. WebFetch: https://academic.oup.com/hcr/article/44/2/197/4957051
35. WebFetch: https://academic.oup.com/jcmc/article/12/4/1143-1168/4582961
36. WebFetch: https://journals.sagepub.com/doi/10.1177/0093650218808186
37. Bash: curl -s --max-time 40 -A "research-helper/1.0" "https://api.crossref.org/works/10.17813/1086-671x-26-2-157" | python3 -I -c '
import json,sys,re
w=json.load(sys.stdin)["message"]
print(w.get("title"),
38. Bash: curl -s -L --max-time 40 -A "Mozilla/5.0" "https://www.hhs.gov/surgeongeneral/reports-and-publications/connection/index.html" -o "<tmp>
39. Write: /private<tmp>
40. Edit: /private<tmp>
41. Edit: /private<tmp>
42. Edit: /private<tmp>
