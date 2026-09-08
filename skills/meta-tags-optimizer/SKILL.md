---
name: meta-tags-optimizer
description: Use when auditing or writing a page's head tags — title, meta description, canonical, robots, Open Graph, Twitter cards, hreflang. Triggers: 'meta tags', 'og:image not showing', 'link preview is broken', 'Twitter card not rendering', 'title too long', 'duplicate title', 'wrong canonical', 'accidentally noindexed', 'social share looks wrong', 'hreflang error', 'no alternate for this locale'. Actions: title 60 chars or fewer and unique site-wide, description 120-160 chars derived from the page's own content, self-referential canonical, og:title / og:description / og:image / twitter:card all present, og:image absolute and at least 1200x630, hreflang reciprocal and only where the translation actually exists. Anti-patterns: a fabricated summary for a page with no derivable description, one canonical claimed by two pages, hreflang pointing at a 404, a relative og:image URL, parsing existing tags by assuming attribute order, a stray noindex left over from staging.
---

Head tags are cheap to get right and expensive to get wrong. A
stray noindex costs you the page entirely.

1. Title
   60 chars or fewer, front-load the distinguishing words, unique
   across the whole site. Two pages sharing a title is a signal to
   Google that one of them is redundant. Check the collision before
   writing, not after.

2. Description
   120-160 chars, written from what the page actually says. If the
   page has no derivable description, report it and skip — a
   fabricated summary is worse than none, because it will be shown
   to a human who then bounces.

3. Canonical
   Self-referential, absolute, and claimed by exactly one page. A
   canonical pointing somewhere else is a request to be deindexed;
   make sure that is what you meant.

4. Open Graph and Twitter
   og:title, og:description, og:image, twitter:card are all
   required for a link preview to render. og:image must be an
   absolute URL, at least 1200x630. Relative image URLs are the
   single most common cause of "the preview is blank".

5. hreflang
   Only declare an alternate that exists on disk and returns 200.
   Reciprocity is required: if EN points at ZH, ZH must point back
   at EN, and both should point at x-default. A dangling alternate
   is worse than none.

6. Parse defensively
   When reading existing tags, never assume attribute order —
   `<meta content="…" property="og:title">` is valid and common.
   Match on the property, not on position.

Prefer generating these from the page's own content with an
idempotent script over hand-editing hundreds of files: the audit
that finds one broken canonical usually finds four hundred.
