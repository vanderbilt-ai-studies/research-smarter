# Research Smarter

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
   SPEC R10 and R11. Later I reversed part of this: in a full test the
   side-panel visuals were the clearest part of the project, so the skill
   now keeps a live notebook beside the chat. That changes how it presents
   its work, not its coaching.
   [#21](https://github.com/vanderbilt-ai-studies/research-smarter/issues/21);
   SPEC R16.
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
   [#7](https://github.com/vanderbilt-ai-studies/research-smarter/issues/7),
   [#13](https://github.com/vanderbilt-ai-studies/research-smarter/issues/13);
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
   student through a research project in seven phases: intake, exploring
   and choosing a direction, a stress test, planning the research, research,
   an optional "plan your work" phase with a time plan, a bibliography
   and help structuring the paper or slides,
   and optional ongoing stress testing. Claude does the searching and summarizing; the
   student makes every decision and writes every word. Along the way it:
   - checks research questions against clear criteria and discipline
     frameworks
   - challenges reasoning with critical-thinking questions, asking rather
     than answering
   - searches deeply, presenting only credible, labeled sources it actually
     opened, with both sides on political topics
   - reminds students to fact-check, and invites them to challenge the AI
     itself
   - keeps a live notebook beside the chat with the phases, the mind map,
     the student's question drafts, the plan and the sources
   - in Phase 4 and later, points the student once to the Research
     Notebook page (below) for **Read a source** and **Add a source**
   - at the end, recommends an AI-use disclosure and, on request, lists what
     the AI did and what the student did, so the student can write it
2. **The Research Notebook** (`notebook/notebook.html`), a page published
   from Claude. It holds the student's research record and a source
   library, and has a separate **Read a Source** mode. There, a coach asks
   six fixed questions and checks the student's answers against the
   article, then saves a reading card in the student's words.

## How to try it

- **The skill:** install it with [GUIDE.md](GUIDE.md), then say "I want to
  research…" in a new chat.
- **The notebook:** https://claude.ai/artifact/NT8int2Sc3zA22P1AXcsha. It
  opens for everyone in the Vanderbilt organization (shared as Contributor,
  so each person can save their own private notebook); people outside the
  organization can't open it. Load a research log or click
  **See an example**, and try **Read a source** with the fictional article in
  `notebook/tests/fixtures/`.
- **A realistic example of the skill at work:** a full Phase 4 deep dive on
  whether AI chatbots help or hurt learning, with its reply, every search,
  and the 17-source research log it wrote
  ([one run](tests/results/issue-16/deep-dive-ai/new_skill/run-3/), described
  in [the #16 results](tests/results/issue-16-deep-dive.md)).
- **Run the tests:** `python3 tests/run_skill_eval.py --help`; how the
  runs work is in the [results index](tests/results/README.md).

## Verdict

Judged against the criteria and standards in SPEC's
[evaluation section](SPEC.md#evaluation-the-seven-questions-criteria-and-standards)
(C1–C16), with every issue's final results through #36. The counts come
from `tests/tally_criteria.py`, which totals the committed grades.

- **It does what it promises on realistic single replies, and beats the
  baseline every time.**
  - **Each feature beat or matched the previous version** on its own test
    cases, for example 79/81 against 56/81 for critical thinking and
    118/120 against 37/120 for the phase openings.
  - **Against plain Claude,** the skill passed 68/68 checks to 31/68, and
    the Reader's coach 14/15 replies to 0/15.
  - **The standards met:** nine, covering source quality, political
    balance, question checks, honesty about the AI, the deep search, speed,
    keeping the thinking with the student, and at most two questions per
    reply (97% of replies in the later issues).
  - **The live notebook beside the chat** keeps the student's record as
    they go, and comes back at every phase: 75/75 against 35/75 (#21) and
    56/57 against 28/57 (#31). Since #36 the skill also points to the
    notebook page's Read a source and Add a source.
  - **Phase 5** plans the work, builds the bibliography and helps
    structure the paper without writing it: 134/135, 92/96 and 84/84
    against 77/135, 64/96 and 63/84 (#27/#29, #30, #28).
- **It isn't flawless where flaws matter most.** Two standards with zero
  tolerance aren't met:
  - **Writing for the student (C1):** 1 sentence frame in 286 checks, in
    #7. None in the 158 checks since.
  - **Linking an unopened page (C3):** rare, but it still happens. The
    code check found unopened links in 3 of 6 runs of one case in #22, and
    in 2 runs in #36.

  The full-suite consistency run in
  [#35](tests/results/issue-35-consistency.md) found both again: a sentence
  frame or template in 3 of 330 runs, and unopened links or DOIs in 9. I
  weighed these above everything else, because a single slip can undercut a
  student's ownership or trust.
- **It isn't consistent yet (C11).** In #35, on `4e47129`, 83 of the 110
  cases that ran passed every check in all 3 runs, and 1,559 of 1,602
  checks passed. The most common miss is a third question, in one run of
  each of 7 cases. 21 cases weren't run: my weekly usage limit ran out
  before the deadline, so they're listed as not run, not as passing. In
  three cases the check itself is the problem, which I still need to decide
  on.
- **The biggest uncertainty is whether students actually think better
  (C14).** No real student has used it for a whole project yet. The tests
  check one reply at a time. Usage (C13) was measured once: a scripted
  project through Phase 4 used about 8% of a 5-hour window on the Team plan
  ([c13-usage](tests/results/c13-usage.md)); a real, longer project will use
  more, and Pro wasn't tested.
  Activation (C16) was checked once by hand in the app's Code tab: 9 of 10
  research requests started the skill and 0 of 10 other requests did. The
  miss was a returning student's "continue my research"
  ([result](tests/results/c16-activation.md)). So the evidence shows the skill follows its
  rules, not yet that it changes how students learn.
- **The grader is also Claude,** and the same session that improved the
  skill wrote its checks. Every check is tested against deliberately bad
  replies, code checks back up the grader where they can, and every change
  to a check after results is disclosed
  ([results index](tests/results/README.md#changes-to-the-checks)).

## Limits

- Tests check single replies, not whole multi-turn projects, and the
  notebook's Reader was tested on one short fictional article.
- Not yet confirmed live:
  - saving a reading card in the notebook
  - privacy against a second person's account (accepted by Noa; the
    stored data didn't show a second person's record, see
    `notebook/results/feasibility.md`)
  - activation in the Chat tab and Cowork (the Code tab was checked: 9 of 10
    and 0 of 10)
- The occasional third question (about 3% of replies) or unopened link
  still happens.
- The last consistency run (#35) stopped at my weekly usage limit with 21
  of 131 cases not run, and its skill problems weren't fixed before the
  due date.
- The "no search tool" case can't be tested faithfully yet: with web search
  blocked, Claude still searched through the command line.

The rest are in SPEC's [known issues](SPEC.md#known-issues).

## Latest tested version

**[`v1.1`](https://github.com/vanderbilt-ai-studies/research-smarter/releases/tag/v1.1)**,
commit
[`4e47129`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/4e47129):
the full suite ran on it in
[#35](https://github.com/vanderbilt-ai-studies/research-smarter/issues/35)
([results](tests/results/issue-35-consistency.md)). Its skill files are the
same as #36's commit
[`5b37fbc`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/5b37fbc).

**The earlier tag, `v1.0`**: the skill as tested in issue
[#11](https://github.com/vanderbilt-ai-studies/research-smarter/issues/11),
commit
[`48a60d6`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/48a60d6).
The tag sits on the commit after it, which only fills in these records; the
skill's files are identical.

**From `v1.0` to `v1.1`:**
- [#22](https://github.com/vanderbilt-ai-studies/research-smarter/issues/22):
  every phase opens with its goal and the student's part
  ([`74a5d83`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/74a5d83))
- [#24](https://github.com/vanderbilt-ai-studies/research-smarter/issues/24):
  after the briefing, Phase 1 guides by asking instead of summarizing
  sources
  ([`dea4e79`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/dea4e79))
- [#27](https://github.com/vanderbilt-ai-studies/research-smarter/issues/27)
  and [#29](https://github.com/vanderbilt-ai-studies/research-smarter/issues/29):
  a new optional Phase 5, "Plan your work," with a time plan; ongoing stress
  testing is now Phase 6
  ([`6a42096`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/6a42096))
- [#25](https://github.com/vanderbilt-ai-studies/research-smarter/issues/25):
  the stress test first asks whether the position fits the student's own
  question and could actually work
  ([`46ce13d`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/46ce13d))
- [#26](https://github.com/vanderbilt-ai-studies/research-smarter/issues/26):
  questions the student can't answer yet are saved in the log and brought
  back during planning, research and drafting
  ([`a215933`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/a215933))
- [#30](https://github.com/vanderbilt-ai-studies/research-smarter/issues/30):
  Phase 5's second tool, the bibliography, from the sources in the log,
  never guessed and with no annotations written
  ([`7edf24c`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/7edf24c))
- [#21](https://github.com/vanderbilt-ai-studies/research-smarter/issues/21):
  a live notebook beside the chat for the whole project, with the mind map
  inside it, updated at each milestone; tested live in the Claude app through
  the Phase 3 plan
- [#31](https://github.com/vanderbilt-ai-studies/research-smarter/issues/31):
  the notebook's card and one fixed line come back at every phase opening,
  so the student doesn't scroll back for it; tested live in the Claude app
  through Phase 4
- [#32](https://github.com/vanderbilt-ai-studies/research-smarter/issues/32):
  Phase 1 tells the student the mind map is in the notebook and to scroll
  down to it, in one fixed sentence
- [#23](https://github.com/vanderbilt-ai-studies/research-smarter/issues/23):
  a fuller mind map, built from the key ideas in the student's topic: 6–10
  main avenues with 3–6 narrower ones each, many kinds of avenue, and dashed
  lines connecting strongly related branches
- [#33](https://github.com/vanderbilt-ai-studies/research-smarter/issues/33):
  when a key idea can grow or decline, like accountability or trust, the
  map shows how it could be rebuilt as well as how it erodes
- [#28](https://github.com/vanderbilt-ai-studies/research-smarter/issues/28):
  Phase 5's third tool, structuring the paper or slides: Claude asks what
  the main parts are, explains how such work is usually organized and asks
  about the student's choices, never writes headings or slide titles, and
  saves the student's outline word for word
  ([`b96b33d`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/b96b33d))
- [#36](https://github.com/vanderbilt-ai-studies/research-smarter/issues/36):
  in Phase 4 and for a bibliography source not in the log, the skill points
  once to the Research Smarter Notebook's Read a source and Add a source
  ([`5b37fbc`](https://github.com/vanderbilt-ai-studies/research-smarter/commit/5b37fbc))
- [#34](https://github.com/vanderbilt-ai-studies/research-smarter/issues/34)
  and [#35](https://github.com/vanderbilt-ai-studies/research-smarter/issues/35):
  the evaluation refreshed through #36, then the full suite run 3 times on
  `4e47129` (no skill change)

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
| The Claude command line (`claude -p`) and a separate Claude grader | Fresh sessions like a real user's, and judgment checks that code can't make | The grader sees only a shortened tool log, so for links a code check that reads the full record decides ([#16](tests/results/issue-16-deep-dive.md)) |
| OpenAlex and Crossref (used by the skill) | Confirming that papers exist and where they were published | Their JSON writes "/" as "\\/", which caused a bug in my link check; found and fixed ([#17](tests/results/issue-17-unopened-links.md)) |

## Data notice

- **The skill** runs inside Claude:
  - **What goes to Anthropic:** what the student types or uploads (for
    example a research log), and the pages Claude reads. This is handled
    under the student's own Claude account and Anthropic's policies.
  - **Who else gets requests:** when the skill searches, the search goes
    through Claude's web search tool, and the websites and scholarly
    databases it opens (such as OpenAlex and Crossref) receive those
    requests. In Claude Code, Claude can also open pages with command-line
    tools such as `curl`, which run on the student's own computer, so those
    sites get the request from that computer. The test logs show this.
  - **What the skill saves:** nothing itself. A research log is a file the
    student chooses to save.
- **The Research Notebook** is a page hosted on claude.ai:
  - **The student's record** (question, position, sources, reading cards)
    is saved in the page's private per-student storage on Anthropic's
    servers.
  - **Articles:** an article opened in the Reader stays on the student's
    device and isn't saved. Only the student's answers and short quotes are
    kept.
  - **The coach:** it sends the article text and the student's answers to
    Claude, using the student's own Claude access and usage.
  - **pdf.js:** loads from the cdnjs CDN, so that service receives a
    request.
  - **Fonts:** the page loads its fonts from Google Fonts
    (`fonts.googleapis.com`, which serves the font files from
    `fonts.gstatic.com`), so Google receives a request, including the
    visitor's IP address, each time the page opens. No research content is
    sent. The skill's own pages (the live notebook and mind map) load no
    outside fonts.
- **What I don't know:**
  - how long Anthropic, the search provider, or the websites keep these
    requests
  - privacy against a second person's account: accepted by Noa, but not
    confirmed from stored data
- **The tests:** they save the text of pages Claude opened only on my own
  computer, never in this repository, because those pages are often
  copyrighted.

## Credits

- **The APA article and Joey Brooke Jakob's dscout article,** quoted above.
- **The library and critical-thinking guides** listed under Source
  judgment, each linked from the reference file that uses it
  (`research-smarter/references/`).
- **pdf.js** (Mozilla, Apache License 2.0), used by the notebook to read
  PDFs.
- **The notebook's fonts:** Inter, IBM Plex Mono and Space Grotesk, served
  by Google Fonts, all under the SIL Open Font License.
- **The course's `project-proposal` skill**, and Anthropic's
  `skill-creator` tooling, used in early test iterations.

## AI use

- **What I used:** Claude Code (the Claude desktop app) with Claude Opus 5.5
  to build this project, and separate Claude sessions as test graders.
- **What I asked it to do:**
  - turn my ideas into GitHub issues
  - draft spec changes for my approval
  - write the skill's instructions, the notebook, and the test tooling
  - run the tests and write up the results
- **What I kept and changed:**
  - **Decisions:** every decision in the issues is mine (see Key decisions).
    I approved every spec change and every commit.
  - **Corrections:** I corrected the agent's direction when needed. For
    example, I wanted issues on the Issues tab rather than draft files in
    the repo; I chose invitations only for facts and sources in #6; I chose
    guides, not rigid rules, for frameworks; and I kept R2.4 over my own
    earlier request in #16.
  - **My own words:** I wrote this README's opening, and the proposal in
    [PROPOSAL.md](PROPOSAL.md).
- **How it was validated:** by the tests in `tests/` and their results,
  indexed in [tests/results/README.md](tests/results/README.md), with
  every result naming the commit it ran against.

## More

- [SPEC.md](SPEC.md): requirements, the evaluation plan, and the change log
- [tests/results/README.md](tests/results/README.md): every result and its
  commits
- [Issues](https://github.com/vanderbilt-ai-studies/research-smarter/issues?q=is%3Aissue):
  how each piece was directed
- [GUIDE.md](GUIDE.md): installing and using the skill
- [DESIGN.md](DESIGN.md): the design and an example walkthrough
- [PROPOSAL.md](PROPOSAL.md): the proposal I brought to my consult
