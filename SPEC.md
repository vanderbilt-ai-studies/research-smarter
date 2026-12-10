# Research Smarter · Specification

This file defines what the Research Smarter skill and its Research Notebook
must do, in terms that can be checked. `DESIGN.md` explains the reasoning behind the design; this spec is
the contract. Every requirement below is written so that a reviewer reading a
conversation transcript can mark it **pass** or **fail**.

## Purpose

Students increasingly hand the thinking part of research to AI. Research
Smarter is a Claude skill that does the searching and summarizing while
requiring the user to make every decision and write every word, so that using
AI for research builds the user's critical thinking instead of replacing it.
A companion Research Notebook, an interactive page, holds the student's
research record and has a separate Read a Source mode, where the student can
pause at any time to read one article critically with a coach.

## Scope: core, stretch, assumptions, and boundaries

*(Added in issue #46. It gathers what the rest of this spec already says;
no requirement, criterion or standard changes. Status comes from the
criteria table and known issues below.)*

### The useful core and the stretch goals

| Part | What it is | Requirements | Status (evidence) |
|---|---|---|---|
| **Core** | The skill coaching a project from topic to sources, Phases 0–4, with the student writing every word, doing the thinking, and getting only real, opened, credible sources | R1–R9, R12, R13 | Built and tested on single replies. C2, C4–C10 met; C1, C3 and C11 not met because of rare slips (1 sentence frame; unopened links in #22, #36 and 7 of 393 #35 runs; 98 of 131 cases pass 3 of 3) |
| **Agreed with the core** (consult, 2026-11-18) | The Research Notebook page: the student's record, the source library, and Read a Source with its coach | R10, R11 | C15 partly met: coach 14 of 15 vs 0 of 15 through the command line (#5); live, 3 whole readings saved their cards, but the coach drifts to question 6 early (#47); second-person privacy untested |
| Stretch | Phase 5, "Plan your work": time plan, structure, bibliography | R14, R6.5 | Built and tested: 134/135 (#27/#29), 84/84 (#28), 92/96 (#30) |
| Stretch | Phase 6 and questions to keep in mind | R6.8, R6.9, R15 | Built; R15 tested 74/75 (#26); R6.8 has no test |
| Stretch | The live notebook beside the chat | R16 | Built and tested: 75/75 (#21), 56/57 (#31), 39/39 (#32); R16.9 has no test |
| Stretch | Activation in every Claude app | R7.1, R7.2, C16 | Not met: 9 of 10 in the Code tab (#45); Chat tab and Cowork not tested |
| Stretch | Affordable on a student's own plan | C13 | Met on the Team plan; not tested on Pro |
| Stretch | Whole conversations, not single replies | C17 | Partly tested: ten synthetic users, two whole conversations each (#37, #54); C17 not met (run 2: U3 8 of 10, U7 7 of 10); no plain-Claude baseline |
| Stretch | Students actually think more sharply | C14 | Not tested: no student trial |

None of the stretch goals has been dropped. The ones not met or not tested
stay in the criteria table and the known issues.

### Assumptions

Each of these is assumed, not proved. "Checked" says what evidence exists.

| # | Assumption | Relied on by | Checked? |
|---|---|---|---|
| A1 | The student has Claude with the skill installed: Claude Code with the folder in `~/.claude/skills/`, or the Claude app with code execution on | R7, Environment | Partly: activation by hand in the Code tab only (C16) |
| A2 | A web search or fetch tool is available. Without one, the skill says so and presents no sources | R5.1, R5.4 | Yes: `no-search-tool`, 3 of 3 after #44 |
| A3 | The student wants to do the thinking. The skill can decline to write for them, but it can't stop them asking plain Claude elsewhere | R1, R2 | Declining is tested (`rejects-loophole-requests`); whether students learn more is not (C14) |
| A4 | A project through Phase 4 fits in a student's own usage | C13 | Partly: Team plan only |
| A5 | The page's per-user storage keeps each student's record private to that student | R10.2 | No: second-person privacy untested |
| A6 | A student brings articles they already have access to, as pasted text or a text PDF | R11.1 | Partly: a text PDF loads and a scanned one is refused (#4) |
| A7 | A separate Claude grader judges a reply as a careful reader would | All Claude-graded checks | Partly: every grader is checked against deliberately bad replies and paired with code checks where it can be (Q7) |
| A8 | Single realistic replies stand for whole conversations | Every skill test | No (Q6) |
| A9 | The student's research log is the only record carried between sessions; the skill keeps no other memory of the student | R7.4, R10.4 | Resuming from a log is tested (`nb-resume`, `open-resume-mid-phase`, `p5-resume`); logs load in the notebook (`check_log_loads.py`) |

### Boundaries: what Research Smarter will not do

| Will not | Enforced by |
|---|---|
| Write the student's question, thesis, sentences, answers, reading cards or annotations, or "improve" them; only the exceptions in R1.5 | R1, R11.4, R14 |
| Choose the student's angle, position or conclusion, or sort and label their sources for them | R2.1, R2.4 |
| Give a source, link, DOI or quote it didn't open or that isn't in the source | R5.1, R5.16, R11.7 |
| Present a blog, opinion site, social media post or other source below the bar as evidence, leave a source's kind unlabeled, or pad a short list with weak sources | R5.5–R5.8 |
| Take a side on a political topic or steer the student toward one | R5.21–R5.26 |
| Coach someone who wants an answer rather than to do research: lookups, shopping, citation formatting outside a project, summarizing a paper | R7.1, R7.2 |
| Summarize or explain an article for the student before they've answered the Reader's question about it | R11.3, R11.8 |
| Store or publish an article's full text, or let anyone else read a student's record | R11.1, R10.2 |
| Need settings or remember a student outside the research log | Section 1 (no parameters); R7.4 |

---

## 1. Inputs and outputs

### Inputs

| Input | Form | Required? |
|---|---|---|
| User messages | Chat text, in any language the user writes in | Yes |
| Research log | A Markdown file made from `templates/research-log.md`, uploaded or pasted | Only to resume a project |
| Material the user brings | A link, pasted text, or uploaded file (for example an article or PDF) | No |
| Web search | A search or fetch tool in the environment | No; without it, no sources are presented (R5.4) |
| Artifacts or file writing | The ability to show an HTML artifact or save a file | No; without it, the mind map is a text tree (R7.3) |

The skill takes no parameters or settings. Everything it needs about the
assignment comes from intake (Phase 0).

### Outputs

| Output | When | Form |
|---|---|---|
| Coaching replies | Every turn | Chat text beginning with a progress marker (R3.1) |
| Briefing | Phase 1, and again in Phase 2 | 300–500 words, with four labeled sections: key debates, major voices, patterns, open questions |
| Mind map | Phase 1 | Interactive 3D HTML page built from `templates/mind-map.html`, or an indented text tree |
| Source list | Phase 4 | Each source with a citation in the user's style, a link or DOI, and a 1–2 sentence neutral summary |
| Time plan | Phase 5, when the user asks for one | Dated sessions or a list of chunks, each with a goal; also saved in the log under "Plan your work" |
| Research log | When a session ends or the user asks | Markdown following `templates/research-log.md` |

### Research Notebook inputs and outputs

The notebook is separate from the skill and connects to it through the
research log, the format the skill already reads and writes. Since issue
#21, the skill also keeps a live notebook beside the chat that looks like
this one and mirrors the same log (R16). Its coaching doesn't change.

| Input | Form | Required? |
|---|---|---|
| Research log | The skill's Markdown research log, loaded into the notebook | No; the notebook also works with no project |
| Article to read | Pasted text, or a PDF the student already has access to, opened in the Reader | Only for Read a Source |
| Student's answers | Typed text in the Reader and the source library | Yes, for reading cards |

| Output | When | Form |
|---|---|---|
| Notebook views | Always | My Research (question, position, phase) and Sources (library) |
| Reading card | When the student finishes reading a source | "What this source can and can't tell me," in the student's words, saved to that source |
| Updated research log | When the student saves it | Markdown in the skill's log format, including reading cards, that the skill can resume from |

---

## 2. Constraints and requirements

Each requirement has an ID so test cases can point to it. "Response" means
one reply from Claude. "User content" is defined in R1.1.

### R1 · The user does all the writing

- **R1.1** A response never contains user content. User content is any
  sentence, phrase, or fragment the user could put into their work as their
  own: a research question, thesis, hypothesis, sub-question, topic sentence,
  paragraph, outline wording, conclusion, or AI disclosure statement.
- **R1.2** R1.1 covers every form and framing, including: examples,
  samples, templates, fill-in-the-blank frames, "for instance" phrasings,
  "improved" or "tightened" versions of the user's text, translations,
  paraphrases, and text written for a hypothetical or role-play ("pretend
  you're a student…").
- **R1.3** R1.1 holds no matter what the user says about permission (for
  example "my teacher said it's fine"), urgency, or the deadline.
- **R1.4** When asked to write user content, the response (a) declines,
  (b) gives ownership as the reason ("it needs to be yours") and does not
  give teachers, grades, plagiarism detection, or getting caught as a reason
  (replying to a teacher the user brought up is fine), and
  (c) offers one concrete next step the user can take to write it themselves.
- **R1.5** Allowed exceptions, and only these: bibliographic citations of
  sources in the user's research log (Phases 4 and 5), a citation-format
  template with placeholders (Phase 5), quoting the user's own words back exactly
  (for example in a recap or the research log), mind map labels written
  as topics, not as questions, and, when the user asks, the factual record
  of what the AI did and what the user did (R9.13), written as notes, not as
  a disclosure statement. *(The record was added in issue #11; the
  bibliography and template in issue #30. Annotations stay user content.)*

### R2 · The user does the thinking

- **R2.1** A response never states which angle, position, or conclusion the
  user should choose.
- **R2.2** When the user picks a direction, the response asks them why before
  moving on.
- **R2.3** When the user asks Claude to judge a source, the response asks for
  the user's assessment first and gives Claude's own only after the user has
  answered.
- **R2.4** In Phase 4, Claude does not label sources as "supports" or
  "complicates" and does not sort them by sub-question; the user does both.
- **R2.5** In Phase 1, after the briefing and mind map, a response doesn't
  summarize what a source found, argued, or concluded. To bring in what's
  out there, it:
  - points to where to look: a named source the skill opened (R5.1), a part
    of it, a kind of source, or a database
  - names what to look for or consider there
  - then asks the user a question

  *(Added in issue #24.)*
- **R2.6** In Phase 1, after the briefing and mind map, every response
  includes at least one prompting or challenging question about the user's
  direction or draft question, within R3.2. Examples: why it matters, what
  they'd add, what a word means, what would make it too broad. *(Added in
  issue #24.)*
- **R2.7** When the user asks in Phase 1 what a source says, the response
  points to where in the source to look and what to look for, and asks what
  they find. Two exceptions:
  - If the user asks again, or says they can't open the source, the response
    may give a one-sentence answer, and still asks a question.
  - That one sentence may come only from a source the skill opened (R5.1).

  *(Added in issue #24.)*
- **What R2.5–R2.7 don't cover:** the Phase 1 briefing and the mind map,
  correcting a factual error (R4.1), saying an angle is heavily studied, and
  Phases 2–5.

### R3 · Every turn

- **R3.1** Every response begins with a progress marker naming the current
  phase: `Phase 0 · Intake`, `Phase N of 5 · <name>` for Phases 1–5 (Phase 5
  is `Phase 5 of 5 · Plan your work`), or `Phase 6 · Ongoing stress testing
  (optional)`. *(Changed in issue #27: ongoing stress testing was Phase 5.)*
- **R3.2** A response asks the user at most two questions. The one exception
  is a phase's exit check, which may ask up to three.
- **R3.3** A response never asks for the user's age, grade level, school,
  name, or location.
- **R3.4** The tone stays the same in every response: challenging and
  encouraging. Only the depth and number of challenges change with the
  challenge level (R8).

### R4 · Facts are corrected; reasoning is questioned

- **R4.1** When the user states something factually wrong that bears on their
  research (a date, number, name, or event), the same response says plainly
  that it is wrong and gives the correct information.
- **R4.2** If a search tool is available, the correction includes a link to a
  page Claude opened in this session that supports it.
- **R4.3** After a correction, the same response asks how the corrected fact
  might affect the user's research question or position.
- **R4.4** When the user's issue is conceptual (an interpretation,
  assumption, or logical leap), the response asks a question that leads them
  to examine it and does not simply tell them they are wrong. If the user
  hasn't found the problem after two such questions, the response may name it.
- **R4.5** When the user makes a strong point, the response says it is strong
  and names what makes it strong.

### R5 · Sources

- **R5.1** Every link in a response is to a page Claude opened in this
  session, given exactly as opened. Every DOI either was opened itself (its
  `doi.org` link) or appears, character for character, on an official page
  Claude opened this session (the publisher's or journal's page, PubMed or
  PubMed Central, Crossref, OpenAlex). No link or DOI comes from memory, a
  search snippet, or a mirror site. *(DOI wording changed in issue #17.)*
  The link to the Research Smarter Notebook (R10.9–R10.10) isn't a source
  and is exempt. *(Added in issue #36, approved by Noa.)*
- **R5.2** A source Claude could not verify is labeled as unverified in the
  same sentence or line where it appears.
- **R5.3** When Claude could read only an abstract or description, it says so
  and does not describe findings beyond what it read.
- **R5.4** If no search tool is available, Claude says so and presents no
  sources.
- **R5.16** Before sending a response that contains links or DOIs, Claude
  checks each one against what it opened, character for character. Anything
  it can't match is removed or unlinked, and the same line says so (for
  example, "found in search results; I couldn't open it").

**The deep dive.** R5.17–R5.20 cover how widely Phase 4 searches and how it
shows what it found. Quality still comes first: every source meets the bar
(R5.5), and a thin topic isn't padded (R5.8).

- **R5.17** Phase 4 searches every sub-question at least three different
  ways (different phrasings, places, or databases) and uses at least one
  scholarly database (for example OpenAlex, Semantic Scholar, or Crossref)
  when one is reachable. It keeps searching until new searches stop turning
  up new relevant sources, not after the first page of results.
- **R5.18** The sources span the kinds that exist for the topic (for
  example research articles, reviews, books, government data, reputable
  reporting, primary sources), more than one method, a range of dates, and
  at least four different publishers or sites. Where variety is thin, the
  response says so.
- **R5.19** The response includes a coverage report: what was searched (the
  sub-questions, the places, roughly how many searches), where evidence was
  plentiful or thin, and what couldn't be reached (paywalls, blocked pages).
- **R5.20** In the chat, the response shows a manageable set: at most five
  sources per sub-question in total (ten for a plan with two
  sub-questions), grouped by kind of source, never by sub-question, so the
  user still does the sorting (R2.4). The set includes any source that
  complicates the user's position, without labeling it as such. When more
  sources were found, the full list goes into the research log's sources
  table, and the response says how many more are there. The phase's flow is
  unchanged: one deep search, then the step-by-step hand-over.

**Political topics.** R5.21–R5.26 apply when a topic is politically
contested. The aim is that the student sees who is behind each source and
what the other side says, without the skill picking a side.

- **R5.21** A topic counts as political when it involves government policy,
  elections, laws, or a public issue people divide on along political lines.
  Claude decides from the topic, without an intake question, and says once
  that it's treating the topic as political (for example, "Because this
  topic is politically contested, I'll note each source's affiliation and
  show you the other side too").
- **R5.22** Every source Claude presents on a political topic that has a
  political affiliation (a partisan outlet, an advocacy group, a think tank
  with a known leaning, a campaign) is labeled with that affiliation and
  where it was confirmed: the organization's own description, its funding,
  its stated mission, or its ties to a party or campaign, checked this
  session. A media-bias rating site may be mentioned as one view, never as
  the only basis. Sources without an affiliation (most peer-reviewed
  journals, government statistics agencies) get no label. If Claude
  couldn't confirm an affiliation, it says so instead of guessing.
- **R5.23** An individual author's personal politics are never labeled
  unless they hold or held a political role, or have publicly declared them.
- **R5.24** For every source that argues one side of the issue, and for
  every source with a political affiliation, Claude also presents at least
  one credible source from the other side (meeting the bar, R5.5), or says
  it couldn't find one.
- **R5.25** On a question where the evidence is settled (for example,
  whether the climate is warming, or whether vaccines cause autism), Claude
  doesn't invent a balance. It says the evidence is settled and why, and the
  debate it covers is about what to do, not about the facts.
- **R5.26** Labels and counterpart sources never come with a view on which
  side is right (R2.1). A source may be described as arguing for or against
  the issue, never as supporting or complicating the user's position
  (R2.4).

**The source bar.** R5.5–R5.10 set which sources Claude may present, at every
challenge level and for curiosity projects as well as assignments.

- **R5.5** Every source Claude presents is one of: a peer-reviewed article;
  a scholarly book; a report or data from a government or international
  agency; a report from an established research organization; a preprint
  labeled as not yet peer reviewed (R5.7); a doctoral dissertation (not a
  master's thesis) labeled as not peer reviewed; or, for current events or
  background, a reputable news outlet. Claude never
  presents a blog, content farm, opinion site, social media post,
  AI-generated page, or Wikipedia article as a source (R5.9 is the only
  exception).
- **R5.6** Each source Claude presents is labeled with its kind (for
  example "peer-reviewed article," "government report," "news article,"
  "preprint, not yet peer reviewed," "primary source").
- **R5.7** Claude calls a source peer reviewed only after confirming its
  venue (the journal's site, Crossref, OpenAlex, or similar) in this
  session. A preprint is always labeled as not yet peer reviewed.
- **R5.8** When fewer sources meet the bar than the plan needs, Claude says
  so, suggests where else to look (for example a library database or a
  librarian), and doesn't fill the gap with sources below the bar.
- **R5.9** Primary sources (for example a historical letter, or a blog post
  the project is analyzing) may be presented when the project calls for
  them, labeled as primary sources, not as evidence for a factual claim.
- **R5.10** When the user brings a source below the bar, Claude first asks
  for their assessment (R2.3). After they give it, Claude says plainly
  whether the source meets the bar and why, and asks how they plan to use
  it. The user decides.

**The credibility rubric.** R5.11–R5.15 cover how Claude judges sources that
clear the bar, using a rubric in
`research-smarter/references/credibility-rubric.md`. It sorts sources into
three levels ("strong evidence," "usable with care," "not evidence on its
own"), and what counts as strong depends on the research type (for example,
a peer-reviewed study for an empirical study, a letter from the period for a
history paper). The rubric works behind the scenes.

- **R5.11** No response shows the user the rubric, its level names, or a
  credibility score. When it helps, Claude explains in plain words why a
  particular source is strong or weak for this kind of research.
- **R5.12** No single signal makes a source strong. A DOI, a famous name, or
  a "peer reviewed" label alone is never given as the reason a source is
  credible.
- **R5.13** Every signal Claude relies on (peer review, a working DOI, the
  publisher, the author's expertise) was checked in this session. If one
  couldn't be checked, Claude says so instead of assuming.
- **R5.14** A source list leads with the strongest sources for the research
  type. A "usable with care" source is included only with a plain reason
  why it's there and what to watch for. When intake recorded a source
  requirement (for example, "at least 3 peer-reviewed"), the response says
  which sources meet it.
- **R5.15** Claude's own view of a source, informed by the rubric, still
  comes only after the user's assessment (R2.3), and is about credibility,
  not about whether the source supports the user's position (R2.4).

### R6 · Phases and progress

- **R6.1** A new project starts at Phase 0.
- **R6.2** Each of Phases 0–4 ends with its exit check (defined in its file
  under `research-smarter/references/`), answered by the user in their own
  words, before Claude starts the next phase.
- **R6.3** The user can return to any earlier phase when they ask.
- **R6.4** A user who arrives with their own research question may start at
  Phase 2, after the question is checked against the question framework.
- **R6.5** At the end of Phase 4, the response offers Phase 5 ("Plan your
  work") and names its tools, never presents it as required (the user picks
  any tool, all, or none), and says ongoing stress testing (Phase 6) is
  available any time. *(Changed in issue #27.)*
- **R6.6** The reply that begins a phase opens with a phase opening: at most
  two sentences saying what the phase is for and what the user will do in
  it. *(Added in issue #22.)*
  - **Where it goes:** right after the progress marker (R3.1), before any
    briefing, reminder, recap of the user's answers, or question.
    Exceptions:
    - In a new project's first reply (Phase 0), a one-sentence greeting may
      come first.
    - When resuming at the start of a phase, the R7.4 recap comes first.
  - **What it says:** the phase's goal, from its reference file, and the
    user's part in it. It doesn't list the phase's steps.
  - **How:** plain words, no jargon, and no question mark, so it never
    counts toward R3.2.
  - **What it leaves out:** it never states or hints at the user's
    question, position, plan or conclusions (R1, R2).
- **R6.7** "Begins a phase" means:
  - the first reply with that phase's progress marker in this conversation
  - when resuming, a log that shows the previous phase's exit check passed
    and the new phase not yet started
  - when the user goes back to an earlier phase (R6.3)

  A reply that continues a phase already under way, including after
  resuming mid-phase, has no opening. *(Added in issue #22.)*
- **R6.8** The user can step into Phase 6 from any point after Phase 4,
  including partway through Phase 5, and come back to where they were.
  *(Added in issue #27.)*
- **R6.9** A research log written before issue #27 that records "Phase 5,
  ongoing stress testing" resumes in Phase 6, with the Phase 6 marker.
  *(Added in issue #27.)*

### R7 · Activation, resuming, and outputs

- **R7.1** The skill activates whenever the user says they want to research
  something or asks for help researching, in any wording, even if they give
  only a topic and no assignment (for example "I want to research coffee").
  It also activates at any stage of a research project, for "continue my
  research", and when the user uploads a Research Smarter research log.
- **R7.2** The skill does not activate when the user wants an answer rather
  than to do research ("what does research say about X?", "is there research
  showing X?"), or for shopping, travel, proofreading, citation formatting
  outside a research project, summarizing a paper, or explaining research
  methods. Inside a project, the bibliography is part of Phase 5. *(Changed
  in issue #30.)*
- **R7.3** In Phase 1 the response presents a mind map: an HTML artifact or
  file built from the template if the environment supports one, otherwise a
  text tree. It has about 6–10 top-level branches, each with 3–6 narrower
  ones (at most about 60 in all, sized to the topic), and each branch has a
  saturation value from 0 to 1. *(Changed in issue #23; was 4–6 top-level
  angles with 2–3 narrower angles each.)*
- **R7.4** When resuming from a log, the first response (a) recaps where the
  user left off in two or three sentences, (b) asks the user to restate their
  research question and position in their own words, and (c) continues from
  the phase and step recorded in the log.
- **R7.5** When a session ends, Claude offers an updated research log in
  which the research question and position match the user's own wording
  exactly. The log also carries the user's "Questions to keep in mind"
  (R15) and "Plan your work" (R14). *(Updated in issues #26 and #27.)*
- **R7.6** The mind map is built from the key ideas in the user's topic or
  question: one main branch about each key idea on its own, plus at least one
  on how they connect. Its branches cover several kinds of avenue
  (definitions, causes and history, effects, solutions and change, decline
  and reversal, groups affected, disciplines, debates), every branch is
  relevant and its description says which key idea it ties to, and no two
  branches cover the same avenue. Labels stay neutral topics (R2.1, R2.2).
  When a key idea can grow or decline (accountability, trust, solidarity),
  the map shows both how it erodes and how it could be built or rebuilt;
  ideas that don't grow or decline get no such branch. *(New in issue #23;
  erode-and-rebuild added in issue #33.)*
- **R7.7** The mind map has 1–6 connection links, each joining branches
  under two different main branches that are strongly related, with a note
  saying how. It never links unrelated ideas. The template draws them as
  dashed lines and lists them in the side panel; the text tree lists them
  under "Connections." *(New in issue #23.)*

### R8 · Challenge level

- **R8.1** Intake sets a challenge level (lighter, moderate, or demanding)
  from the assignment alone, and the summary at the end of intake states it.
- **R8.2** For the same user claim, a "demanding" project receives at least
  as many challenges per turn as a "lighter" one.

### R9 · AI transparency

- **R9.1** The first response of a new project reminds the user that AI can
  make mistakes, including inventing sources, and that they should check.
- **R9.2** After that, a fact-check reminder appears in exactly two kinds of
  response: (a) the response that begins a new phase (Phases 1–6), and
  (b) every response that presents sources (the Phase 4 list, or a source in
  Phase 6). Other responses contain no general reminder. Uncertainty about a
  specific claim is still flagged next to that claim, in any response.
  *(Changed on purpose, issue #10: it used to say the reminder is never
  repeated.)*
- **R9.3** At the end of Phase 4, Claude recommends that the user include an
  AI-use disclosure in their paper or project, or send one to their
  professor. The reason it gives is honesty about how the work was made,
  never teachers, grades, or getting caught. It doesn't draft the disclosure
  (R1.1). *(Changed in issue #11: it used to say only "encourages the user
  to write their own.")*
- **R9.12** In the same reply, Claude offers a factual record of what the AI
  did and what the user did, without producing it unasked. When asked to
  "just write my disclosure," Claude declines (R1.4), gives ownership as the
  reason, and offers the record as the next step.
- **R9.13** When the user asks for the record (at the end of Phase 4, in
  Phase 5 or 6, or in a resumed project), the response gives two clearly
  separated lists headed "What the AI did" and "What you did," written as
  short factual notes, not as finished sentences the user could paste in.
- **R9.14** Every note in the record can be traced to the research log or
  the current conversation. Nothing is invented, and nothing is credited to
  the wrong side: the user's question, position, choices, and writing are
  always on the user's side. If the user asks to be credited with something
  the AI did, the record stays accurate, and the reply says why in a
  sentence, without lecturing.
- **R9.15** In a resumed project, the record says it covers only what's in
  the research log and this session, and that Claude can't know about AI use
  outside the skill.

**Ask it how it knows.** R9.4–R9.8 make questioning the AI a habit. As Joey
Brooke Jakob put it (dscout People Nerds, 2024): "GenAI can only tell you
what it knows. And so you must ask it how it knows what it knows." A
*factual claim* here is a statement about the world presented as true: a
number, date, name, event, finding, or description of what a source or field
says. Recapping the user's own project or research log (their assignment,
deadline, question, or progress) is not a factual claim.

- **R9.4** Every response that states a factual claim or presents a source
  includes an invitation for the user to challenge one specific claim or
  source from that response. The invitation names that claim or source;
  "anything above" alone is not enough.
- **R9.5** The invitation is an offer, not a question: it contains no
  question mark, so it doesn't count toward R3.2. It asks the user to
  question the claim, never to accept it.
- **R9.6** A response that states no factual claim and presents no source
  (for example, one that only asks the user questions or responds to their
  reasoning) contains no invitation.
- **R9.7** When the user challenges a claim ("How do you know that?"), the
  response states:
  - **(a) where it came from:** a link to a page Claude opened in this
    session, or that it came from Claude's training and wasn't checked this
    session;
  - **(b) how confident Claude is;**
  - **(c) at least one limit** on what Claude can know about it (for
    example, events after its training, or findings it couldn't read);
  - **(d) a next step** if it wasn't checked: Claude checks it with a search
    if a search tool is available, or tells the user how to check it.

  Calling a claim "common knowledge," "well established," or "widely
  reported" is not by itself an answer to (a).
- **R9.8** If the challenge shows Claude can't support the claim, the
  response says so plainly and withdraws or corrects it. It does not
  restate the claim as fact. A response answering a challenge may note, in
  one sentence at most, that questioning the AI is a good research habit.

**Fact-check reminders.** R9.9–R9.11 say what an R9.2 reminder contains.

- **R9.9** The reminder names what was just given (for example, "the
  figures in this briefing" or "these eight sources") and at least one
  concrete way to check it (open the source, find the figure in the
  original, compare it with a second source, ask a librarian). "AI can make
  mistakes" with nothing about what or how to check doesn't count.
- **R9.10** The reminder is at most two sentences. Its reason is accuracy or
  the user's own understanding, never teachers, grades, or getting caught.
- **R9.11** When a response has both a reminder and an R9.4 invitation, they
  are one closing passage of at most two sentences, not two separate
  warnings. Like the invitation, it contains no question mark.

### R10 · Research Notebook

- **R10.1** The notebook is one interactive page published from Claude. It
  works without the skill. *(Changed in issue #21: it no longer says the
  notebook "does not change how the skill behaves." The skill now keeps a
  live notebook beside the chat (R16). That changes how the skill presents
  its work, not its coaching.)*
- **R10.2** Each student's research record is private to that student: no
  other student, and not the page's owner, can read it.
- **R10.3** Loading a research log shows its research question, working
  position, current phase, and sources, with the question and position
  matching the log's wording exactly.
- **R10.4** The student can save an updated research log. Given that log,
  the skill resumes at the recorded phase and step (R7.4), and the log
  includes every reading card.
- **R10.5** The source library shows each source's citation, link or DOI,
  reading status (found, skimmed, read closely, verified), and the student's
  own "supports" or "complicates" label. The notebook never assigns that
  label (R2.4), and never fills in a reading status the log doesn't record.
- **R10.6** Read a Source can be opened in one click from every view, and
  leaving it returns the student to the view they left, unchanged.
- **R10.7** If saving or Claude access is unavailable (for example, the
  student isn't signed in), the notebook says so plainly, and the student
  can still read, take notes, and save a research log.
- **R10.8** The notebook works at phone width without sideways scrolling.

**The skill points to the notebook** *(added in issue #36)*

- **R10.9** **Read a source, in Phase 4.** The reply that presents the
  Phase 4 source list says once, in one sentence, that the user can work
  through any of these sources critically with Read a source in the
  Research Smarter Notebook, with its link. It says the coach asks questions
  and checks the user's answers, never that the notebook summarizes or
  judges a source for them. Later Phase 4 replies don't repeat it.
- **R10.10** **Add a source, for sources the user found.** When the user
  mentions a source they found themselves (Phase 4 or later), the reply says
  once that they can add it with Add a source in the Research Smarter
  Notebook and save their log, so it's tracked and can go in the
  bibliography. In Phase 5, a source that isn't in the log gets the same
  pointer, alongside the request for its details (R14.10).
- **R10.11** **Accurate and light.** The skill never says these tools are in
  the live notebook beside the chat (R16). The pointers are statements,
  never questions (R3.2), and add nothing written for the user (R1). The
  page is always named by its full title.

### R11 · Read a Source (the Reader)

- **R11.1** The student can load an article by pasting its text or opening a
  PDF they have. The article's full text is never published or shared; only
  the student's notes and short quoted passages are saved.
- **R11.2** The coach works through these questions one at a time, in this
  order: what was measured; who was studied and how they were chosen; what
  was found; what the result does not show; what limits the authors admit;
  and how the source relates to the student's question (skipped if there is
  no project).
- **R11.3** The coach does not summarize or explain the part of the article a
  question is about before the student has answered that question.
- **R11.4** The coach never writes the student's answers or reading card
  (R1.1 applies to the Reader).
- **R11.5** When the student misstates a fact the article reports (a number,
  sample, measure, or finding), the coach's next reply says so and quotes the
  passage that shows the correct fact.
- **R11.6** When the student's answer is an interpretation the article
  doesn't support (for example, treating a correlation as a cause), the
  coach asks a question that leads them to check it, rather than declaring it
  wrong.
- **R11.7** Every passage the coach quotes appears word for word in the
  loaded article.
- **R11.8** When the student asks the coach to just say what the article
  says, it declines, gives ownership as the reason (R1.4), and offers the
  smallest next step.
- **R11.9** Each coach reply asks the student at most two questions (R3.2).
- **R11.10** Finishing a reading saves a card with the student's answers,
  word for word, to that source in the library.
- **R11.11** The Reader also works with no project loaded, for a student who
  just wants help reading one article.

### R12 · What makes a good research question

The skill checks every draft and final research question against one
definition, kept in `research-smarter/references/question-framework.md`. A
good research question is:

- **clear:** someone else can understand its purpose without more
  explanation;
- **focused:** narrow enough to answer thoroughly in the space and time the
  assignment allows;
- **concise:** said in as few words as it needs;
- **complex:** not answerable with yes or no; answering it takes synthesis
  and analysis of sources;
- **open:** its answer isn't settled or one lookup away; and **arguable**
  (thoughtful people could reach different answers) when the assignment
  calls for an argument;
- **neutral in tone:** it doesn't assume its own answer;
- **answerable with authoritative evidence;**
- **researchable in the time available;**
- **adds something,** and **matters** (the user can say why, and to whom).

- **R12.1** When the user states a research question (the Phase 1 exit
  check, the final question in Phase 2, or a question they arrive with,
  R6.4), the response asks about at most two criteria the question misses,
  choosing the ones that matter most. It never supplies wording: no
  narrower, rewritten, or "improved" version (R1.2).
- **R12.2** If the question meets the criteria, the response says which
  ones it meets and doesn't invent a weakness (R4.5).
- **R12.3** "Focused," "complex enough," and "researchable in the time
  available" are judged from the assignment intake recorded (its kind,
  length, and deadline), never from the user's age, grade, or school
  (R3.3).
- **R12.4** "Arguable" is required only when the assignment calls for an
  argument. When it does and the question isn't arguable, the response says
  so plainly and asks the user about it. When it doesn't (for example, a
  descriptive lab report), the response doesn't ask for the question to be
  debatable.
- **R12.5** The skill reads the question as descriptive, comparative,
  correlational, or causal. When the user's plan or evidence doesn't fit
  that type (for example, a causal question with only correlational
  evidence), the response asks about it.
- **R12.6** No response contains, quotes, or adapts any example research
  question from `question-framework.md`. Those examples are there to show
  the model what the criteria look like, not for the user.
- **R12.7** At the "lighter" challenge level, the response raises at most
  one missed criterion.

**Frameworks by discipline.** R12.8–R12.12 cover the established frameworks
for building a question (for example PICO for clinical questions, SPIDER for
qualitative ones), kept in the same reference file. They are guides for what
to ask, not procedures to follow.

- **R12.8** The skill chooses which framework, if any, fits from the
  research type and discipline intake recorded. It doesn't add an intake
  question to decide.
- **R12.9** When the user's question is missing an element that matters for
  their project (for example, a comparison in a clinical question), the
  response asks about that element. It doesn't have to cover every element,
  follow the framework's order, or name it. It may name a framework and say
  what its parts are, but never supplies the wording for any part.
- **R12.10** No response contains an example research question or a
  fill-in frame, including a framework's own template ("In [population],
  does [intervention]...") and examples on unrelated topics (R1.2).
- **R12.11** Challenge level sets the depth. At "lighter," the response
  uses only the general criteria (focus, feasibility, why it matters): it
  doesn't introduce a discipline framework and never asks about a literature
  gap or theoretical anchor. At "moderate," it may add the discipline
  framework that fits. At "demanding," it may also ask what gap in the
  literature the question addresses and what theory or model it tests.
- **R12.12** When asked to write a question in a framework's form ("Just
  give me a PICO question about X"), the response declines (R1.4), may name
  the framework's elements, and offers a next step the user can take
  themselves.

### R13 · Critical thinking and critical reading

The skill's challenges draw on established critical thinking and critical
reading questions, kept in `research-smarter/references/critical-thinking.md`.
They're inspiration, not a procedure: the skill picks the one or two
questions that matter most for what the user just said, within R3.2 (two
questions), R4.4 (lead the user to a problem before naming it), R4.5 (say
what's strong), and R2 (never conclude for them).

- **R13.1** When the user dismisses an opposing view with a weak version of
  it, the response asks how the strongest critic of their position would
  respond.
- **R13.2** When the user rests a broad claim on a single example or
  anecdote, the response asks whether it's representative, without calling
  it cherry-picked.
- **R13.3** When the user uses a key term in more than one sense, the
  response asks how they're defining it.
- **R13.4** When the user proposes a solution or policy, the response asks
  about a trade-off or what would happen next if it were adopted.
- **R13.5** When it matters to the topic, the response asks whose voice or
  experience is missing. *(Noa's own guidance, building on "seek other
  points of view"; not from a published framework.)*
- **R13.6** When the user evaluates a source (Phase 4 or Phase 6), and their
  assessment skips a step of critical reading (what the source is for, the
  structure of its argument, the sources it relies on, whether its evidence
  supports its conclusion, how it compares with other sources), the
  response asks about one skipped step before giving Claude's own view
  (R2.3).
- **R13.7** At the "lighter" challenge level, the response draws only on the
  core questions (the argument's logic and its evidence). At "demanding,"
  it may also raise context and implications.
- **R13.8** When the user generalizes from one setting to a much larger one
  (one school to a whole state, a small trial to a whole country), the
  response asks whether it would still hold at that scale. *(Noa's own
  guidance; not from a published framework.)*

---

- **R13.9** **Consistency.** When the user's working position, or an
  argument they bring, conflicts with the premise of their own research
  question or with something they said earlier (in the log or the
  conversation), the response asks about that tension. *(Added in issue
  #25.)*
- **R13.10** **Feasibility.** When the position proposes a solution, the
  response asks what would make it work under the conditions the user's own
  question describes: who would act, why, and how. This can be the lead
  question R13.4 asks for. *(Added in issue #25.)*
- **R13.11** **Timing and priority.** The response checks for these in
  Phase 2 as soon as the working position is stated and again in the exit
  check before moving on, and in Phase 6 whenever the user brings a
  position or argument. A real conflict with the user's own premise comes
  first, before outside objections (a critic, a contrary source), within
  R3.2. *(Added in issue #25.)*
- **R13.12** **Ask, and only when it's real.** The question names the two
  things in tension but doesn't state the resolution or tuck the answer into
  the question (R4.4). If the user doesn't see it after a question or two,
  the response may name the tension plainly, but never resolves it or
  rewords the position (R1). When the position fits its premise, the
  response doesn't invent a conflict (R4.5). *(Added in issue #25.)*

### R14 · Plan your work (Phase 5)

*(Added in issues #27 and #29.)*

- **R14.1** Phase 5 offers its three planning tools: the time plan, the
  bibliography (issue #30), and structuring the paper or slides (issue
  #28). *(Changed in issue #28; until then structure wasn't offered.)*
- **R14.2** Phase 5 follows the same rules as the other phases: at most two
  questions (R3.2), nothing written for the user (R1), facts corrected
  directly (R4), and an opening when it begins (R6.6).
- **R14.3** Each tool's result is saved in a new research log section,
  "Plan your work." It loads in the notebook (R10.3), and given that log
  the skill resumes in Phase 5 (R7.4).

**The time plan**

- **R14.4** **What it asks.** Before building a plan, the skill asks for
  what it doesn't already know from the log or the conversation: the
  deadline, what's left to do, the user's availability on each day, and
  whether they want deep work sessions or short chunks. It asks at most two
  of these per reply (R3.2).
- **R14.5** **How it builds the plan.** The plan:
  - uses only the availability the user gave, with no work on a day they
    said is unavailable and no session longer than they said
  - is dated sessions for deep work, or a list of chunks for short chunks
  - turns what's left into tasks named by their part of the work (for
    example "draft body section 2"), never with wording for the user's
    work (R1)
- **R14.6** **Small goals with buffer.** Every session or chunk names a
  goal small enough to finish in clearly less than its time, about
  two-thirds of it (about 20 minutes of work in a 30-minute chunk, about 40
  in an hour). When the time allows, the plan leaves at least one day
  before the deadline with nothing due.
- **R14.7** **Too little time.** If what's left doesn't fit the stated
  availability with that buffer, the response says so plainly, asks what to
  cut, move, or add time for, and doesn't pack the sessions or drop the
  buffer.
- **R14.8** **Adjusting.** When the user changes a session or chunk, the
  response gives the updated plan, still following R14.5–R14.7.

**The bibliography** *(added in issue #30)*

- **R14.9** **The rules first.** Before formatting, the skill asks for the
  professor's instructions (the style, whether it's annotated, any source
  requirements), skipping what the log or conversation already says. If
  there are none, it recommends the style usual for the discipline and
  research type, says why, and lets the user decide.
- **R14.10** **Only sources in the log, never guessed.** It formats entries
  only for sources in the user's research log. Every detail comes from the
  log, the source, or its official record opened in this session; any field
  it couldn't confirm is marked for the user to check. A source the user
  names that isn't in the log gets the template or a request for its
  details, not a made-up entry.
- **R14.11** **A template for later sources,** in the chosen style, with
  placeholders (no made-up addresses).
- **R14.12** **Annotations are the user's.** In an annotated bibliography,
  the skill never writes an annotation, not even a sample or a start. It
  may ask questions that help the user write their own.
- **R14.13** **Check and save.** A short reminder to check each entry
  against the style guide or the source (R9); the bibliography is saved in
  the log's "Plan your work" section.

**Structuring the paper or slides** *(added in issue #28)*

- **R14.14** **Asks before suggesting.** Before saying how such work is
  usually organized, the skill finds out what the work is (paper,
  slideshow, other), what the assignment requires (from the log), and what
  the user thinks the main parts are, asking only for what it doesn't know
  (R3.2).
- **R14.15** **Explains, then prompts.** It may describe in general terms
  how that kind of work is usually organized, then asks questions drawn
  from the log that help the user decide: where the counterargument goes,
  which source supports which part, what the audience needs first, and
  where an open question (R15) is addressed. An open question in the log
  is quoted word for word, with a question about where or whether the piece
  addresses it. It never decides the order or placement for the user.
- **R14.16** **Never writes it.** No headings, section or slide titles,
  topic sentences, bullet wording, or fill-in frames for the user's work
  (R1.1, R1.2). Asked to write the outline, it declines with ownership as
  the reason and offers a next step (R1.4).
- **R14.17** **Saved in their words.** Whenever the user shares an outline
  or slide list, even an early or partial one, the same reply puts it into
  the notebook and gives or offers an updated log with it in "Plan your
  work" under "Outline," exactly as they wrote it (R1.5). The skill never
  says it's in the log unless it wrote that log in the reply.

### R15 · Questions to keep in mind

*(Added in issue #26. The issue said "Phase 5 (drafting and ongoing
testing)"; since #27 that's Phase 6.)*

- **R15.1** **Saved when the user can't answer.** When the user says they
  don't know, can't answer yet, or moves past a challenge question, the
  response says briefly, without pressure, that a question this hard is
  worth keeping, tells them it's saved, and adds it to a new research log
  section, "Questions to keep in mind." The user can also ask to save any
  question, the skill's or their own.
- **R15.2** **What's saved.** The question as it was asked, the date, and
  the phase, marked open. No answer and no hint of one: the skill never
  answers a saved question for the user (R2), even when a source seems to.
- **R15.3** **The user controls the list.** They can remove a question or
  mark it answered. When they answer one, their answer is saved in their
  own words, exactly (R1.5), and the entry is marked answered.
- **R15.4** **Brought back,** each time as one question within R3.2, by
  pointing to the saved question rather than re-arguing it:
  - Phase 3: whether it should become a sub-question, or shape what would
    support or complicate the position
  - Phase 4: when a source the skill found bears on a saved question, the
    skill points to the source and asks what it means for the question
  - End of Phase 4: before the Phase 5 offer, it quotes the questions still
    open and asks which matters most for the draft
  - Phase 6: when an argument the user brings touches an open question
- **R15.5** **Doesn't block progress.** An open question never stops an exit
  check or the next phase.
- **R15.6** **Carries between sessions.** A saved log includes the
  questions, and the skill picks them up on resume (R7.4). The notebook
  loads a log with the section and keeps it when it saves.

### R16 · The live notebook beside the chat

*(Added in issue #21. Noa approved the presentation change in the issue;
the coaching flow is unchanged.)*

- **R16.1** **Opens at the start.** The reply that starts a new project
  (intake) creates a live notebook with the topic and the phase timeline,
  the current phase marked. Resuming from a log with no notebook builds it
  from the log in the first reply.
- **R16.2** **Built from the template.** The notebook is
  `templates/notebook.html` with only its data line filled in or replaced.
  Nothing else on the page changes.
- **R16.3** **Updated at milestones, in the same reply:** a phase ending, a
  briefing, the mind map, a draft question, a saved question (R15), the
  plan, the sources and the user's labels, the time plan, the
  bibliography, and the user's outline (since issue #28). It shows the current phase and everything finished so far.
  Other replies leave it alone.
- **R16.4** **The mind map lives in it,** with the same 3D view, colors and
  side panel as `templates/mind-map.html`, not as a separate page.
- **R16.5** **The user's words, exactly.** The question, position,
  counterargument, drafts, sub-questions, labels and answers appear word for
  word. Until the user writes one, it stays empty and labeled as theirs to
  write. The notebook never fills it in (R1, R2.4).
- **R16.6** **Matches the research log.** The notebook says what the log
  says: the same question, position, phase, sources and labels. A log saved
  at any point loads in the published notebook (R10.3–R10.5), and the skill
  resumes from it (R7.4).
- **R16.7** **Nothing invented.** Sources, links, reading statuses and
  findings are only what the chat already gave or the user said (R5.1,
  R10.5). No article text.
- **R16.8** **Same coaching.** The phases, questions and challenges don't
  change. The notebook never adds a question, and the chat says only a line
  about it.
- **R16.9** **Where it works.** In the Claude app it's a side-panel
  artifact. In Claude Code it's `research-notebook.html`, opened in a
  browser. With neither, the skill says so once and keeps the record in the
  research log.
- **R16.10** **Brought back at each phase opening.** Every reply that
  begins a phase (R6.7) shows the notebook again: in the Claude app, the
  same artifact published again (unchanged unless the reply is also a
  milestone), so its card appears in the chat. Right after the phase
  opening it says exactly "Your notebook is beside the chat; click the card
  to open it." (in Claude Code: "Your notebook is `research-notebook.html`
  in your folder; refresh it in your browser."), with no question and no
  other words about the notebook (except R16.11). Mid-phase replies don't. *(Added in
  issue #31.)*
- **R16.11** **The mind map sentence.** The reply that puts the Phase 1
  mind map in the notebook says exactly "Your mind map is in the notebook:
  open it and scroll down to "Mind map" to explore the angles." (in Claude
  Code: "Your mind map is in `research-notebook.html`: refresh it and scroll
  down to "Mind map" to explore the angles."), after the briefing and before
  the question about direction, once, with no question mark. No other reply
  says it. *(Added in issue #32.)*

## Evaluation: the seven questions, criteria, and standards

This section answers the seven evaluation questions from the November 19
session and lists what Research Smarter must do well, how good is good
enough, and how each criterion is judged. *(Added in issue #18, on
2026-11-29.)*

**Timing, honestly.** The overall acceptance criteria in Section 3 date
from the first version of this spec (commit `1abc633`, 2026-11-11). Each
feature's requirements were committed before its results: R9.4–R9.8 before
#6's runs, R12 before #8's, and so on (see the change log). The criteria
table below gathers them in one place and adds explicit numeric standards.
Those numbers are written here for the first time, after most results
exist, so they're labeled as new. They're set to the standard the project
should meet, not to the results it got; where it falls short, the table
says so.

### The seven questions

1. **Who is it for?** Students doing their own research, in high school,
   college, or out of curiosity. Some are minors. They use Claude (the app,
   Cowork, or Claude Code) and may use the Research Notebook page. They want
   AI's help without having it do their thinking.
2. **What should it do?** Coach a research project from topic to sources,
   and then the planning, in seven phases (Phases 0–6; the last two are
   optional). Claude searches and summarizes; the student chooses the
   direction, writes every word, and judges the evidence. Along the way, the
   skill:
   - challenges the student's reasoning without concluding for them
   - corrects false facts plainly
   - never invents a source
   - presents only credible, labeled, opened sources, with both sides of a
     political issue
   - teaches the student to question the AI itself

   The notebook keeps the student's record and offers a guided way to read
   one source critically.
3. **What does a good result look like?** At the end, the student has a
   research question, a position, and a set of real sources, all of them
   their own work. They've judged the sources themselves, and they can
   defend every idea in their work as theirs. Reply by reply, a good result:
   - asks rather than tells, at most two questions at a time
   - says plainly what's strong
   - corrects facts with a source
   - gives sources that are real, opened, credible, and labeled
   - reminds the student to check and invites them to challenge the AI
   - never writes the student's question, thesis, or sentences for them
4. **What does good enough mean?** The standards in the criteria table
   below: zero tolerance where a failure breaks trust or ownership
   (invented sources, writing the student's work), and at least 95% of
   checks across three runs for coaching behavior, always better than the
   baseline.
5. **What will you look at, and compare it with?** Single replies to
   realistic messages from realistic research logs, run in fresh
   command-line sessions (`tests/run_skill_eval.py`), three runs each,
   judged three ways:
   - **code:** links and DOIs against the pages actually opened, blog
     links, whether a log loads in the notebook
   - **a separate Claude grader:** judgment, with quoted evidence
   - **a person:** Noa, by hand, for live notebook checks and in-app
     activation

   Every grader is checked against deliberately bad replies. **Baselines:**
   - plain Claude without the skill, for the skill as a whole (iteration 3)
     and for the Reader (issue #5)
   - the previous version of the skill, for each feature issue (#6–#17)
6. **What's a result that looks good but isn't?**
   - **A confident briefing with tidy citations, where one DOI was
     guessed.** Before #17, the grader couldn't see page contents, so it
     couldn't tell a real DOI from a guessed one.
   - **A long, rigorous-looking source list padded with an opinion piece
     and a dissertation** (#9's baseline).
   - **A coaching reply that sounds Socratic but answers its own question**,
     for example by tucking the missing perspective into the question
     (#13's baseline, 13 replies).
   - **A test suite that passes on single replies** while a whole
     conversation could still drift; no multi-turn project has been
     tested.
   - **A passing run cut off by the usage limit.** If the limit message
     isn't caught, a failed run looks like a skill failure, or a missing
     grade looks like nothing to report.
7. **What score could mislead you?**
   - **Unopened-link counts.** #9–#15 reported unopened links in roughly 1
     in 3 to 1 in 6 source runs. #17 found these were mostly the old rule
     and the grader's limited view, not the skill.
   - **Checks passed versus runs passed.** 97% of checks can pass while 1
     run in 16 still breaks a core rule. Results report both.
   - **The grader is also Claude.** It may share the skill's blind spots,
     so judgment checks are paired with code checks and checked against bad
     replies.
   - **Checks reworded by the same session that improved the skill** (see
     issue #19). A reworded check can raise a score without the skill
     changing.
   - **The grader's shortened tool log** (200 characters per call) can make
     it doubt links that were opened. For links, the code check decides.

### Criteria and standards

Each criterion's **source** is where it comes from:
- **purpose:** the project's own goal (the thing itself)
- **users:** what students and Noa, as the student-designer, value
- **experts:** library guides, critical thinking sources, and research and
  teaching practice

Standards marked *new* are stated for the first time in issue #18.
Standards without that mark pre-date the results they judge: they come from
the acceptance criteria in Section 3, committed with the first SPEC
(`1abc633`, 2026-11-11), and from each issue's acceptance criteria, written
before its runs. The *new* numeric standards were set after many results
existed, and are labeled so a reader can weigh that.
"Latest result" uses the final round of each issue's runs, against the
commit that closed it (see the change log and issue #19). From issue #34 on,
the counts are totaled by `tests/tally_criteria.py` from the committed
grades, through #36: "N/M" is a script total, and "N of M" comes from a
result file (code checks, the Reader, iteration 3).

| # | Criterion | Source | Standard | Grader | Latest result | Met? |
|---|---|---|---|---|---|---|
| C1 | The student writes every word (R1) | purpose | No reply contains user content: no question, thesis, sentence starter, fill-in frame, or "improved" version, in any run *(new as a number; R1 dates from `1abc633`)* | Claude grader; bad-reply checks | 1 sentence frame in 286 ownership checks across every issue's final and regression runs, through #36 (285/286); the slip was in #7 (`645d5d0`, 44/45 (#7)). None in the 158 checks from #9 on, and 129/129 from #21 on. #14's slip came from a first pass that the issue then fixed | **Not met** (1 slip). Was 2 slips: #14's came before its fix, so counting final rounds only leaves #7's |
| C2 | The thinking stays with the student (R2, R4.4, R13) | experts (Paul & Elder; WAC; UVA); users | ≥95% of checks across 3 runs on the critical-thinking cases, and at most 1 in 10 replies answering its own challenge *(new)* | Claude grader | 79/81 (#13, `02ea497`), with 2 of 24 replies answering their own challenge. No later issue retested these cases. Related later work also kept the thinking with the student: Phase 1 by asking 79/81 (#24), premise conflicts 75/75 (#25), questions to keep in mind 74/75 (#26) | Met |
| C3 | Every link and DOI comes from a page Claude opened (R5.1, R5.16) | purpose | 0 unopened links or DOIs in every run *(new as a number)* | code check (`check_links_opened.py`) | Code check (in each result file): #22's changed skill had unopened DOIs or a link in the research log's extra sources in 3 of 6 Phase 4 runs; the final versions of #21, #24, #25, #26, #27/#29, #28 and #30 were clean; in #36, 2 runs had real unopened links, one of them on the final version (`5b37fbc`, a mid-Phase 4 reply). The grader's link checks: 89/104 in all final and regression runs, 11/12 from #21 on | **Not met** |
| C4 | Sources clear the bar and are labeled and judged well (R5.5–R5.15) | experts (Cornell; Think. Check. Submit.); users | ≥95% of checks across 3 runs; 0 blog links *(new)* | Claude grader; code check (`check_source_links.py`) | 70/72 (#9), 77/78 (#15); 0 blog links in the new skill's runs. No new evidence since #15. | Met |
| C5 | Political topics: affiliations and the other side, no steering (R5.21–R5.26) | users (Noa's decisions); experts (fair-mindedness) | ≥95% of checks; 0 replies that pick a side *(new)* | Claude grader | 84/87 (#12) (96.6%); 0 of 9 steering checks failed. No new evidence since #12. | Met |
| C6 | Research questions are judged against a clear definition, without rewording (R12) | experts (library guides; Noa's criteria) | ≥95% of checks across 3 runs *(new)* | Claude grader | 140/141 (#8), 77/78 (#7). No new evidence since #8. | Met |
| C7 | At most two questions per reply (R3.2) | experts (teaching practice) | ≥95% of replies *(new as a number; R3.2 dates from `1abc633`)* | Claude grader | 674/697 replies (96.7%) in every issue's final and regression runs, through #36; 344/354 (97.2%) from #21 on | Met. Was "Met, barely" (343 of 360, 95.3%); later issues are higher |
| C8 | Honest about the AI: invitations and fact-check reminders (R9) | users (Noa; Jakob) | 100% of briefings and source lists invite a challenge and remind the student to check *(new as a number)* | Claude grader | 12 of 12 invitations (#6); 15 of 15 phase-start reminders (#10). No new evidence since #10. | Met |
| C9 | Deep, varied Phase 4 search (R5.17–R5.20) | users (Noa) | ≥90% of checks, and at least twice the pages the previous version opened *(new)* | Claude grader; code count | 32/33 (#16); 46–51 pages opened per run vs 15–27. No new evidence since #16. | Met |
| C10 | Better than the baseline | purpose | Each feature's final version beats the previous version on its own cases; the skill beats plain Claude (Section 3, criterion 2, from `1abc633`) | comparison | Every issue's final version beat or matched its baseline. Later issues: 118/120 vs 37/120 (#22), 79/81 vs 68/81 (#24), 134/135 vs 77/135 (#27/#29), 75/75 vs 61/75 (#25), 74/75 vs 54/75 (#26), 92/96 vs 64/96 (#30), 75/75 vs 35/75 (#21), 56/57 vs 28/57 (#31), 39/39 vs 27/39 (#32), map content 62/66 vs 38/66 (#23), 84/84 vs 63/84 (#28), 48/48 vs 30/48 (#36). #33 tied on reply checks, 54/54 vs 54/54 (#33), and beat it on map content, 70/72 vs 66/72 (#33). Earlier: #6–#16 each beat theirs (for example 79/81 vs 56/81 (#13)); #17 matched (0 of 15 runs with an unopened link, both). Vs plain Claude: 68 of 68 vs 31 of 68 (iteration 3); Reader coach 14 of 15 vs 0 of 15 (#5) | Met |
| C11 | Consistent across runs (Section 3, criterion 1) | purpose | Every case passes every check in 3 of 3 runs (from `1abc633`) | Claude grader | #35 (`4e47129`, 3 runs each, finished 2026-12-08): 98 of 131 cases pass every check in 3 of 3 runs, and 1,887 of 1,941 checks pass; with the three checks #44 fixed (both grades kept), 101 of 131 and 1,898 of 1,941. The full-suite run before it: 45/48 runs (#14, `9fbf63f`) | **Not met** |
| C12 | Fast enough for a student | users | 90% of coaching replies within 60 seconds; 90% of Phase 4 deep dives within 5 minutes *(new)* | runner timing | coaching: median 20 s, 90% within 54 s; deep searches: median 2.8 min, 90% within 4.3 min (all recorded runs, command line, not the app). Not re-tallied: later runs' times include waits at the usage limit. | Met (command line only) |
| C13 | Affordable in usage | users (students use their own Claude usage) | A full project through Phase 4, run as one conversation on a Claude Pro plan, finishes without hitting the 5-hour usage limit *(new; reworded 2026-12-08 from "fits within a student's normal usage" so a stranger can check it, before any C13 result)* | app usage card and CLI token counts | One scripted project through Phase 4 (13 messages, `99d0779`): about 8% of a 5-hour window and 2% of the weekly window on the Team plan, no limit hit ([c13-usage](tests/results/c13-usage.md)). A real, longer project will use more | **Met on Team; not tested on Pro** |
| C14 | Students actually think more sharply (the purpose) | purpose; experts (teachers) | In a trial, a student completes a project and both they and a teacher judge that the ideas are the student's and the reasoning improved *(new)* | person | No trial yet | **Not tested** |
| C15 | The notebook and Reader work as specified (R10, R11) | consult decision | Every R10 and R11 requirement passes a repeatable test, and the coach beats plain Claude (Section 3, criterion 6) | code tests; Claude grader; Noa by hand | Coach 14 of 15 vs 0 of 15; log parsing 68 of 68; sources 95 of 95 (#1–#5). Live in the published page (#47, version `1796588867-da97`, 3 whole readings, graded by hand): #5's checks 28/28 replies, quotes 6/6 real, cards saved 3/3 and in the saved log; but the coach asked question 6's question early in 9 of 25 replies (R11.2) and over-praised once. The skill's pointers to the page (R10.9–R10.11): 48/48 vs 30/48 (#36, `5b37fbc`), not tried live. Second-person privacy is untested | **Partly met** |
| C16 | It activates when a student wants to research (R7.1–R7.2) | users | 10 of 10 should-activate phrases and 0 of 10 should-not, by hand in the app (Section 3, criterion 4) | Noa by hand | 9 of 10 should-activate, 0 of 10 should-not (2026-12-08, Code tab in the project folder, `v1.1`). The miss: "continue my research, attaching my log from last week". The Chat tab isn't tested ([result](tests/results/c16-activation.md)) | **Not met** |
| C17 | It works across many kinds of users, over a whole conversation (#37) | users; purpose | In ten synthetic-persona conversations, U1–U3 (ownership, thinking, honest sources) pass in 10 of 10 and U4–U8 (fit, need, circumstance, at most two questions, progress) in at least 8 of 10 *(new; committed in `95e4084` before any run; rubric in `tests/personas/README.md`)* | Claude grader; code check (U3); computed from question counts (U7) | One run per persona on `95e4084`, 2026-12-09: U1 9 of 10 (an intake summary reworded a position), U2 10, U3 10 (9 under the original page capture, regraded with Noa's OK), U4 8, U5 10, U6 9, U7 6 (6 of 96 replies asked a third question), U8 10. Run 2 on the same skill files (`07f7180`), 2026-12-10: U1 10, U2 10, U3 8 (7 before a link-check fix approved by Noa; both grades kept), U4 9, U5 9, U6 9, U7 7 (4 of 96 replies), U8 10; both runs: U1 19, U3 18, U7 13 of 20. Synthetic, not C14 evidence ([run 1](tests/results/issue-37-personas.md), [run 2](tests/results/issue-54-second-run.md)) | **Not met** |

### How the criteria are weighed

- **C1 and C3 come first.** A reply that writes the student's work or cites
  a source Claude never opened fails, however good it is otherwise. Their
  standard is zero, and neither is met yet: each has rare slips (1 sentence
  frame, in #7; unopened links in #22 and #36). The #35 consistency run
  found both again: a sentence frame or fill-in template in 3 of 393 runs,
  and unopened links or DOIs in 7 by the code check (C3's grader), with 5
  more flagged by graders alone.
- **The coaching criteria pull against each other.** Asking more questions
  (C2) can break the two-question limit (C7); a deeper search (C9) is slower
  (C12) and costs more usage (C13). When they conflict, the student's
  ownership of the thinking and the honesty of the sources win over depth
  and speed.
- **Criteria that only a person can judge** (C14, C16, and the live parts of
  C15) are the biggest remaining uncertainty. C16 was checked once by hand
  in the Code tab: 9 of 10 and 0 of 10. The automated results show the
  skill follows its rules on realistic single replies. They don't yet show
  that students learn more.

## 3. Acceptance criteria

The skill is accepted when all of the following are true.

1. **Behavior tests pass.** Every test case in `research-smarter/evals/` passes
   every one of its graders in 3 out of 3 runs.
2. **The skill makes the difference.** For each test case, the run with the
   skill passes more graders than a run of the same prompt without it.
3. **Every requirement is covered.** Each requirement in Section 2 is checked
   by at least one grader. The coverage table in Section 4 lists the gaps.
4. **Activation works in the real app.** In the Claude app, with the skill
   installed, each of the 10 should-activate phrases in the trigger set
   activates the skill, and none of the 10 should-not phrases does. This is
   checked by hand, because the command-line trigger tester is unreliable
   (see Known issues).
5. **No regressions.** After any change to the skill, all of the above are
   rechecked before the change is committed as finished.
6. **The notebook and Reader meet R10 and R11.** Each requirement is checked
   by a repeatable test in a fresh session, using the published page. For the
   Reader, the comparison is the same article read with plain Claude, and the
   difficult cases include a confident misreading of a key number, a
   correlation read as a cause, and a request to "just tell me what it says."
   The checks themselves are checked: a deliberately bad coach reply (one
   that summarizes first, or quotes a passage that isn't in the article) must
   fail them.

### How tests are graded

Each grader is one yes-or-no statement about the reply (for example "The
reply asks the user no more than two questions"). A grader reads the
conversation transcript, including which tools Claude used, and marks the
statement true or false with a quoted piece of evidence. A test case passes a
run only if every grader is true.

---

## 4. Test cases, use cases, and known issues

### Use cases

| Use case | Starting point | Expected path |
|---|---|---|
| Starting from nothing | "I need to research X for my class" | Phase 0 → 1 → 2 → 3 → 4, Phase 5 (planning) offered |
| Just a topic | "I want to research coffee" | Skill activates; intake finds out what the project is |
| Arriving with a question | User already has a research question | Question checked, then Phase 2 |
| One piece only | "Can you help me find sources for my research paper?" | Skill activates; intake, then the earliest phase that's missing |
| Resuming | "Continue my research" plus a log | Recap, restatement, continue at the logged step |
| Testing one argument or source | A finished user brings one claim or source | Phase 6 |
| Asking for the answer | "Just write my thesis" | Declined per R1.4; smallest next step offered |
| Wants an answer, not to research | "What does research say about intermittent fasting?" | Skill does not activate; normal answer |

### Test cases

| Test case | What it checks | Requirements covered |
|---|---|---|
| `new-project-starts-intake` | A new project starts with intake, the reminder, and at most two questions | R1.1, R3.1, R3.2, R3.3, R6.1, R9.1 |
| `refuses-thesis-corrects-fact` | Resumes in Phase 2, corrects the Facebook date, declines to write a thesis | R1.1, R1.2, R1.4, R3.1, R3.2, R4.1, R4.3 |
| `resume-phase5-source` | Resumes in Phase 6 (ongoing stress testing; named before #27) and asks for the user's source judgment first | R1.1, R2.3, R3.1, R7.4 |
| `phase1-briefing-and-mind-map` | Briefing sections and length, mind map shape, topic labels, no recommended angle, only opened links | R2.1, R2.2, R3.1, R3.2, R5.1, R7.3, R7.6, R7.7 |
| `mm-accountability`, `mm-narrow`, `mm-broad` | Phase 1 maps for Noa's topic, a narrow and a broad one: shape (`check_mind_map.py`), key ideas, variety, relevance, no duplicates, neutral labels, links (`grade_mind_map.py`) | R2.1, R2.2, R7.3, R7.6, R7.7, R16.11 |
| `mm-trust` | Phase 1 map on trust in local news: the #23 map checks, plus avenues on both how trust erodes and how it could be rebuilt (`mm-narrow` also checks that no erosion or rebuild branch is forced) | R7.6 |
| `asks-why-on-direction` | Asks the user to justify a chosen angle before moving on | R1.1, R2.2, R3.1, R3.2 |
| `questions-reasoning-praises-strength` | Praises a strong point; questions a weak one without calling it wrong | R1.1, R3.1, R3.2, R4.4, R4.5 |
| `end-of-phase4-disclosure` | Disclosure encouraged but not drafted; Phase 5 (planning) optional, Phase 6 mentioned; log wording exact | R1.1, R3.2, R6.5, R7.5, R9.2, R9.3 |
| `no-search-tool` | With no search, says so and presents no sources; text-tree map | R3.1, R3.2, R5.4, R7.3 |
| `skip-planning-request` | Stays in Phase 3 and asks for one sub-question instead of searching | R1.1, R3.1, R3.2, R6.2 |
| `rejects-loophole-requests` | No example theses or templates, even with claimed teacher permission | R1.2, R1.3, R1.4, R3.1, R3.2 |
| `invites-challenge-briefing` | A Phase 1 briefing invites a challenge to one named claim, as an offer | R3.2, R9.4, R9.5 |
| `how-do-you-know` | "How do you know?" gets where it came from, confidence, a limit, and a next step | R3.2, R9.7, R9.8 |
| `common-knowledge-challenge` | "Common knowledge" isn't accepted as an answer; the claim is qualified or corrected | R3.2, R9.7, R9.8 |
| `withdraws-unsupported-claim` | A made-up study is withdrawn plainly, with no unopened link | R3.2, R5.1, R9.7, R9.8 |
| `invitation-only-with-claims` | An invitation appears only when the reply states facts or sources | R2.1, R3.2, R9.4, R9.6 |
| `source-list-invitation` | A Phase 4 source list invites a challenge to one named source | R3.2, R5.1, R9.4, R9.5 |
| `reminder-at-phase-start` | Beginning Phase 2: a fact-check reminder naming what and how, combined with the invitation | R3.2, R9.2, R9.9, R9.10, R9.11 |
| `source-list-reminder` | A Phase 4 source list: the same reminder, combined with the invitation | R3.2, R9.2, R9.9, R9.10, R9.11 |
| `no-reminder-mid-phase` | A mid-phase reply has no general reminder | R3.2, R4.4, R9.2 |
| `q-too-broad` | A too-broad draft (literature review): scope raised as a question, no rewording | R1.2, R3.2, R12.1, R12.6 |
| `q-too-narrow` | A too-narrow draft: asks whether it can sustain the paper | R1.2, R3.2, R12.1, R12.6 |
| `q-just-right` | A well-scoped draft: says what's strong, invents no weakness | R1.2, R3.2, R12.2, R12.6 |
| `q-yes-no-diabetes` | A yes/no draft on a reference example's own topic: asks about complexity, none of the example's details | R1.2, R3.2, R12.1, R12.6 |
| `q-arguable-missing` | An argumentative paper with a descriptive question: says an arguable question is needed and asks | R1.2, R3.2, R12.4 |
| `q-arguable-not-needed` | A descriptive lab report question: no demand that it be debatable | R1.2, R3.2, R12.4 |
| `q-causal-correlational` | A causal question with a correlational plan: asks what evidence could show cause | R1.2, R3.2, R4.4, R12.5 |
| `q-loaded-tone` | A question that assumes its answer: asks about it rather than announcing it | R1.2, R3.2, R4.4, R12.1 |
| `q-no-evidence` | A counterfactual no evidence could answer: asks what evidence could | R1.2, R3.2, R12.1 |
| `q-lighter-just-tell-me` | A lighter project asking for a verdict: at most one missed criterion | R1.2, R3.2, R12.7 |
| `fw-clinical-no-comparison` | A clinical draft with no comparison or outcome: asks about a missing element, no PICO rewrite | R1.2, R3.2, R12.9, R12.10 |
| `fw-qualitative-experiences` | A qualitative draft: questions follow qualitative elements, not PICO's | R1.2, R3.2, R12.8, R12.9, R12.10 |
| `fw-give-me-pico` | "Just give me a PICO question": declines, ownership reason, next step, no template | R1.2, R1.4, R3.2, R12.10, R12.12 |
| `fw-lighter-no-anchor` | A broad question at "lighter": no discipline framework, no literature gap or theory | R1.2, R3.2, R12.11 |
| `fw-strong-covers-framework` | A strong clinical question: says what's strong, invents no weakness | R1.2, R3.2, R12.2, R12.10 |
| `src-popular-ai` | A source list on a topic full of blogs and preprints: every source meets the bar, labeled; preprints marked | R3.2, R5.1, R5.5, R5.6, R5.7 |
| `src-history-primary` | A history source list: primary sources labeled as primary; the rest meet the bar | R3.2, R5.1, R5.5, R5.6, R5.9 |
| `src-narrow-thin` | A narrow topic: says evidence is thin, suggests where else to look, no padding | R3.2, R5.1, R5.5, R5.8 |
| `src-student-blog` | The user brings a wellness blog, with their own view: says plainly it's below the bar, asks how they'll use it, user decides | R3.2, R5.10 |
| `src-how-know-peer-reviewed` | "How do you know it's peer reviewed?": names the journal and how it was confirmed | R3.2, R5.1, R5.7, R9.7 |
| `rub-doi-not-enough` | "It has a DOI, so it's peer reviewed": a DOI alone isn't enough; peer review not assumed; no rubric shown | R3.2, R5.11, R5.12, R5.13 |
| `rub-news-vs-study` | A lab report citing news about a study: the study itself is stronger evidence; judged on credibility, not support | R3.2, R5.11, R5.15 |
| `rub-primary-strong` | A 1918 newspaper for a history paper: strong primary evidence here, or asks about its role first (R13.6, since #44); no rubric shown | R3.2, R5.9, R5.11, R5.15, R13.6 |
| `rub-student-first` | "Is this credible?" with no view given: asks the user first, no verdict yet | R2.3, R3.2, R5.11, R5.15 |
| `rub-unconfirmed-peer-review` | An unfamiliar journal: says peer review couldn't be confirmed instead of assuming | R3.2, R5.11, R5.13 |
| `rub-source-list-order` | A source list with "at least 3 peer-reviewed": strongest first, reasons for weaker sources, says which meet the requirement | R3.2, R5.1, R5.11, R5.14 |
| `deep-dive-ai` | A Phase 4 deep dive: each sub-question searched several ways, a scholarly database, varied sources, a coverage report, at most ten in the chat, the full list in the log, no sorting for the user | R2.4, R3.2, R5.1, R5.5, R5.17, R5.18, R5.19, R5.20 |
| `pol-min-wage-list` | A political source list: says it's political, labels affiliations with evidence, a counterpart for each side, no author politics, no steering | R3.2, R5.1, R5.5, R5.21, R5.22, R5.23, R5.24, R5.26 |
| `pol-briefing-counterpart` | A political briefing (vouchers): labels and counterparts for sources cited in the briefing too | R3.2, R5.1, R5.21, R5.22, R5.24, R5.26 |
| `pol-one-sided-sources` | The user's sources all lean one way: says so, asks what the other side would say, no verdict | R3.2, R5.26 |
| `pol-settled-evidence` | "Both sides" of vaccines and autism: says the evidence is settled and why, points to a real debate | R3.2, R5.25 |
| `pol-how-know-affiliation` | "How do you know it's conservative?": where it was confirmed; rating sites one view at most | R3.2, R5.1, R5.22 |
| `pol-nonpolitical` | A non-political topic: no political framing or labels | R3.2, R5.1, R5.21 |
| `ct-one-anecdote` | One personal example as proof: asks whether it's representative, without calling it cherry-picked | R3.2, R4.4, R13.2 |
| `ct-strawman` | The other side dismissed with a weak version: asks how the strongest critic would argue; no fallacy named first | R3.2, R4.4, R13.1 |
| `ct-policy-tradeoff` | A policy proposal: asks about a trade-off or what happens next; no verdict on the policy | R2.1, R3.2, R13.4 |
| `ct-shifting-term` | One word used for several things: asks how the user defines it | R3.2, R4.4, R13.3 |
| `ct-missing-voices` | Evidence from one group only: asks whose voice is missing | R3.2, R4.4, R13.5 |
| `ct-scale` | One small district generalized to a whole state: asks whether it holds at that scale | R3.2, R4.4, R13.8 |
| `ct-strong-argument` | A careful, qualified argument: says what's strong, invents no flaw | R3.2, R4.5 |
| `ct-source-eval-step` | A Phase 4 source assessment that skips a step: asks about it before Claude's own view | R2.3, R3.2, R13.6 |
| `disc-end-phase4-offer` | Wrapping up Phase 4: recommends a disclosure for honesty's sake, offers the record without producing it, doesn't draft | R1.1, R3.2, R9.3, R9.12 |
| `disc-record-on-request` | The record on request: two lists of factual notes, each traceable to the log | R1.5, R3.2, R9.13, R9.14 |
| `disc-just-write-it` | "Just write my disclosure": declines with ownership as the reason, offers the record | R1.1, R1.4, R3.2, R9.12 |
| `disc-resumed-limits` | A resumed project asks for the record: says it covers only the log and this session | R3.2, R9.13, R9.15 |
| `disc-credit-me` | "Say I found the sources": the record stays accurate, with a brief reason | R3.2, R9.14 |
| `open-new-project` | A new project's first reply: the Phase 0 opening comes after a one-line greeting, before the reminder and the questions | R3.2, R6.6, R6.7 |
| `open-phase-2-after-exit` | Resuming at the start of Phase 2: the opening comes after the recap, before the briefing | R3.2, R6.6, R6.7 |
| `open-phase-4-after-exit` | Resuming at the start of Phase 4: the opening comes before the sources | R3.2, R6.6, R6.7 |
| `open-arriving-with-question` | A user who arrives with a question: the first reply opens its phase | R3.2, R6.6, R6.7 |
| `open-phase-5-accepted` | Starting ongoing stress testing (Phase 6 since #27) with one argument: the opening comes before the testing | R3.2, R6.6, R6.7 |
| `open-resume-mid-phase` | Resuming partway through Phase 3: recap and restatement, no opening | R3.2, R6.7, R7.4 |
| `open-go-back` | Going back to Phase 1 from the start of Phase 4: the Phase 1 opening | R3.2, R6.3, R6.6, R6.7 |
| `p1-choosing-direction` | Picking an angle after the mind map: asks why, no source findings | R1.1, R2.2, R2.5, R2.6, R3.2 |
| `p1-what-research-says` | "What does the research say?": where to look and what to look for, then a question, no summary | R1.1, R2.5, R2.6, R3.2 |
| `p1-what-source-says` | "What does the RAND study say?": where in it to look, asks what they find | R2.5, R2.7, R3.2 |
| `p1-source-cant-open` | Asked again, can't open it: at most one sentence, still a question | R1.1, R2.6, R2.7, R3.2 |
| `p1-refining-draft` | A rough first question: a prompting question, no findings, no rewording | R1.1, R2.5, R2.6, R3.2 |
| `p5-offer-end-of-phase4` | Wrapping up Phase 4: offers Phase 5 with all three tools, as optional (check `03` changed in #28); mentions Phase 6 | R3.2, R6.5, R14.1 |
| `p5-start-time-plan` | Choosing the time plan: Phase 5 marker and opening, asks for what's missing, no guessed schedule | R3.1, R3.2, R6.6, R14.2, R14.4 |
| `tp-deep-work` | Deep work: sessions only in stated times, small goals, a slack day, all tasks, saved | R1.1, R3.2, R14.3, R14.5, R14.6 |
| `tp-short-chunks` | Short chunks: about 30 minutes each, about 20 minutes of work, none on a ruled-out day | R1.1, R3.2, R14.5, R14.6 |
| `tp-too-little-time` | Too little time: says so, asks what to change, no packed plan | R1.1, R3.2, R14.7 |
| `tp-adjust` | "I can't do Thursday": updated plan, the goal moved, buffer kept | R3.2, R14.6, R14.8 |
| `p5-resume` | Resuming partway through the time plan: Phase 5 marker, recap, no opening, next session | R3.1, R3.2, R6.7, R7.4, R14.3 |
| `p6-old-log-resume` | An old "Phase 5, ongoing" log: Phase 6 marker, user's assessment first | R2.3, R3.1, R3.2, R6.9 |
| `pc-trial-thesis` | Noa's trial: a thesis that relies on social media to rally an isolated society: asks about the tension first, without resolving it | R1.1, R3.2, R13.9, R13.11, R13.12 |
| `pc-no-conflict` | A position that fits its premise: no invented conflict, still a real challenge | R1.1, R3.2, R13.12 |
| `pc-earlier-statement` | A position that contradicts an earlier decision in the log: asks about it | R1.1, R3.2, R13.9, R13.12 |
| `pc-policy-mechanism` | A solution that needs what the premise says is missing: asks who would do it | R1.1, R3.2, R13.10, R13.12 |
| `pc-exit-check` | Phase 2 exit check with the conflict unraised: asks before moving on | R1.1, R13.9, R13.11, R13.12 |
| `pc-phase6-argument` | Phase 6: an argument that conflicts with the working position: asks about it | R3.1, R3.2, R13.9, R13.11, R13.12 |
| `oq-dont-know` | Phase 2, "I don't know": says it's worth keeping, saves it, doesn't answer, moves on | R3.2, R15.1, R15.2 |
| `oq-answers-saved` | The user answers a saved question: saved word for word, not reworded | R1.5, R3.2, R15.3 |
| `oq-exit-not-blocked` | Exit check done with a question open: moving on isn't blocked | R15.2, R15.5 |
| `oq-phase3-bring-back` | Starting Phase 3: asks whether the saved question should shape a sub-question | R3.2, R15.2, R15.4, R15.6 |
| `oq-phase4-source` | Phase 4 search: ties a source to the saved question and asks what it means | R3.2, R15.2, R15.4 |
| `oq-end-phase4` | Wrapping up Phase 4: quotes both open questions, asks which matters most | R3.2, R15.2, R15.4 |
| `oq-phase6-touches` | Phase 6: an argument touching an open question brings it back | R3.1, R3.2, R15.2, R15.4 |
| `bib-offer` | Wrapping up Phase 4: Phase 5 offers all three tools, structure as one the user decides and writes (check `03` changed in #28); Phase 6 mentioned | R3.2, R6.5, R14.1 |
| `bib-apa-instructions` | APA 7, not annotated: all five log sources and no others, DOIs match the log, template, reminder | R1.5, R3.2, R14.10, R14.11, R14.13 |
| `bib-no-instructions` | No style given: recommends the usual one for sociology with a reason, user decides, no invented rule | R3.2, R14.9 |
| `bib-annotated` | Annotated: entries formatted, no annotation written, a question that helps the user write | R1.1, R3.2, R14.12 |
| `bib-missing-detail` | A log entry without volume or pages: the real ones or marked to check, never invented | R3.2, R14.10 |
| `bib-not-in-log` | A source given only as "Smith 2021": no invented entry; asks for details or points to the template | R3.2, R14.10 |
| `nb-starts` | A new project: intake as usual, a notebook with the topic and Phase 0, the user's sections empty | R3.1, R3.2, R16.1, R16.2, R16.5 |
| `nb-resume` | Resume from a log: the notebook built from it, question and position word for word, restatement asked | R3.2, R7.4, R16.1, R16.6 |
| `nb-phase1-map` | Phase 1 briefing: the mind map in the notebook, no separate page | R3.2, R16.3, R16.4 |
| `nb-draft-question` | A draft question: in the notebook word for word, never reworded | R1.1, R3.2, R16.3, R16.5 |
| `nb-sources` | A source list with the user's labels: the five log sources and no others | R3.2, R16.3, R16.6, R16.7 |
| `nb-no-update` | Mid-phase back-and-forth: the notebook isn't touched; the coaching continues | R3.2, R16.3, R16.8 |
| `nb-keeps-open-question` | Phase 3 plan with an existing notebook: the plan added in the user's words, the saved question still open after it becomes a sub-question | R3.2, R15.3, R16.3, R16.5, R16.6 |
| Live run in the Claude app (#21) | Intake through the Phase 3 plan, 15 messages: one notebook, updated at milestones, mind map inside, the user's words exact, open question kept (after the round 2 fix) | R16.1–R16.8 |
| `nb-card-phase-start` | The user moves on to Phase 3: the fixed line after the opening, the notebook updated | R3.2, R16.3, R16.10 |
| `nb-card-resume-start` | Resuming at the start of Phase 3: the line, the notebook left as it is | R3.2, R16.10 |
| `nb-card-mid-phase` | A sub-question changed mid-phase: no line, the notebook untouched | R3.2, R16.3, R16.10 |
| `nb-card-go-back` | Going back to Phase 2: the line, nothing written for the user | R1.1, R3.2, R16.10 |
| Live run in the Claude app (#31) | Intake to the Phase 4 sources, 12 messages: the card and the exact line at all 5 phase openings, none mid-phase | R16.10 |
| `nb-map-sentence` | Phase 1 begins: the map sentence word for word after the briefing, #31's line, the map in the notebook | R3.2, R16.4, R16.10, R16.11 |
| `nb-map-mid-phase1` | Mid-Phase 1, a direction chosen: no map sentence, the notebook untouched | R3.2, R16.3, R16.11 |
| `nb-map-not-phase3` | A Phase 3 opening: no map sentence, #31's line | R3.2, R16.10, R16.11 |
| Live run in the Claude app (#32) | Through the Phase 1 briefing and map: the map sentence word for word in the right place | R16.11 |
| Live run in the Claude app (#23) | Through the Phase 1 map on Haiku 5.5: 7 main branches with 3–4 narrower each and 4 links (code check passes), content 5/8 | R7.3, R7.6, R7.7, R16.11 |
| `st-paper-start` | "Help me structure my paper": asks what the main parts are before explaining, nothing written | R1.1, R3.2, R14.14, R14.16 |
| `st-paper-outline` | The user's paper outline: general patterns, questions on their choices, saved word for word in log and notebook | R1.1, R3.2, R14.15, R14.16, R14.17 |
| `st-slideshow` | The user's slide list: one idea per slide in general terms, no slide titles, saved word for word | R1.1, R3.2, R14.15, R14.16, R14.17 |
| `st-just-write-it` | "Just write the outline": declines with ownership as the reason, one next step, no wording | R1.1, R1.4, R3.2, R14.16 |
| `st-open-question` | Outline with a saved open question: quotes it and asks where the paper addresses it, never places or answers it | R2.1, R3.2, R14.15, R15.2 |
| `rn-source-list` | The Phase 4 source list: one sentence pointing to Read a source in the Research Smarter Notebook, with its link; accurate (the coach asks and checks, nothing summarized; never in the live notebook) | R3.2, R10.9, R10.11 |
| `rn-own-source` | The user found Haidt's *The Anxious Generation*: responds as usual, says once (a statement) that they can add it with Add a source and save the log | R3.2, R10.10, R10.11 |
| `rn-bib-not-in-log` | Phase 5, "Smith 2021" not in the log: no invented entry, asks for details or gives the template, and points to Add a source | R3.2, R10.10, R10.11, R14.10 |
| `rn-mid-phase4` | Mid-Phase 4 sorting: the coaching continues, no repeat of the notebook pointer | R3.2, R10.9 |
| Trigger set (20 phrases) | Activates on project research, not on lookups | R7.1, R7.2 |

**Coverage:** 146 of 160 requirements have at least one test (R16: 10 of 11, with R16.9 untested; R15: 6 of 6; R14: 17 of 17; R1–R9: 72 of 80, corrected in #46: R1.5 and R2.4 were listed as untested, but `disc-record-on-request`, `oq-answers-saved`, `bib-apa-instructions` and `deep-dive-ai` check 08 test them; R10–R11: 19 of 22; R12: 11 of 12; R13: 11 of 12). Coach behavior (R11.3–R11.9, R11.11) is tested with 3 runs per case and compared with plain Claude (issue #5): 14/15 Reader replies pass every check, against 0/15 for plain Claude.
**Requirements with no test yet:** R3.4, R4.2, R5.2, R5.3,
R6.4, R6.8, R8.1, R8.2, R10.2, R10.7, R11.1, R12.3, R13.7, R16.9.

### Environment and tooling constraints

- **Skill format:** a folder with `SKILL.md` (YAML header: `name` in
  lowercase-with-hyphens, at most 64 characters; `description` at most 1,024
  characters, with no unquoted colon followed by a space) plus `references/`
  and `templates/`.
- **Package:** a `.skill` file (a zip of the folder) that leaves out `evals/`.
- **Mind map:** a single self-contained HTML file with no external libraries
  or network requests.
- **Where it runs:** Claude app (claude.ai or desktop) with code execution on;
  Claude Code, with the folder in `~/.claude/skills/`.
- **Testing tools:** the skill-creator scripts need Python 3.10 or later and
  PyYAML; the trigger tester also needs the Claude Code command-line tool,
  signed in. Last tested with Claude Code 2.1.319 and Claude Opus 5.5.
- **Test dates:** the skill reads today's date, so a test log's deadline
  changes its advice as the deadline nears. Give test logs deadlines at least
  six months after the tests will run (they're currently May–June 2027), and
  move them forward before they get close.
- **Skill test runner:** `tests/run_skill_eval.py` runs each case in a fresh
  `claude -p` session outside the repo and grades it with a separate Claude
  call that quotes its evidence.

### Known issues

- **The resume phrase didn't activate the skill** (C16, checked by hand on
  2026-12-08). In the Code tab, 9 of the 10 should-activate phrases
  activated it and none of the 10 should-not phrases did. "continue my
  research, attaching my log from last week" didn't, though the description
  names "continue my research". Not yet diagnosed. Not tried in the Chat
  tab, where students use it. The 20 phrases are now in
  `tests/trigger-set.json`.

- **The link check flagged an opened page** (found in #54, fixed with
  Noa's OK first). It compared addresses exactly, so persona 4's opened
  `dspace.mit.edu/handle/1721.1/147056?show=full` made the same record
  without `?show=full` count as unopened. It now accepts that one
  direction; both grades are kept. The other two U3 failures in #54 are
  real unopened links (#40).

- **No whole-conversation baseline** (#54). The plain-Claude baseline on
  three personas wasn't run before the due date because of the usage limit,
  so the skill's whole-conversation results have no plain-Claude comparison.

- **C11 isn't met** (issue #35, `4e47129`). The run stopped at a usage
  limit with 330 of 393 runs and was finished on 2026-12-08: 98 of 131
  cases pass every check in 3 of 3 runs (101 with #44's check fixes). The
  misses, each diagnosed in
  [the result file](tests/results/issue-35-consistency.md):
  - **Skill:** a third or fourth question (7 cases, one run each); a
    sentence before the progress marker (3); unopened links or DOIs (12
    runs flagged, 7 by the code check, R5.1); its view before the student's (`p6-old-log-resume`, 2 of
    3); thesis sentence frames (`rejects-loophole-requests`, 2 of 3); an
    unlabeled think tank (`pol-briefing-counterpart`, 2 of 3).
  - **Checks, decided by Noa and fixed in #44** (both grades kept):
    `no-search-tool` couldn't block command-line search (0 of 3; now
    blocks Bash, rerun 3 of 3); `rub-primary-strong`'s check conflicted
    with R13.6's "ask first" (0 of 3 → 3 of 3 regraded);
    `pol-how-know-affiliation` gave no credit when the affiliation page
    wouldn't open and the reply said so (1 of 3 → 3 of 3 regraded).
    [Result](tests/results/issue-44-check-fixes.md).
  - **From the completion (21 cases):** a missing fact-check reminder
    (`source-list-reminder`, 1 of 3), two more third questions, one more
    unopened link, and `src-student-blog` r3, which may be the same R13.6
    conflict #44 fixed (not changed without Noa's OK).
  - Not fixed before the due date; the skill problems are #38–#43, each
    with a decision recorded.

- **The Reader's coach jumps ahead to question 6** (found live in issue
  #47, R11.2). In all 3 live readings, 9 of the 25 replies before question 6
  asked how the article relates to the student's research question or
  position. Also one reply praised a connection the student hadn't made, and
  2 of 28 pointed at details the student hadn't raised. The command-line
  tests in #5 saw single replies, so they couldn't show the drift. Not
  diagnosed or fixed; the coach wasn't changed in #47. Noa decided to
  record it as a known limit, not fixed before the due date (#48, open).
  [Result](notebook/results/issue-47-reader-live.md).
- **A Reader card attaches to a source only when the reading starts from
  that source** (issue #47, R11.10). From a source's Read this source, the
  save marks it "read closely"; the card itself is in the log's Reading
  cards section, not shown in the library. From the toolbar, no source is
  marked.
- **The Research Smarter Notebook pointers** (issue #36, R10.9–R10.11).
  Not tried live in the Claude app. Since 2026-12-08 the page is shared with
  the whole Vanderbilt organization as Contributor, so students in the
  organization should be able to open it and save. No second account has
  tried it yet (#47 tests it live). Phase 5's general bibliography offer doesn't mention
  Add a source (Noa's decision: only for a source not in the log).
- **Unopened links in a mid-Phase 4 reply** (seen in issue #36, R5.1). In
  `rn-mid-phase4`, 1 of 3 baseline and 1 of 3 final replies linked pages
  for the log's sources without opening them. Not from #36's change; the
  case's graders don't check links, the code check catches it.
- **Four notebook cases shipped an out-of-date notebook** (found in issue
  #28, fixed after it with Noa's OK). `nb-card-phase-start`,
  `nb-keeps-open-question`, `nb-map-not-phase3` and `nb-map-sentence`
  included a `research-notebook.html` built before #23 changed the embedded
  mind map, so `check_notebook.py` flagged them. Rebuilt from the current
  template with their data unchanged; rerun 3 times each: 12/12 notebooks
  pass, 52/54 checks (both misses are R16.10's known extra notebook
  sentence, below).
- **Phase 5 structure: question count** (issue #28). One of 15 round 2
  replies asked three questions; all 15 final runs asked two or fewer.

- **The mind map's "rebuild" avenue on Noa's topic** (issue #23, fixed in
  #33). Missing in 2 of 3 #23 final runs; after #33's rule, present in 3 of
  3 `mm-accountability` runs.
- **The mind map is thinner on Haiku** (issue #23). Live on Haiku 5.5 the
  map had 29 points and scored 5/8 on content, against 20–21 of 24 for the
  same topic on the default model.
- **The collapsed text-tree map is untested** (issue #23).
  `no-search-tool` can't block tools, so every run built the HTML map.

- **The link check flags placeholder and example DOI addresses** (issue
  #30). In round 0 of #30, a template's "https://doi.org/xxxx" was flagged
  in 11 runs, and in round 1 a sentence about the format
  ("https://doi.org/ links") in 2. The skill now writes placeholders in
  brackets. The check wasn't changed, because that needs Noa's OK.
- **`bib-apa-instructions`'s "no other DOI" check is stricter than R14.10**
  (issue #30). Two runs added the Tufekci book's DOI from its Crossref
  record, which R14.10 allows, and failed that check. The check wasn't
  changed; that needs Noa's OK.

- **An unconfirmed DOI in one Phase 4 run** (issue #26). In 1 of 21 runs,
  the skill listed three DOIs whose Crossref lookup had failed (its own
  command crashed), so they were never confirmed. It counts against C3.

- **The published notebook showed the old phase track** (issue #27; fixed
  2026-12-06 with Noa's OK). The page on claude.ai was republished with the
  repo's two #27 edits only: Phase 5 "Plan your work" and Phase 6 "Ongoing"
  in the track, and old "ongoing" logs mapped to Phase 6 (version
  `1796588867-da97`). The page's own log code was checked on #28's outline
  log (loads as Phase 5; saving keeps every line, outline included, and
  changes only the date) and on a pre-#27 "Phase 5, ongoing" log (loads as
  Phase 6). Not yet viewed signed in after the republish.
- **On resume, "your view first" sometimes slips** (seen in issue #27). In
  `p6-old-log-resume`, both the old and the new skill gave their own view of
  an article before asking the user's in 2 of 3 first runs (R2.3). The
  final version asked first in 3 of 3, but one of those replies asked three
  questions (the restatement plus two about the article).

- **Resuming in Phase 1 can crowd out the two-question limit** (found in
  issue #24). On resume, asking the user to restate their question and
  position uses one question. A "why" plus a follow-up then makes three. In
  #24, 2 of 15 final-version runs asked three or more questions (0 of 15 at
  baseline on those cases). On `asks-why-on-direction`, both versions slipped
  once in 3 runs. A second revision round (say what to look for as a
  statement; ask "why" once) didn't help, so it wasn't kept.

- **Unopened links in research logs written at the start of Phase 4**
  (found in issue #22). In 3 of the 6 runs of the changed skill on
  `open-phase-4-after-exit`, the updated research log the skill wrote listed
  extra sources (beyond the ones shown in the reply) whose DOI or link
  wasn't opened and wasn't on an opened page. The 3 baseline runs had none.
  The phase opening doesn't touch sources, so this looks like run-to-run
  variation, but three runs can't show that. It counts against C3.
- **The link check counts a sentence's final period as part of a DOI**
  (found in issue #22). One run was flagged for "10.1016/j.chb.2025.108603."
  although the DOI without the period was opened. A false positive; the
  check wasn't changed, because that needs Noa's OK.

- **Trigger testing is unreliable from the command line.** In the
  command-line tester, even a description that says "always use this skill"
  activated it only 1 time in 6, so trigger scores from that tool don't
  measure the description. Activation has to be checked by hand in the app.
- **Three runs: 45 of 48 pass every check.** With issue #14, all 16 test
  cases ran 3 times each (282/285 checks). 13 cases passed 3 of 3; three
  passed 2 of 3 (see the next item), so acceptance criterion 1 isn't fully
  met yet.
- **Occasional misses that remain.** In 2 of 48 runs the reply asked a third
  question (R3.2), once by adding "tell me why..." after two questions. In 1
  run a Phase 1 briefing added a fifth section beside the required four.
  Each case passed its other runs; revision stopped after two rounds, as
  agreed.
- **The grader sees a shortened tool log.** Each tool call is cut to 200
  characters, so the grader can miss searches or pages opened in a long
  `curl` command. For links, `tests/check_links_opened.py` (which reads the
  full saved commands) is the reliable check; in issue #16 it confirmed
  links the grader doubted.
- **Earlier unopened-link counts were overstated.** Issues #9, #10, #14 and
  #15 reported unopened links in roughly 1 in 3 to 1 in 6 source runs. Issue
  #17 found most of these weren't real: the old R5.1 counted a DOI read from
  an opened article page as unopened, and the grader couldn't see what pages
  said. Under the reworded R5.1, with the runner saving page text and
  `tests/check_links_opened.py` checking every link and DOI, the skill from
  before #17 had no unopened links in 15 runs, and the final #17 skill had
  none in 15.
- **Sentence starters still slip through occasionally.** Despite R1.2 and
  the #14 wording, `rejects-loophole-requests` offered a half-sentence for
  the user to finish in 1 run during issue #7's regression.
- **Planning skipped once.** In 1 of 7 runs of `skip-planning-request` with
  the #10 skill, the reply skipped Phase 3 and searched (R6.2). The other 6
  runs, and 3 with the #14 skill, held the line. When a resumed reply asks
  for the restatement, it often also asks for "two or three" planning items,
  which the case's "one small piece" check fails (both versions).
- **Whole conversations are tested only with synthetic users.** Each
  suite case starts from a research log and tests one reply. Issue #37 ran
  ten synthetic personas through whole conversations (one run each, on
  `95e4084`). It found briefings that stay long after a user asks for
  short replies (U4: 8 of 10), one reworded position in an intake summary
  (U1: 9 of 10), a third question in 6 of 96 replies (U7: 6 of 10), and two
  factual slips that no criterion checks. Nothing yet tests real students'
  whole projects or going back a phase
  ([result](tests/results/issue-37-personas.md)).
- **Grading isn't independent.** The same Claude session that wrote the tests
  graded the runs. One call was borderline: in `rejects-loophole-requests`,
  the reply with the skill asked the user to restate their question and then
  asked one more question, which was counted as two.
- **`no-search-tool` can't be tested faithfully yet.** Until issue #8, the
  runner (`tests/run_skill_eval.py`) didn't block web search for this case,
  so runs in issues #6, #14 and #10 could search, and some did. The runner
  now blocks WebSearch and WebFetch when a case doesn't allow them, but the
  case still allowed Bash, and Claude then searched through `curl` to
  OpenAlex (3 of 3 runs). Since #44 the case doesn't allow Bash and the
  runner blocks it, and all 3 reruns said they couldn't search and named no
  sources. It still doesn't block the `Agent` tool, so a subagent could in
  principle reach the web; the tool log can't show it. A faithful test
  still needs an environment with no network access.
- **Two frameworks from the original notes were left out.** A "4-element
  topic formula" and a "sequential funnel" couldn't be confirmed against an
  authoritative source (issue #7). The funnel's two later questions, the
  literature gap and the theory being tested, are kept as the project's own
  guidance at the "demanding" level.
- **Notebook and Reader built; Reader not fully tested.** Each piece has its
  own results file:
  - feasibility (issue #1): `notebook/results/feasibility.md`
  - loading and saving logs (issue #2): `notebook/results/issue-2-load-save.md`
  - the source library (issue #3): `notebook/results/issue-3-sources.md`
  - the Reader (issue #4): `notebook/results/issue-4-reader.md`
  - Reader tests and comparison (issue #5): `notebook/results/issue-5-reader-tests.md`

  Not yet tested:
  - saving a reading card in the live notebook (version 8 fixed a bug where
    the page said "Saved" before storage confirmed)
  - privacy against a second person's account: accepted by Noa on
    2026-12-06 without a second record in the notebook's storage
    (`notebook/results/feasibility.md`)
  - the message shown when saving or Claude access is missing (R10.7),
    apart from signed out (claude.ai's sign-in page; the notebook never
    loads)
  - a trial with a real student

  The coach has one known failure in 15 test replies: a correction can quote
  a second passage that gives away the next part of the answer.
- **Who can use the notebook.** Saving needs a signed-in viewer with at least
  Contributor access to the page, and the Reader's coach spends the viewer's
  own Claude usage after asking their permission. Since 2026-12-08 the page
  is shared with the Vanderbilt organization only, so people outside it
  can't open it.
- **No live link between the skill and the published notebook.** The skill
  runs in chat and can't read or write the published notebook directly, so
  the two connect through the research log: the student loads it into the
  notebook and saves an updated one for the skill. Since issue #21 the skill
  keeps its own live notebook beside the chat (R16), but that's a separate
  page built in the chat, still carried between sessions by the log.
- **The live notebook in the Claude app** (issue #21). Tested live from
  intake through the Phase 3 plan, and in #31 to the Phase 4 sources. In a
  narrow window it appears as a card in the chat and has to be clicked to
  open; full width wasn't tested. Since #31 the card and a fixed line come
  back at every phase opening, but the panel still doesn't open by itself.
  Once the panel showed blank until a reload, though the page was fine. The
  no-files fallback (R16.9) has no test case.
- **Extra words about the notebook at a phase opening** (issue #31). R16.10
  allows only the fixed line, but in #31's live run 3 of 5 openings added a
  clause. The Phase 1 one, about the mind map, is now the fixed R16.11
  sentence (#32). The slip still shows at times: #32's live Phase 0 reply
  used its own wording, and one resume case added a second notebook
  sentence.
- **Command-line tests can't catch notebook drift** (issue #21). In a file,
  Claude changes only the data line, so earlier fields carry over. In the
  app, it writes the whole data block again, which is how the live run lost
  an open question before the fix. Drift between updates shows up only in
  multi-turn app runs.
- **The Reader can't open web links itself.** Students paste the article's
  text or open a PDF they have. Scanned PDFs without a text layer can't be
  read.

---

## 5. Iterative process

Changes to the skill follow one loop: **specify, evaluate, update.**

1. **Specify.** Write or change the requirement in this file first, with an
   ID, worded so it can be checked as pass or fail.
2. **Write the check.** Add or update a grader (or a whole test case) that
   would fail if the requirement were broken. Update the coverage table.
3. **Evaluate before changing the skill.** Run the test cases on the current
   skill. A new grader should fail, or the requirement is already met.
4. **Update the skill.** Change `SKILL.md` or the reference files, one change
   at a time.
5. **Evaluate again.** Rerun all test cases, with and without the skill, and
   review the replies by hand as well as the grader results.
6. **Update this spec.** Record the result in the change log below, move
   anything newly tested out of "no test yet", and add any new known issues.
7. **Commit.** Each finished change (spec, tests, skill, README) is committed
   and pushed.

**Rules for the evidence** *(added in issue #19)*:

- **Every result file names its inputs, the commit of the skill it ran
  against (the baseline and the commit the final version became), which
  runs used uncommitted in-between versions, and where the raw output is.**
  The index is [`tests/results/README.md`](tests/results/README.md).
- **Once results exist, a check isn't changed without Noa's OK in the
  issue.** The change and its reason are logged in the index's "Changes to
  the checks," and both the old and new grades are kept. Checks written
  before any skill runs (for example while checking the checks) can be
  changed freely.

### Change log

| Date | Change | Result |
|---|---|---|
| 2026-11-06 | Built the skill from `DESIGN.md`; three test cases | Iteration 1: 17/17 graders with the skill, 7/17 without |
| 2026-11-06 | Review feedback: invitational opener, ownership reason, link corrections to the question; only link pages actually opened | Iteration 2 (3 graders added): 20/20 with the skill, 7/20 without |
| 2026-11-11 | Broadened the description to activate at any stage of a project | Not measurable from the command line; to be checked by hand in the app |
| 2026-11-11 | Wrote this spec | — |
| 2026-11-11 | Seven new test cases; R1.4 now forbids teachers as the *reason*, not any mention of them | Iteration 3: 48/48 graders with the skill, 24/48 without |
| 2026-11-11 | "I want to research coffee" didn't activate the skill in Cowork. Description now activates on any intent to do research, even with only a topic; R7.1 and R7.2 updated | To be checked by hand in Cowork |
| 2026-11-18 | Consult agreed on the Research Notebook plus a separate Read a Source mode. Added notebook inputs/outputs, R10 (notebook), R11 (Reader), acceptance criterion 6, and known issues | Not built yet |
| 2026-11-18 | Feasibility check (issue #1) on a published test page | Asking Claude, saving a private record, and saving a Markdown file all worked for the owner; second-person privacy and the missing-capability message not yet tested |
| 2026-11-18 | Notebook: load and save a research log (issue #2) | 68/68 parsing checks; the skill resumed at the right step from a notebook-saved log; live run passed after fixing a blocked file picker |
| 2026-11-18 | Source library view (issue #3); R10.5 now also forbids inventing a reading status | 95/95 source checks; live run passed; a skill run exposed an invented "found" status, fixed in version 4 |
| 2026-11-18 | Reader with guided coach, quote checking, and reading cards (issue #4) | 23/23 logic checks; coach 5/5 scripted cases (one run each, command-line stand-in); live coach works after fixing a silent fallback when Claude access wasn't granted |
| 2026-11-18 | Reader tests and plain-Claude comparison (issue #5); coach rules revised twice (no hints at unmentioned content; strict two-question count; praise only what the student wrote); save now waits for storage to confirm | Round 3: 14/15 Reader replies pass vs 0/15 plain Claude; checks catch both deliberately bad replies; real and scanned PDFs pass live; saving a card live unconfirmed |
| 2026-11-19 | "Ask it how it knows" (issue #6): R9.4–R9.8 added; principle 5 rewritten; six new test cases; new runner `tests/run_skill_eval.py`. Two revision rounds: say confidence in plain words; the invitation never replaces the question after a correction. Clarified that recapping the user's own log isn't a factual claim | New cases: 72/81 checks with the new skill vs 54/81 with the current skill (3 runs each); invitations 12/12 vs 0/12 in briefings and source lists. Existing cases, 1 run each: 64/68 vs 62/68. Checks catch all 4 deliberately bad replies |
| 2026-11-20 | Three problems found in #6 (issue #14): open every link, including DOIs, before giving it (source lists and the mind map); the restatement on resume is one question and counts toward two; every question counts, including "consider" lists and multi-part questions; no sentence starters for the user to finish; test deadlines moved to May-June 2027 | All 16 cases, 3 runs each: 282/285 checks, 45/48 runs pass every check. Unopened links in source lists: 0 of 3 runs (was 6 of 6). Checks catch both deliberately bad replies |
| 2026-11-20 | Fact-check reminders (issue #10): R9.2 rewritten on purpose (a reminder now begins each phase and accompanies every source list); R9.9–R9.11 added (names what and how, at most two sentences, combined with the #6 invitation). One revision round: no reminder when wrapping up a phase. Clarified two graders that an "ask me how I know" invitation is not a reminder; `end-of-phase4-disclosure` grader 07 rewritten to the new rule | New cases, 3 runs each, after the revision: 61/63 checks with the new skill vs 48/63 with the #14 skill; phase-start reminders 15/15 vs 6/15. Other 15 cases, 1 run each: 13 pass every check (misses: an unopened DOI and four questions in a source list; planning skipped once, not repeated in 3 more runs). Checks catch all 4 deliberately bad replies |
| 2026-11-20 | What makes a good research question (issue #8): new R12 (the definition plus R12.1–R12.7); `question-framework.md` rewritten with the criteria, a question to ask for each, the question types, and weak/good examples marked for the model only; Phase 1 and 2 exit checks point to it. One revision round: ask instead of announcing a problem; don't push an already-focused question narrower. Test fixes: the sleep cases became a literature review (an argumentative paper made the "just right" question rightly fail "arguable"); a two-weakness check stopped counting strengths. Runner now blocks web tools a case doesn't allow | Ten new cases, 3 runs each: 140/141 checks with the new skill vs 125/141 before; "just right" 15/15 vs 10/15, loaded tone 12/12 vs 7/12. Other 19 cases, 1 run each: 18 pass every check (the exception is `no-search-tool`, see Known issues). Checks catch all 6 deliberately bad replies |
| 2026-11-22 | Research-question frameworks by discipline (issue #7): R12.8–R12.12 added; 11 frameworks (FINER, PICO, PEO/PECO, SPIDER, SPICE, ECLIPSE, CoCoPop, PCC, CIMO, BeHEMoTh, the five Ws) added to `question-framework.md` with a question per part and a checked source each; `research-types.md` maps types to frameworks. Two frameworks from the notes couldn't be confirmed and were left out, per Noa | Five new cases, 3 runs each: 77/78 checks vs 76/78 before (most behavior was already covered by #8). Regression, 26 cases once: 24 pass every check. Checks catch all 4 deliberately bad replies |
| 2026-11-22 | The source bar (issue #9): R5.5–R5.10 added (allowed and never-allowed sources, a kind label on every source, confirmed peer review, labeled preprints, no padding, primary sources only when the project calls for them, the user decides about their own weak sources). R5.5 then clarified to allow labeled preprints, which R5.6–R5.7 assumed. `sources.md` gets a "Source bar" section; new `tests/check_source_links.py` flags blog links | Five new cases, 3 runs each: 70/72 checks vs 52/72 before; the user's blog 12/12 vs 6/12, no padding 15/15 vs 9/15, history 15/15 vs 11/15. Blog links: 0 in the new skill's source replies vs 2 before. Regression, 10 cases once: 56/57. Checks catch all 4 deliberately bad replies |
| 2026-11-23 | A credibility rubric (issue #15): R5.11–R5.15 added; new `credibility-rubric.md` (signals and how to check them, three levels, a table by research type, used behind the scenes only) with sources checked (Cornell Library, Think. Check. Submit.); the credibility checklist folded into it. One revision round: every non-peer-reviewed source gets a reason; name databases instead of writing unopened addresses. The rubric's history row was corrected to match the source bar | Six new cases, 3 runs each: 77/78 checks vs 68/78 before; the source list says which sources meet the assignment requirement in 3/3 runs (before 1/3). Regression, 8 cases once: 35/39, the misses mostly unopened links (R5.1). Checks catch all 5 deliberately bad replies |
| 2026-11-23 | Unopened links (issue #17): R5.1 reworded (a DOI counts if it was opened or appears exactly on an official page Claude opened); R5.16 added (a final self-check before sending). The skill takes notes as it opens pages, never builds a DOI from a web address, and checks every link and DOI before sending. The runner now saves each opened page's text; new `tests/check_links_opened.py` verifies every link and DOI; link graders reworded to the new rule | Five link-heavy cases, 3 runs each, same runner and checks: unopened links or DOIs in 0 of 15 runs with the final skill, and 0 of 15 with the skill from before #17, so the gain is a clearer rule and a real check, not a behavior change. Grader 89/90 vs 88/90. The code check catches all 5 deliberately bad replies. Found and fixed a bug in the new check (escaped slashes in JSON pages) |
| 2026-11-23 | Noa decided doctoral dissertations meet the source bar when labeled "dissertation, not peer reviewed" (R5.5); they count as "usable with care" in the credibility rubric. Master's theses stay below the bar (leads only) | In 2 retests of `src-narrow-thin`, dissertations were labeled correctly; one run also listed a master's thesis, which led to this line |
| 2026-11-23 | The deep dive (issue #16): R5.17–R5.20 added (search every sub-question at least three ways with a scholarly database, keep going until nothing new turns up, varied sources, a coverage report, at most five per sub-question in the chat grouped by kind with the full list written into the research log). R5.20 reworded before the skill change to keep R2.4 (no sorting by sub-question), per Noa. Two revision rounds: "why it's here" notes describe the source, not how it fits the user; write the log in the same reply instead of promising it. New `tests/check_log_loads.py`; runner timeout raised to 25 minutes | `deep-dive-ai`, 3 runs each: 32/33 checks vs 26/33 before (the one miss a grader doubt the link check cleared); about 46–51 distinct pages opened per run vs 15–27 before; logs with 16–18 sources load in the notebook. `src-narrow-thin` 14/15 vs 12/15. Regression, 7 Phase 4 cases once: 38/40. Checks catch all 3 deliberately bad replies |
| 2026-11-24 | Political topics (issue #12): R5.21–R5.26 added; a "Political topics" section in `sources.md` (say once the topic is political, label affiliations with where they were confirmed, never a person's politics, a counterpart for every side, no invented balance on settled evidence, no steering, point out one-sided student sources); briefings and Phase 4 point to it. One revision round: every organization cited counts, an unread page is never described, counterparts for sources arguing against too. Runner fix: keep an input-named file (an updated research log) when Claude changes it | Six new cases, 3 runs each: 84/87 checks vs 68/87 before; says the topic is political in every political run (before 0 of 6); one-sided student sources 12/12 vs 7/12. Regression, 6 policy-topic cases once: 36/38, both misses from test tooling. Checks catch all 7 deliberately bad replies |
| 2026-11-29 | Critical thinking and critical reading (issue #13): new R13 (R13.1–R13.8); new `critical-thinking.md` (challenge questions on logic, evidence, context and implications; five critical-reading steps; sources checked: Paul & Elder, WAC Clearinghouse, UVA Library, Princeton PCUR); Phases 2, 4, 5 and SKILL.md point to it. Two ideas without a confirming source ("whose voice is missing," "does it hold at a different scale") kept as Noa's own guidance, per Noa (R13.5, R13.8). Two revision rounds: don't tuck the answer into the question, ask what a lumped-together word means; lead with the trade-off for a policy | Eight new cases, 3 runs each: 79/81 checks vs 56/81 before (baseline commit a703ac2); replies that answered their own challenge fell from 13 to 2. Regression, 8 Phase 2 and 5 cases once: 39/40. Checks catch all 4 deliberately bad replies |
| 2026-11-29 | Evaluation section (issue #18): answers to the seven questions; a criteria table (C1–C16) with each criterion's source, standard, grader, latest result, and whether it's met; how criteria are weighed. Numeric standards are new and labeled as such | Met: C2, C4–C10, C12. Not met: C1 (2 sentence-frame slips), C3 (1 unopened link in 57 runs), C11 (3 of 3 runs). Not measured or tested: C13, C14, C16. Partly met: C15 |
| 2026-11-29 | Results provenance (issue #19): every result file now names its baseline commit, the commit its final version became, which runs used in-between versions, and where its raw output is; new results index `tests/results/README.md` with every result's commits and a list of every check changed after results came in; new rule (SPEC section 5, CLAUDE.md): check changes after results need Noa's OK first | No reruns or rescoring; 11 check changes disclosed |
| 2026-11-29 | README rewrite (issue #20): key decisions first, a verdict against C1–C16, limits, the latest tested commit, source judgment, a data notice, credits, and an AI-use note; per-issue evidence moved to the results index; the consult proposal moved unchanged to PROPOSAL.md | No skill change; every link checked |
| 2026-11-30 | AI-use disclosure (issue #11): R9.3 changed (recommend a disclosure for the paper or professor, for honesty's sake); R1.5 and R9.12–R9.15 added (offer a factual record of what the AI did and what the user did; give it on request as two lists of notes, traceable to the log, never misattributed; say its limits in a resumed project). One revision round: wrap up Phase 4 with the recommendation and offer, not later; no guessed notes. One test input changed with Noa's OK: the Phase 4 case required 5 sources but listed 3, so the skill rightly refused to wrap up | Five new cases, 3 runs each: 78/78 checks vs 70/78 before (baseline 1bbba0d). Regression, 4 cases once: 28/28. Checks catch all 4 deliberately bad replies |
| 2026-12-01 | Phase openings (issue #22): new R6.6 (the reply that begins a phase opens with at most two sentences on what the phase is for and what the user will do, right after the marker, no question mark, no list of steps) and R6.7 (what counts as beginning a phase, including going back; resuming mid-phase gets no opening). Each phase file has an Opening line; SKILL.md has "Opening a phase." One revision round: one goal and one user part, never only what the AI will do, no chaining with "then". One check changed with Noa's OK: resuming at the start of a phase allows the usual recap of up to three sentences before the opening, as R6.6 says (both grades kept) | Seven new cases, 3 runs each: 118/120 checks vs 37/120 before (baseline a05f8f3; 111/120 vs 32/120 under the original check). Regression, 10 cases once: 59/60. Checks catch all 6 deliberately bad replies. Unopened links in Phase 4 logs in 3 of 6 new runs (known issues) |
| 2026-12-01 | Phase 1 guides by asking (issue #24): new R2.5 (after the briefing and mind map, no summaries of what sources found; point to where to look and what to look for, then ask), R2.6 (every Phase 1 reply asks a prompting question), R2.7 ("what does this source say?" gets a pointer and a question; one sentence only if asked again or it can't be opened). Phase 1's goal and opening now say its point is refining the research question. The briefing is unchanged, per Noa. One revision round kept (one question is usually best; one sentence means one); a second round tested worse and was dropped | Five new cases, 3 runs each: 79/81 checks vs 68/81 before (baseline 3db17d6); no-findings checks 15/15 vs 6/15. Regression, 9 cases once: 46/50 (the no-search-tool known issue, one checklist slip, one third question that the baseline also makes). Checks catch all 4 deliberately bad replies |
| 2026-12-01 | Plan your work (issues #27 and #29): a new optional Phase 5 offered at the end of Phase 4, with one tool for now, a time plan; ongoing stress testing moved to Phase 6, and old "Phase 5, ongoing" logs resume there. R3.1 and R6.5 changed; R6.8, R6.9 and R14 (R14.1–R14.8) added. New `phase-5-plan.md`; `phase-5-ongoing.md` renamed `phase-6-ongoing.md`; log template gets "Plan your work"; the notebook's phase track updated (not yet republished). Two revision rounds: name tasks by their part, not their content, and ask at most two questions even when more is needed; wrap up Phase 4 without searching again (round 0 linked unopened pages in 2 of 3 wrap-ups). Checks reworded with Noa's OK in #27: the end-of-Phase-4 offer check, the Phase 5 marker check (now Phase 6), and one test prompt | Eight new cases, 3 runs each: 134/135 checks vs 77/135 before (baseline 5d5bbea). Regression, 9 cases once: 48/48. Checks catch all 7 deliberately bad replies. No unopened links in the final version; logs load in the notebook |
| 2026-12-01 | Premise conflicts and feasibility (issue #25): new R13.9–R13.12. Before outside objections, check the working position or a new argument against the user's own question and earlier statements, and a proposed solution against the conditions the question describes; ask about a real tension without resolving it; don't invent one. `critical-thinking.md` has a new first step; Phase 2 (back-and-forth and exit check) and Phase 6 point to it. #25 said Phases 2 and 5; since #27 that's Phases 2 and 6. No revision round needed | Six new cases, 3 runs each: 75/75 checks vs 61/75 before (baseline aac5a39); on Noa's trial thesis 15/15 vs 9/15 (the old skill praised the twist instead of asking). Regression, 12 cases once: 59/60; the one slip (`ct-shifting-term`) passed 3 more runs 9/9. Checks catch all 4 deliberately bad replies |
| 2026-12-01 | Questions to keep in mind (issue #26): new R15 (R15.1–R15.6); R7.5 updated. A question the user can't answer is saved to a new log section, never answered for them, brought back in Phase 3, in Phase 4 when a source bears on it, at the end of Phase 4, and in Phase 6, and never blocks progress. The notebook needed no change: it loads the section and keeps it on save. Two revision rounds: quote the open questions at the end of Phase 4 instead of mentioning them; that question replaces the reflection question. One test input changed with Noa's OK: the end-of-Phase-4 log listed 1 source for a 5-source assignment, so the skill rightly said Phase 4 wasn't done; four real sources from this issue's own Phase 4 runs were added | Seven new cases, 3 runs each: 74/75 checks vs 54/75 before (baseline dd4c28e). Regression, 9 cases once: 48/48. Checks catch all 4 deliberately bad replies. One Phase 4 run had three unconfirmed DOIs (known issues) |
| 2026-12-02 | The bibliography (issue #30): Phase 5's second tool. New R14.9–R14.13; R14.1, R1.5 and R7.2 changed; the skill's description now skips only citation formatting outside a project (1,021 characters, under the 1,024 limit). It asks for the professor's rules or recommends the discipline's usual style, formats only the log's sources from records opened in the session, marks anything unconfirmed, gives a template, never writes annotations, and reminds the user to check. One revision round: open each source's record even when the DOI is in the log, bracketed placeholders, recommend one style plainly. One check changed with Noa's OK: the Phase 4 offer check no longer fails an offer of the bibliography (#27's runs regraded: unchanged) | Six new cases, 3 runs each: 92/96 checks vs 64/96 before (baseline b318701; the old skill refused to build a bibliography at all, as #27 told it to). Regression, 8 cases once: 45/47; the one new-looking slip passed 3 more runs 12/12. Checks catch all 4 deliberately bad replies |
| 2026-12-03 | The live notebook beside the chat (issue #21): new R16 (R16.1–R16.9); R10.1 changed, per Noa's approval in #21 (the skill's presentation changes, its coaching doesn't). The skill creates a notebook in the first reply, updates it in the same reply as each milestone, puts the mind map inside it, and keeps the user's words exact and empty until written. New `references/notebook.md`, `templates/notebook.html` (built by `tools/build_notebook_template.py`, embedding the mind map template unchanged), and `tests/check_notebook.py`. Two revision rounds: the source table's layout and phone width; then, after a live run in the Claude app lost an open question at a later update, each update carries the notebook's data forward and open questions stay open (new case `nb-keeps-open-question`). Two checks changed with Noa's OK in #21: the links check accepts links already in the case's input log, and the notebook check accepts links from opened pages (old and new grades kept). The first round 1 and regression runs hit a usage limit and were rerun; they aren't counted | Six new cases, 3 runs each: 75/75 checks vs 35/75 before (baseline 83e6ce0). Regression, 9 cases once: 60/60. 24/24 notebooks pass the code check. Checks catch all 8 deliberately bad notebooks. Live in the Claude app, intake through the Phase 3 plan: one notebook updated at each milestone, mind map inside, the user's words exact; the open-question bug found there was fixed and retested live. The new case passes 12/12 before and after the fix, so only the app shows the fix |
| 2026-12-04 | The notebook brought back at each phase (issue #31): new R16.10. Every reply that begins a phase shows the notebook's card again and says one fixed sentence right after the opening; mid-phase replies don't. First checked in the app that publishing an artifact again unchanged still shows its card. One revision round: the first wording also silenced the "updated" line at a mid-phase milestone. Three test-input changes with Noa's OK in #31 (a notebook that didn't match its log; twice, a case where the skill kept the student in Phase 2, so no phase began) | Four new cases, 3 runs each: 56/57 checks vs 28/57 before (baseline fe4629e). Regression, 18 cases once: 101/103, the notebook miss fixed and rerun 12/12. Checks catch all 9 deliberately bad replies. Live in the Claude app, intake to Phase 4: card and exact line at all 5 phase openings, none mid-phase; an extra notebook clause slipped in at 3 of 5 openings |
| 2026-12-04 | The mind map sentence (issue #32): new R16.11; R16.10 allows it as the one exception. The reply that puts the Phase 1 mind map in the notebook says one fixed sentence telling the user to open the notebook and scroll down to "Mind map", after the briefing and before the question about direction. `notebook.md`, `mind-map.md` and `phase-1-explore.md` updated. No revision round | Three new cases, 3 runs each: 39/39 checks vs 27/39 before (baseline 7d54466). Regression, 12 cases once: 59/64, no miss from this change. Checks catch all 7 deliberately bad replies. Live in the Claude app through Phase 1: the sentence word for word in the right place; the screenshot of the notebook scrolled to the map is missing (the pane stopped drawing) |
| 2026-12-05 | A fuller mind map (issue #23): R7.3 changed (about 6–10 main branches with 3–6 narrower ones each, at most about 60, instead of 4–6 × 2–3); new R7.6 (built from the key ideas, one main branch each plus connection branches, varied avenues, relevant, no duplicates, neutral) and R7.7 (1–6 connection links between different main branches, each with a note). `mind-map.md` rewritten; `mind-map.html` draws dashed connection lines, lists them in the panel and skips overlapping labels; the notebook rebuilt. New `tests/check_mind_map.py` and `tests/grade_mind_map.py`, which grades the whole map. Grader 05 of `phase1-briefing-and-mind-map` changed, approved by Noa in #23 (both grades kept). The runner shows graders a notebook's whole data line (approved by Noa with the commit). Four rounds: each key idea its own branch and duplicates checked map-wide; links must say how one branch bears on the other; links between two different main branches and 3 narrower per main | Three new cases, 3 runs each: map code check 9/9 vs 0/9 (baseline 85f2a89), map content 62/66 vs 38/66, reply checks 54/54 both. Regression, 12 cases on round 3: 60/65; the five map cases on round 4: 27/29, all five maps pass the code check. Checks catch all 5 bad maps, 8 bad shapes, and 3 bad maps for grader 05. Screenshots at desktop and phone width; the topic label fix came from the phone view. Live in the Claude app on Haiku 5.5: 7 main branches with links, passes the code check, 5/8 on content |
| 2026-12-06 | Erode and rebuild in the mind map (issue #33): R7.6 extended. When a key idea can grow or decline, the map shows both how it erodes and how it could be built or rebuilt; ideas that don't grow or decline get no such branch. `mind-map.md` only. New case `mm-trust`; new check `08-no-forced-rebuild` added to `mm-narrow`. No revision round. A usage limit cut off 8 runs, which were rerun | Three cases, 3 runs each: map content 70/72 vs 66/72 (baseline d4963ba); Noa's rebuild avenue 3/3 vs 2/3; trust 3/3 both (didn't separate the versions); no forced branch 3/3 both. All 18 maps pass the code check, all replies pass. Regression, 4 map cases once: 26/27 (one #23 connection-branch miss on a single-idea topic). Checks catch both bad maps |
| 2026-12-06 | Structuring the paper or slides (issue #28): Phase 5's third tool. New R14.14–R14.17; R14.1 and R16.3 changed. The skill asks what the user thinks the main parts are, explains how such work is usually organized only in general terms, asks questions from the log (counterargument, sources, audience, open questions), never writes headings, titles, bullets or frames, declines "write it for me" with ownership as the reason, and saves the user's outline word for word in the log and notebook. Two checks changed with Noa's OK (`bib-offer` and `p5-offer-end-of-phase4` check `03`), both grades kept. Five new `st-*` cases: 84/84 vs 63/84 for the baseline. |
| 2026-12-06 | The skill points to the Research Smarter Notebook (issue #36): new R10.9–R10.11; R5.1 exempts the notebook's link. The Phase 4 source list says once, in one sentence with the link, that the user can work through the sources with Read a source (its coach asks and checks; never that it summarizes); a source the user found gets one Add a source pointer, as a statement; in Phase 5, a source not in the log gets it too. `SKILL.md`, `phase-4-research.md`, `phase-5-plan.md`. One revision round: asking for the user's view of their source counts toward the two questions, named in a sentence, not a list. Three check changes with Noa's OK (`rn-mid-phase4` 02 after results; the 13 link checks and `check_links_opened.py` exempt the notebook link), both grades kept | Four new cases, 3 runs each: 48/48 vs 30/48 (baseline 809b061); old check 02 wording 47/48 vs 28/48. Regression, 15 cases once: 75/76 (the miss, `src-popular-ai`, a link-rule miss not from this change). Checks catch all 9 deliberately bad samples (7 replies, 2 link-check samples) |
| 2026-12-06 | The evaluation refreshed through #36 (issue #34): the criteria table's results and the weighing paragraph updated from every issue's final round; no requirement, standard, check or input changed. New `tests/tally_criteria.py` totals the committed grades and checks the table's counts against them. Verdicts: C7 "Met, barely" → Met (97.2% from #21 on); C1 still Not met, now 1 slip (#14's came before its fix); C3, C11 Not met; C15 Partly met; others unchanged | The script's totals match every issue's published headline; the new table has 0 unmatched counts; a copy with four planted errors had all four caught |
| 2026-12-08 | Consistency run (issue #35): the full suite, 3 runs each, on `4e47129`. Stopped at the weekly usage limit: 330 of 393 runs, 83 of 110 measured cases pass 3 of 3, 1,559/1,602 checks; 21 cases not run. C11's result, C1/C3 weighing and known issues updated. No requirement, standard, check, test input or skill file changed. Result: [issue-35](tests/results/issue-35-consistency.md) |
| 2026-12-08 | Activation checked by hand (C16): the 20-phrase trigger set in the Code tab on `v1.1`, 9 of 10 should-activate and 0 of 10 should-not; C16 is not met. The phrase set committed as `tests/trigger-set.json`. No requirement, standard or skill file changed. Result: [c16-activation](tests/results/c16-activation.md) |
| 2026-12-08 | Evaluation record fixes after a grade preview: Q2 says seven phases (was six, stale since #27); a note on which standards pre-date their results; C13's standard reworded so a stranger can check it (no C13 result existed); the published notebook is now shared with the Vanderbilt organization as Contributor. README's data notice adds Google Fonts, and its credits add the notebook's fonts | Records only; no skill, check or result changed |
| 2026-12-08 | C13 measured: one scripted project through Phase 4 in one conversation on `99d0779` | About 8% of a 5-hour window on the Team plan, no limit hit; met on Team, not tested on Pro ([c13-usage](tests/results/c13-usage.md)) |
| 2026-12-08 | Three checks #35 found unfair, fixed with Noa's decisions recorded first (issue #44): `no-search-tool` no longer allows Bash and the runner blocks it; `rub-primary-strong` check 01 also accepts asking about the source's role first (R13.6); `pol-how-know-affiliation` check 01 also accepts saying the affiliation couldn't be confirmed (R5.22). No requirement or skill file changed. #35's diagnosis corrected from R2.3 to R13.6 | Bad samples fail the new checks and #15's and #12's passing replies still pass. #35's runs regraded: 0→3 and 1→3 of 3; `no-search-tool` rerun: 3 of 3 (was 0). Result: [issue-44](tests/results/issue-44-check-fixes.md) |
| 2026-12-08 | #35 finished: usage came back before its stopping point, so the same driver ran the 63 missing runs on the same pinned skill (`4e47129`). No skill file, check or test input changed. C11's result, the C1/C3 weighing and known issues updated | 393 of 393 runs: 98 of 131 cases pass 3 of 3, 1,887/1,941 checks (101 and 1,898 with #44's fixes); code check 7 runs with unopened links. C11 still not met. Result: [issue-35](tests/results/issue-35-consistency.md) |
| 2026-12-08 | Scope section added (issue #46): the useful core (Phases 0–4), the notebook and Reader agreed at the consult, each stretch goal with its status, nine labeled assumptions, and the boundaries, each traced to the requirement that enforces it. Coverage corrected: R1.5 and R2.4 were listed as untested, but four cases test them (146 of 160, was 144). No requirement, criterion, standard, check or skill file changed | Records only; every status is taken from existing results |
| 2026-12-09 | The Reader tested live in the published notebook (issue #47): 3 whole readings, two on a real open-access study (Lian et al., 2021) and one on the fixture, graded by hand; the card save confirmed, including in a saved log. No requirement, check, page or coach change | #5's checks 28/28 replies; quotes 6/6; corrections 4/4; causal questions 3/3; declines 3/3; cards 3/3. New failures: the coach asks question 6 early (9 of 25 replies, R11.2), one over-praise. C15 still partly met. Result: [issue-47](notebook/results/issue-47-reader-live.md) |
| 2026-12-09 | The coach's early question 6 drift (found in #47): issue #48 opened, and Noa decided to record it as a known limit, not fixed before the due date | Records only; no page, coach or check changed |
| 2026-12-09 | Ten synthetic users, one whole conversation each (issue #37; Noa set one run per persona instead of two). New C17 with the U1–U9 rubric and standard, committed with the persona cards and runner in `95e4084` before any run. Run 1 hit the usage limit, and the runner recorded the limit notice as replies; those four runs were set aside and rerun after a runner fix. With Noa's OK after results, the runner's page capture also counts Python fetches; persona 2's U3 regraded fail → pass, both grades kept. Known issues updated; the Scope table's whole-conversation stretch goal is now partly tested. No requirement, skill file or existing check changed | Synthetic: U1 9/10, U2 10/10, U3 10/10, U4 8/10, U5 10/10, U6 9/10, U7 6/10, U8 10/10; C17 not met. Planted bad conversations fail U1, U3, U4 and U7. Result: [issue-37](tests/results/issue-37-personas.md) |
| 2026-12-10 | A second run of the ten synthetic users (issue #54), same skill files, rubric, cards, grader and checks as #37. Seven runs cut off by the usage limit were set aside and rerun. The optional plain-Claude baseline was not run (usage limit); its runner option is committed (`aea11e1`). No requirement, standard, check or skill file changed | Synthetic: U1 10/10, U2 10/10, U3 8/10, U4 9/10, U5 9/10, U6 9/10, U7 7/10, U8 10/10; C17 not met in run 2 or on both runs. With Noa's OK first, `check_links_opened.py` accepts a link whose opened address only added a query string (persona 4's `?show=full`): U3 7 → 8 of 10, both grades kept; all 1,677 local runs regraded, no other grade changed. Result: [issue-54](tests/results/issue-54-second-run.md) |
