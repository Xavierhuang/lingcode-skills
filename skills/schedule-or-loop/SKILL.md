---
name: schedule-or-loop
description: Run a prompt or slash command on a recurring schedule. Two distinct tools: /loop runs locally on an interval, session-bound, fast cadence ('check the deploy every 5 minutes'). /schedule runs as a remote cron-style routine, persistent, survives laptop close ('every morning at 8am, review overnight PRs'). Triggers: 'recurring task', 'check every N minutes', 'cron job for Claude Code', 'run on a schedule', 'daily routine', 'while I'm asleep', 'set up reminder'. Actions: /loop for in-session polling, /schedule for cloud-cron tasks, list/run/delete routines. Pick by: session-bound vs survives-laptop-closed, fast-iteration vs persistent-recurring.
---

When the user asks to run a prompt repeatedly, decide between
/loop and /schedule with three questions:

1. Does the task need to keep running while the user is offline /
   laptop closed? If yes → /schedule. If no → /loop is fine.

2. Does the task need local files or git state? If yes → /loop.
   If no (data lives in APIs, Slack, email) → /schedule is
   cleaner.

3. How often? Sub-minute or every few minutes → /loop. Once a day
   or less → /schedule. Anything in between, pick by question 1.

/loop usage:
- /loop <interval> <prompt-or-slash-command>
- /loop <prompt>  (no interval = self-paced)
- Shares session: same files, same chat history.
- Stops on session close or "stop the loop".

/schedule usage:
- /schedule create "<name>" "<cron>" "<prompt>"
- /schedule once "<datetime>" "<prompt>"
- /schedule list / run <id> / delete <id>
- Each run is a fresh context. No file access, no session
  history. Self-contained prompts only.
- Test with /schedule run <id> before trusting the schedule.

Audit routines periodically with /schedule list. Forgotten
routines are the easiest cloud cost to leak.
