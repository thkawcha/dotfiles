---
name: technical-writing
description: >-
  Shared clarity and readability standard for anything written for other
  engineers: PR descriptions, issues, review comments, docs, design docs, commit
  messages, and status summaries. Use when drafting or tightening such text, or
  when another writing skill loads it. Provides advisory budgets, a cut pass,
  and a lint script.
---

# Technical Writing

Write so a busy engineer gets the point in one skim. Sources: Microsoft Writing
Style Guide, Google developer documentation style guide, Google eng-practices,
Diataxis, and plain-language guidance.

For writing addressed to the user, apply the
[personal writing guidance](../../copilot-instructions.md): preserve technical
precision and respect expertise, without assuming session recall or that earlier
output was read. Agent-facing briefs, handoffs, memory, and documents may be dense
unless the user says they are for people.

## Rules

1. **Conclusion first.** Open with the outcome, decision, or ask. Context follows.
2. **Know the reader.** Write for the stated audience without explaining the
   user's own field. Avoid private shorthand; briefly reintroduce a coined label
   when it returns after a gap.
3. **Write full, plain sentences.** Prefer active voice and one clear thought per
   sentence. Split tangled sentences, not sentences that merely cross a word
   count. Do not compress prose into fragments to meet a budget.
4. **Front-load keywords** in titles, headings, and bullet starts.
5. **Make evidence understandable.** State the relevant fact and consequence in
   a clause, then cite the clickable file path, link, ID, or exact error text.
   References support the explanation; they do not replace it.
6. **Match structure to the answer.** Short answers need no headings. Use
   sentence-case headings and tables only for genuinely multi-part answers,
   numbered lists for sequences, and bullets when they improve scanning. Use
   code font for identifiers and descriptive link text.
7. **Avoid repetition, not necessary context.** Don't mechanically restate
   headings, the diff, or the template, or add a closing recap. Retain the brief
   reintroduction needed for a standalone reply and the reminders of unresolved
   items awaiting the user.
8. **Omit empty or ceremonial content.** Drop sections with nothing to say, plus
   preambles, hedges, apologies, and offers of more help.
9. **Keep what readers need.** Concision never removes the decision, the evidence,
   material risks or limitations, or the required next action.

## Budgets

Prose budgets are starting points, not hard caps. Exceed them when needed for a
self-contained explanation, complete requested text or code, or a decision and
its consequences. Keep exact names, numbers, commands, and meaningful evidence.

| Artifact | Default | Exceed when |
|---|---|---|
| PR title | <=72 chars, imperative | never |
| PR body (no Validation section) | <=200 words | needed context, breaking or cross-cutting changes, or the user asks |
| Issue body | <=150 words, plus links | needed context, an incident write-up, or the user asks |
| Review summary | <=3 lines | the target, risk, or limitation needs more context |
| Review finding or inline comment | <=60 words | the trigger, consequence, evidence, or fix needs more context |
| How-to or reference doc | one screen per task or entry | a complete procedure or example needs more space |
| Design doc | no cap; TL;DR aims for <=150 words | the decision or tradeoff needs more context |

The user saying "detailed", "deep dive", or "explain fully", or the artifact being
a design doc, also lifts the prose budget. Focus and readability still apply.

## Cut pass (before returning or publishing)

1. Read the first sentence alone. Does it state the point? If not, rewrite it.
2. Delete redundant restatements, but retain context needed without earlier turns.
3. Delete filler and hedges, for example "in order to", "note that", "basically",
   "it seems", "robust", and "comprehensive".
4. Read for full sentences and clear connections. Split overloaded sentences or
   bullets when it helps understanding, not to satisfy a word or line count.
5. Remove empty sections and unused template prompts.
6. Return the complete requested draft or corrected text, not instructions for
   the user to assemble it. Optionally run the advisory lint check below.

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
  them legitimately. Sentence-length and artifact-budget warnings are heuristics;
  do not cut needed context, full sentences, or requested output to silence them.

See [examples.md](references/examples.md) for a before/after rewrite of each artifact.
