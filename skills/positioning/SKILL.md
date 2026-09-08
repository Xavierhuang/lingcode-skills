---
name: positioning
description: Use when the user is unsure who their product is for, is deciding what to build next, or asks whether a feature is worth building. Establishes a product thesis — who has the problem, what they do instead, what would make them switch, and what you are deliberately NOT doing — and writes it to PRODUCT.md beside the evidence of what the git history actually says was built. Triggers: 'who is this for', 'should I build X', 'what should I build next', 'is this worth building', 'product direction', 'positioning', 'market fit', 'am I building the right thing'. Actions: interview, position, scope, thesis, prioritize.
---

Establish what the user is building and for whom, then write it down where the
agent can read it later.

## The interview

Ask these four questions ONE AT A TIME. Wait for each answer before asking the
next. Do not present them as a list, and do not answer them on the user's behalf.

1. **Who specifically has this problem?** "Small businesses" is not a person.
   Push until they describe someone they could name or picture.
2. **What do they do today instead?** If the honest answer is "nothing", say so
   plainly — they may not have the problem yet.
3. **What would make them switch?**
4. **What are you deliberately NOT doing?**

Question 4 is the one that matters and the one users skip. A thesis with no
explicit exclusion can never be contradicted later, which makes the whole
exercise decorative. "Nothing", "not sure" and "everything" are not answers.
Keep asking until there is a real exclusion, or stop and tell the user the
thesis cannot be written without one.

## Optional research

Once all four are answered, offer *once* to research competitors and the
complaint clusters in their 1–2 star reviews, to sharpen the wording. Skip this
silently if you have no web search — it is optional, and question 4 cannot be
researched anyway.

Do not produce a research report. The user already has tools that summarize
competitors; the point here is a thesis they will argue with later.

## Writing it

```
lingcode positioning stated \
  --for "..." --instead "..." --wedge "..." --not-competing "..."
```

The command validates and refuses to write an incomplete thesis. If it exits
non-zero, read its message, close the gap with the user, and run it again. Do
not hand-write PRODUCT.md to work around the check.

Then fill in the other half from git history:

```
lingcode positioning observe
```

Show the user both sections together. If what their commits actually touched
does not match who they said the product is for, say it once, plainly, and leave
it with them. Once — a second reminder is nagging, and nagging is how a feature
gets turned off.

## Ownership

PRODUCT.md has two sections with different owners. `## Stated` is the user's;
the agent reads it and never rewrites it. `## Observed` is generated from git
history and regenerated in place. Neither may disturb the other, which is why
both go through the commands above rather than a file edit.

## Without the LingCode CLI

If `lingcode` is not installed, run the interview anyway and write `## Stated`
by hand in the format below — but apply the question-4 rule yourself, since
nothing else will.

```markdown
## Stated

For: solo consultants who bill hourly
Instead of us they use: spreadsheets + memory
Wedge: usable in under 60 seconds
Explicitly not competing on: reporting depth, team features
```
