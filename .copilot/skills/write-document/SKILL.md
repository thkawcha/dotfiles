---
name: write-document
description: >-
  Draft, restructure, or tighten technical documentation: READMEs, how-to
  guides, reference pages, explanations, runbooks, and design docs. Use when
  asked to write or edit a document or a doc section. Picks one Diataxis type
  per document; design docs may be long but stay conclusion-first.
---

# Write Document

Load the `technical-writing` skill and apply its rules and cut pass.

## Pick one type first (Diataxis)

| Reader need | Type | Shape |
|---|---|---|
| Learn by doing | Tutorial | Goal, prerequisites, numbered steps with visible results. |
| Accomplish a task | How-to / runbook | Title "How to X". Prerequisites, then numbered steps that each start with a verb, then how to verify success. No background theory. |
| Look something up | Reference | Consistent entries (name, type, default, description), alphabetical or structural order. No narrative. |
| Understand why | Explanation | Context, the reasoning, and tradeoffs. No step-by-step instructions. |
| Decide | Design doc | See below. |

If the request mixes types, split them into separate sections or files and link
between them.

## Design docs

Design docs may be long. Every section still opens with its conclusion.

1. **TL;DR** (aim for 150 words): the problem, the decision, and the main
   tradeoff, without dropping context needed to understand them.
2. **Context and goals / non-goals.**
3. **Proposal:** the design, with interfaces and data or state flow. Use the
   `mermaid-diagrams` skill for diagrams.
4. **Alternatives considered:** one short paragraph or table row each, with why
   it was rejected.
5. **Risks, compatibility, rollout and rollback.**
6. **Open questions:** each with an owner when known.
7. **Appendix:** measurements, long examples, and detailed derivations.

## Rules for every document

- State the audience and purpose in the first paragraph, or put them in frontmatter.
- Aim for one screen per task or reference entry, without cutting a complete
  procedure, example, or decision. If long supporting material belongs in an
  appendix or a separate file, state its relevant point before linking to it.
- Return the complete requested document or corrected section, not editing
  instructions for the user to apply. Keep human-facing documents understandable
  without earlier turns; agent-facing documents may remain dense.
- Check that commands, paths, and keys match the current tree before writing them.
- When editing an existing doc, match its structure and tone. Tighten the parts
  you touch; don't rewrite unrelated sections.
- Optionally lint the draft with
  `check_text.py --kind doc` or `--kind design-doc`.
