# LingCode Skills

25 production-tested skills for native iOS, Android, and macOS development — plus search and AI-answer-engine content, with an evidence gate in front of it. Compatible with Claude Code, Cursor, Windsurf, Codex, Gemini CLI, and [LingCode](https://lingcode.dev).

## Featured: Flutter → Native migration

`flutter-to-native` reads your Flutter repo as a *design spec* — not source to translate — and writes fresh idiomatic SwiftUI, Jetpack Compose, and macOS SwiftUI. Zero Dart in the output. Five-phase workflow (inventory → architecture → scaffold → port screen-by-screen → verify builds) with checkpoints at each phase. See [the tutorial](https://lingcode.dev/tutorials/migrate-a-flutter-app-to-native-with-lingcode.html).

## Skills included

**Apple shipping (4)** — `flutter-to-native`, `mac-codesign-and-notarize`, `ios-signing-and-app-store`, `submission-audit`. `submission-audit` covers the App Review guidelines a static checker cannot decide — 4.2 minimum functionality, 2.3 listing-vs-app mismatch, purpose strings that restate the permission instead of explaining it — and defers everything mechanical to `lingcode audit`. Covers the macOS 26.2+ TCC `/Volumes` trap, `errSecInternalComponent` Full Disk Access trap, Sparkle EdDSA recovery after DerivedData wipes, "No account for team" signing failures, capability/entitlement sync.

**Planning & execution (5)** — `positioning` (who the product is for, and what you're deliberately *not* doing — written to `PRODUCT.md` beside what your git history says you actually built), `brainstorm`, `writing-plans`, `executing-plans`, `grill-me` (the hostile-interviewer stress test for plans).

**Dev workflow (4)** — `receiving-code-review`, `finishing-a-development-branch`, `systematic-debugging`, `test-driven-development`.

**Settings & customization (3)** — `update-config` (settings.json permissions + env), `keybindings-help`, `fewer-permission-prompts`.

**Quality & API (5)** — `verification-before-completion`, `claude-api` (Anthropic SDK with prompt caching), `dispatching-parallel-agents`, `schedule` (recurring tasks via `/loop` and `/schedule`), `simplify` (changed-code review pass).

**Search & AI answer engines (5)** — `evidence-gated-content` (classifies every number in a draft as SOURCED / MEASURABLE / UNSOURCED and refuses to ship the third kind), `geo-content-optimizer` (scores a page on eight citation factors for AI Overviews, Perplexity, ChatGPT, Claude, Gemini), `schema-markup-generator` (JSON-LD only for content a visitor can actually see), `seo-content-writer`, `meta-tags-optimizer`. The last two encode invariants from a real 445-page audit: under 150 words reads to Google as a soft 404, titles unique site-wide, canonicals self-referential, no orphan pages, hreflang reciprocal.

`evidence-gated-content` is the one to install if you only take one. It exists because this project once published a "Measured Results" table that nothing in the repo produced — a GEO skill that tells a model to raise "factual density" without a claim gate in front of it is a fabrication machine with good intentions.

## Install

### Claude Code (plugin marketplace) — modular

This marketplace ships seven plugins. Pick the focused ones you need (keeps your agent's context lean) or grab them all:

```bash
/plugin marketplace add Xavierhuang/lingcode-skills

# Focused packs (recommended):
/plugin install lingcode-apple-shipping       # 3 skills: flutter-to-native, mac codesign+notarize, iOS signing traps
/plugin install lingcode-planning             # 5 skills: positioning, brainstorm, writing-plans, executing-plans, grill-me
/plugin install lingcode-dev-workflow         # 4 skills: receiving-review, finishing-branch, systematic-debugging, TDD
/plugin install lingcode-settings             # 3 skills: settings.json, keybindings, permission allowlist
/plugin install lingcode-api-automation       # 5 skills: claude-api, parallel-agents, schedule, verification, simplify

/plugin install lingcode-seo-geo              # 5 skills: evidence gate, GEO, JSON-LD, SEO writing, meta tags

# Or all-in-one:
/plugin install lingcode-skills               # all 25 skills above in one shot
```

### Any tool with `~/.claude/skills/` (manual)

```bash
git clone https://github.com/Xavierhuang/lingcode-skills.git ~/lingcode-skills
cp -r ~/lingcode-skills/skills/* ~/.claude/skills/
```

### Cursor

```bash
cp -r ~/lingcode-skills/skills/* ~/.cursor/skills/
```

### LingCode IDE

Open the Skill Gallery sheet → "From GitHub" tab → paste `https://github.com/Xavierhuang/lingcode-skills` → Fetch → Install all.

## Prior art

The four-skill split for search work — GEO optimizer, schema generator, content writer, meta-tag optimizer — was popularised by [`seo-geo-claude-skills`](https://github.com/aaron-he-zhu/seo-geo-claude-skills) (Apache-2.0). The taxonomy is theirs; the prose here is written fresh in this collection's house style, and the evidence gate is ours.

## License

MIT — see [LICENSE](LICENSE). Use freely, attribution appreciated.

## Maintained by

[LingCode](https://lingcode.dev) — the native Mac IDE for iOS, Android, and macOS development. Each skill here corresponds to a tutorial in [the LingCode Tutorials hub](https://lingcode.dev/tutorials.html).
