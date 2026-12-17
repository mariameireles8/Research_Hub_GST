---
title: "What still needs a person to check"
as_of: 2026-12-17
kind: open_items
---

# What still needs a person to check

The Hub answers from approved files only. Everything below is unfinished. Until someone does it, treat the related claims as hypotheses and say so. Nobody except the research owner has reviewed anything yet (the other designers get access when the Hub moves to the shared team repository).

## Summary

- All 11 approved items have one reviewer only: the research owner. None has a second reviewer.
- The two 16 Oct walkthroughs are approved provisionally. The research owner still has to validate them.
- Three glossary terms have no definition. A trading or risk colleague has to write them.
- Two transcripts no longer exist: the 26/05 traders interview and the December task analysis. Nothing can be quoted verbatim from them.
- The workshop card outcomes were read by an AI from photos and have not been checked card by card.

## Overview

| # | What | Who can do it | How | Affects |
|---|---|---|---|---|
| 1 | Second review of the 11 approved items | A designer who did not collect the item | Open the folder, read `metadata.yaml` (basis and limits), spot-check 3 claims against the source, set `second_reviewer` and the basis in a pull request | All approved items |
| 2 | Check the workshop card outcomes card by card | A designer who attended the sessions | Compare `card-outcomes.md` with the photographed sheets for the unanimous cards (R1, R3, T13 fix; O8, T1, T7, T8, T9 keep) and for the 25 kill items | Workshop synthesis and every "kill/fix/keep" answer |
| 3 | Validate the two 16 Oct walkthroughs | Research owner | Read the notes against the recording or transcript, then replace the "provisional" line in `metadata.yaml` | Risk and ops walkthrough answers |
| 4 | Define SGx, OBP and "unsettled market report" | Someone from trading or risk (role to confirm) | Write a one-line definition in `glossary.md` and set the status to `validated` | Glossary and any answer that uses those terms |
| 5 | Gloss Arbor, Arabet and Feedbee in the ops transcript | Someone from operations (role to confirm) | They look like customer categories (arbers, arb bets, feed beaters). Confirm or correct | Ops walkthrough |
| 6 | Say what "Gamma Alerts" and "Omni" are | Someone from risk or product (role to confirm) | One line each | Any answer that mentions them |
| 7 | Review the two pending Hub pages | Research owner, then a second designer | Tools matrix (check the tool count of 27) and the survey page (99 collected, 96 analysed) | Tools and survey answers |
| 8 | Find the lost transcripts | Research owner, asking the designer who left or the team that holds the recordings | Look in recordings and the old tool the transcripts came from | 26/05 interview and December task analysis |
| 9 | Check 5 expected answers in the Hub tests against the sources | Any designer | Pick 5 rows of `tools/hubtest/questions.md` and check the expected answer in the source folder | Whether the tests are right |
| 10 | Check the November survey (closed, 50 responses): brand and role coding, the 16 login and 18 copy-and-re-key theme codes, the five answers added after the 45-answer snapshot, and the two report verdicts recomputed with 50 answers (issues lead to change, data flows between tools) | A designer who did not write the synthesis | Open `approved/2026-12-01_ux-survey-november-2026/`, re-code 10 free-text answers from `responses-pseudonymised.csv`, spot-check 3 percentages against the CSV, then set `second_reviewer` and the basis | November survey answers; the numbers the 2026 report quotes for the 45-answer snapshot |

## Detail

- **Why a second reviewer matters.** One person approving their own collection cannot catch their own reading errors. We already corrected several after approval (see the README correction table).
- **Numbers.** Times, volumes and counts in the interviews and walkthroughs are stated by people, not measured. A measured source would be needed to confirm them (role to confirm: the team that holds trading performance data).
- **Privacy.** Any claim must refer to people by role. If a role plus brand points to one person, say it more generally ("a risk trader").

## Open questions

- Which designers do the second reviews, and in what order?
- Which role in trading or risk defines the three glossary terms?
- Does the team want the research owner's contact removed from the original HTML exports too? (Done in this repo: replaced by "[contact: research owner]".)
