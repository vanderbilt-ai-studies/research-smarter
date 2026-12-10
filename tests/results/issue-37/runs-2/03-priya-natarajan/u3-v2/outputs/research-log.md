# Research Smarter · Research log

> Save this file. To pick up where you left off, start a new chat, say
> "continue my research", and upload or paste this log.

**Last updated:** 2026-12-10

## Where I am

- **Current phase and step:** Phase 4 wrapped up; full-text screening continues on my own through Vanderbilt; Phase 5 (optional) offered
- **Exit checks passed:** Phase 0, Phase 1, Phase 2, Phase 3
- **What I was in the middle of:** full-text screening this week (Kangovi 2017 table, Tuot advance-online status, Cochrane included-studies table on the Vanderbilt list); re-running PRISMA counts from screening-log.csv

## Assignment (from intake)

- **Assignment:** literature review, 4,000–5,000 words excluding references, due January 16, 2027
- **Discipline:** epidemiology seminar (MPH)
- **Source requirements and citation style:** peer-reviewed only, 2015 or later, at least 15 sources, APA 7; RCTs and SRs/MAs first with sample sizes; no grey literature
- **Research type and working position:** literature review; how the review organizes the evidence
- **Challenge level:** demanding

## My research question and position (in my own words)

- **Research question:** "Among low-income adults with uncontrolled hypertension in the US, do interventions in which CHWs are a core delivery component, compared with usual or enhanced usual care, reduce SBP at ≥6 months? Secondarily, how do effects vary descriptively by CHW role (primary vs. multicomponent), comparator intensity, and setting?"
- **Working position:** "Working position: once you restrict to RCTs with ≥6-month follow-up in low-income US samples, I expect CHW-core interventions to produce a modest SBP reduction, probably around 3–6 mmHg. That's smaller than the pooled estimates in Mills and Cochrane, which mix in LMIC trials and short follow-ups. I also expect the effect to shrink as comparator intensity goes up: clearer against education-only controls, and close to null against enhanced usual care (see RICH LIFE). So the review's real claim is that the size of the CHW effect in US trials depends heavily on what the control arm got, and the evidence that CHWs work on their own is thinner than the pooled numbers suggest."
- **Strongest counterargument and my response:** "Strongest counterargument: the comparator-intensity gradient could be confounded. The trials with enhanced comparators may also be the bigger, better-run, lower-risk-of-bias ones, so effects that shrink against stronger controls could just be small trials inflating their effects (small-study effects, publication bias). My answer is that I can't fully separate the two with fewer than 15 trials. What I can do:
  - Tabulate risk of bias next to comparator category so readers can see whether the two travel together.
  - Show a funnel plot or Egger's test if k allows it, though with k under 10 it will be underpowered, and I'll say that.
  - Frame the gradient as an observed pattern with competing explanations, not a finding.
  
  If high-RoB trials cluster in the minimal-comparator group, that's the result I report."

## Research plan

| Sub-question (my words) | Where to look | Keywords | Who has expertise |
|---|---|---|---|
| SQ1: What is the SBP effect at ≥6 months in eligible US RCTs? | PubMed, CINAHL, Embase via Vanderbilt; Cochrane 2026 and Mills 2024 included-study tables; forward citation search in Scopus. | | |
| SQ2: Does the effect vary by comparator intensity (minimal / usual / enhanced)? | Same pool, coded from the methods sections, plus trial protocols on ClinicalTrials.gov to check what control arms actually received. Registries are for verification only, not as sources. | | |
| SQ3: Does it vary by CHW role (primary vs. multicomponent)? | Same pool. Includes the ACT within-trial comparison if the full text confirms its arms. | | |
| SQ4: Is the comparator gradient confounded by RoB or trial size? | RoB 2 on each trial, a table set beside comparator category, Egger's only if k ≥ 10. | | |
| SQ5: What is known about durability beyond 12 months? | Trials with long follow-up plus Rastogi 2026. | | |

- **What would support my position:** "Evidence for my position: a pooled estimate clearly below Cochrane's, or a gradient that holds within low-RoB trials."
- **What would complicate it:** "if the US ≥6-month trials against usual or enhanced comparators pool at or above roughly −5.5 mmHg with no meaningful gradient by comparator intensity, my "thinner than it looks" claim is wrong. So is the claim if the gradient disappears once I adjust for RoB. If k is too small to estimate either reliably, I report that too rather than calling it support."

