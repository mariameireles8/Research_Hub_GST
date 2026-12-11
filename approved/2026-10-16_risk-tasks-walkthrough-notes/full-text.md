# Risk tasks walkthrough, 16 Oct 2026 (AI meeting notes) (full text)

> Text extracted from the original PDF, content not rewritten. Status: approved provisionally by the research owner on 2026-12-09 (basis and limits in `metadata.yaml`).
> These are AI-generated meeting notes, not a verbatim transcript. The participant's name and the researcher's name were replaced by roles. A reviewer must check for other names.

Risk - tasks walkthrough 2026-10-16
10:00(GMT+1:00)
Key Outcomes​

• the participant provided a comprehensive walkthrough of the Risk and Trading operational workflow,
  focusing on bet management, customer profiling, and liability management within the GTC
  Hub and FanDuel Hub. 1 2 3

• The session demonstrated how the team identifies pricing errors, manages customer stake
  factors, monitors large liabilities, and uses automated tools like GRAC and Anomaly
  Detection to mitigate risk. 1 4 5

• the researcher gained visibility into the current toolset and manual processes, which will inform
  future suggestions for improvement and integration across GVP and overall GST tools.          6

Customer Bet Management​

• Bet Monitoring: The team uses a global rep monitor tool to spot bad prices or bets that
  should not be coming through in near real-time.                 1

• Customer Profiling:
   ◦ Stake Factor: A multiplier applied to default betting limits (e.g., 1.0 is default, 50.0 for
      VIPs, 0.01 for limited customers).   7   8

   ◦ Liability Groupings: Customers are categorized into groups like Arbors, High Risk, VIP,
      Low Risk, and Super Whales for quick identification.            8

   ◦ Customer Risk UI: Provides lifetime metrics, trading margin, future expected margin,
      and betting history to inform decisions.          9    10

• Decision Process:
   ◦ Risk managers review customer metrics, existing notes, and bet history before adjusting
      stake factors or BIR delay factors. 11       12   13

   ◦ BIR delay factor controls the confirmation lag for in-play bets (typically 3–8 seconds) to
      prevent customers from exploiting live event delays.            9

---

   ◦ Decisions to increase stake factors are typically based on consistent betting patterns
      and customers hitting their limits, rather than single large bets. 14 15

• Account Verification: GeoComply is used to check geolocation and device history to
  detect potential account sharing or ownership changes. 16 17      18

• Audit Trail: All changes are documented with customer notes to provide context for future
  reviews and training. 12 19

Liability Management​

• Monitoring Tools: The team uses the Global Alert Monitor (GAM), Global Liability Hub, and
  Liability Engine.   3

• Alerting:
   ◦ Liability alerts are triggered at thresholds such as $50M, $100M, and $150M.                4

   ◦ Alerts are claimed in GAM, and actions are documented with comments (e.g., "liability
      escalated"). 20

• Risk Mitigation:
   ◦ Price Management: Trading adjusts prices to slow liability growth.           21   22

   ◦ Stake Management: A max stake (e.g., $1) can be applied to specific parlay
      combinations to limit exposure. 22

   ◦ Suspension: The team generally avoids suspending content to maintain customer
      experience but must adhere to a $350M liability limit agreed with leadership. 21 23

• Communication: Large liabilities are communicated to leadership via email or Slack to
  ensure visibility. 24 25

Automated Risk Tools​

• GRAC & Anomaly Detection:
   ◦ Used to detect and automatically suspend markets when suspicious betting patterns
      occur, such as a flood of bets from known "sharp" tip groups.      5   26

   ◦ GRAC can trigger market or event suspensions and send alerts to GAM.                   27

---

• Reversion Process: After trading adjusts prices, Risk managers use the mitigation action in
  GRAC to reverse the suspension so the market can be reopened. 27 28

• Alert Configuration:
   ◦ Alerts are created reactively based on real-time issues and are back-tested to ensure
      effectiveness and avoid excessive noise. 29 30

    ◦ Access to create alerts is restricted; most go through a designated owner (e.g., Morris
      Costello). 29

Pending Confirmation​

• Risk/Trading Integration: The teams are currently separate but moving toward a unified
  Risk and Trading pillar; full integration is expected within the next 3 weeks to a month. 31

• Alert Routing: Work is ongoing to split alerts into sport-specific desks (e.g., NFL, baseball,
  basketball) to improve efficiency. 32 33

• Liability ID Visibility: The Parlay ID/Liability ID is currently only available in certain alerts and
  not on-demand in the Liability Hub or bet monitors, which is a known pain point. 34 35 36

Action Items​

• the participant: Send the researcher the names of the senior NFL traders in Dublin and the US for further
  shadowing. 37

• the researcher: Follow up with the participant after gathering more information from other team exercises.           37

---
