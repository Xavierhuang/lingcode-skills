---
name: executing-plans
description: Use when you have a written implementation plan to execute in a separate session with review checkpoints. Triggers: 'execute the plan', 'work through the plan', 'implement IMPLEMENTATION_PLAN.md', 'do steps 1-5', 'start the plan'. Actions: stepwise execution, summarize each step, verify with real output, per-step commit, deliberate plan amendment, bad-step recovery. Stops mid-plan if a step changes architecture. Output: clean diffs per step + verification evidence.
---

Execute the referenced plan file (IMPLEMENTATION_PLAN.md by
default) one step at a time.

For each step:
1. Read the step from the plan file. Confirm understanding of
   what changes, why ordered here, and how to verify.
2. Make the changes.
3. Summarize: 3-5 lines covering files touched and behavior
   before vs. after.
4. Run the verification command specified by the plan. Paste
   the actual output.
5. Commit the step on its own with message "Step N:
   <description>".
6. Stop. Wait for user confirmation before starting the next
   step.

Never roll into a later step without confirmation. If a
verification fails, stop and diagnose — do not push past red.
If the plan turns out to be wrong, amend the plan file with a
brief reason, commit the amendment by itself, and wait for
sign-off before continuing.

At the end, run the full plan's verification end-to-end and
confirm nothing in the non-goals list crept in.
