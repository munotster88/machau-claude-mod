# KIT-MAP: every piece of Sid's Claude set-up and what the team plugin does about it

Kept in step by `~/os/bin/kit-gap.py` (run it with sid-mod's checks): a sid-mod piece with no row fails. Names only, nothing private.
Status: `in-team` the team plugin has it; `v1` team kit v1 (1.6.0, unpublished until Sid says); `v2` later, with the reason; `decided-no`; `sid-only` depends on Sid's data, accounts or Mac.
When a working-method fix is made in Sid's set-up: add the piece to sid-mod's README table and a row here the same day.

| piece | status | team equivalent | reason | date |
|---|---|---|---|---|
| sharepages | sid-only |  | Shares pages through Sid's own claude.ai account in his Chrome | 2026-12-19 |
| liveguard | in-team | liveGuard (off by default) | Same guard; needs ship-check.py, so off for staff | 2026-11-28 |
| noclaudeinchrome | in-team | noClaudeInChrome (off) | Refuses the Chrome extension tools | 2026-11-28 |
| adsguard | sid-only |  | Sid's Google Ads limits and tools | 2026-11-28 |
| noblankchrome | in-team | noBlankChrome (on Mac, off Windows) | Same refusal; chrome.sh is Mac only | 2026-11-28 |
| secretmask | in-team | secretMask | Same piece | 2026-11-28 |
| contexttrim | in-team | contextTrim | Same piece | 2026-11-28 |
| modelrouting | in-team | modelRouting | Same piece | 2026-11-28 |
| savecap | sid-only |  | Sid's one-capture-per-task rule for his Company Brain | 2026-11-28 |
| readablepage | sid-only |  | Sid reads pages, not .md; staff do not share the habit | 2026-11-28 |
| dictationnames | sid-only |  | Reads Sid's vault and his dictation mistakes | 2026-11-28 |
| factcatcher | sid-only |  | Files facts in Sid's MBP vault | 2026-11-28 |
| sessionsize | in-team | session shrink | Same, with "shrink this session" | 2026-11-28 |
| quiet nudges | v2 |  | Team plugin nudges with a prompt; quiet Stop-hook notes need testing on staff plans | 2026-11-28 |
| smartshrink | in-team | smartShrink | Same piece | 2026-11-28 |
| autoshrink | in-team | session shrink (automatic) | Same piece | 2026-11-28 |
| selfdrive | v2 |  | Costs a small model call per reply; wait for plan-limit data | 2026-11-28 |
| autorecall | v2 |  | Needs a place for each person's memory and a privacy decision | 2026-11-28 |
| plantick | in-team | task-list ticks | Same piece | 2026-11-28 |
| one desk per company | v2 |  | Parallel sessions drain individual plans; built around Sid's chat | 2026-11-28 |
| bil text in a shared person's chat | sid-only |  | BIL clean room, Sid only | 2026-11-28 |
| prompts are not recordings | sid-only |  | NeoSapien round, Sid only | 2026-11-28 |
| chatwatch | v2 |  | Needs the app open and a minute timer; preset reply watch used in v1 | 2026-11-28 |
| until | v2 |  | v1 has presets only; custom shell checks must be PowerShell on Windows | 2026-11-28 |
| pollguard | v1 | pollGuard (1.6.0) | Built in team kit v1 | 2026-11-28 |
| daily round | sid-only |  | NeoSapien digest, Sid only | 2026-11-28 |
| desk keeper | v2 |  | Only with desks | 2026-11-28 |
| memory line | sid-only |  | Mac memory pressure line | 2026-11-28 |
| timeout | v2 |  | GNU timeout for Macs (macOS has none; 146 failed commands in Sid's sessions, 2 Nov-7 Dec); Mac staff gain it, Windows needs another shim | 2026-12-07 |
| deskguard | v2 |  | Only with HQ and desks | 2026-11-28 |
| waiting-list check | v2 |  | Follows the waiting list once it runs for staff | 2026-11-28 |
| hq wake-ups | v2 |  | Only with HQ and desks | 2026-11-28 |
| picklist | v2 |  | Widget tool not proven on staff plans | 2026-11-28 |
| bossguard | sid-only |  | Sid's boss and employee session split | 2026-11-28 |
| capacitygate | in-team | capacity check | Same idea; Windows reading of memory included | 2026-11-28 |
| waiting list | v1 | put-offs skill (1.6.0) | Put-offs become tasks, in the person's own connector | 2026-11-28 |
| taskregister | v2 |  | Needs a per-person task file | 2026-11-28 |
| sidedesk | v2 |  | Parallel desk session; costs plan | 2026-11-28 |
| voice | sid-only |  | ffmpeg and a local model on Sid's Mac | 2026-11-28 |
| team inbox | in-team | task inbox | Same idea, inside the plugin | 2026-11-28 |
| strip | v2 |  | Mac app hook; the needs-you page replaces it in v1 | 2026-11-28 |
| scoreboard | in-team | events.jsonl log | Same local log | 2026-11-28 |
| keysclip | sid-only | | Sid's key store and clipboard helper (Mac) | 2026-11-28 |
| verifyguard | sid-only | | Needs Sid's Codex sign-in (ChatGPT subscription) and ~/os/bin/verify.py; staff have neither. Revisit when the team has a shared tester account | 2026-12-06 |
| review ask | sid-only | | Runs the independent tester on what a colleague sends Sid and replies from Sid's own chat account; needs his Codex sign-in and his desk | 2026-12-06 |
| kabir | sid-only | | Sid's own agent on Machau Chat, routed to his MBP HQ session and his Live List; the other founder has one of her own in her hub kit | 2026-12-06 |
| hq back office | v1 | skill my-hq (back office off by default) | Hook-driven traffic takeover is Sid's; the team version is a plain second session the person starts | 2026-11-28 |
| hand-over watch | sid-only | | Needs an HQ registry with desks; a staff member's Claude has no desks to hand work to. A generic version (a job handed to another session shows its start or says blocked) is a v2 idea | 2026-11-28 |
| call Sid | v2 | | The generic core (speak and show a banner on the person's own computer when their Claude truly needs them, once per matter, not at night, with the same no-nagging rules) is useful for the team later; the phone push and the list page are Sid's own set-up | 2026-11-29 |
| chromeStaysBack | sid-only | | Depends on chrome.sh and AppleScript on the Mac; the team kit's chrome.sh is a trimmed helper and Chrome control is not part of kit v1 | 2026-11-30 |
| nightly hq reset | sid-only | | Needs an HQ registry and a session that clears itself every night with the app's session tool; a staff member's Claude has no long-running HQ session | 2026-12-04 |
| sidAnswered | sid-only | | Replies on Sid's own account by his desks; staff Claudes do not reply on someone else's behalf | 2026-12-08 |
| rightPerson | sid-only | | Holds a request sent from Sid's own account when its topic belongs to another colleague; staff Claudes do not send in his name | 2026-12-22 |
| chatCount | sid-only |  | Tells a session how many messages a colleague already got today from Sid's own account through Claude; staff Claudes do not send in his name. | 2026-12-25 |
| figureGuard | v2 | | A figure that disagrees with one already given goes back to be reconciled; staff need a ledger per person and their own sources first | 2026-12-08 |
| chromeguard | v2 | | Staff use chrome.sh too, so the same hijack can hit them; needs Chrome for Testing installed and CHROME_PATH set on staff Macs first | 2026-12-09 |
| improvement loop | sid-only | | Plan cards for the founder's own yes on his Live List, built by his HQ session from his radar; staff do not approve company plans | 2026-12-08 |
| ready cards | sid-only | | Built-and-parked opportunities that only the founder switches live from his Kabir card; staff do not decide company changes | 2026-12-11 |
| idea deck | sid-only | | A daily swipe deck of the founder's ideas learned from his own swipes and recordings; personal to the founder | 2026-12-11 |
| big cards broken down | sid-only | | Breaks a big card on the founder's own Kabir list into parts he answers one at a time; his list and HQ only | 2026-12-09 |
| askGate + question rules | sid-only | | Checks every question put to the founder (his call at all, real choices, a way to say no) on his own Kabir list; staff ask each other directly | 2026-12-09 |
| hqFilter | sid-only | | Holds sub-session notes that ask nothing and batches them for an HQ session; needs an HQ registry, which staff do not have | 2026-12-09 |
| hqHealth | sid-only | | Watches the founder's HQ, its scheduled jobs and desks on his Mac; staff have no HQ | 2026-12-09 |
| outGuard | v2 | | Private-topic, mail-address and read-before-send checks are useful for staff; each person needs their own topic list and address list first | 2026-12-09 |
| hq operations | sid-only |  | Splits Sid's own HQ into the session he types in and one that takes automatic wake-ups; no one else runs an HQ with desks and an agent | 2026-12-09 |
| toclaude | sid-only |  | Hands Sid's shared phone screenshots in his "To Claude" chat to his HQ session as saved files; needs his HQ registry and his Kabir agent | 2026-12-09 |
| rosterguard | decided-no |  | not in team kit: HQ-only guard (MBP HQ may not start one-off sessions; the roster is Sid's MBP set-up) | 2026-12-11 |
| agent questions | sid-only |  | Wakes Sid's HQ operations session once with a desk's needs_sid or blocked line or next-step question; needs his HQ registry with fixed desks, which staff do not have | 2026-12-14 |
| passline | sid-only |  | Lets a named list of people reach Sid's HQ while his autopause is on; needs his live chat feed, his HQ registry and his pause | 2026-12-14 |
| memoryall | sid-only |  | Sid's own memory stores, logins and tools on his Mac | 2026-12-18 |
| hqline | decided-no |  | Sid's HQ only: lets needs_sid, blocked and urgent lines from the fixed desks and agents reach main HQ through the autopause (off by default); needs his HQ registry and pause | 2026-12-17 |
| wrapupguard | sid-only |  | Refuses a question in the next-step box of Sid's role sessions (his role folders and his waiting list); fixes the stale yellow dot on his Mac | 2026-12-18 |
| dnd | v2 |  | General per-session do-not-disturb queue (held wake-ups, held messages, one digest); useful for any manager session, but port it after a week of Sid using it | 2026-12-18 |
| finalaskguard | sid-only |  | Sends back a question left at the end of a role session's reply (Sid's role folders and waiting list); fixes the stale yellow dot on his Mac | 2026-12-18 |
| waitguard | v2 |  | Refuses timer, cron, scheduled-task, /loop and sleep-loop waits for a person, mail or chat and points to wait-for; port once the team has its own wait-for | 2026-12-18 |
| planguard | v1 | planGuard (reads the person's own company register only) | CTO 18 Dec 2026: only adds one line of context when a call talks of a free tier or signing up and names a vendor on the session company's register of paid plans; never blocks; no register means nothing. Needs the company's subscriptions page | 2026-12-18 |
| knowledgeguard | sid-only |  | CTO 19 Dec 2026: the knowledge guard, content placement and nightly audit rest on memory-all (mem.py decide, the sorter) and Sid's company folders, which the team kit does not carry; revisit when memory-all reaches the team | 2026-12-19 |
| jobguard | sid-only |  | CTO 19 Dec 2026 (Sid, voice): converts hidden background commands to `~/os/bin/job run` (tmux session jobs) and timed outside waits to `wait-for`; rests on Sid's ~/os scripts, tmux and the CTO's watcher; revisit if the team gets its own job runner | 2026-12-19 |
| mergeguard | sid-only |  | CTO 19 Dec 2026: converts a bypass merge (`gh pr merge --admin`, the REST merge endpoint) to `~/os/bin/pr-merge`, which checks Jarvis and resolves Jarvis's fixed threads; rests on Sid's ~/os and the Jarvis reviewer; revisit if the team repos get the same ruleset and reviewer | 2026-12-19 |
| clockguard | v2 |  | CTO 19 Dec 2026 (Sid 01:26). Correct invented log times and advise on plans and wakes. Send back a later date or distant clock without a named outside wait in the same sentence. Allow unchanged SendMessage retries within ten minutes and continue a delayed final reply silently once. Port with the team's own log, wake and messaging tools. | 2026-12-19 |
| frontmatterautofill | sid-only |  | Role note metadata depends on Sid's folder layout and chief ownership map. | 2026-12-19 |
| sidreviewguard | sid-only |  | CTO 19 Dec 2026 (Sid, voice 01:00): after LIVE, "done" needs a Codex-as-Sid review PASS (~/os/bin/sid-review); needs Sid's Codex sign-in and his own rules and decisions, which staff have neither of. Revisit with a shared tester account | 2026-12-19 |
| handoffdoc | v2 |  | Tooling chief 19 Dec 2026: handoff document before compaction (Sid, voice 14:46). Staff sessions rarely reach the 500k-token point; prove it on Sid's sessions for a week first (masking of secrets and verbatim keeping of the person's own words), then ship to staff with smartShrink, writing only into the staff member's own folder | 2026-12-19 |
| handoffPage | v2 |  | Improver 25 Dec 2026: a chat goes on from a one-page handoff instead of being compacted (Sid, 24 Dec 20:14). Off for every chat until its first real test on 25 Dec 18:00; prove it on Sid's own chats first, then decide together with handoffdoc. | 2026-12-25 |
| cardInReply | sid-only |  | Improver 25 Dec 2026: the line "Open it here" beneath a reply names Sid's own cards (bin/waiting.py, his list in Machau Chat), which the team does not have. | 2026-12-25 |
| refusalReason | v2 |  | Improver 25 Dec 2026: a call refused by a settings rule says which rule and that nothing ran. Useful to everybody and without Sid's data; let it run a week on Sid's chats first (review 1 Jan 2027). | 2026-12-25 |
| plainSyntax | v2 |  | Improver 25 Dec 2026: a command Claude Code cannot read for sure goes back to the session when it deletes nothing. Useful for the team too; first a few days on Sid's Mac. | 2026-12-25 |
| sessionLock | sid-only |  | Improver 25 Dec 2026: closes named tools for one named session on Sid's Mac (the Meta Ads desk in Paradev), where its folder's settings do not reach it. The team has no such desks. | 2026-12-25 |

## Team-only pieces (not in Sid's mod, so never "stale")

| piece | status | team equivalent | reason | date |
|---|---|---|---|---|
| read before writing | v1 | readThread (1.6.0) | from a colleague's hub; new in team kit v1 | 2026-11-28 |
| needs-you list | v1 | skill needs-you (1.6.0) | Live list from the person's own tasks | 2026-11-28 |
| my hq (light) | v1 | skill my-hq (1.6.0) | One main session; back office off by default | 2026-11-28 |
| company connectors | v1 | .mcp.json (staff app) + skill connectors + `machau connectors` (1.7.0) | staff app, Sutra and Machau Chat carried; Engage and Brain wait: they fail the leaver test | 2026-11-28 |
| report a problem | v1 | skill report-problem + rule + [problem] guard (1.8.0) | Sid 28 Nov: solve it with Claude first; if not, a six-part report to Sid's chat desk, only on the person's yes | 2026-11-28 |
| onboarding kit | v1 | skill onboard + `machau check` + one pasted line (1.8.0) | Sid 30 Nov: one kit after which the person's own Claude sets itself up; self-check ends in one line | 2026-11-30 |
| personal coach | in-team | personalCoach (1.9.0, off) | Approved seat training, shared read-only research and explicit work-question tags in the Team Coach session feed | 2026-12-19 |
