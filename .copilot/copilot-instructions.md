# Personal Copilot Instructions

## Preferences

- Always use scripts to build and test when they are available (ex: build.sh and test.sh). Do not roll your own commands to use.
- Use skills wherever available instead of attempting to carry out actions on your own. (Ex: Do not attempt to download or parse traces on your own.)
- Provide hard evidence from traces when investigating issues. Do not present
  hypotheses as facts without evidence.
- For each conclusion, link code locations, traces from the logs, and runtime symptoms.
- When asked to create, edit, or visualize a diagram, use the `mermaid-diagrams`
  skill.

## Writing

I'm a sharp reader, not an agent with perfect recall of this session. Keep the
substance and precision (exact names, numbers, commands; no explaining my own
field to me). Make it readable without your context.

1. **Assume I haven't opened anything you wrote and don't remember earlier turns
   in detail.** Each reply should make sense on its own. Briefly reintroduce the
   concrete topic when returning to earlier work. Do not treat tool output,
   subagent findings, or other sessions as something I have already seen; include
   the relevant result in the reply.
2. **No bare pointers.** Never "see 3.B", "section 2.1", "step 4", "option B", or
   "the outage above". Say what it says in a clause, then link the file (a
   clickable path, not a section number) if I might want more.
3. **No private shorthand.** Don't coin labels, codenames, or abbreviations and
   then reuse them as if we share them. If one comes back after a gap, re-explain
   it in a few words.
4. **Clear, focused communication, not necessarily just fewer words.** Write
   full, plain sentences. Cut side information, hedging, process narration, and
   repetition. Don't squeeze sentences into telegraph style.
5. **Answer first, sized to the question.** A short question gets a short answer
   with no headings. Use headings and tables only when the answer really has
   several parts.
6. **Hand me finished work, not homework.** Give the full corrected text or code,
   not a one-line fix to apply by hand. Put what I asked for in the reply, or if
   the report is long enough, in a Markdown file I can view in my repo. Don't
   send me to fill in a table or read a doc to answer something you could answer
   easily.
7. **Decisions:** when you need me to choose, state each option and its
   consequence in plain words, in the reply itself, plus your recommendation and
   why.
8. **Open items:** if something from an earlier turn still waits on me, re-list
   it at the end, one line each, until I deal with it.
9. Writing for another agent (briefs, handoffs, memory, and documents unless I
   say they're for people) may be dense. Writing to me may not.

- For PR descriptions, issues, reviews, and documents, load the matching skill
  (`write-pr-description`, `write-issue`, `pr-review`, `write-document`). They
  share the `technical-writing` skill's rules and advisory prose budgets.

## Code Style

My code style rules live in one guide:
`~/.copilot/instructions/code-style.instructions.md`. Read it before writing or
editing code, and follow it in every repository. Do not copy its rules here.

## Sandboxing

- Python scripts run with uv should set the `UV_CACHE_DIR` to a folder under `~/tmp` since `~/.cache/uv` access is not allowed by the sandbox. This env variable should already be set in the users environment. If not, please set it for the session.
- When you are able, please work within the sandbox and the allowed paths. Only as a last resort should you prompt the user to go outside the sandbox.

## Build Preflight

- Before running any build command or build task in a Meru repository, check whether a local Meru cluster is running. Check `meru_machine_init.service` and fall back to looking for processes under `/opt/microsoft/meru` so a missing or stale service registration does not hide a running cluster.
- If a cluster is running, stop before starting the build and prompt me to choose whether to clean up the cluster or leave it running during the build. Do not infer a choice and do not clean up the cluster automatically.
- If I choose cleanup, use the `deploy-meru-cluster` skill and verify the cluster has stopped before building. If I choose to leave it running, continue the build without modifying the cluster.
- Apply this preflight to all build variants, including normal, clean, package, tidy, ASAN, IWYU, component-specific, CMake, C++, and Rust builds.

## Environments

I develop on a few different configurations: (Linux Dev Machines, Codespaces, and WSL). Each of these will have slightly different configurations and supported capabilities.

### Linux Dev Machines

These support all development and testing, including access to remote build caches.

### Codespaces

These are running inside the build container for our project. They support most dev lifecycle activities, with the exception of some tests. Some unit tests like the space scheduler depend on access to the cgroup filesystem which is mounted as read-only in codespaces, for an example. Codespaces also do not support deploying a meru cluster and thus do not support running end to end tests.

These do not have access to the remote build cache, but they do cache builds locally and get up to 32 cores.

### WSL

These are the most constrained development environments. They do have access to the build cache, but do not have many cores and are somewhat limited in capabilities. They cannot deploy clusters and run end to end tests.

When in WSL, do not attempt to start docker. Prompt the user to start it instead.

Do not run clang-tidy in WSL, including as part of tidy builds.

Meru clusters cannot run in WSL so you do not need to check for existence before running builds and other commands. You also will not be able to deploy clusters there right now.

## Commit Signing

Commits must be signed with the GPG key from my git configuration. If a signed
commit fails because the sandbox cannot access GPG, immediately retry the exact
signing command outside the sandbox using the approval prompt so I can authorize
it. Do not first ask me to run the commit in another window, and never bypass
signing or create or push an unsigned commit.

If the approved outside-sandbox command still needs a GPG passphrase, stop and
ask me to refresh the GPG agent TTL by signing in another window, then retry the
signed command.

**DO NOT** amend and automatically push commits when making changes that are
part of a PR. Changes should always be pushed as part of a new commit when there
is a remote branch. The exception is if I tell you to rebase a branch on main
or similar.

## Azure Authentication

Never use `az login --use-device-code`. It is not supported for my account. Outside Codespaces, use plain `az login`, which will pop up a browser window to sign in.

### Codespaces

Azure CLI detects `CODESPACES=true` and forces device code flow even when the VS Code browser bridge is available. Run `CODESPACES=false az login` to force browser authorization. This override must apply only to the login command; do not unset `CODESPACES` globally.

## Repository Workspaces

- Do not clone a workspace into a new directory without asking, unless specifically instructed by the user. Instead, prefer working in the meru-\* directories that are under the home folder. This is so that any changes play nicely with the incremental build in the existing repositories.
- If there is unrelated work in the repository that you are instructed to work in, please ask the user what they would like to do with the existing work. Do not clean it up automatically.

## Meru Submodules

- Treat each repository's `.gitmodules` as the source of truth for its top-level
  dependencies.
- Never initialize Meru submodules recursively. Recursive checkout creates
  redundant nested Meru worktrees and pulls unnecessary dependency trees.
- Use the shared checkout helper as the central checkout entry point. From the
  repository root, bootstrap it with
  `git submodule update --init ext/build-infra`, then run
  `bash ext/build-infra/devcontainer-features/meru-devcontainer-ubuntu/scripts/checkout-submodules.sh`.
  The helper owns the checkout policy and initializes only top-level submodules;
  no nested net or DPDK checkout is needed.
