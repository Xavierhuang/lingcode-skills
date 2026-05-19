---
name: fewer-permission-prompts
description: Use to reduce permission-prompt fatigue. Scans Claude Code session transcripts for common read-only Bash and MCP tool calls (ls, cat, grep, git status, find, etc.), then adds a prioritized allowlist to project .claude/settings.json. Triggers: 'too many permission prompts', 'allowlist commands', 'stop asking permission', 'auto-approve safe commands', 'reduce prompts', 'allow X command'. Actions: scan transcripts, classify SAFE-READ vs JUDGMENT, append to permissions.allow, save the 3-second tax on every ls. Hard exclude: rm, sudo, package installs, network writes.
---

Reduce LingCode permission prompts by analyzing past transcripts and
proposing a personalized allowlist.

Steps:
1. Walk ~/.claude/projects/<cwd>/ JSON transcripts (or the
   user-specified directory if asked). Count approved Bash and MCP
   tool calls per pattern. If a date floor was given, only count
   approvals after it.

2. Classify each pattern:
   - SAFE-READ: inspection-only verbs (ls, cat, head, tail, file,
     stat, pwd, which, git status, git diff, git log, git show, git
     branch, cargo check, swift build, npm test, npm run lint, npx
     tsc --noEmit, node --version, env, echo).
   - JUDGMENT: anything writing to disk, network, or system state.
     Do NOT propose these — leave them prompting.

3. Sort SAFE-READ by frequency. Drop one-offs (≤2 approvals).
   Convert exact commands to prefix-glob "Bash(<verb>:*)" only
   when the verb is universally safe; otherwise keep the literal.

4. Default target is <repo>/.claude/settings.json. Universal
   patterns (ls, cat, git status, git diff) can be hoisted to
   ~/.claude/settings.json — note this as an option in the diff.

5. Show the diff first. Never modify settings.json until the user
   approves. Preserve existing entries; only append.

6. After applying, suggest re-running the scan in 2 weeks with a
   date floor of today.

Hard exclusions — never propose: rm, mv, dd, shutdown, kill, sudo,
doas, npm install, pip install, brew install, cargo install, git
push, scp, rsync to remotes, curl -X POST, curl|sh patterns.
