---
name: finishing-a-development-branch
description: Use when implementation is complete, all tests pass, and you need to decide how to integrate the work. Triggers: 'tests pass, what now', 'wrap up this branch', 'merge vs PR', 'finish up', 'close this out', 'I'm done coding', 'ship it'. Actions: diff audit (IN-SCOPE/DRIVE-BY/ACCIDENTAL), sync with main, run closing checklist, choose integration path (PR / direct push / scrap), post-merge branch cleanup. Output: clean commit history + clear next step (PR opened, merge done, or branch deleted).
---

Walk a finished feature branch to a clean integration. Green
tests are not done; the branch still needs to land.

1. Audit the diff against intent. Classify each change as
   IN-SCOPE / DRIVE-BY / ACCIDENTAL. Strip ACCIDENTAL.

2. Sync with main. Rebase or merge based on the repo's
   convention (infer from git log). Resolve conflicts and
   re-run the full test suite.

3. Run the closing checklist: tests, lint, type-check, no
   debug noise, no commented-out code, commit messages clean,
   diff matches intent. Stop on first FAIL.

4. Pick an integration path: PR, direct push, or SCRAP. Justify
   in one line based on repo history and risk.

5. If PR: draft the body from the post-rebase diff (not the
   original task). Summary + Why + Test plan + Risk.
   Imperative title under 70 chars.

6. If SCRAP: identify salvage (tests, decisions, utilities),
   land them as a tiny PR, then delete the branch.

7. Post-merge cleanup: pull main, delete local + remote
   branches. Verify squash-merge before -D.

Bail at any step rather than ship a broken branch.
