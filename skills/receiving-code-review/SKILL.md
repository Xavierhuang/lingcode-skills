---
name: receiving-code-review
description: Use when receiving code review feedback, before implementing suggestions — especially if feedback seems unclear or technically questionable. Triggers: 'fix the review comments', 'address feedback', 'apply review', 'reviewer said X', PR comments fetched, code review thread, 'agree with the review and apply'. Actions: verify each claim against the actual code (quote the line), classify AGREE/DISAGREE/UNCLEAR, push back when wrong (write rebuttal with evidence), implement when right, ask reviewer when ambiguous. Anti-patterns: blind agreement, reflexive defense, summarizing reviews into 'address feedback' before reading line-by-line.
---

Process incoming code review feedback with technical rigor. The
two failure modes are blind agreement (implement bad suggestions)
and reflexive defense (ignore good ones). Avoid both.

For each review comment:

1. Fetch the raw thread (gh pr view --comments or equivalent).
   Preserve file + line anchors. Do not summarize away detail.

2. Verify the claim. Open the cited file. Quote the actual code.
   State whether the reviewer's description is accurate. Note
   missed context (helpers, callers, tests).

3. Classify only after verification: AGREE, DISAGREE, UNCLEAR.
   "Looks reasonable" is not verification.

4. For AGREE: apply the change, run tests, group commits by
   intent (not one per comment).

5. For DISAGREE: write a short reply that restates the concern,
   quotes the code that addresses it (or names the missed
   constraint), and proposes a path forward. Not defensive,
   not apologetic — precise.

6. For technically-incorrect feedback: say so with evidence
   (docs link or minimal repro). Politely implementing wrong
   feedback is rude to the next maintainer.

7. For UNCLEAR: ask the reviewer which interpretation they
   meant. Do not guess and implement.

Compose with /review on your own draft before posting for
human review.
