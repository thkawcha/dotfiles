---
name: write-issue
description: >-
    Draft or tighten a GitHub issue or Azure DevOps work item: bug, task, feature
    request, or failure report. Use when asked to file, write, or summarize an
    issue from an investigation, failure, or request. Chooses the target repo
    (meru-core, meru-planner, or meru-release); produces a scannable,
    evidence-linked body; publishes only when asked.
---

# Write Issue

Load the `technical-writing` skill and apply its rules, budget, and cut pass.

## Choose the repository

All three are in the `microsoft` org. Pick one before drafting, and use its issue
forms and search scope.

| Repo | File here |
|---|---|
| `meru-core` | Most bugs: product defects, CI failures, pipeline failures, and test failures. It has forms for build, unit-test, pipeline, and core-dump failures. This is the default for a bug. |
| `meru-planner` | Planned work items and features: tasks, feature requests, and roadmap items. |
| `meru-release` | Issues that affect multiple repos, are very significant, live in a repo very different from `meru-core`, or affect MnM or build and test infrastructure. |

- Route by where the work or failure belongs, not by where you found it.
- A CI or pipeline failure goes to `meru-core` when the product or its tests are at
  fault. It goes to `meru-release` when the cause is MnM or build and test
  infrastructure, such as provisioning, agents, credentials, or the build cache.
- If an issue fits more than one row, prefer the narrowest repo. For a cross-repo
  issue, file one issue in `meru-release` and link the affected repos.
- If the repo is still unclear, ask the user instead of guessing.

## Inputs

- The investigation evidence: links to builds, logs, traces, commits, and
  `path:line` locations.
- The chosen repo's issue forms (`.github/ISSUE_TEMPLATE/*.yml` or `*.md`). When one
  fits, fill its fields in order. Keep its required fields even when the answer
  is short.

## Content

- **Title:** symptom plus component, front-loaded. For example:
  "`space_scheduler.test` fails on main since abc1234". Keep it to 80 characters
  or fewer, and don't add "Bug:" unless the repository does.
- **Body:** aim for 150 words, plus links; use more when needed to make the issue
  understandable without earlier conversations. Use full sentences. When
  several parts are needed, use bullets in this order and omit any that don't
  apply:
    - **Impact:** who or what is affected, and how badly or how often.
    - **Evidence:** state what the evidence establishes, then include its links
      and the exact first error line. Quote up to 10 log lines in a fenced block,
      and link the full log instead of pasting it.
    - **Expected / Actual**, or **Repro** steps (numbered) for bugs.
    - **Scope / constraints** for tasks: what must not change.
    - **Done when:** testable acceptance criteria.
- Label each statement as a confirmed fact (with a link) or a hypothesis. Don't
  present a hypothesis as the cause.
- Put suspected cause and investigation notes in a short `Notes` bullet, or a
  follow-up comment, not the main body.

## Workflow

1. Search for an existing open issue with the same symptom in the chosen repo and,
   for a cross-repo issue, the affected repos. If one exists, propose a comment on
   it instead of a new issue.
2. Draft, run the cut pass, and optionally lint the draft:
   `check_text.py --kind issue --title "<title>"`.
3. Return the draft and the target repo. Create, edit, or comment only when the
   user asked for that write. Use the repository's issue tooling or
   `gh issue create --repo microsoft/<repo>`.
