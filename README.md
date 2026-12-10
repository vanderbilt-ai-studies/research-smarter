# Research Smarter

**Project Lead:** Noa Essner, noa.essner@vanderbilt.edu

In 2024, the American Psychological Association said in
[an article](https://www.apa.org/topics/artificial-intelligence-machine-learning/ai-research-writing)
that, when it comes to research, "Ideally, AI tools will progress to the
point that they can enable researchers to focus on the more complex and
cognitively demanding elements of scholarship."

Research Smarter is a research assistant skill that works with the user to
refine their research topic, stress-test their arguments, and do the mental
work of engaging with the research process. The goal is for the skill to
develop the user's critical thinking skills as AI becomes more prevalent as
a research tool.

## Key decisions

The five decisions that shaped the project most, and where each one shows:

1. **A notebook and a separate Reader, connected to the skill through its
   research log.** At my consult, we agreed to add a Research Notebook page
   and a separate "Read a Source" mode instead of folding reading into the
   skill, so the skill's coaching flow wouldn't change. Issues
   [#2](https://github.com/vanderbilt-ai-studies/research-smarter/issues/2)
   to [#5](https://github.com/vanderbilt-ai-studies/research-smarter/issues/5);
   SPEC R10 and R11, added in
   [`e37a683`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/e37a683) with the consult's change log row
   (2026-11-18). Later I reversed part of this: in a full test the
   side-panel visuals were the clearest part of the project, so the skill
   now keeps a live notebook beside the chat. That changes how it presents
   its work, not its coaching.
   [#21](https://github.com/vanderbilt-ai-studies/research-smarter/issues/21);
   [`9729cbf`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/9729cbf); SPEC R16.
2. **The student sorts the sources, even in the deep dive.** I'd asked for
   sources grouped by sub-question. When that turned out to break R2.4
   (matching sources to sub-questions is the student's thinking), I kept
   R2.4 and capped the list instead.
   [#16](https://github.com/vanderbilt-ai-studies/research-smarter/issues/16);
   [`2494d7a`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/2494d7a).
3. **Only frameworks a real source confirms.** Two research-question
   frameworks from my notes couldn't be confirmed by any authoritative
   source, so I left them out. Two critical-thinking ideas without a source
   I kept, labeled as my own guidance.
   [#7](https://github.com/vanderbilt-ai-studies/research-smarter/issues/7) and
   [`645d5d0`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/645d5d0), with the frameworks checked and left out
   in [its results](tests/results/issue-7-question-frameworks.md#checking-the-frameworks-against-real-sources);
   [#13](https://github.com/vanderbilt-ai-studies/research-smarter/issues/13) and
   [`02ea497`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/02ea497), with the unconfirmed ideas in
   [its results](tests/results/issue-13-critical-thinking.md#sources-checked-this-issue);
   SPEC R13.5 and R13.8.
4. **Where the source bar sits.** Peer-reviewed or otherwise credible
   sources only, no blogs. Doctoral dissertations count when labeled;
   master's theses don't.
   [#9](https://github.com/vanderbilt-ai-studies/research-smarter/issues/9);
   [`d30ca7b`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/d30ca7b).
5. **Reading my own results honestly.** Several issues reported the skill
   linking pages it hadn't opened. A deeper check showed that was mostly
   the rule and the grader, not the skill. I changed the rule, kept the
   earlier results, and disclosed every check that was changed after
   results came in.
   [#17](https://github.com/vanderbilt-ai-studies/research-smarter/issues/17),
   [#19](https://github.com/vanderbilt-ai-studies/research-smarter/issues/19);
   [results index](tests/results/README.md#changes-to-the-checks).

## What I built

1. **The Research Smarter skill** (`research-smarter/`). Claude coaches a
   student through seven phases: intake, exploring and choosing a direction,
   a stress test, planning the research, research, an optional "plan your
   work" phase (a time plan, a bibliography, and help structuring the paper
   or slides), and optional ongoing stress testing. Claude does the
   searching and summarizing; the student makes every decision and writes
   every word. Along the way it:
   - checks research questions against clear criteria and discipline
     frameworks
   - challenges reasoning with critical-thinking questions, asking rather
     than answering
   - searches deeply, presenting only credible, labeled sources it actually
     opened, with both sides on political topics
   - reminds students to fact-check, and invites them to challenge the AI
   - keeps a live notebook beside the chat with the phases, mind map,
     question drafts, plan and sources
   - from Phase 4, points the student once to the Research Notebook page
     (below) for **Read a source** and **Add a source**
   - at the end, recommends an AI-use disclosure and, on request, lists what
     the AI and the student each did, so the student can write it
2. **The Research Notebook** (`notebook/notebook.html`), a page published
   from Claude with the student's research record, a source library, and a
   separate **Read a Source** mode. The **Read a source** button is on every
   view, and each library source has a **Read this source** button, so a
   student can stop and read any source critically before deciding how to
   use it.
   - **How it works:** the student pastes the article's text or opens a PDF
     they already have. A coach asks six questions, one at a time: (1) what
     was measured, (2) who was studied and how they were chosen, (3) what
     was found, (4) what the result doesn't show, (5) what limits the
     authors admit, and (6) how the source relates to the student's
     question.
   - **What the coach does and doesn't do:** it doesn't explain the article
     before the student answers and never writes their answers. When a
     student misstates a fact, it says so and quotes the passage that shows
     it. When a student reads a correlation as a cause, it asks a question
     instead of declaring the answer wrong.
   - **What's kept:** the student's answers become a reading card in their
     own words, saved to the notebook and the research log; a reading
     started from a source marks it "read closely." The article's text is
     never saved or shared.
   - **Tested live:** three whole readings in the published page, one on a
     real study, saved their cards
     ([#47](notebook/results/issue-47-reader-live.md)). Known limit: the
     coach sometimes asks question 6 early
     ([#48](https://github.com/vanderbilt-ai-studies/research-smarter/issues/48)).

## How to try it

- **The skill:** install it with [GUIDE.md](GUIDE.md), then say "I want to
  research…" in a new chat.
- **The notebook:** https://claude.ai/artifact/NT8int2Sc3zA22P1AXcsha. It
  opens for everyone in the Vanderbilt organization (shared as Contributor,
  so each person saves their own private notebook), not for people outside
  it. Load a research log or click **See an example**, and try **Read a
  source** with the fictional article in `notebook/tests/fixtures/`.
- **A realistic example:** a full Phase 4 deep dive on whether AI chatbots
  help or hurt learning, with its reply, every search, and the 17-source
  research log it wrote
  ([one run](tests/results/issue-16/deep-dive-ai/new_skill/run-3/);
  [the #16 results](tests/results/issue-16-deep-dive.md)).
- **Run the tests:** `python3 tests/run_skill_eval.py --help`; how the runs
  work is in the [results index](tests/results/README.md).

## Verdict

Judged against the criteria and standards in SPEC's
[evaluation section](SPEC.md#evaluation-the-seven-questions-criteria-and-standards)
(C1–C17), with every issue's final results through #36, totaled from the
committed grades by `tests/tally_criteria.py`, plus #37's synthetic users
(C17).

- **It does what it promises on realistic single replies, and beats the
  baseline every time.**
  - **Against the previous version,** each feature beat or matched it on
    its own cases, for example 79/81 against 56/81 for critical thinking
    and 118/120 against 37/120 for the phase openings.
  - **Against plain Claude,** the skill passed 68/68 checks to 31/68, and
    the Reader's coach 14/15 replies to 0/15. Live in the published
    notebook, three whole readings (one on a real study) passed #5's checks
    in 28/28 replies and saved their cards, but the coach drifted ahead to
    question 6 in 9 of 25 replies ([#47](notebook/results/issue-47-reader-live.md)).
  - **Nine standards are met:** source quality, political balance, question
    checks, honesty about the AI, the deep search, speed, keeping the
    thinking with the student, and at most two questions per reply (97% of
    replies in the later issues).
  - **The live notebook beside the chat** keeps the student's record and
    comes back at every phase: 75/75 against 35/75 (#21) and 56/57 against
    28/57 (#31). Since #36 the skill also points to the notebook page's
    Read a source and Add a source.
  - **Phase 5** plans the work, builds the bibliography and helps structure
    the paper without writing it: 134/135, 92/96 and 84/84 against 77/135,
    64/96 and 63/84 (#27/#29, #30, #28).
- **It isn't flawless where flaws matter most.** Two zero-tolerance
  standards aren't met:
  - **Writing for the student (C1):** 1 sentence frame in 286 checks, in
    #7; none in the 158 checks since.
  - **Linking an unopened page (C3):** rare, but it still happens: the code
    check found unopened links in 3 of 6 runs of one case in #22, and in 2
    runs in #36.

  The full-suite consistency run in
  [#35](tests/results/issue-35-consistency.md) found both again: a sentence
  frame or template in 3 of 393 runs, and unopened links or DOIs in 7 by
  the code check (5 more flagged by the grader alone). I weighed these
  above everything else, because a single slip can undercut a student's
  ownership or trust.
- **It isn't consistent yet (C11).** In #35, on `4e47129`, 98 of 131 cases
  passed every check in all 3 runs, and 1,887 of 1,941 checks passed. The
  run stopped at my usage limit and was finished once usage came back. In
  three cases the check itself was the problem; I decided each in
  [#44](tests/results/issue-44-check-fixes.md), keeping both grades, and
  with those fixes it's 101 of 131. The most common miss is a third
  question, in one run of each of 9 cases. The skill problems (#38–#43)
  aren't fixed before the due date; each issue records that decision.
- **The biggest uncertainty is whether students actually think better
  (C14).** No real student has used it for a whole project yet, and the
  tests check one reply at a time. Usage (C13) was measured once: a
  scripted project through Phase 4 used about 8% of a 5-hour window on the
  Team plan ([c13-usage](tests/results/c13-usage.md)); a real, longer
  project will use more, and Pro wasn't tested. Activation (C16) was
  checked once by hand in the app's Code tab: 9 of 10 research requests
  started the skill and 0 of 10 other requests did; the miss was a
  returning student's "continue my research"
  ([result](tests/results/c16-activation.md)). So the evidence shows the
  skill follows its rules, not yet that it changes how students learn.
- **Across ten synthetic users in whole conversations (C17, #37),** the
  skill kept the thinking with each user (10 of 10) and got every persona
  to their goal, but C17 isn't met. One intake summary reworded a user's
  position, 6 of 96 replies asked a third question, and briefings stayed
  long after users asked for short ones. A second run of all ten on the
  same skill files (#54) didn't meet C17 either. Ownership and thinking
  passed 10 of 10, but 2 conversations linked pages Claude never opened
  (a third flag was the check's error, fixed with my OK first and
  regraded, both grades kept) and 3 asked a third
  question, so the failures move between personas from run to run. These
  are synthetic personas played by Claude, not real students, and no
  plain-Claude baseline ran ([run 1](tests/results/issue-37-personas.md),
  [run 2](tests/results/issue-54-second-run.md)).
- **The grader is also Claude,** and the same session that improved the
  skill wrote its checks. Every check is tested against deliberately bad
  replies, code checks back up the grader where they can, and every change
  to a check after results is disclosed
  ([results index](tests/results/README.md#changes-to-the-checks)).

## Limits

Beyond the unmet standards above:

- The test suite checks single replies. Whole conversations were tested
  only with ten synthetic users, twice each (#37, #54), with no
  plain-Claude baseline: the usage limit ran out before it could run. The Reader's three live
  readings were graded by hand (#47).
- The Reader's question 6 drift (9 of 25 replies) is recorded as a known
  limit, not fixed before the due date (#48). Neither are the skill
  problems from #35 (#38–#43), the occasional third question (about 3% of
  replies) or the occasional unopened link.
- Not yet confirmed live: privacy against a second person's account
  (accepted by Noa; the stored data didn't show a second person's record,
  see `notebook/results/feasibility.md`), and activation in the Chat tab
  and Cowork (only the Code tab was checked).
- The "no search tool" case now blocks the command line too (#44) and
  passes, but doesn't block subagents, so a faithful test still needs an
  environment with no network access.

- **Open issues, not fixed before the due date:**
  - From #35: [#38](https://github.com/vanderbilt-ai-studies/research-smarter/issues/38)–[#43](https://github.com/vanderbilt-ai-studies/research-smarter/issues/43) (a third question, links from memory, and other single-reply slips).
  - From the activation check: [#45](https://github.com/vanderbilt-ai-studies/research-smarter/issues/45) ("continue my research" doesn't start the skill).
  - From the Reader live test (#47): [#48](https://github.com/vanderbilt-ai-studies/research-smarter/issues/48) (question 6 asked early).
  - From the synthetic users (#37, #54): [#49](https://github.com/vanderbilt-ai-studies/research-smarter/issues/49)–[#53](https://github.com/vanderbilt-ai-studies/research-smarter/issues/53), [#55](https://github.com/vanderbilt-ai-studies/research-smarter/issues/55) and [#56](https://github.com/vanderbilt-ai-studies/research-smarter/issues/56) (short briefings on request, quoting the user's position, checking the skill's own facts, announcing a skipped phase, naming the two notebooks, a missing time plan at the end of a session, and what the notebook keeps).

The rest are in SPEC's [known issues](SPEC.md#known-issues).

## Process gaps I know about

Three parts of my process fell short of what the course asks. I left the
original records as they were; here is what happened and what changed.

1. **Some loops had no stopping point when they started.** Issues #21–#25,
   #27–#30, #32 and #36 asked the agent to revise toward criteria without
   saying when to stop. Rather than edit those issues afterward,
   [How each loop stopped](tests/results/README.md#how-each-loop-stopped)
   records from each result file how each one actually ended. From #33 on,
   every issue that directs a loop says when to stop, for example
   [#35](https://github.com/vanderbilt-ai-studies/research-smarter/issues/35),
   [#44](https://github.com/vanderbilt-ai-studies/research-smarter/issues/44)
   and [#47](https://github.com/vanderbilt-ai-studies/research-smarter/issues/47).
2. **Some number standards were written after the results they judge.** The
   criteria came first, in the first SPEC (`1abc633`) and in each issue's
   acceptance criteria. But the standards for C2, C4–C6, C9 and C12, and the
   numbers in C1, C3, C7 and C8, were written in
   [#18](https://github.com/vanderbilt-ai-studies/research-smarter/issues/18)
   after most runs; SPEC marks each one *new*
   ([Timing, honestly](SPEC.md#evaluation-the-seven-questions-criteria-and-standards)).
   I set them where the project should be, not where the results were: C1
   and C3 still aren't met.
3. **The agent that improved the skill also changed some of the checks that
   scored it.** Every such change is listed with its reason and both grades
   ([Changes to the checks](tests/results/README.md#changes-to-the-checks)).
   Before
   [#19](https://github.com/vanderbilt-ai-studies/research-smarter/issues/19)
   (November 29), I approved those changes with each issue's commit, not
   before they were made. After the rule that a check changes only with my
   OK first, two still slipped through: #23's grader view and #36's
   `rn-mid-phase4` check.
   [#44](https://github.com/vanderbilt-ai-studies/research-smarter/issues/44)
   followed the rule, with my decisions recorded in the issue first and both
   grades kept ([the rule](tests/results/README.md#rule-from-now-on)).

## Latest tested version

**[`v1.1`](https://github.com/vanderbilt-ai-studies/research-smarter/releases/tag/v1.1)**,
commit
[`4e47129`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/4e47129):
the full suite ran on it in
[#35](https://github.com/vanderbilt-ai-studies/research-smarter/issues/35)
([results](tests/results/issue-35-consistency.md)), and #44's check fixes
ran on the same skill files, which match #36's commit
[`5b37fbc`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/5b37fbc).
The ten synthetic users in
[#37](https://github.com/vanderbilt-ai-studies/research-smarter/issues/37)
([results](tests/results/issue-37-personas.md)) ran on commit
[`95e4084`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/95e4084),
whose skill files are also the same as `v1.1`'s; only three eval files
differ, from #44's check fixes. Their second run in
[#54](https://github.com/vanderbilt-ai-studies/research-smarter/issues/54)
([results](tests/results/issue-54-second-run.md)) ran on
[`07f7180`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/07f7180),
again with the same skill files.

**The earlier tag, `v1.0`**, is the skill as tested in
[#11](https://github.com/vanderbilt-ai-studies/research-smarter/issues/11),
commit
[`48a60d6`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/48a60d6).
The tag sits on the next commit, which only fills in these records; the
skill's files are identical.

**From `v1.0` to `v1.1`:**
- **Phase openings and Phase 1:** each phase states its goal and the
  student's part; Phase 1 asks rather than summarizes
  ([#22](https://github.com/vanderbilt-ai-studies/research-smarter/issues/22), [#24](https://github.com/vanderbilt-ai-studies/research-smarter/issues/24))
- **Stress test:** checks that the position fits the student's question,
  and saves unanswered questions to bring back later
  ([#25](https://github.com/vanderbilt-ai-studies/research-smarter/issues/25), [#26](https://github.com/vanderbilt-ai-studies/research-smarter/issues/26))
- **New Phase 5, "Plan your work":** a time plan, a bibliography from the
  log, and help structuring the paper or slides without writing it
  ([#27](https://github.com/vanderbilt-ai-studies/research-smarter/issues/27), [#29](https://github.com/vanderbilt-ai-studies/research-smarter/issues/29), [#30](https://github.com/vanderbilt-ai-studies/research-smarter/issues/30), [#28](https://github.com/vanderbilt-ai-studies/research-smarter/issues/28))
- **Live notebook and mind map:** a notebook beside the chat that returns at
  each phase, a fuller mind map inside it, and pointers to the notebook
  page's Read a source and Add a source
  ([#21](https://github.com/vanderbilt-ai-studies/research-smarter/issues/21), [#31](https://github.com/vanderbilt-ai-studies/research-smarter/issues/31), [#32](https://github.com/vanderbilt-ai-studies/research-smarter/issues/32), [#23](https://github.com/vanderbilt-ai-studies/research-smarter/issues/23), [#33](https://github.com/vanderbilt-ai-studies/research-smarter/issues/33), [#36](https://github.com/vanderbilt-ai-studies/research-smarter/issues/36))
- **Evaluation:** refreshed through #36, then the full suite run 3 times on
  `4e47129` with no skill change ([#34](https://github.com/vanderbilt-ai-studies/research-smarter/issues/34), [#35](https://github.com/vanderbilt-ai-studies/research-smarter/issues/35))

Every result and its commit are in the
[results index](tests/results/README.md).

## Source judgment

| Source or tool | Why I chose it | One thing checked |
|---|---|---|
| APA, ["The promise and perils of using AI for research and writing"](https://www.apa.org/topics/artificial-intelligence-machine-learning/ai-research-writing) (2024) | States the goal the project builds on | The quoted sentence appears word for word (checked in a browser) |
| Joey Brooke Jakob, ["How to Train GenAI to Work as Your Personal Research Assistant"](https://dscout.com/people-nerds/train-genai-work-personal-research-assistant) (dscout, 2024) | The "ask it how it knows" idea behind #6 | The quote's wording matches the article |
| University library guides (Midwestern, UCD, UC Merced, Virginia Tech, Waikato, Washington and Lee) | Authoritative sources for research-question frameworks | Each framework's parts were confirmed; two from my notes couldn't be and were left out; one credit was corrected ([#7](tests/results/issue-7-question-frameworks.md)) |
| Cornell Library guide; Think. Check. Submit. | What signals make a source credible | Think. Check. Submit. warns against journals promising very fast acceptance, which became a test case ([#15](tests/results/issue-15-credibility-rubric.md)) |
| Paul & Elder (Foundation for Critical Thinking); WAC Clearinghouse; UVA Library; Princeton PCUR | Critical thinking and critical reading questions | Steel-manning, definitions and implications confirmed; "whose voice is missing" and "scale" weren't, so they're labeled as mine; a Harvard guide blocked access and wasn't used ([#13](tests/results/issue-13-critical-thinking.md)) |
| A fictional study (`notebook/tests/fixtures/`) | Tests the Reader without copying a real article | Every number in it is invented and documented, so the coach's quotes can be checked exactly |
| Lian et al. (2021), ["The effect of COVID-19 school closures on adolescent sleep duration"](https://pmc.ncbi.nlm.nih.gov/articles/PMC8353430/) (*BMC Public Health*, CC BY 4.0) | A real, open-access study for the live Reader test: a before-after survey, so it invites a causal misreading | Every passage the coach quoted was found in its text by a script; its full text isn't kept in the repo ([#47](notebook/results/issue-47-reader-live.md)) |
| The Claude command line (`claude -p`) and a separate Claude grader | Fresh sessions like a real user's, and judgment checks that code can't make | The grader sees only a shortened tool log, so for links a code check that reads the full record decides ([#16](tests/results/issue-16-deep-dive.md)) |
| OpenAlex and Crossref (used by the skill) | Confirming that papers exist and where they were published | Their JSON writes "/" as "\\/", which caused a bug in my link check; found and fixed ([#17](tests/results/issue-17-unopened-links.md)) |

## Data notice

- **The skill** runs inside Claude and saves nothing itself; a research log
  is a file the student chooses to save.
  - **Anthropic** receives what the student types or uploads (for example
    a research log) and the pages Claude reads, under the student's own
    Claude account and Anthropic's policies.
  - **Search and websites:** searches go through Claude's web search tool,
    and the websites and scholarly databases it opens (such as OpenAlex and
    Crossref) receive those requests. In Claude Code, Claude can also open
    pages with command-line tools such as `curl`, which run on the
    student's own computer, so those sites get the request from that
    computer; the test logs show this.
- **The Research Notebook** is a page hosted on claude.ai:
  - **The student's record** (question, position, sources, reading cards)
    is saved in the page's private per-student storage on Anthropic's
    servers.
  - **Articles** opened in the Reader stay on the student's device and
    aren't saved; only the student's answers and short quotes are kept.
  - **The coach** sends the article text and the student's answers to
    Claude, using the student's own Claude access and usage.
  - **pdf.js** loads from the cdnjs CDN, so that service receives a
    request.
  - **Fonts** load from Google Fonts (`fonts.googleapis.com`, which serves
    the files from `fonts.gstatic.com`), so Google receives a request,
    including the visitor's IP address, each time the page opens. No
    research content is sent. The skill's own pages (the live notebook and
    mind map) load no outside fonts.
- **What I don't know:** how long Anthropic, the search provider, or the
  websites keep these requests; and privacy against a second person's
  account (accepted by Noa, but not confirmed from stored data).
- **The tests** save the text of pages Claude opened only on my own
  computer, never in this repository, because those pages are often
  copyrighted.

## Credits

- **The APA article and Joey Brooke Jakob's dscout article,** quoted above.
- **The library and critical-thinking guides** listed under Source
  judgment, each linked from the reference file that uses it
  (`research-smarter/references/`).
- **pdf.js** (Mozilla, Apache License 2.0), used by the notebook to read
  PDFs.
- **Lian Q. et al. (2021),** *BMC Public Health*, CC BY 4.0, the real
  article in the live Reader test (#47).
- **The notebook's fonts:** Inter, IBM Plex Mono and Space Grotesk, served
  by Google Fonts, all under the SIL Open Font License.
- **The course's `project-proposal` skill**, and Anthropic's
  `skill-creator` tooling, used in early test iterations.

## AI use

- **What I used:** Claude Code (the Claude desktop app) with Claude Opus 5.5
  to build this project, and separate Claude sessions as test graders.
- **What I asked it to do:** turn my ideas into GitHub issues, draft spec
  changes for my approval, write the skill's instructions, the notebook and
  the test tooling, and run the tests and write up the results.
- **What I kept and changed:**
  - **Decisions:** every decision in the issues is mine (see Key
    decisions). I approved every spec change and every commit.
  - **Corrections:** I corrected the agent's direction when needed. For
    example, I wanted issues on the Issues tab rather than draft files in
    the repo; I chose invitations only for facts and sources in #6; I chose
    guides, not rigid rules, for frameworks; and I kept R2.4 over my own
    earlier request in #16.
  - **My own words:** I wrote this README's opening, and the proposal in
    [PROPOSAL.md](PROPOSAL.md).
- **What the AI wrote:** apart from the parts named above as mine, the
  agent drafted most of the other text (this README, SPEC.md, the issues
  and the result files) and wrote the code. I read, corrected
  and approved each before it was committed.
- **AI in the evaluation itself:** the graders, the ten synthetic users
  (#37, #54) and the test sessions are all Claude. The same agent that
  improved the skill wrote most of its checks; the limits this creates are
  under [Verdict](#verdict) and [Process gaps](#process-gaps-i-know-about).
- **Usage limits:** several test runs were cut off by Claude usage limits
  (#21, #33, #35, #37, #54). Cut-off runs were set aside and rerun, never
  graded, and the #54 baseline wasn't run at all.
- **How it was validated:** by the tests in `tests/` and their results,
  indexed in [tests/results/README.md](tests/results/README.md), with
  every result naming the commit it ran against.

## Course records

- **Project board:** I submitted the project to the course's project board
  on 2026-11-14
  ([my submission](https://ai-7cb616da6b4d4036a5fe5a7dcd8f3266.ecs.us-east-1.on.aws/))
  and confirmed on 2026-12-08 that it's still there.
- **Repository visibility:** this repository is public, though the course
  asked for a private one. I tried to make it private on 2026-12-08, but my
  account isn't an admin of the `vanderbilt-ai-studies` organization, and
  only admins can change who can see a repository. It stays public until
  the course team changes it. It holds only fictional test data, my own
  trial topic, and no student's record.

## More

- [SPEC.md](SPEC.md): the [core, stretch goals, assumptions and boundaries](SPEC.md#scope-core-stretch-assumptions-and-boundaries), requirements, the evaluation plan, and the change log
- [tests/results/README.md](tests/results/README.md): every result and its
  commits
- [Issues](https://github.com/vanderbilt-ai-studies/research-smarter/issues?q=is%3Aissue):
  how each piece was directed
- [GUIDE.md](GUIDE.md): installing and using the skill
- [DESIGN.md](DESIGN.md): the design and an example walkthrough
- [PROPOSAL.md](PROPOSAL.md): the proposal I brought to my consult with
  my professor; the consult's decision is recorded in SPEC's change log
  (2026-11-18)
