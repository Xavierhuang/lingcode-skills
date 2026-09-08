---
name: schema-markup-generator
description: Use when adding or fixing JSON-LD structured data — FAQPage, HowTo, Article, TechArticle, Product, Organization, BreadcrumbList, LocalBusiness, Event, Review, VideoObject. Triggers: 'add schema', 'structured data', 'JSON-LD', 'rich results', 'rich snippet not showing', 'Search Console structured data error', 'FAQ schema', 'breadcrumb schema', 'HowTo markup', 'Rich Results Test failing', 'unparsable structured data', 'mismatched content manual action'. Actions: read the rendered page first, emit only properties backed by content a visitor can see, one script block per type, confirm the JSON parses, keep url/@id self-referential, derive breadcrumbs from the URL rather than from existing breadcrumb markup, reference one canonical Organization by @id instead of repeating it. Anti-patterns: FAQPage for Q&As not on the page, aggregateRating with no visible reviews, HowTo steps manufactured from headings that are not steps, VideoObject with invented uploadDate or duration, a site-search node inside a BreadcrumbList, JSON-LD broken by unescaped quotes in non-ASCII copy.
---

Schema describes what the page shows. If it is not visible, it
does not go in the markup.

1. Read the rendered page first
   Extract the visible headings, Q&A pairs, steps, prices, dates.
   Build the JSON from that extraction, not from the brief and not
   from what you assume the page says.

2. Never trigger on a heading alone
   A heading containing "FAQ" is often a nav card linking to a FAQ
   page, with no Q&A beneath it. Require the actual pairs. Same for
   HowTo: numbered-looking headings are frequently not steps.
   Require two or more real items, or emit nothing.

3. Skip rather than fabricate
   A page with nothing to describe gets no schema. Report it and
   move on. VideoObject is the usual trap — it wants uploadDate,
   duration and thumbnailUrl, and if you do not have them you are
   about to invent three properties to satisfy a validator.

4. Derive breadcrumbs from the URL
   Not from the page's own breadcrumb markup, which frequently
   contains a site-search node or a "Home > Search > Page" trail
   that is wrong in structured data. URL path segments are the
   reliable source. Positions must be contiguous from 1.

5. One entity, referenced by @id
   Define Organization once, at a stable @id like
   https://example.com/#organization, with sameAs pointing at real
   external profiles. Everywhere else, reference that @id instead
   of repeating the name. Hundreds of inline copies with no @id are
   hundreds of anonymous organizations that happen to share a name.

6. Validate before shipping
   Confirm the JSON parses. Non-ASCII copy with unescaped quotes is
   a common silent breaker. One script block per type; keep url and
   mainEntityOfPage self-referential. Then run it through Google's
   Rich Results Test.

If your build regenerates these blocks, make the generator emit the
correct markup rather than patching its output afterwards — two
scripts fighting over the same block will churn every deploy.
