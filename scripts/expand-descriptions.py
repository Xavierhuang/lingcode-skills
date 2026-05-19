#!/usr/bin/env python3
"""Replace each skill's terse `description:` frontmatter line with a
keyword-stuffed version that mirrors the pattern UI UX Pro Max uses for
better Claude skill-matcher fire rates.

Touches two surfaces so they stay consistent:
1. skills-plugin/skills/<name>/SKILL.md           (canonical, plugin install)
2. website/tutorials/<corresponding>.html         (copy-paste block, SEO)

The website `<meta name="description">` (marketing copy aimed at humans)
is deliberately left alone.

Run from skills-plugin/:
    python3 scripts/expand-descriptions.py
"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
TUTORIALS = ROOT.parent / "website" / "tutorials"

# Tutorial slug → skill name (extract-skills.py shows the inverse mapping;
# this is the forward path: which HTML has each skill's copy-paste block).
TUTORIAL_FOR_SKILL = {
    "brainstorm": "brainstorm-before-you-build.html",
    "claude-api": "build-with-the-claude-api.html",
    "dispatching-parallel-agents": "dispatch-parallel-agents.html",
    "executing-plans": "execute-a-plan-with-checkpoints.html",
    "fewer-permission-prompts": "reduce-permission-prompts.html",
    "finishing-a-development-branch": "finish-a-development-branch.html",
    "flutter-to-native": "migrate-a-flutter-app-to-native-with-lingcode.html",
    "grill-me": "stress-test-your-plan-with-grill-me.html",
    "ios-signing-and-app-store": "fix-ios-signing-errors.html",
    "keybindings-help": "customize-keybindings.html",
    "mac-codesign-and-notarize": "codesign-and-notarize-a-mac-app.html",
    "receiving-code-review": "give-and-receive-code-review-with-lingcode.html",
    "schedule-or-loop": "run-a-prompt-on-a-schedule.html",
    "simplify": "simplify-changed-code.html",
    "systematic-debugging": "debug-systematically-with-lingcode.html",
    "test-driven-development": "test-driven-development-with-lingcode.html",
    "update-config": "customize-permissions-and-env-vars-in-settings.html",
    "verification-before-completion": "verify-before-claiming-done.html",
    "writing-plans": "write-an-implementation-plan-with-lingcode.html",
}

# Keyword-stuffed descriptions — each is one long sentence (or two) packed
# with action verbs, triggers, tool names, and error strings so Claude's
# skill matcher fires reliably on natural-language requests.
EXPANSIONS = {
    "brainstorm": "Use BEFORE any creative work — building a feature, scaffolding a project, designing a component, adding functionality. Forces scope clarification, requirement gathering, and a tiny design sketch before code is written. Triggers: 'let's build', 'I want to add', 'help me design', 'how should I approach', 'what should we build', 'design X'. Actions: brainstorm, clarify, scope, requirement-gather, sketch, design-doc, plan. Stops vague prompts from producing vague code.",

    "claude-api": "Build, debug, and optimize Claude API / Anthropic SDK apps in TypeScript or Python. Apps built with this skill should include prompt caching. Also handles migrating between Claude model versions (Sonnet/Opus/Haiku 4.5 → 4.6 → 4.7, retired-model replacements). Triggers: anthropic SDK import, @anthropic-ai/sdk usage, prompt caching questions, tool use loops, streaming, batch API, files API, citations, memory, thinking. Actions: build Claude app, add prompt caching, migrate model version, fix Anthropic API error, optimize tokens, wire tool use. Skip if: code imports openai or other-provider SDK.",

    "dispatching-parallel-agents": "Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies. Triggers: 'do these in parallel', 'split this work', 'run multiple agents', 'parallelize', 'fan out', batch of independent file edits, multiple test fixtures, multiple isolated components. Actions: dispatch, parallelize, batch, fan-out, fan-in. Anti-pattern: tasks that share state, sequential dependencies, conflicting writes. Compresses wall time when the two-question test passes (no shared state + no sequential dep).",

    "executing-plans": "Use when you have a written implementation plan to execute in a separate session with review checkpoints. Triggers: 'execute the plan', 'work through the plan', 'implement IMPLEMENTATION_PLAN.md', 'do steps 1-5', 'start the plan'. Actions: stepwise execution, summarize each step, verify with real output, per-step commit, deliberate plan amendment, bad-step recovery. Stops mid-plan if a step changes architecture. Output: clean diffs per step + verification evidence.",

    "fewer-permission-prompts": "Use to reduce permission-prompt fatigue. Scans Claude Code session transcripts for common read-only Bash and MCP tool calls (ls, cat, grep, git status, find, etc.), then adds a prioritized allowlist to project .claude/settings.json. Triggers: 'too many permission prompts', 'allowlist commands', 'stop asking permission', 'auto-approve safe commands', 'reduce prompts', 'allow X command'. Actions: scan transcripts, classify SAFE-READ vs JUDGMENT, append to permissions.allow, save the 3-second tax on every ls. Hard exclude: rm, sudo, package installs, network writes.",

    "finishing-a-development-branch": "Use when implementation is complete, all tests pass, and you need to decide how to integrate the work. Triggers: 'tests pass, what now', 'wrap up this branch', 'merge vs PR', 'finish up', 'close this out', 'I'm done coding', 'ship it'. Actions: diff audit (IN-SCOPE/DRIVE-BY/ACCIDENTAL), sync with main, run closing checklist, choose integration path (PR / direct push / scrap), post-merge branch cleanup. Output: clean commit history + clear next step (PR opened, merge done, or branch deleted).",

    "flutter-to-native": "Convert a Flutter app to native iOS (SwiftUI), Android (Jetpack Compose), and/or macOS (SwiftUI). Reads the Flutter repo as a design spec and writes fresh idiomatic native code — zero Dart in the output. Triggers: 'migrate from Flutter', 'rewrite Flutter app in native', 'flutter to swiftui', 'flutter to compose', 'flutter to native', existing pubspec.yaml, lib/main.dart. Actions: inventory Flutter app, propose native architecture per target, scaffold ios/ android/ macos/, port screen-by-screen, verify each build clean. Anti-pattern: Flutter embed, add-to-app, faked platform channels. Five phases with checkpoints.",

    "grill-me": "Interview the user relentlessly about a plan or design until reaching shared understanding, resolving each branch of the decision tree. Triggers: 'grill me', 'stress-test my plan', 'poke holes', 'find gaps', 'play devil's advocate', 'interview me', 'is this plan complete', 'what am I missing'. Actions: hostile interviewer, walk decision branches, surface unresolved assumptions, list open items (NOT direct fixes). Output: open-items list the user must answer before implementation. Anti-pattern: making suggestions instead of asking questions.",

    "ios-signing-and-app-store": "Use when shipping an iOS app to TestFlight or the App Store — Apple Developer enrollment, automatic signing, capabilities provisioning, archive, export, and notarytool/Transporter upload. Triggers: 'No account for team', 'No matching provisioning profile', 'TestFlight upload fails', 'App Store submission', 'iOS signing error', capability/entitlement sync failure, simulator-doesn't-need-signing baseline question, errSecInternalComponent during xcodebuild. Actions: prove simulator builds, pick automatic vs manual signing, fix entitlement drift, run notarytool, upload via Transporter. Errors: 'No account for team X', 'Capabilities X requires entitlement', expired profile, bundle ID mismatch. Skip if: just running on simulator.",

    "keybindings-help": "Use when the user wants to customize keyboard shortcuts, rebind keys, add chord bindings, or modify ~/.claude/keybindings.json. Triggers: 'rebind ctrl+s', 'add a chord shortcut', 'change the submit key', 'customize keybindings', 'remap key', 'I'm used to Cursor / VS Code / Vim keys', 'keyboard shortcuts'. Actions: edit ~/.claude/keybindings.json, add {keys, command} entry, import Cursor/VS Code/Vim conventions, sync to dotfiles, debug malformed JSON / focus-context issues / OS-level shortcut grabs.",

    "mac-codesign-and-notarize": "Use when shipping a macOS app outside the App Store — codesign, notarize, staple, DMG creation, and Sparkle EdDSA signing. Triggers: 'codesign fails', 'notarization rejected', 'errSecInternalComponent', 'internal error in Code Signing subsystem', 'sign_update not found', 'DMG mount fails', /Volumes write blocked, Sparkle EdDSA issue, hardened runtime error. Actions: archive, export with developer-id method, codesign with --options runtime + --timestamp, notarytool submit --wait, stapler staple, hdiutil create DMG, sign Sparkle update. Errors: errSecInternalComponent (FDA missing), macOS 26.2+ TCC /Volumes trap, missing sign_update after DerivedData clean. Skip if: App Store submission (use ios-signing-and-app-store) or simulator builds.",

    "receiving-code-review": "Use when receiving code review feedback, before implementing suggestions — especially if feedback seems unclear or technically questionable. Triggers: 'fix the review comments', 'address feedback', 'apply review', 'reviewer said X', PR comments fetched, code review thread, 'agree with the review and apply'. Actions: verify each claim against the actual code (quote the line), classify AGREE/DISAGREE/UNCLEAR, push back when wrong (write rebuttal with evidence), implement when right, ask reviewer when ambiguous. Anti-patterns: blind agreement, reflexive defense, summarizing reviews into 'address feedback' before reading line-by-line.",

    "schedule-or-loop": "Run a prompt or slash command on a recurring schedule. Two distinct tools: /loop runs locally on an interval, session-bound, fast cadence ('check the deploy every 5 minutes'). /schedule runs as a remote cron-style routine, persistent, survives laptop close ('every morning at 8am, review overnight PRs'). Triggers: 'recurring task', 'check every N minutes', 'cron job for Claude Code', 'run on a schedule', 'daily routine', 'while I'm asleep', 'set up reminder'. Actions: /loop for in-session polling, /schedule for cloud-cron tasks, list/run/delete routines. Pick by: session-bound vs survives-laptop-closed, fast-iteration vs persistent-recurring.",

    "simplify": "Review changed code for reuse, quality, and efficiency, then fix any issues found. Triggers: 'simplify this', 'clean up the code', 'reduce', 'too verbose', 'review my diff', 'is there a simpler way', 'shorter version', 'refactor for clarity'. Actions: scan diff for five categories — missed reuse opportunities, over-abstraction, defensive code for impossible cases, dead branches, narrating comments. Output: structured report + edits. Explicitly NOT: behavior changes, performance optimization, taste rewrites, test changes.",

    "systematic-debugging": "Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes. Triggers: 'this is broken', 'why does X fail', 'debug this', 'find the bug', stack trace pasted, failing test output, runtime exception, 'doesn't work', 'unexpected behavior'. Actions: five-step protocol — reproduce → isolate → hypothesize → test the hypothesis (not the fix) → narrow to minimal fix with a regression test. Triage gate: FIRE (drop everything) / INVESTIGATION (full protocol) / TYPO (one-line fix, skip protocol). Anti-pattern: pattern-match-and-guess, fix-before-reproducing.",

    "test-driven-development": "Use when implementing any feature or bugfix, before writing implementation code. Triggers: 'write tests', 'add test coverage', 'TDD', new feature, new function, regression fix, 'verify it works', 'test first'. Actions: red (write failing test, paste output to verify real red), green-minimum (smallest code that passes), mutation-test each new green (catch false greens), refactor only while green. Reframes TDD as anti-hallucination tool — stops AI from writing plausible code that doesn't actually work. The test is the spec; AI can't fake passing.",

    "update-config": "Configure the Claude Code harness via settings.json — permissions allow/deny and env vars (NOT hooks; hooks have their own skill). Triggers: 'allow X command', 'add permission to allowlist', 'set DEBUG=true', 'environment variable for Claude Code', 'move permission to user settings', 'configure settings.json', 'permissions config'. Actions: edit ~/.claude/settings.json (user) or .claude/settings.local.json (project), append to permissions.allow / permissions.deny, set env keys. File shape: JSON with permissions, env, hooks. Skip for: theme/model switches (use /config command), hook setup (use add-custom-hooks skill).",

    "verification-before-completion": "Use when about to claim work is complete, fixed, or passing, before committing or creating PRs. Triggers: 'this is done', 'I fixed it', 'tests pass', 'it builds clean', 'ready to commit', 'all green', 'ship it'. Actions: require evidence per claim — build output for 'builds', test count + zero failures for 'tests pass', linter output for 'lints clean', manual reproduction for 'feature works'. Anti-patterns: 'should work' without running, 'tests pass' with zero tests run, suppressing/skipping/lowering test thresholds. Discipline: evidence before assertion, always.",

    "writing-plans": "Use when you have a spec or requirements for a multi-step task, before touching code. Triggers: 'plan this', 'write an implementation plan', 'how should I approach this multi-step task', 'design doc', complex task with >3 steps, spec / requirements input. Actions: produce IMPLEMENTATION_PLAN.md with goal, non-goals, 6-12 ordered steps each with per-step verification, explicit riskiest step (put first), rollback plan. Output: reviewable plan file. Anti-patterns: ordering-by-dependency-only (risky-first beats dependency-first), unverified steps, no rollback.",
}

DESC_RE = re.compile(r"^description:\s*.*$", re.MULTILINE)


def update_skill_md(path: pathlib.Path, new_description: str) -> bool:
    text = path.read_text(encoding="utf-8")
    if not DESC_RE.search(text):
        print(f"  !! no description: line in {path}")
        return False
    new_text = DESC_RE.sub(f"description: {new_description}", text, count=1)
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def update_tutorial_html(path: pathlib.Path, new_description: str) -> bool:
    """Update the description: line inside the <pre><code>...</code></pre>
    SKILL.md block. The <meta name="description"> in <head> is left alone.
    """
    text = path.read_text(encoding="utf-8")
    # Match `description:` only inside the SKILL.md copy-paste block (between
    # "Use this in LingCode" and "</code></pre>"). Restrict via the bounded
    # region to avoid touching <meta name="description"> in <head>.
    block_re = re.compile(
        r"(Use this in LingCode.*?<pre><code>---\s*\n.*?\n)description:\s*[^\n]*",
        re.DOTALL,
    )
    if not block_re.search(text):
        print(f"  !! no SKILL block in {path.name}")
        return False
    new_text = block_re.sub(
        lambda m: m.group(1) + f"description: {new_description}",
        text,
        count=1,
    )
    if new_text == text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    updated_plugin = 0
    updated_html = 0
    for skill_name, new_desc in EXPANSIONS.items():
        # 1. skills-plugin/skills/<name>/SKILL.md
        md_path = SKILLS_DIR / skill_name / "SKILL.md"
        if md_path.exists():
            if update_skill_md(md_path, new_desc):
                print(f"  plugin   skills/{skill_name}/SKILL.md")
                updated_plugin += 1
        else:
            print(f"  !! missing {md_path}")

        # 2. website/tutorials/<corresponding>.html
        html_name = TUTORIAL_FOR_SKILL.get(skill_name)
        if html_name:
            html_path = TUTORIALS / html_name
            if html_path.exists():
                if update_tutorial_html(html_path, new_desc):
                    print(f"  website  tutorials/{html_name}")
                    updated_html += 1
            else:
                print(f"  !! missing {html_path}")
        else:
            print(f"  !! no tutorial mapping for {skill_name}")

    print(f"\nUpdated: {updated_plugin} SKILL.md files, {updated_html} tutorial HTMLs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
