---
name: technical-writing
description: >-
  Shared concision and readability standard for anything written for other
  engineers: PR descriptions, issues, review comments, docs, design docs, commit
  messages, and status summaries. Use when drafting or tightening such text, or
  when another writing skill loads it. Provides budgets, a cut pass, and a lint
  script.
---

# Technical Writing

Write so a busy engineer gets the point in one skim. Sources: Microsoft Writing
Style Guide, Google developer documentation style guide, Google eng-practices,
Diataxis, and plain-language guidance.

## Rules

1. **Conclusion first.** Open with the outcome, decision, or ask. Context follows.
2. **Know the reader.** Write for the stated audience. Define a term once or link it.
3. **One idea per sentence.** Use active voice and present tense. Aim for 15-20 words,
   and treat 30 as a hard ceiling.
4. **Front-load keywords** in titles, headings, and bullet starts.
5. **Show evidence, don't narrate it.** Use `path:line`, links, IDs, and exact error
   text instead of prose that retells what they contain.
6. **Structure for scanning.** Use sentence-case headings, numbered lists for
   sequences, bullets for everything else, and tables for comparisons. Use code font
   for identifiers. Link text must say where it goes.
7. **Say it once.** Don't restate the title, the diff, the template, or an earlier
   section. Don't add a closing summary.
8. **Omit empty or ceremonial content.** Drop sections with nothing to say, plus
   preambles, hedges, apologies, and offers of more help.
9. **Keep what readers need.** Concision never removes the decision, the evidence,
   material risks or limitations, or the required next action.

## Budgets

| Artifact | Default | Lift only when |
|---|---|---|
| PR title | <=72 chars, imperative | never |
| PR body (no Validation section) | <=200 words | the change is breaking or cross-cutting, or the user asks |
| Issue body | <=150 words, plus links | an incident write-up, or the user asks |
| Review summary | <=3 lines | never |
| Review finding or inline comment | <=60 words | a security or data-loss trace needs the steps |
| How-to or reference doc | one screen per task or entry | n/a |
| Design doc | no cap; TL;DR <=150 words | by definition |

The user saying "detailed", "deep dive", or "explain fully", or the artifact being
a design doc, lifts the length budget only. Rules 1, 6, 7, and 8 still apply.

## Cut pass (before returning or publishing)

1. Read the first sentence alone. Does it state the point? If not, rewrite it.
2. Delete sentences that restate a heading, the title, or the diff.
3. Delete filler and hedges, for example "in order to", "note that", "basically",
   "it seems", "robust", and "comprehensive".
4. Split any sentence over 30 words and any bullet over 2 lines.
5. Remove empty sections and unused template prompts.
6. Optionally run the lint check below and fix what it reports, or say why it
   doesn't apply.

## Lint script

```bash
~/.copilot/skills/technical-writing/scripts/check_text.py --kind pr --title "<title>" body.md
```

- `--kind`: `pr`, `issue`, `review-summary`, `review-comment`, `doc`, `design-doc`,
  or `generic`. Reads stdin when the path is `-` or omitted.
- Prints a JSON report with word, line, and bullet counts, long sentences, filler
  hits, empty sections, and `warnings`. For `pr`, a Validation, Testing, Tests, or
  Test plan section produces a "remove section" warning.
- Exit codes: `0` means a report was produced (warnings are advisory), `1` means
  warnings were found with `--strict`, and `2` means the input was unreadable.
- Warnings are signals, not gates. Code identifiers and quoted errors can trip
  them legitimately.

See [examples.md](references/examples.md) for a before/after rewrite of each artifact.
