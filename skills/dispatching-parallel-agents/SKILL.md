---
name: dispatching-parallel-agents
description: Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies. Triggers: 'do these in parallel', 'split this work', 'run multiple agents', 'parallelize', 'fan out', batch of independent file edits, multiple test fixtures, multiple isolated components. Actions: dispatch, parallelize, batch, fan-out, fan-in. Anti-pattern: tasks that share state, sequential dependencies, conflicting writes. Compresses wall time when the two-question test passes (no shared state + no sequential dep).
---

Before dispatching parallel agents, answer two questions about
the task set:

1. Is there shared mutable state? (Same file, same DB row, same
   git branch, same in-memory variable.) If yes — stay serial.
2. Does any task's input depend on another task's output? If yes
   — stay serial.

Both must be "no" to parallelize.

When parallelizing:
- Give each sub-agent a self-contained task description. They do
  not share conversation history.
- Have each sub-agent write to its own artifact path. No two
  agents writing the same file.
- Plan the merge step explicitly. The synthesis turn is serial
  and reads the artifacts; it should not re-scan source.

Good fits: multi-target builds, per-file independent reviews,
independent research questions.

Bad fits: implementing one feature, refactor across coupled
files, two writes to the same git branch, iterative debugging.

After parallel runs, sanity-check: no file written by two agents,
wall time actually beat serial.
