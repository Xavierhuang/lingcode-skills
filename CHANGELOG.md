# Changelog

All notable changes to `lingcode-skills` are recorded here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) — the marketplace bumps a single version across all sub-plugins.

## [Unreleased]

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
