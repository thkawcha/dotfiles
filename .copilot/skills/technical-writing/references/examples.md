# Before/after examples

Each pair shows the same facts. The "after" keeps the decision, evidence, risks,
and next action, and drops everything else.

## PR description

Before (162 words):

> ### [What]
> This PR makes a number of changes in order to improve the robustness of the
> resource manager by updating the validation logic. Basically, it changes the
> name length limit.
> ### [Why]
> It is important to note that the previous limit was causing issues in some tests,
> and it seems that this could potentially affect users as well...
> ### [How]
> I updated the validation code, added tests, and updated docs. Overall, this should
> provide a comprehensive fix.

After (61 words):

> ### [What]
> Raise the resource-name limit from 63 to 128 bytes.
> ### [Why]
> The 63-byte limit rejects the generated name in `StatelessResource.test`.
> Closes #8646.
> ### [How]
> - Update RM create validation and boundary tests.
> - Add RM paths to the core FabricTest scope classifier.
> - Limitation: downstream providers may still reject names over 63 bytes.

## Issue

Before:

> Hey, so I was running the tests today and noticed that something seems off with
> the scheduler. It might be related to the recent change but I'm not totally sure.
> Here's the full log: (300 pasted lines)

After:

> **`space_scheduler.test` fails on main since abc1234**
>
> - Impact: core-ci is red for all PRs touching `src/prod/space`.
> - Evidence: [build 12345](link), first failure at `scheduler.cpp:412`:
>   `assert(capacity >= 0)`.
> - Expected: test passes. Actual: fails 10/10 runs since abc1234.
> - Done when: the test passes on main and a regression test covers negative capacity.

## Review finding

Before:

> I was looking at this function and I noticed that there might potentially be an
> issue here. When the task is cancelled, it seems like the promise might not get
> fulfilled, which could lead to a hang in some cases. You might want to consider
> looking into this and maybe adding a test.

After:

> **issue (blocking):** Cancellation leaves `open_promise_` unfulfilled
> (`manager.cpp:210`).
>
> On cancel, the early `co_return` at L214 skips `set_value`, so
> `open_async()` callers hang. Fulfil the promise on the cancel path and add a
> cancel-during-open test.

## Document section

Before:

> In this section we will discuss how the retry policy works. The retry policy is a
> very important part of the system and was designed to be robust...

After:

> ## Retry policy
>
> Requests retry up to 5 times with exponential backoff (100 ms base, 5 s cap).
> Non-idempotent RPCs never retry. Configure with `retry.max_attempts`.
