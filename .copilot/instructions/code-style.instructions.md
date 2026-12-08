---
applyTo: "**/*.{cpp,cc,cxx,h,hpp,hxx,ipp,inl,cmake},**/CMakeLists.txt"
description: >-
  Personal code style guide. Applies to code I write and code I review, in every
  repository. The single source of truth for both coding and the pr-review skill.
---

# Code Style Guide

These rules apply to code I write and code I review, in every repository. Where a
repository's own conventions conflict, follow the repository and mention the
conflict.

## C++

### Documentation

- All header functions and interfaces should have doxygen style comments describing
  their behavior, parameters, return values, and any side effects.
- Implementation details and gotchas should be explained inline in function implementations
  for areas of the code that are not clear or may contain confusing logic.

### Tracing

- **Trace objects, not formatted strings.** Pass the object itself (proto message,
  enum, container, identity) to the tracepoint, and include its `.trace.h` and the
  `stlext/trace/*` adapter it needs. Do not build strings, join fields, or extract
  fields only so that a value can be traced.
- **Trace enums through tracing traits.** Give an enum an `htl::field_traits`
  specialization (`enum_trace_traits`) and an `hstd::type_name` specialization in
  `<name>.trace.h` and `<name>.type_name.h`, rather than a `to_string()` function.

### Parameters

- **No out parameters.** Return results instead. When a failure needs context
  (for example, the key that failed), return `hstd::conditional_result<T, Error>`
  with a small error struct that carries it.
- deadlines and cancellation tokens should come last in argument lists unless the 
  function uses default parameters or has a good reason to avoid this.

### Naming

- **Name `conditional_result` variables with a `_res` suffix**, for example
  `txn_res`, `apply_res`, or `copies_res`. Keep `_err` for plain `std::error_code`.
- **Name `std::optional` variables with an `_opt` suffix**, for example
  `entry_opt`.
- Parameters like conditional_results, option, expected, etc. should move the results
  before using so that their values are clear and ownership is explicit. This avoids
  the necessity of `*` or `->` operators which is error-prone and less readable.

### Logic & Complexity

- **No ternary operators.** Write an explicit `if`/`else`.
- **Keep conditions simple.** Prefer one check per `if`, with early returns or
  `continue`, over compound `&&`/`||` expressions. Spell out each branch even when
  it is more verbose.
- **One object per role.** Do not reuse or mutate one object (for example, an
  `optional` transaction) across different purposes. Create separately named
  objects, such as `deleting_txn`, that say what each one does.

### Reuse

- **Use existing helpers.** Before writing retry, wait, or conversion logic, search
  for an existing helper (for example, `invoke_with_retry_async`) and use it
  instead of a hand-written loop.

### Reliable Collections

- Transactions should always use a transaction guard or other RAII wrapper like the
  stream publish wrapper to ensure that they are either committed or aborted.
- Functions should construct such a wrapper like `rc_utils::transaction_guard txn{std::move(*txn_res)}`
  immediately after creating the transaction and not maintain separate pointers.

### Tests

- **Synchronize with LNM primitives and async events.** Wait on event handlers,
  async manual-reset events, or other `co_await`ed operations. Do not use
  `sleep_for_async`, sleep-and-poll loops, `std::jthread`, `std::atomic`, or
  thread yields to coordinate a test.
- **Keep test-only code out of production code.** Do not add test friend classes
  or test-only creation helpers to production sources. Put helpers in test code
  and reach behavior through public APIs or subclass overrides.

## CMake

- **Register test directories with `add_test_directory`**, not
  `add_subdirectory`, so tests are skipped when `O_BUILD_TESTS` is off, for
  example in downstream repositories (`ext/build-infra/cmake/modules/TestUtility.cmake`).
