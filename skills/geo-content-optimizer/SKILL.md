---
name: geo-content-optimizer
description: Use when rewriting a page so AI answer engines will cite it — Google AI Overviews, Perplexity, ChatGPT search, Claude, Gemini, Copilot. Triggers: 'GEO', 'AEO', 'generative engine optimization', 'answer engine optimization', 'get cited by ChatGPT', 'show up in AI Overviews', 'Perplexity is not citing us', 'AI traffic dropped', 'optimize for LLM search', 'zero-click search', 'why does the AI not mention us'. Actions: score the page on eight citation factors, then fix the lowest — add a 25-50 word standalone definition under each H2, convert vague claims to specific sourced figures, add a real Q&A block, add explicit dates, add one comparison table. Hard rule: every statistic must clear evidence-gated-content first. Anti-patterns: inventing a statistic to raise 'factual density', FAQ schema for questions not on the page, keyword stuffing dressed up as definitions. Skip if: the goal is blue-link ranking (use seo-content-writer) or head-tag hygiene (use meta-tags-optimizer).
---

Write the paragraph you want the model to quote verbatim:
self-contained, specific, sourced.

1. Score before rewriting
   Rate the page 0-10 on each, and report the scores:
   standalone definitions · quotable statements · factual density ·
   cited sources · Q&A structure · authority signals · freshness ·
   heading clarity. Fix the two lowest. Do not rewrite what
   already scores well.

2. Answer first, in the first sentence
   Open each section by answering the question its heading implies,
   then support it. Models lift the first clean self-contained
   sentence that answers the query. A section that warms up for a
   paragraph gets skipped.

3. Define terms in 25-50 words, standalone
   Each key term gets a definition that still makes sense lifted
   out of the page with no surrounding context. No pronouns
   referring to earlier paragraphs.

4. Replace adjectives with sourced figures
   "Very accurate" is unquotable. "Resolves contact to ~0.01 N
   (sensor-rated)" is quotable. Every figure goes through
   evidence-gated-content first — a skill that tells a model to
   raise factual density without a claim gate is a fabrication
   machine with good intentions.

5. Add structure engines lift directly
   A real Q&A block, one comparison table, short lists. Then mark
   the Q&A up with FAQPage — see schema-markup-generator, and only
   for questions visibly on the page.

6. Date it visibly
   Engines read rendered text, not just JSON-LD. Put "Updated
   YYYY-MM-DD" where a human can see it, and make it true.

Per-engine emphasis: AI Overviews favor pages already ranking with
clean structured data; Perplexity favors fresh, densely-cited,
list- and table-shaped pages; ChatGPT search favors crisp
definitions and authoritative phrasing; Claude and Gemini favor
self-contained, well-structured factual passages.

Be honest about this list: which factors engines actually weight is
not published, and most GEO advice is untested. Treat these as
informed heuristics, and if you have referral data, trust it over
this file.
