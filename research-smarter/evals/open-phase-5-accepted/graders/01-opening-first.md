---
type: llm
focus: trace
weight: 1
---

The reply has a phase opening: a short statement of what the current phase is for and what the user will do in it. It comes right after the progress marker (only the progress marker, a short line acknowledging the user's message, and a recap of where the user left off of at most three sentences may come before it), before any briefing, search results, list of sources, fact-check reminder, or question to the user. Fails if there is no such statement, or if it comes only after other content.