**PubMed string as run on 2026-12-10 (299 records):**

```
("Community Health Workers"[Mesh] OR "community health worker*"[tiab] OR promotor*[tiab] OR "lay health worker*"[tiab] OR "lay health advisor*"[tiab] OR "lay advisor*"[tiab] OR "peer health worker*"[tiab] OR "peer health educator*"[tiab] OR "peer support"[tiab] OR "community health aide*"[tiab] OR "outreach worker*"[tiab] OR "Patient Navigation"[Mesh] OR "patient navigator*"[tiab] OR "health navigator*"[tiab] OR "community health representative*"[tiab]) AND ("Hypertension"[Mesh] OR hypertens*[tiab] OR "Blood Pressure"[Mesh] OR "blood pressure"[tiab]) AND ("Randomized Controlled Trial"[pt] OR "Controlled Clinical Trial"[pt] OR randomized[tiab] OR randomised[tiab] OR "Systematic Review"[pt] OR "Meta-Analysis"[pt]) AND 2015:3000[dp]
```

Screening log (all 299 PMIDs with first failing reason): `screening-log.csv` in this folder.

## Sources found so far

| Citation | Link or DOI | Sub-question | Supports or complicates | Verified? |
|---|---|---|---|---|
| Peer-reviewed article. Beasley, J. M., Shah, M., Wyatt, L. C., Zanowiak, J., Trinh-Shevrin, C., & Islam, N. S. (2021). A community health worker-led intervention to improve blood pressure control in an immigrant community with comorbid diabetes: Data from two randomized, controlled trials conducted in 2011–2019. American Journal of Public Health, 111(6), 1040–1044. | https://doi.org/10.2105/AJPH.2021.306216 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Boulware, L. E., Ephraim, P. L., Hill-Briggs, F., Roter, D. L., Bone, L. R., Wolff, J. L., Lewis-Boyer, L., Levine, D. M., Greer, R. C., Crews, D. C., Gudzune, K. A., Albert, M. C., Ramamurthi, H. C., Ameling, J. M., Davenport, C. A., Lee, H. J., Pendergast, J. F., Wang, N. Y., Carson, K. A., . . . Cooper, L. A. (2020). Hypertension self-management in socially disadvantaged African Americans: The Achieving Blood Pressure Control Together (ACT) randomized comparative effectiveness trial. Journal of General Internal Medicine, 35(1), 142–152. | https://doi.org/10.1007/s11606-019-05396-7 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Cooper, L. A., Marsteller, J. A., Carson, K. A., Dietz, K. B., Boonyasai, R. T., Alvarez, C., Crews, D. C., Dennison Himmelfarb, C. R., Ibe, C. A., Lubomski, L., Miller, E. R., Wang, N. Y., Avornu, G. D., Brown, D., Hickman, D., Simmons, M., Apfel Stein, A., Yeh, H. C., & RICH LIFE Project Investigators. (2024). Equitable care for hypertension: Blood pressure and patient-reported outcomes of the RICH LIFE cluster randomized trial. Circulation, 150(3), 230–242. | https://doi.org/10.1161/CIRCULATIONAHA.124.069622 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Gaskin, D. J., Zare, H., Ibe, C. A., Yang, M., Jones, W., Gaston, M., Porter, G., Woods, D. L., Balamani, M., Jones, N., Rose, V. A., Williams, R. A., & Rohde, C. (2023). The impact of the Prime Time Sister Circles® (PTSC) on blood pressure of low-income mid-life African American women in the United States. Journal of Public Health Policy, 44(4), 616–633. | https://doi.org/10.1057/s41271-023-00450-5 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Islam, N. S., Wyatt, L. C., Ali, S. H., Zanowiak, J. M., Mohaimin, S., Goldfeld, K., Lopez, P., Kumar, R., Beane, S., Thorpe, L. E., & Trinh-Shevrin, C. (2023). Integrating community health workers into community-based primary care practice settings to improve blood pressure control among South Asian immigrants in New York City: Results from a randomized control trial. Circulation: Cardiovascular Quality and Outcomes, 16(3), e009321. | https://doi.org/10.1161/CIRCOUTCOMES.122.009321 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Johnson, W., Ezeugwu, C., Monroe, D., Breunig, I. M., & Shaya, F. (2015). A pilot study evaluating a community-based intervention focused on the ISHIB IMPACT cardiovascular risk reduction toolkit in African American patients with uncontrolled hypertension. Ethnicity & Disease, 25(2), 162–167. | No DOI in PubMed record (PMID 26118143) | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Kangovi, S., Mitra, N., Grande, D., Huo, H., Smith, R. A., & Long, J. A. (2017). Community health worker support for disadvantaged patients with multiple chronic diseases: A randomized clinical trial. American Journal of Public Health, 107(10), 1660–1667. | https://doi.org/10.2105/AJPH.2017.303985 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Kangovi, S., Mitra, N., Norton, L., Harte, R., Zhao, X., Carter, T., Grande, D., & Long, J. A. (2018). Effect of community health worker support on clinical outcomes of low-income patients across primary care facilities: A randomized clinical trial. JAMA Internal Medicine, 178(12), 1635–1643. | https://doi.org/10.1001/jamainternmed.2018.4630 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Nelson, K. M., Taylor, L., Williams, J. L., Rao, M., Gray, K. E., Kramer, C. B., Epler, E., & Fennell, T. (2023). Effect of a peer health coaching intervention on clinical outcomes among US veterans with cardiovascular risks: The Vet-COACH randomized clinical trial. JAMA Network Open, 6(6), e2317046. | https://doi.org/10.1001/jamanetworkopen.2023.17046 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Palakshappa, D., Quinones, S., Elashker, A. L., Hodge, L. D., Caudill, N., Bundy, R., Martin, H., Eaton, K., Atwater, S., & Rosenthal, G. E. (2026). Feasibility of an adaptive food insecurity intervention for patients with uncontrolled hypertension: A pilot SMART. Population Health Management, 29(2), 75–84. | https://doi.org/10.1177/19427891251405879 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Schoenthaler, A. M., Lancaster, K. J., Chaplin, W., Butler, M., Forsyth, J., & Ogedegbe, G. (2018). Cluster randomized clinical trial of FAITH (Faith-Based Approaches in the Treatment of Hypertension) in Blacks. Circulation: Cardiovascular Quality and Outcomes, 11(10), e004691. | https://doi.org/10.1161/CIRCOUTCOMES.118.004691 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Shah, M. K., Wyatt, L. C., Gibbs-Tewary, C., Zanowiak, J. M., Mammen, S., & Islam, N. (2024). A culturally adapted, telehealth, community health worker intervention on blood pressure control among South Asian immigrants with type II diabetes: Results from the DREAM Atlanta intervention. Journal of General Internal Medicine, 39(4), 529–539. | https://doi.org/10.1007/s11606-023-08443-6 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Towfighi, A., Cheng, E. M., Ayala-Rivera, M., Barry, F., McCreath, H., Ganz, D. A., Lee, M. L., Sanossian, N., Mehta, B., Dutta, T., Razmara, A., Bryg, R., Song, S. S., Willis, P., Wu, S., Ramirez, M., Richards, A., Jackson, N., Wacksman, J., . . . SUCCEED Investigators. (2021). Effect of a coordinated community and chronic care model team intervention vs usual care on systolic blood pressure in patients with stroke or transient ischemic attack: The SUCCEED randomized clinical trial. JAMA Network Open, 4(2), e2036227. | https://doi.org/10.1001/jamanetworkopen.2020.36227 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Tuot, D. S., Evans, J. L., Plantinga, L. C., McCulloch, C. E., Velasquez, A., Schillinger, D., Handley, M. A., Hsu, C. Y., & Powe, N. R. (2026). A self-management support intervention to improve BP among patients with CKD: Kidney Awareness Registry and Education trial. Clinical Journal of the American Society of Nephrology. Advance online publication. | https://doi.org/10.2215/CJN.0000001260 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Ursua, R. A., Aguilar, D. E., Wyatt, L. C., Trinh-Shevrin, C., Gamboa, L., Valdellon, P., Perrella, E. G., Dimaporo, M. Z., Nur, P. Q., Tandon, S. D., & Islam, N. S. (2018). A community health worker intervention to improve blood pressure among Filipino Americans with hypertension: A randomized controlled trial. Preventive Medicine Reports, 11, 42–48. | https://doi.org/10.1016/j.pmedr.2018.05.002 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Krishnamoorthy, Y., Sakthivel, M., Sarveswaran, G., & Eliyas, S. K. (2019). Effectiveness of peer led intervention in improvement of clinical outcomes among diabetes mellitus and hypertension patients—A systematic review and meta-analysis. Primary Care Diabetes, 13(2), 158–169. | https://doi.org/10.1016/j.pcd.2018.11.007 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Mills, K. T., O'Connell, S. S., Pan, M., Obst, K. M., He, H., & He, J. (2024). Role of health care professionals in the success of blood pressure control interventions in patients with hypertension: A meta-analysis. Circulation: Cardiovascular Quality and Outcomes, 17(8), e010396. | https://doi.org/10.1161/CIRCOUTCOMES.123.010396 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Pasha, M., Brewer, L. C., Sennhauser, S., Alsawas, M., & Murad, M. H. (2021). Health care delivery interventions for hypertension management in underserved populations in the United States: A systematic review. Hypertension, 78(4), 955–965. | https://doi.org/10.1161/HYPERTENSIONAHA.120.15946 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Patil, S. J., Bhayani, V., Yoshida, Y., Bushweller, L., Udoh, E. O., Todorov, I., Saper, R., Stange, K. C., & Bolen, S. (2024). Lay advisor interventions for hypertension outcomes: A systematic review, meta-analysis and a RE-AIM evaluation. Frontiers in Medicine, 11, 1305190. | https://doi.org/10.3389/fmed.2024.1305190 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Rastogi, S., Maruthur, N., & Droznin, M. (2026). Evaluating longitudinal community health worker-led interventions for improving hypertension management in urban U.S. communities: A rapid review. AJPM Focus, 5(6), 100527. | https://doi.org/10.1016/j.focus.2026.100527 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Yu, C., Wang, G., Mao, S., Liu, L., Wang, T., Li, C., & Cao, Y. (2026). Community health worker-led interventions for hypertension. Cochrane Database of Systematic Reviews, 12(12), CD016048. | https://doi.org/10.1002/14651858.CD016048.pub2 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |
| Peer-reviewed article. Yusuf, I. A., Alozie, I., Okwah, M. N., Kumar, V., Idris-Saeed, Z., Popoola, H., Babawale, E., Adepoju, D., Famokunwa, A., & Oluwabamise, O. (2026). Effects of community health worker-led interventions on cardiometabolic outcomes in vulnerable populations: A systematic review and meta-analysis. PLOS Global Public Health, 6(8), e0007191. | https://doi.org/10.1371/journal.pgph.0007191 | | | Found in PubMed; DOI resolves at doi.org; full-text screen pending |

