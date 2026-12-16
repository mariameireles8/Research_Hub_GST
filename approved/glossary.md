# Glossary

Definitions the Hub may use. `definition_status` says how far to trust each one:
- `validated`: checked by someone from trading or risk
- `from_source`: taken from a Hub source (cited), not yet validated by a reviewer
- `general_unvalidated`: general betting-industry meaning, not checked by the team
- `needed`: the Hub has no definition. A trading or risk colleague should write one

| Term | Definition | definition_status | Source |
|---|---|---|---|
| Stake factor | A multiplier applied to default betting limits (1.0 is default, 50.0 for VIPs, 0.01 for limited customers) | from_source | Risk tasks walkthrough notes, 2026-10-16 (AI meeting notes) |
| Delay betting (also written "delay beating") | Betting ahead of a feed, taking advantage of a delay (the risk interviewee describes it as "getting ahead of a feed"). The auto-generated transcript and the old synthesis write "delay beating". The research owner reads it as "delay betting". Spelling to confirm | from_source | Price History Interview: Risk Team, 2026-05-27 (transcript) |
| BIR delay | The delay applied to bets placed while an event is in play before they are accepted ("BIR" is in-running betting) | general_unvalidated | General industry meaning |
| Liability | The amount the sportsbook stands to pay out (its exposure) on an outcome if it wins. In Portuguese, keep "liability" or say "exposição". It is not "liquidez" (liquidity) | general_unvalidated | General industry meaning |
| SGP | Same game parlay: a multi-leg bet where all legs are from one game | general_unvalidated | General industry meaning |
| SGx | Not defined in the Hub sources. Appears as "SGx (60%+ of bet mix)" in the 2026 report | needed | |
| OBP | Outcome Based Pricing: a newer product that spreads risk across many linked outcomes (as the 2026 report puts it). What "OBP resettlement" involves is not explained in the Hub | from_source | Research report 2026, "Words you will see" (approved by the research owner alone, not validated by trading or risk) |
| Settlement | Deciding the result of bets and paying them out | general_unvalidated | General industry meaning |
| Void | Cancelling a bet and returning the stake | general_unvalidated | General industry meaning |
| Resettle | Settling a bet again after an error | general_unvalidated | General industry meaning |
| Suspension | Temporarily stopping bets on a selection, market or event | general_unvalidated | General industry meaning |
| Unsettled market report (UMR) | Currently a SQL script (a Databricks query built with the data team) that the team runs every two hours on a Slack reminder. It flags markets that are genuinely overdue, 3 hours after the start. A more automated version is expected | from_source | Research report 2026 and Task analysis 2026 (ops walkthrough, one person) |
| Par (pair) | In the Cockpit Lab workshops, two traders who worked together on one sheet, sketch or cockpit. Not the same as the "participantes" of the interviews | from_source | Workshop synthesis |
| Keep, fix, kill | Columns on the workshop sheets. Keep: keep the task manual. Fix: a task they want to correct. Kill: automate it. The framing was the same in all three sessions | from_source | Research owner, 2026-12-03 (workshop synthesis) |
| Cartão (card) | A printed task card from the deck of 81, with a code (R, O, T, G, U, K, C or A), a task, and a friction label from the task analysis | from_source | Task card deck (workshops) |
| Cockpit | A paper page called "The screen I wish I had", where a pair drew the screen they would want for one job, with tabs open today, who does the work, what stops them and a 2031 note | from_source | Workshop synthesis |
| Bet monitor (GBM) | A live feed of bets as they are placed, watched like a ticker. The survey lists it as "Global Bet Monitors (GBM)" | from_source | Research report 2026, "Words you will see" (approved by the research owner alone, not validated by trading or risk) |
| Alert inbox (GAM) | Raises alerts that must each be claimed and handled, then they disappear | from_source | Research report 2026, "Words you will see" (same limit) |
| GRAC / Anomaly Detection | Automated tools that spot suspicious betting patterns and can suspend a market by themselves | from_source | Research report 2026, "Words you will see" (same limit) |
| Double settlement | A check that holds a large payout until a person confirms the settlement is right | from_source | Research report 2026, "Words you will see" (same limit) |
| CXO | The customer-facing operations team (legacy name). It now sits in Trading Operations & Protection | from_source | Research report 2026, "Words you will see" (same limit) |
| GFB (Global Fieldbook), DA, MPM, BMUI, CRUI | Tool names used by respondents in the November survey. The Hub has no definition of what each one does | needed | |
