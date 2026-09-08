# Changelog

All notable changes to `lingcode-skills` are recorded here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) — the marketplace bumps a single version across all sub-plugins.

## [Unreleased]

## [0.2.0] — 2026-09-08

### Added
- **`lingcode-seo-geo` (5 skills)** — search and AI-answer-engine content, led by an evidence gate:
  - `evidence-gated-content` — classifies every factual claim as SOURCED (URL, `file:line`, or pasted command output), MEASURABLE (run the measurement now), or UNSOURCED (delete it). Also: never format a generated number to look measured, publish n and the date, publish the losses, publish the null result.
  - `geo-content-optimizer` — scores a page on eight citation factors and rewrites the two weakest, for AI Overviews, Perplexity, ChatGPT search, Claude and Gemini. Every statistic it would add must clear `evidence-gated-content` first.
  - `schema-markup-generator` — JSON-LD only for content a visitor can actually see. Never triggers on a heading alone (a "FAQ" heading is often a nav card); skips rather than fabricating `uploadDate`/`duration` for VideoObject; derives breadcrumbs from the URL; one Organization referenced by `@id`.
  - `seo-content-writer` — one page one intent, plus the thresholds that decide indexation: under 150 words reads as a soft 404, titles unique site-wide, canonicals self-referential, never ship an orphan. Comparison pages must publish the rows the competitor wins.
  - `meta-tags-optimizer` — title/description/canonical/OG/Twitter/hreflang, including the relative-`og:image` blank-preview trap and the "never assume attribute order" parsing rule.
- `positioning` added to `lingcode-planning` in the preceding commit; 0.1.0's entry below counted 19 skills and 4 in that pack.

### Changed
- Seven plugins and 25 skills; the `lingcode-skills` bundle grew from 20 to 25.
- Top-level marketplace description widened beyond native-Apple development.
- All seven plugin entries bumped to `0.2.0` — this project bumps a single version across all sub-plugins.

### Notes for maintainers
- **`scripts/extract-skills.py` will silently overwrite these five SKILL.md files** the day a matching tutorial exists on the website, because it writes `skills/<name>/SKILL.md` from the tutorial's "Use this in LingCode" block and never prunes. Today it is a no-op for them. If such a tutorial is written, keep the block and the SKILL.md byte-identical, with the SKILL.md as source of truth.
- **Do not re-run `scripts/expand-descriptions.py`.** Its `EXPANSIONS` dict is a one-shot backfill that does not know about `positioning` or the five new skills, and running it would clobber the `description:` line of all 19 original skills.

## [0.1.0] — 2026-05-19

### Added
- Initial release. 19 production-tested skills covering native iOS / Android / macOS development.
- **Modular distribution.** Six plugin entries in `marketplace.json`:
  - `lingcode-apple-shipping` (3 skills) — `flutter-to-native`, `mac-codesign-and-notarize`, `ios-signing-and-app-store`
  - `lingcode-planning` (4 skills) — `brainstorm`, `writing-plans`, `executing-plans`, `grill-me`
  - `lingcode-dev-workflow` (4 skills) — `receiving-code-review`, `finishing-a-development-branch`, `systematic-debugging`, `test-driven-development`
  - `lingcode-settings` (3 skills) — `update-config`, `keybindings-help`, `fewer-permission-prompts`
  - `lingcode-api-automation` (5 skills) — `claude-api`, `dispatching-parallel-agents`, `schedule-or-loop`, `verification-before-completion`, `simplify`
  - `lingcode-skills` — all-in-one bundle (every skill above)
- Keyword-stuffed `description:` frontmatter on every SKILL.md, modeled on UI UX Pro Max's pattern for reliable skill-matcher firing.
- `$schema` reference in `marketplace.json` for IDE autocomplete + validation.
- MIT license.
- Companion tooling under `scripts/`:
  - `extract-skills.py` — extracts SKILL.md from each LingCode tutorial's "Use this in LingCode" copy-paste block.
  - `expand-descriptions.py` — replaces the `description:` line in both the plugin SKILL.md and the corresponding website tutorial in one pass, so both surfaces stay in sync.
