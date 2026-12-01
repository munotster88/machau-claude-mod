---
name: onboard
description: 'Sets up this person''s Claude for work at the company, step by step, and teaches the first lesson. Use when they say set me up, onboard me, get me started, or when machau check shows something missing.'
---
# Onboarding: set this person up (Claude does the work; the person only signs in)

You are setting up the person you are talking to. Work through the steps in order. Do each yourself; ask the person only for sign-ins and for their role. Say what you did in one line per step. Never print a key or token. Everything here works on Mac and Windows.

## 0. Before anything (check, do not assume)
- Memory: at least 8 GB. Check it yourself: Mac `sysctl -n hw.memsize` (bytes), Windows PowerShell `(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory`. On 4 GB, tell the person the heavier set-up (hub structure) is skipped and carry on with the rest.
- `claude --version` and `git --version` must both answer. "Not recognized" on Windows: open a NEW terminal; if still not, sign out and in, then quit Claude fully from the tray and reopen. Without `winget` or with an admin-password prompt, tell the person to ask IT and carry on with the steps that do not need it.
- A first install on a new laptop is `claude plugin marketplace add munotster88/machau-claude-mod` then `claude plugin install machau-mod@machau`. "Marketplace 'machau' not found" means it was never added: use these two, not "update".

## 1. The plugin
Run `claude plugin marketplace update machau`, then `claude plugin list`. Say which machau-mod version is installed. If it is not the latest, run `claude plugin update machau-mod@machau` and tell the person to close and reopen Claude when you are done with the other steps.

## 2. Company connectors (they sign in as themselves; nothing to paste)
Run `claude mcp list`. The plugin brings Machau One (the company connector: staff app tools and more), Sutra and Machau Chat. Start with `company_what_can_i_do` to see what the person can do. For each one that says "Needs authentication", tell the person to type `/mcp`, pick it, and sign in with their company Google account (Sutra: their Sutra sign-in). Wait for them. Engage and Company Brain join in a later version: say so, do not call them missing. Company Brain is also narrowed for staff and paused for some people: if it answers "confidential" or is refused, that is access control, not a fault. Google's own connectors (Gmail, Drive, Calendar, Docs, Sheets, Slides): the person adds the ones they use themselves, in Settings, Connectors; offer to explain it.

## 3. Their role
Ask once: "What is your role: tech, website, marketing, marketplaces, customer care, accounts or operations?" Their answer sets which connectors are checked for them.

## 4. Settings that keep Claude light
Follow the section "Settings" at the end of this skill. Show the person what you will change in their settings file and change it only after they say yes.

## 5. Work record (optional, HQ gives a code)
If HQ has given them a one-hour code, they type `machau enrol <code>`. What is sent is in the plugin's README: a daily check-in, and a short written record after real work (never the conversation). It can be stopped at any time. Do not ask for the code in this chat.

## 6. First lesson: how to work with Claude (give it in plain words, short)
1. Tell Claude the problem, not the steps: what you want done, for which order or product, by when.
2. Claude can look things up in the company tools itself. Ask it to check the order, the stock or the listing instead of looking yourself.
3. Say "check it" before you trust a number; Claude should say what it checked and what it did not.
4. If something is not yours to decide, Claude makes a task for the right person: ask "what is waiting on me?" any time.
5. If Claude cannot solve a work problem, say "report a problem": it writes six short lines and sends them to Sid only after you say yes.
6. Never paste a password, key or a customer's phone number into Claude or a chat. Say "a key is needed" and Claude will tell you where to put it.
7. Short sessions are cheaper than long ones: start a new one for a new task.
End by asking what the person wants to do first today, and do it with them.

## 7. Check
Finish by running `machau check` (the person types it, or tell them to): it prints what is installed, which connectors are signed in, which settings are right and what is missing, ending in one line they can send to whoever is helping them.

## Settings
What can be set by a file, and what only the person can tap (from Anthropic's own documentation, 30 Nov 2026):

**Claude Code and the desktop app's Code tab** read the same file: `~/.claude/settings.json` (Mac) or `%USERPROFILE%\.claude\settings.json` (Windows).
- Tool search keeps connectors light: only tool names load at the start, the full definition of a tool loads when Claude needs it. It is on by default. Read the file (your file tools work on both computers). If `env.ENABLE_TOOL_SEARCH` is `"false"`, or `env.CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` is set, tell the person that every connector tool is loading at the start (Machau One alone is about 35,000 to 47,000 tokens), show the line, and with their yes remove it (or set `ENABLE_TOOL_SEARCH` to `"true"`). Make a copy of the file first and keep every other setting as it is. If the variable is not there, nothing is to be done.
- Ask the person to type `/context` and read the line for MCP tools. Healthy: tool names only (Machau One about 2,000 tokens). Say in plain words what they see.
- Do not change anything else in the file. A plugin cannot set settings; this skill only edits the person's own file, with their yes.

**claude.ai (web, phone) and the chat side of the desktop app** cannot be set by a file. Manual, once, by the person: Settings, Connectors, then "Tool access". Choose "On demand" for Machau One and Sutra (they have many tools); "Always available" is only for a few small connectors. Anthropic says this applies to Claude, Cowork, Claude Desktop and mobile; some users report "On demand" does not always hold tools back, so if a chat feels slow or full early, switch off connectors you do not need in that chat (the "+" menu).

**Where to do the heavy work:** in Claude Code or the desktop app's Code tab. They hold tools back reliably. Use claude.ai and the phone for short questions with one or two connectors.

**What the kit cannot do:** tap the claude.ai settings, add Google's connectors for the person, sign the person in, or measure the load in claude.ai. It can say these steps plainly and check the file settings.
