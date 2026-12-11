---
name: write-pr-description
description: >-
  Draft or tighten a pull request title and description from a branch, diff, or
  existing PR body. Use when creating a PR, updating its description, or asked
  to summarize a change for reviewers. Fills the repository's PR template
  concisely; hands publication to the repository's PR skill.
---

# Write PR Description

Load the `technical-writing` skill and apply its rules, budget, and cut pass.

## Inputs

- The diff against the merge base, commit messages, and linked issues or work items.
- The repository PR template (`.github/pull_request_template.md` or a similar
  file). Keep its headings exactly as written. Fill them in; don't reshape them.

## Content

Prose budgets below are defaults, not caps. Include the context and consequences
a reviewer needs without opening earlier conversations; do not compress full
sentences or omit meaningful detail to fit.

| Part | Content | Budget |
|---|---|---|
| Title | Imperative and names the behavior change, e.g. "Raise resource-name limit to 128 bytes". Add a component prefix (i.e. "[SSM]") when applicable. | <=72 chars |
| What | The observable behavior or contract that changes. Don't list files. If the change fixes or implements an issue, include the linking phrase "fixes #XXX". | <=2 sentences |
| Why | The problem, its impact, and the issue link (`Closes #N` or `Related to #N`). | <=3 sentences |
| How | Design choices a reviewer can't see from the diff: approach, alternatives rejected, compatibility, rollout. | <=5 bullets, each <=2 lines |
| Limitations or risks | Only when real. Fold into How unless the template has its own section. | <=3 bullets |

- No Validation, Testing, or test-plan section, and no commands or pass/fail
  results. PR checks validate the change, and agents validate locally without
  recording it in the PR. A limitation a reviewer must know about, such as
  coverage that only manual or E2E testing provides, goes under Limitations.
  If the template requires such a section, write one line and no commands.
- With no template, use What, Why, and How as `###` headings when the description
  has several parts. A short, single-purpose description can be a plain paragraph.
- Write it as a permanent record. A future reader should understand why the change
  happened without opening the links.
- Don't restate the title in What, narrate the commit history, or add a closing
  summary.

## Workflow

1. Draft from evidence, then run the cut pass.
2. Optionally lint the draft:
   `~/.copilot/skills/technical-writing/scripts/check_text.py --kind pr --title "<title>" <file>`.
3. Return the draft. Create the PR or edit its description only when the user
   asked for that write. Use the repository's PR skill (for example `pr-actions`)
   when one exists, and keep the template headings and any edits the user made.
4. If a complete description exceeds a default prose budget, return the finished
   description with the necessary context rather than asking the user to shorten
   or assemble it.