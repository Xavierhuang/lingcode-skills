---
name: simplify
description: Review changed code for reuse, quality, and efficiency, then fix any issues found. Triggers: 'simplify this', 'clean up the code', 'reduce', 'too verbose', 'review my diff', 'is there a simpler way', 'shorter version', 'refactor for clarity'. Actions: scan diff for five categories — missed reuse opportunities, over-abstraction, defensive code for impossible cases, dead branches, narrating comments. Output: structured report + edits. Explicitly NOT: behavior changes, performance optimization, taste rewrites, test changes.
---

Review the current diff (default: git diff HEAD; or the scope the
user names) against five categories, in priority order:

1. Reuse — does this diff add code that already exists elsewhere
   in the codebase? Grep for similar shapes before accepting new
   helpers. Prefer call-site updates over duplicate utilities.

2. Over-abstraction — protocols with one conformer, factories
   with one product, generics with one concrete type. Inline.
   Re-add the abstraction when a second use case appears.

3. Defensive code for impossible inputs — guard clauses on
   non-nullable types, range checks the type system already
   enforces, catch-and-rethrow that adds nothing. Delete.

4. Dead branches and unused parameters — error cases that can't
   reach, params no caller passes, "for future use" knobs.
   Delete.

5. Comments that narrate code — "// increment counter" above
   "counter += 1" is noise. Keep comments that explain *why* (a
   constraint, a non-obvious invariant), drop comments that
   describe *what*.

Group findings by category. For each, give file:line, the smell,
and a concrete rewrite. Use a "Consider" bucket for judgment
calls.

After applying fixes, re-run the test suite. Revert any fix that
breaks a test; keep the rest.

Do not change behavior. Do not optimize for performance. Do not
rewrite working code that's just verbose by taste. Do not touch
test files.
