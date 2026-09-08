---
name: evidence-gated-content
description: Use before publishing any number, benchmark, comparison, or superlative — landing pages, README, docs, changelog, launch posts, investor decks. Triggers: 'write the landing page', 'add some stats', '10x faster', 'make this more convincing', 'add social proof', 'comparison vs competitor', 'studies show', 'add a benchmark table', 'punch up the copy', 'we need numbers here'. Actions: extract every factual claim, classify each as SOURCED (URL, file:line, or pasted command output), MEASURABLE (a command exists that would produce it — run it now), or UNSOURCED (delete, or rewrite as qualitative), then emit copy where every surviving number carries its provenance. Anti-patterns: invented percentages, 'up to Nx faster' with no run behind it, competitor numbers not taken from the competitor's own docs, a generated table formatted to look measured, a median presented as a typical case. Discipline: no source, no number.
---

No source, no number. Run this before any skill that writes or
optimizes copy — never after.

1. Extract the claims
   List every factual assertion in the draft: numbers, comparisons,
   superlatives, "the only", "fastest", version support, user
   counts, uptime. Vague adjectives count once they imply a
   measurement ("dramatically faster").

2. Classify each one
   SOURCED — you can point at a URL, a file:line, or pasted command
   output. Keep it, and record the pointer next to it.
   MEASURABLE — no source yet, but a command would produce one. The
   correct move is to run the measurement, not to soften the
   wording. Run it, then it is SOURCED.
   UNSOURCED — neither. Delete it, or rewrite it as something you
   can stand behind qualitatively.

3. Never launder a generated number
   A table you produced from an estimate must not be formatted like
   a table produced from a run. That is the failure mode that makes
   fabrication survive review: it looks identical to real data.
   If a figure is modelled, say "estimated" in the same sentence.

4. Report the sample honestly
   Publish n, the date, and the configuration. A median is not a
   best case. One run is "directional", not a benchmark. If an arm
   lost, publish the arm that lost — a comparison in which you win
   every row reads as a brochure and is discounted accordingly.

5. Publish the null result
   "We measured and found no significant difference" is a
   publishable outcome and a strong credibility signal. Suppressing
   it while publishing the wins is how a measurement culture rots.

Output: the copy, plus a short provenance list — every number, and
the URL, file:line, or run directory it came from. If you cannot
write that list, the copy is not ready.

Applies to your own claims about your own work, most of all.
