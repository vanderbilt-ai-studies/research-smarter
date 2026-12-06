# The live notebook

The live notebook is a page beside the chat that shows the whole project as
it grows: the phases, the mind map, the user's question drafts, the
challenges, the plan, the sources, the time plan, the bibliography, and the
user's outline. It
mirrors the research log; the log is still what carries the project between
sessions.

## Build it from the template

Use `templates/notebook.html`. Don't redesign it or edit anything outside
its data block:

```
// DATA START
const DATA = __NOTEBOOK_DATA__;
// DATA END
```

Replace `__NOTEBOOK_DATA__` with one JSON object (format below), on that
one line, and change nothing else. To update it later, replace only the
`const DATA = {...};` line with the new data.

**Where it goes:**
- **Claude app (artifacts):** create an HTML artifact from the filled
  template in the first reply, titled "Research notebook." Update that same
  artifact afterward; if you can edit an artifact in place, replace only the
  data line rather than rewriting the page.
- **Claude Code or another environment with files:** save it as
  `research-notebook.html` in the user's working folder, and tell them once
  to open it in their browser and refresh it as you go. To update it,
  replace only the data line (for example with a short script), not the
  whole file.
- **Neither:** say once that the notebook isn't available here and that the
  research log keeps the record, then carry on.

## When to create and update it

- **Create it** in the first reply of a new project (Phase 0), or, when
  resuming from a log and no notebook exists, in the first reply after the
  log, built from the log.
- **Update it** in the same reply as a milestone, and only then:
  - a phase ends (its exit check passed)
  - a briefing
  - the mind map (it lives in the notebook, so don't make a separate
    mind map page)
  - a draft question from the user
  - a challenge the user can't answer yet, saved to "Questions to keep in
    mind"
  - the research plan
  - the source list, and the user's sorting and labels
  - the time plan
  - the bibliography
  - the user's outline
- **Each update starts from the notebook's current data.** Copy every
  field as it stands and change only what this milestone adds or the user
  just changed. Nothing already there is dropped, reworded, or re-marked.
- **Other replies leave it alone.** A reply in the middle of a phase's
  back-and-forth doesn't touch it.
- **Keep it short in the chat:** one line saying it's updated is enough.
  The coaching itself doesn't change; the notebook never adds a question.

## Bring it back at each phase opening

The notebook's card scrolls out of view as the chat grows, so every reply
that begins a phase (see "Opening a phase" in SKILL.md, including a resume
at a phase's start and going back to an earlier phase) shows it again:

- **Claude app:** publish the "Research notebook" artifact again in that
  reply, so its card appears in the chat. If the reply is also a milestone,
  that's the update; if not, publish it with its current data unchanged.
  Never make a second notebook.
- **Claude Code or files:** don't create or rewrite the file for this; it
  changes only at a milestone, as above.
- **The line.** Right after the phase opening, say exactly this sentence,
  every phase, with no other words about the notebook in the reply (it
  replaces the "updated" line). The one exception is the mind map sentence
  below:
  - Claude app: "Your notebook is beside the chat; click the card to open
    it."
  - Claude Code or files: "Your notebook is `research-notebook.html` in your
    folder; refresh it in your browser."
- **The mind map sentence.** The reply that puts the Phase 1 mind map in
  the notebook also says exactly this sentence, on its own, after the
  briefing (and its check-and-challenge passage) and before you ask which
  direction interests them:
  - Claude app: "Your mind map is in the notebook: open it and scroll down
    to "Mind map" to explore the angles."
  - Claude Code or files: "Your mind map is in `research-notebook.html`:
    refresh it and scroll down to "Mind map" to explore the angles."
  Say it only in that reply, never in other phases or later Phase 1
  replies, and don't add other words about where the map is.
- **Only at phase openings.** A reply in the middle of a phase doesn't
  republish the notebook just to bring it back, and doesn't use this line.
  A milestone update mid-phase keeps its usual one line saying what's
  updated and where to see it (in Claude Code: refresh
  `research-notebook.html`). Without a notebook (neither artifacts nor
  files), there's no line.

## What goes in it

```json
{
  "topic": "Accountability, truth, and isolation on social media",
  "updated": "2026-12-02",
  "phase": {"current": 2, "step": "Phase 2, the back-and-forth"},
  "exit_checks_passed": [0, 1],
  "question": "the user's research question, word for word, or null",
  "position": "the user's working position, word for word, or null",
  "counterargument": "the user's strongest counterargument and response, word for word, or null",
  "question_drafts": [{"text": "a draft, word for word", "phase": 1}],
  "briefings": [{"phase": 1, "points": ["a short neutral point from the briefing you gave"]}],
  "mind_map": {"topic": "...", "overview": "...", "branches": []},
  "challenges": [{"phase": 2, "question": "a challenge you asked", "status": "open", "answer": null}],
  "plan": {"subquestions": [{"text": "the user's sub-question", "where": "...", "keywords": "...", "done": false}],
           "support": "the user's words or null", "complicate": "the user's words or null"},
  "sources": [{"citation": "...", "link": "...", "subquestion": "the user's match or null",
               "label": "supports or complicates, the user's label, or null", "status": "found"}],
  "time_plan": {"mode": "deep work sessions", "deadline": "...", "rows": [{"when": "Mon", "time": "1 hour", "goal": "...", "done": false}]},
  "bibliography": {"style": "APA 7", "annotated": false, "entries": ["..."], "to_check": ["..."]},
  "outline": {"kind": "paper", "text": "the user's outline, word for word, line breaks kept"}
}
```

- **phase.current** is 0 to 6. **exit_checks_passed** lists the phases
  whose exit checks are done. Leave out any section that doesn't exist yet;
  the page shows only what's there.
- **mind_map** uses exactly the format in `mind-map.md`.
- **challenges** holds the stress-test questions you asked, as cards.
  "open" marks a "Question to keep in mind"; "answered" carries the user's
  answer word for word; "discussed" is everything else. An open question
  stays open until the user answers it or removes it (SKILL.md, "Questions
  to keep in mind"), even when it becomes a sub-question or a source bears
  on it. Never move it to "discussed."
- **Valid JSON**, escaped properly, all on the one data line.

## Rules

- **The user's words, exactly.** Question, position, counterargument,
  drafts, sub-questions, labels, answers, and the outline appear word for word, as in
  the log. Until the user writes one, leave it null; the page shows it as
  theirs to write. Never fill it in, reword it, or suggest one (SKILL.md,
  principles 1 and 2).
- **The same as the log.** When you also write a research log, the notebook
  says the same thing: the same question, position, phase, sources,
  labels, and open questions.
- **Nothing invented.** Sources, links, statuses, and findings are only what
  you already gave in the chat (following `sources.md`) or what the user
  said. Labels and sub-question matches are the user's; leave them null
  until they give them (R2.4).
- **Nothing else stored.** No article text, nothing from outside the
  conversation.
