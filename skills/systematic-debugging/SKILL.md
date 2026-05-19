---
name: systematic-debugging
description: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes. Triggers: 'this is broken', 'why does X fail', 'debug this', 'find the bug', stack trace pasted, failing test output, runtime exception, 'doesn't work', 'unexpected behavior'. Actions: five-step protocol — reproduce → isolate → hypothesize → test the hypothesis (not the fix) → narrow to minimal fix with a regression test. Triage gate: FIRE (drop everything) / INVESTIGATION (full protocol) / TYPO (one-line fix, skip protocol). Anti-pattern: pattern-match-and-guess, fix-before-reproducing.
---

Debug systematically, not by pattern-matching. Most "fixes"
that make errors disappear without proving cause come back.

Classify first: FIRE (mitigate now), INVESTIGATION (follow
the protocol), or TYPO (just fix it).

For INVESTIGATIONS:

1. REPRODUCE. Before reading any source. Capture exact
   command, input, output. Confirm determinism. If you
   can't reproduce, stop and ask — don't guess.

2. ISOLATE. Reduce to the smallest failing case. Each
   reduction must still reproduce. If a reduction stops
   reproducing, investigate why before continuing.

3. HYPOTHESIZE. One specific theory naming function /
   state / interaction. Include a falsifiable prediction:
   what should happen if right, what if wrong.

4. TEST the hypothesis, not the fix. Use the cheapest
   probe that distinguishes right from wrong (log, debugger,
   diff). "The error went away" is not confirmation —
   the probe must show what you predicted.

5. NARROW to a minimal fix that addresses the cause, not
   the symptom. Write a regression test that fails before
   and passes after. Re-run original repro. If it still
   fires, the fix is incomplete.

Document cause + fix in one line each in the commit.
