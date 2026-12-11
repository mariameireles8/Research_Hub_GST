# Ops tasks walkthrough, 16 Oct 2026 (AI meeting notes) (full text)

> Text extracted from the original PDF, content not rewritten. Status: approved provisionally by the research owner on 2026-12-09 (basis and limits in `metadata.yaml`).
> These are AI-generated meeting notes, not a verbatim transcript. The participant's name and the researcher's name were replaced by roles. A reviewer must check for other names.

Ops - tasks walkthrough 2026-10-16
14:01(GMT+1:00)
Key Outcomes​

• the researcher is conducting research to map day-to-day tasks and tools used by the Trading and
  Operations team to inform design improvements.

• the participant demonstrated the end-to-end process for handling settlement delays, settlement
  disputes, and known results, including the tools used for investigation and reporting.

• Several operational pain points were identified, including manual data entry, lack of audit
  visibility in some tools, and the need for better automation for bulk actions and reporting.

Process Overview​

• Daily Start: the participant begins by checking Threads to stay on top of queries and overnight
  developments.     1

• Team Structure: The team was set up in the past few months, merging CXO Legacy with
  compliance teams; responsibilities are split between operations tasks (customer
  settlements/resettlements, delays) and compliance-related work (known results, quantifying
  data, voiding bets). 1

• Real-time Monitoring: The team monitors several channels 24/7, including:
   ◦ CS operation leaders channel: Where CS posts escalations they cannot rectify
      themselves.       2

   ◦ Task channel: For notifications like error reports from teams outside FanDuel (e.g.,
      Global Sports, tennis, soccer) when FanDuel bets are affected.   2

   ◦ Bet Protect Plus: Real-time approvals for customers who opt into the promotion or live
      in states where the promotion is not permitted (e.g., Massachusetts, Connecticut,
      Virginia). 3

Settlement Delay & Dispute Workflow​

---

• Initial Investigation:
   ◦ Use the bet management tool to check wager status and settlement time.       4

   ◦ Grab the ramp ID and check the status in GitHub.           4

   ◦ Use NPM as the first protocol for settlement delays; sometimes markets are settled on
      the back end but remain open on the customer side.            5

• Escalation:
   ◦ If a market is open and the game is finished, the participant typically creates a ticket for the
      relevant trading team (e.g., NHL trading team).   5

   ◦ For settlement disputes (e.g., arguing the outcome), more research is done to compare
      the settlement with the customer's bet before raising it to the trading team for
      feedback. 6

• Error Reporting:
   ◦ If a settlement error is confirmed, it is documented in the error log.7

   ◦ The current error log tool is approximately 5–6 years old and limited, especially for
      outages affecting multiple events.   8

   ◦ Data in the error report expires once the event is no longer accessible in Global Fuel
      Book.   8

• Cost Quantification:
   ◦ Use Fieldbook to find the cost of affected bets.       9

   ◦ A macro tool is used to copy/paste market details and get a breakdown of bet count
      and total stake (e.g., 15 bets with a total stake of $161.25). 10

Known Results & Late Bets​

• Late Bets Process:
   ◦ A new report/tool was built (by [a colleague]) to document known results, which is
      easier than the previous macro-based process. 11

   ◦ The process involves recording the known result timestamp and suspension timestamp
      in Eastern Time. 12

---

   ◦ A limitation is that bet management does not currently support Eastern Time, requiring
        manual conversion. 12

• Severity Levels:
   ◦ SEV2: Error exceeds $25,000.      13

   ◦ SEV1: Error exceeds $50,000.      13

   ◦ VIP Wagers: If a VIP wager over $5,000 is voided, the VIP manager must be notified.         13

• VIP Visibility Gap: There is no clear indicator in the bet management tool to identify if a
  user is a VIP; this currently requires checking Resettance or the Risk Metrics page. 14

Other Operational Tasks​

• Risk Withdrawals: Reviewing high-value withdrawals (e.g., $25,000) for potential fraud or
  suspicious betting patterns (e.g., large bets on high-odds outcomes just before withdrawal).
   15

• Retail V1 Check: A manual weekend task involving removing low-grade soccer content from
  DA to reduce site clutter and potential issues. 16

• Massachusetts Stake Factor Comms: A manual process to notify customers of stake factor
  changes, using a Databricks app to generate a CSV of affected accounts. 17      18

• Box Score Scrapers: Automated checks for stat changes (e.g., NBA/NHL) that may trigger
  resettlements. 19

• IBAs (Integrity Alerts): Investigating potential match-fixing or suspicious betting patterns
  reported by governing bodies like IBA. 20

Identified Pain Points & Improvement Ideas​

• Audit History: the participant noted a need for better audit logs in bet management to see the
  lifecycle of a wager (e.g., if it was changed from loser to winner and by whom). 21

• Dead Heat Resettlements: Currently, there is no way to undo or override a dead heat
  settlement in Evo, which can lead to significant manual work (e.g., 1,400 bets handled one
  by one). 22 23

• Bulk Actions Tool:

---

   ◦ The current tool is limited when handling multiple events/markets (e.g., 15 events with 2
     markets each). 24

   ◦ Proposed Improvement: Ability to upload a CSV of affected events/markets and
     timestamps to automate bulk voids/resettlements. 25 26

• Automation Opportunities:
   ◦ Retail V1 Check: Automating the removal of low-grade content based on time
     parameters (e.g., Friday–Sunday). 27

   ◦ Stake Factor Comms: Automating the notification process for Massachusetts
     customers. 18

   ◦ Stat Adjustments: A tool (being worked on by Dana Riordan) to automatically reset
     multiple markets based on stat changes (e.g., rebounds/assists) instead of manual one-
     by-one updates. 28

---
