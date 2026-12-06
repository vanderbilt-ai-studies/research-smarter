# Building the mind map (Phase 1)

The mind map lets the user explore every relevant avenue on their topic
visually: the topic sits at the center, each main branch is an avenue built
from one of the key ideas in their topic, and smaller branches go deeper.
Colors show how crowded each avenue is, from cool blue (under-explored) to
warm red (crowded). A few dashed lines connect strongly related branches in
different parts of the map.

The map's job is to help the user explore, not to steer them. Descriptions are
neutral, and each branch offers questions to consider, never conclusions or a
recommended choice.

## Plan it from the key ideas

Before writing any branch, work out the map's shape:

1. **Find the key ideas** in the user's topic or question, as they wrote it:
   usually 2 to 5 (in "how we hold each other accountable to the pursuit of
   truth when social media isolates us": accountability, the pursuit of
   truth, social media, isolation). If the topic is a single idea, use its
   main facets instead.
2. **One main branch per key idea,** plus one or more main branches on how
   the ideas connect (for example, how isolation affects accountability).
   Each key idea gets a main branch about that idea on its own (in "climate
   change and food," one on climate change and one on food), even when most
   of the topic is about how they meet.
3. **Explore each in depth.** Under each main branch, give 3 to 6 narrower
   branches that cover different kinds of avenues, drawn from these where
   they fit the topic:
   - definitions and meanings (what the idea means, and to whom)
   - causes and history
   - effects and who is affected
   - solutions, reforms, and how change happens
   - decline or erosion, and whether it can be reversed
   - groups affected or involved
   - disciplines that study it (sociology, psychology, law, economics…)
   - debates and disagreements
   Use the kinds that matter for this topic; a map shouldn't be all one kind.
   **When a key idea can grow or decline** (accountability, trust,
   solidarity, participation, a habit or a norm), its branch covers both
   directions: how it erodes or declines, and how it is built or rebuilt.
   Either can be a narrower branch or a question to consider, labeled as a
   topic ("Rebuilding trust"), not as advice. Ideas that don't grow or
   decline (a schedule, a policy, a place) don't need this; don't add an
   erosion or rebuilding branch just to have one.
4. **Size it to the topic:** about 6 to 10 main branches with 3 to 6 narrower
   ones each, no more than about 60 points in all. A narrow topic sits at
   the low end, a broad one at the high end.
5. **Check before sending:**
   - every key idea has its own main branch about that idea alone;
   - every branch, main and narrower, is relevant, and its description names
     the key idea it ties to and how;
   - no two branches cover the same avenue, even in different words or under
     different main branches (compare the narrower branches across the whole
     map; if two would share a note like "both are about…", merge them);
   - every label is a topic, with no question mark;
   - every link joins branches under two different main branches: for each
     link, name the main branch each end sits under, and if it's the same
     one, drop the link (two narrower branches of "Student achievement" are
     already joined by the tree). The note's claim matches both branches'
     descriptions;
   - every main branch has at least 3 narrower ones;
   - every key idea that can grow or decline shows both how it erodes and
     how it could be built or rebuilt;
   - every link says how one branch bears on the other (one causes, shapes,
     measures, or answers the other). If the best note you can write is
     "both are about…", the two are either the same avenue (merge them) or
     only loosely related (drop the link). Two or three strong links are
     better than five loose ones.

## How to build it

Use the ready-made template in `templates/mind-map.html`. Don't redesign it:
the template handles the 3D view, rotation, zoom, colors, and the side panel,
so the map looks and works the same every time. You only supply the data.

1. Write the map's data as a JSON object in the format below.
2. Present it:
   - **In the live notebook (the usual case):** put the object in the
     notebook's `mind_map` field and update the notebook (`notebook.md`).
     The notebook shows the same 3D map, so don't make a separate mind map
     page.
   - **If the notebook isn't available but artifacts or files are:** read
     `templates/mind-map.html`, replace its single token `__MIND_MAP_DATA__`
     with the object, change nothing else, and present it as an HTML
     artifact or as `mind-map.html` in the user's folder.
   - **No artifacts or files:** fall back to an indented text tree (see below).
3. In the notebook, say the fixed mind map sentence first ("The mind map
   sentence" in `notebook.md`), so they know to open the notebook and scroll
   down to it.
4. Ask the user to explore it, then tell you which direction they want to take
   and why.

## Data format

```json
{
  "topic": "Social media and teen mental health",
  "overview": "Two or three neutral sentences describing the landscape.",
  "branches": [
    {
      "label": "School phone bans",
      "saturation": 0.4,
      "description": "One or two neutral sentences about this angle.",
      "sources": ["Short description of a kind of source or a real source you found"],
      "questions": ["A question for the user to consider"],
      "children": [
        {
          "label": "Bullying and social life",
          "saturation": 0.3,
          "description": "One sentence.",
          "questions": ["A question to consider"]
        }
      ]
    }
  ],
  "links": [
    {"from": "Bullying and social life", "to": "Online harassment",
     "note": "One neutral sentence on how these two are related."}
  ]
}
```

- **branches:** 6 to 10 main branches, each with 3 to 6 children (see "Plan
  it from the key ideas"). Every branch, main or narrower, has a label,
  saturation, description, and at least one question.
- **label:** short (under about 45 characters), written as a topic, not as a
  research question. Never phrase the user's question for them. A prompt
  like "what does accountability mean?" belongs in **questions**, not in a
  label.
- **description:** one or two neutral sentences that say which key idea the
  branch ties to and how. Neutral means no "promising," "best," or
  "recommended."
- **links:** 1 to 6 dashed connection lines between branches in different
  main branches that are strongly related, each with a one-sentence note
  saying how. Use each branch's exact label. Only the strongest links; never
  link ideas that aren't really related, and never a branch to its own parent
  or sibling.
- **saturation:** a number from 0 (barely studied) to 1 (heavily studied),
  based on what your preliminary research found. Spread values honestly; don't
  bunch everything in the middle.
- **sources:** only sources you actually found (with the rules in
  `sources.md`), or general descriptions of kinds of sources ("early
  evaluations of school phone policies"). Never invent a specific citation.
  The link rule in `sources.md` applies here too: give only a link you
  opened, and only a DOI you opened or saw exactly on an official page you
  opened. Include the mind map in your final check before sending.
- **questions:** open questions that make the user think, not hints toward a
  particular answer.
- Escape quotes properly; the result must be valid JSON.

## Text-tree fallback

The same plan and size, collapsed so it stays readable: one line per main
branch, with its narrower branches on the line below.

```
Social media and teen mental health
├── Effects on mood and sleep [crowded]
│     Correlation vs. causation [crowded] · Sleep loss [moderate] · Size of the effect [crowded]
├── School phone bans [moderately explored]
│     Bullying and social life [under-explored] · Enforcement [under-explored] · Teacher views [under-explored]
└── ...

Connections:
- Sleep loss ↔ School phone bans: one neutral sentence on how they're related.
```

Below the tree and connections, give each main branch its one-sentence
description (with the key idea it ties to) and one question to consider.
