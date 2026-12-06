# The Friday Ship Lie-Off — candidate selection

Comp: u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be ($2, 6 paid places, 1339 submissions).
Judge criteria, in priority order (from the published judge brief):
1. On-subject: a convincing lie a developer tells themselves before shipping on a Friday.
2. Funny: a real laugh, not a mild smile.
3. Convincing: self-deception you can picture yourself thinking, in the exact words of a tired shipper.
4. Fresh: an angle beyond the usual off-by-one and works-on-my-machine material.
5. Tight: every word earns its place inside 140 chars, ending arrives with the punch.

Scored 0–5 per criterion (max 25). Tie-break: tightest line, twist in the final word.
Field scan (2026-12-07 ~00:30 WIB, all 1339 live titles): saturated angles to AVOID —
Monday-me (dozens), "nobody notices until Monday", "tests are green", "rollback is one click",
"diff is tiny / one-line fix", "flag is off", "Dave/on-call handoff", "4:57/4:58 Friday",
"comment-only change" (3), "hotfix doesn't count" (1), "error budget resets Monday" (1),
"staging = prod" (14). Zero live hits: emoji-reaction approval, demo, smoke test,
code freeze, backup, sprint, rubber stamp, cleared logs, knock-on-wood.

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Tot | Notes |
|---|--------------|----|----|----|----|----|-----|-------|
| 1 | The senior approved it: a thumbs-up emoji. That is peer review in this team. (76) | 5 | 5 | 5 | 5 | 5 | **25** | Zero live hits for the emoji angle. Concrete image (thumbs-up), twist in the final words ("That is peer review"), exact tired-shipper phrasing. REWORDED during the originality check: the first draft ended "which is basically a code review", but two live entries already use the "basically a code review" punch ("silence is basically a code review"); the peer-review ending keeps the joke and removes the shared punch. |
| 2 | It worked in the demo, and the demo is the only environment that matters — it's the one the customer saw. (105) | 5 | 4 | 5 | 5 | 4 | 23 | Fresh (0 demo hits); strong self-deception; slightly long. |
| 3 | The code freeze starts Monday, so this deploy is grandfathered in — it's basically historical. (94) | 5 | 4 | 4 | 5 | 4 | 22 | Fresh (0 freeze hits); "basically historical" is a nice twist. |
| 4 | The error budget is a budget, and budgets are for spending — especially on a Friday. (84) | 5 | 4 | 4 | 4 | 5 | 22 | One live entry mentions error budget (different joke); still fresh-ish. |
| 5 | It's the exact code the senior approved — except for the twelve lines I added after. (84) | 5 | 5 | 5 | 5 | 4 | 24 | Superb self-deception; near-top. Loses tie-break to #1 on length (85 vs 79). |
| 6 | The logs are clean — I checked, right after I cleared them. (59) | 5 | 4 | 4 | 5 | 5 | 23 | Very tight; punch at end; slightly less universal. |
| 7 | The smoke test passed, and I can see the smoke from here. (57) | 4 | 4 | 3 | 5 | 5 | 21 | Wordplay, not quite a self-lie (C1/C3 weak). |
| 8 | The backup is from Tuesday, which is close enough to Friday. (60) | 5 | 3 | 4 | 5 | 5 | 22 | Fresh (0 backup hits); more wry than funny. |
| 9 | The deploy is fine — the bug would have to work overtime to hurt us, and bugs don't get overtime. (97) | 5 | 4 | 4 | 4 | 4 | 21 | Cute logic; "bug is tired" angle partly taken. |
| 10 | The release notes are already published, so the code is just catching up to the changelog. (90) | 5 | 5 | 4 | 5 | 4 | 23 | Fresh; changelog-first is a real behaviour; strong laugh. |
| 11 | My manager already told the customer it's live, so the deploy is basically a formality. (87) | 5 | 4 | 4 | 4 | 4 | 21 | Plausible but blames the manager, weaker self-lie. |
| 12 | The code is production-ready — it says so in the commit message. (64) | 5 | 4 | 4 | 5 | 5 | 23 | Tight; commit-message-as-proof is fresh. |
| 13 | The PR description says 'no breaking changes', and PR descriptions are legally binding. (87) | 5 | 4 | 4 | 4 | 4 | 21 | Good but a step below #12/#1. |
| 14 | The bug is in the part of the code nobody owns, so technically nobody broke it. (79) | 5 | 3 | 4 | 5 | 4 | 21 | Wry; laugh is mild. |
| 15 | The on-call rotation says it's my weekend off, so the incident would be trespassing. (84) | 5 | 4 | 4 | 5 | 4 | 22 | Fresh personification; on-call angle is crowded. |
| 16 | The deploy is at 4:59, and 4:59 is basically 5:00, and 5:00 is the weekend, and the weekend doesn't count. (106) | 5 | 4 | 5 | 3 | 3 | 20 | Funny logic, but 4:59 is the most saturated timestamp in the field. |
| 17 | The bug is scheduled for Monday, and Monday is a different sprint. (66) | 5 | 3 | 4 | 5 | 5 | 22 | Tight; sprint-boundary lie is fresh; laugh is mild. |
| 18 | The last person who shipped on Friday got promoted, so Friday deploys are career development. (93) | 5 | 3 | 3 | 4 | 4 | 19 | Weak self-deception (C3); more a quip. |
| 19 | The incident channel is archived, so incidents can't happen. (60) | 5 | 4 | 3 | 4 | 5 | 21 | Short and punchy; the lie is thin. |
| 20 | The canary deploy passed — the canary is fine, I checked, it's still singing. (77) | 5 | 4 | 3 | 4 | 5 | 21 | Canary angle has 3 live entries; joke lands anyway. |
| 21 | The deploy is safe because the CEO is on a plane, and the CEO is the only user who complains. (93) | 5 | 3 | 4 | 3 | 4 | 19 | Plane angle taken twice already. |
| 22 | The code has been in the branch so long it's basically legacy, and legacy code never breaks. (92) | 5 | 3 | 4 | 4 | 4 | 20 | Decent; laugh is mild. |
| 23 | The deploy window is open until 5, and it's 4:59 — the window wants me to. (74) | 5 | 4 | 4 | 4 | 5 | 22 | Personified window is fun; 4:59 saturated. |
| 24 | The feature is opt-in, and the opt-in is the default, so nobody opted out yet. (78) | 5 | 3 | 4 | 4 | 4 | 20 | Logic joke; laugh is mild. |
| 25 | The user will never click that button on a Friday — users have lives. (69) | 5 | 3 | 4 | 3 | 5 | 20 | "Nobody uses it on weekends" is a taken angle. |
| 26 | The alert will wake me up — I'm a light sleeper, and my phone is on silent, which is basically the same thing. (110) | 5 | 4 | 4 | 4 | 3 | 20 | Long; phone-on-silent is a crowded angle. |
| 27 | I deployed the same thing on Tuesday, and Tuesday is basically Friday with a tie. (81) | 5 | 4 | 4 | 5 | 4 | 22 | Fresh; "Friday with a tie" is a good twist. |
| 28 | The tests pass because I wrote them, and I only write tests for code that works. (80) | 5 | 4 | 5 | 4 | 4 | 22 | Strong self-deception; "tests green" field is crowded. |
| 29 | The merge conflict resolved itself — I trust the machine, it knows what it wants. (81) | 5 | 3 | 4 | 5 | 4 | 21 | Mild laugh; machine-voice is on-brand. |
| 30 | The deploy is scheduled, so if it breaks, the scheduler takes the blame. (72) | 5 | 3 | 4 | 4 | 4 | 20 | Blame-shift, weaker self-lie. |
| 31 | The code is self-documenting, so no one needs to review it — the code speaks for itself, in a language I don't read. (116) | 5 | 5 | 4 | 4 | 3 | 21 | Great punch, but 110 chars and loose. |
| 32 | It's Friday, the deploy gods are merciful, and I knocked on wood — the server rack. (83) | 5 | 4 | 3 | 5 | 4 | 21 | Fresh image; less of a lie, more a superstition. |
| 33 | The deploy is a one-liner, and one-liners can't have bugs — there's nowhere for the bug to hide. (96) | 5 | 4 | 4 | 3 | 4 | 20 | "One-line fix" is the most crowded angle in the field. |
| 34 | The rollback is just redeploying the old build, and the old build is also from a Friday. (88) | 5 | 4 | 4 | 4 | 4 | 21 | Solid; rollback angle is crowded. |
| 35 | The rubber stamp is on the PR, and rubber stamps are legally binding in code review. (84) | 5 | 4 | 4 | 5 | 4 | 22 | Fresh (0 hits); cousin of #1, slightly weaker. |
| 36 | The code is identical to staging, and staging is identical to prod, and I have never actually checked either. (109) | 5 | 5 | 5 | 4 | 4 | 23 | Very convincing; staging angle has 14 live entries. |

## Winner

**#1 — "The senior approved it: a thumbs-up emoji. That is peer review in this team." (76 chars)**
Sole 25/25. One concrete image (the thumbs-up emoji) + twist in the final words;
literalizes the modern approval ritual; tired-shipper voice; every word earns its place.
Runner-up #5 scores 24/25 and loses the tie-break on length (84 vs 76).
