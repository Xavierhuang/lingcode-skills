---
name: submission-audit
description: Use when judging whether an app will survive App Review on the guidelines a static checker cannot decide — 4.2 minimum functionality / "it's just a website in a wrapper", 2.3 the listing describes features the app doesn't have, 5.1.1 purpose strings that restate the permission instead of explaining it, and placeholder content that is actually reachable. Triggers: 'will this pass App Review', 'why was my app rejected', 'is this app store ready', 'review my listing', a rejection letter citing 4.2 / 2.3 / 5.1.1, or a `lingcode audit` finding whose fix says to ask the agent. Skip if: the question is answerable by `lingcode audit` alone (missing plist keys, privacy manifest, entitlements) — run that instead, it is instant and free.
---

Judge the App Review guidelines that need reading comprehension.

## Step 0 — Run the checker first, always

    lingcode audit --json

Do this before reading any code. It settles every mechanically
checkable guideline in under a second, offline, and its findings
are the input to everything below. Re-deriving what it already
knows wastes turns and money — on the equivalent signing checks,
feeding the agent pre-checked facts turned a 51-turn $1.14 dead
end into a 35-second diagnosis.

If the audit is silent and the user's question is "will this pass",
the remaining risk is entirely in the four judgments below.

## What only you can judge

The audit deliberately refuses to decide these. Do not restate its
findings as if they were yours; add the part it could not do.

### 4.2 — Minimum functionality

The question is not "does it use a web view" — the audit already
flags that shape. The question is: **what does this app do that a
browser tab could not?**

Read the project and answer concretely. Offline capability, push
notifications, device integration (camera, location, HealthKit),
native navigation, background work, share extensions, widgets.

Report honestly. An app that loads one remote URL and wraps it in
a tab bar will be rejected, and telling the user it looks fine is
worse than useless — they lose a review cycle discovering it. If
it is thin, say so and name the two or three additions that would
change the answer.

### 2.3 — The listing must match the app

Compare the App Store description against what the source actually
does. Apple rejects listings that claim features the binary does
not have.

Check each claim against code you can point at. Flag anything you
cannot verify — iCloud sync, widgets, notifications, subscriptions,
AI features, "works offline" — with the file that would prove it,
or the absence of one. Never soften this: an unverifiable claim in
a listing is a rejection waiting to happen.

### 5.1.1 — Purpose strings must state a purpose

The audit catches missing and obviously generic strings. What it
cannot judge is whether a *plausible-looking* string describes what
this specific app does with the data.

"Used to take photos" is generic. "Used to photograph receipts so
expenses fill in automatically" is a purpose. Read the code that
requests the permission, then write a string naming the concrete
feature it powers. One sentence. No hedging, no restating the
permission name.

### 2.1 — Placeholder and unreachable content

The audit greps for "Lorem ipsum" and friends. You decide whether
a hit is actually reachable in a release build, or sits behind a
debug flag. Check the build configuration before recommending a
change.

## How to report

Lead with the verdict, not the process. For each judgment:

- what you found, and the file that shows it
- the guideline number
- whether it would likely be rejected, and how confident you are
- the smallest change that fixes it

Never say the app will be approved. Reviewers are human and see
things no analysis will. Say what you checked and what you found.

## Fixing

For a finding whose fix is a feature — account deletion, restore
purchases, Sign in with Apple, native functionality for 4.2 —
implement it properly rather than doing the minimum to get past a
checker. A restore button that calls nothing passes the audit and
fails review.

Re-run `lingcode audit` after any fix to confirm it cleared.