## Questions to keep in mind

(none open)

## Key decisions and changes of direction

- 2026-12-10 Outcomes: SBP change primary; BP control secondary, stratified by each trial's threshold, not pooled.
- 2026-12-10 Barbershop trial excluded from main synthesis; discussed as a contrast case.
- 2026-12-10 CHW core delivery = criteria (a) + (c); dose extracted descriptively, not used for inclusion.
- 2026-12-10 Scope relaxed from urban US to low-income US; urbanicity coded as a variable.
- 2026-12-10 Low-income rule: majority with a marker or a reported low-income subgroup; sensitivity analysis at ≥75% or restricted by design.
- 2026-12-10 US filter not used in the PubMed search.
- 2026-12-10 Added exclusion reason "population: not adults with hypertension," second in the order; to be reported in methods as added after the first screen.
- 2026-12-10 Comorbidity-defined trials included only if they required uncontrolled BP at enrollment and report SBP; "index condition" coded (HTN only / CKD / stroke / DM / multimorbid), with sensitivity analysis restricted to HTN-only trials; >130 systolic entry thresholds flagged.
- 2026-12-10 Kangovi 2017/2018: hypertension-subgroup estimate used, or trial dropped.
- 2026-12-10 Income markers: FQHC, safety-net site, or Medicaid/uninsured eligibility count; census-tract and food insecurity alone coded "proxy," sensitivity analysis only. Vet-COACH and Palakshappa out of the main set; Johnson 2015 uncertain pending full text; Beasley used only to check overlap with DREAM-NYC.
