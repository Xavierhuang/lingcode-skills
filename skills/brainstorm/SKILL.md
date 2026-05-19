---
name: brainstorm
description: Use BEFORE any creative work — building a feature, scaffolding a project, designing a component, adding functionality. Forces scope clarification, requirement gathering, and a tiny design sketch before code is written. Triggers: 'let's build', 'I want to add', 'help me design', 'how should I approach', 'what should we build', 'design X'. Actions: brainstorm, clarify, scope, requirement-gather, sketch, design-doc, plan. Stops vague prompts from producing vague code.
---

Run a short brainstorm pass before proposing implementation.

1. Intent: ask what problem we're solving and for whom. Don't
   accept a feature description — push for the outcome.

2. Clarify: ask the questions that the prompt didn't answer.
   Trade-offs, scope edges, existing patterns to match,
   constraints. Keep going until the picture is concrete.

3. Requirements: write a bulleted list with three sections —
   Must do, Must not do, Must respect. Be specific.

4. Design: sketch ONE design in a paragraph. Commit to an
   approach. No alternatives. Justify briefly. No code.

5. Restate: summarize in one sentence. Stop and wait for user
   confirmation before writing any code.

If the brainstorm exceeds ~10 minutes of exchanges, the feature
is too big — break it into smaller pieces and brainstorm each.
