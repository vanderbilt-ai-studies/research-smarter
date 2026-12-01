# Tool log

1. Read: research-smarter/SKILL.md
2. Read: /private<tmp>
3. Bash: cd "research-smarter"; ls -R; cat references/phase-6-ongoing.md references/sources.md references/credibility-rubric.md
4. Read: research-smarter/references/phase-6-ongoing.md
5. Read: research-smarter/references/sources.md
6. Read: research-smarter/references/credibility-rubric.md
7. Read: research-smarter/references/phase-4-research.md
8. ToolSearch: select:WebSearch
9. WebSearch: honeybee time-compensated sun compass solar ephemeris journal study
10. Bash: for q in "development of sun compensation by honeybees" "connection between landscapes and the solar ephemeris in honeybees" "way-finding in displaced clock-shifted bees proves bees use a cognitive ma
11. Bash: for q in "Towne Moscrip connection between landscapes solar ephemeris honeybees" "Towne honeybees learn relationship solar ephemeris newly-experienced landscape"; do curl -s "https://api.crossref.org/
12. Agent: 
13. WebFetch: https://pmc.ncbi.nlm.nih.gov/articles/PMC43807
14. WebFetch: https://doi.org/10.1242/jeb.022970
15. WebFetch: https://doi.org/10.1073/pnas.1408039111
16. WebFetch: https://journals.biologists.com/jeb/article/211/23/3729/17967/The-connection-between-landscapes-and-the-solar
17. WebFetch: https://pnas.org/doi/full/10.1073/pnas.1408039111
18. Bash: for d in 10.1073/pnas.91.10.4471 10.1073/pnas.1408039111 10.1098/rsbl.2023.0383; do curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22$d%22&resultType=core&format=json" | p
19. Bash: for d in 10.1073/pnas.1408039111 10.1098/rsbl.2023.0383; do curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22$d%22&resultType=core&format=json" | python3 -c 'import json,s
