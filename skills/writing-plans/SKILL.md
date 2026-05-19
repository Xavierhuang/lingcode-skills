---
name: writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code. Triggers: 'plan this', 'write an implementation plan', 'how should I approach this multi-step task', 'design doc', complex task with >3 steps, spec / requirements input. Actions: produce IMPLEMENTATION_PLAN.md with goal, non-goals, 6-12 ordered steps each with per-step verification, explicit riskiest step (put first), rollback plan. Output: reviewable plan file. Anti-patterns: ordering-by-dependency-only (risky-first beats dependency-first), unverified steps, no rollback.
---

Write an implementation plan to IMPLEMENTATION_PLAN.md before
writing any code.

Structure the file:
1. Goal — one sentence.
2. Non-goals — bulleted list of out-of-scope items.
3. Steps — 6-12 numbered steps. Each step has:
   - What changes (files, new behavior).
   - Why ordered here (dependencies, what it unblocks).
   - How to verify before moving on (specific commands or
     observable outcomes, not "looks right").
4. Riskiest step — name the single step most likely to fail
   and why. Move it as early in the order as dependencies
   allow.
5. Rollback plan — what to revert if a step fails.

After writing the plan, stop and wait for review. Don't start
implementing. Apply requested edits to the plan file, not to
code.

If the task naturally needs more than 12 steps, split it into
multiple plan files for sequential delivery rather than one big
plan.
