---
name: keybindings-help
description: Use when the user wants to customize keyboard shortcuts, rebind keys, add chord bindings, or modify ~/.claude/keybindings.json. Triggers: 'rebind ctrl+s', 'add a chord shortcut', 'change the submit key', 'customize keybindings', 'remap key', 'I'm used to Cursor / VS Code / Vim keys', 'keyboard shortcuts'. Actions: edit ~/.claude/keybindings.json, add {keys, command} entry, import Cursor/VS Code/Vim conventions, sync to dotfiles, debug malformed JSON / focus-context issues / OS-level shortcut grabs.
---

Customize LingCode's keyboard shortcuts by editing
~/.claude/keybindings.json directly.

Format: a JSON array of objects, each with two fields:
- keys: the keystroke. Modifiers cmd, shift, alt, ctrl joined with +.
  Key names lowercase (k, enter, escape, tab, arrows, f1..f12).
  Chords are two combos separated by a space ("cmd+k cmd+s").
- command: the action to fire. Run "list all keybinding commands" in
  chat to discover them.

Workflow:
1. Create ~/.claude/keybindings.json if it doesn't exist; seed with
   an empty array [].
2. Identify the user's source-editor convention (Cursor, VS Code,
   JetBrains, Vim) so the proposed bindings match their muscle
   memory.
3. Append entries — never silently replace existing ones unless
   asked. Show a diff first.
4. Validate with `python3 -m json.tool` before declaring done.
5. The file hot-reloads on save — no restart needed.

If a binding doesn't fire, check: JSON validity, focus context (chat
input vs editor vs terminal), and OS/global app shortcuts (Raycast,
Alfred, System Settings → Keyboard Shortcuts) that may grab the key
first.
