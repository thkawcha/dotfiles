# Before/after examples

The "after" examples keep the decision, evidence, risks, and next action without
assuming the reader remembers another message. Identifiers and links here are
illustrative.

## PR description

Before:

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

After:

> ### [What]
> Raise the resource-name limit from 63 to 128 bytes.
> ### [Why]
> The 63-byte limit rejects the generated name in `StatelessResource.test`.
> Closes #8646.
> ### [How]
> - Update resource-manager create validation and boundary tests.
> - Add resource-manager paths to the core FabricTest scope classifier.
> - Downstream providers may still reject names over 63 bytes.

## Issue

Before:

> Hey, so I was running the tests today and noticed that something seems off with
> the scheduler. It might be related to the recent change but I'm not totally sure.
> Here's the full log: (300 pasted lines)

After:

> **`space_scheduler.test` fails on main since abc1234**
>
> - Impact: core-ci fails for all PRs touching `src/prod/space`.
> - Evidence: [build 12345](link) first fails at `scheduler.cpp:412` with
>   `assert(capacity >= 0)`.
> - Expected / Actual: the test should pass, but it fails 10/10 runs since abc1234.
> - Done when: the test passes on main and a regression test covers negative capacity.

## Review finding

Before:

> I was looking at this function and I noticed that there might potentially be an
> issue here. When the task is cancelled, it seems like the promise might not get
> fulfilled, which could lead to a hang in some cases. You might want to consider
> looking into this and maybe adding a test.

After:

> **issue (blocking):** Cancellation leaves `open_promise_` unfulfilled
> ([`manager.cpp:210`](manager.cpp#L210)).
>
> On cancellation, the early `co_return` in
> [`manager.cpp:214`](manager.cpp#L214) skips `set_value`, so `open_async()`
> callers hang. Fulfil the promise on the cancel path and add a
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

## Reply after a gap

Before:

> Use option B from section 3.B.

After:

> You can keep one shared communication section, which needs updating in one
> place, or repeat the rules in every skill, which makes the skills independent
> but harder to maintain. I recommend the shared section because these are
> general communication preferences.

## Reply using a tool finding

Before:

> As the checker showed, fix the warnings above.

After:

> The writing checker flags sentences longer than 30 words as advisory warnings.
> The revised guidance keeps full sentences and needed context even when those
> warnings remain; it no longer treats 30 words as a hard ceiling.
