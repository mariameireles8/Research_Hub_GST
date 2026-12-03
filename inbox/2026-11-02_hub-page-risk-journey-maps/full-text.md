# Risk Journey Maps (Hub page) (full text)

> Text extracted from the original PDF, content not rewritten. Status: pending_review.

Risk Journey Maps

    Source: converted from the Figma Make prototype Research Hub v1 (GST Risk & Trading).
    Content is unchanged from the prototype.

    What the full interview set adds. This content was synthesised from 13 interviews; 31
    sessions now exist under the Interview Manifest. Gaps worth folding in:
       No journeys yet for Team Leads, Risk Efficiency, International shift leads (GAM-first
       desks) or the UKI overnight team
       Monitor-vs-GAM behaviour has shifted since: UKI Central has moved back to monitors
       as its primary tool, see Bet Monitors: Insights from Risk Interviews

  Operational Risk Trader (Sportsbook)
  Racing Trader / Specialist Racing Trader
  Risk Operations Executive / Specialist (FanDuel) - SDM shift
  Head of Risk Operations & Strategy

Operational Risk Trader (Sportsbook)
Scenario: A typical pre-match-to-in-play shift, e.g. a Premier League Saturday

 Stage                    Actions                   Tools        Thoughts &          Pain points
                                                                 feelings
 1. Shift start /            Check Verint   Verint, Slack        Orienting - needs     Handover
 handover                    rota for shift                      to quickly            quality
                             type                                understand what       depends on
                             Review                              happened              what the
                             overnight                           overnight and         overnight team
                             handover                            what's already        chose to flag;
                             notes from                          flagged               no structured
                             Melbourne                                                 single source
                             team                                                      of truth
                             Open relevant
                             Slack channels
                             (price
                             changes,

---

                   fraud,
                   escalations)
2. Monitor setup   Arrange GBM      Global Bet       Methodical but     GAM forces
                   monitors         Monitor (GBM),   reactive -         every alert to
                   across 2         Global Alert     configuring        be processed
                   screens for      Monitor (GAM)    screens to catch   with no way to
                   football, SAS,                    as much as         revisit later,
                   retail, delay                     possible           unlike monitors
                   beaters, new                                         which support
                   customers,                                           pattern-based
                   max bets, in-                                        scanning
                   play, player
                   props
                   Cross-check
                   GAM alert
                   queue
3. Customer        Spot a           OpenBet, Looker, Time-pressured -   Needs to
profiling          notable/max      Yoda             'OpenBet gives     context-switch
                   bet on a                          enough info for    across 2-3
                   monitor                           most profiling     tools per
                   Pull up                           needs under time   decision; Yoda
                   customer in                       pressure'          is noticeably
                   OpenBet for                                          slower than
                   bet history                                          Looker
                   Cross-
                   reference in
                   Looker (or
                   Yoda if more
                   detail needed)
                   for staking
                   trends, cash-
                   out %,
                   exchange-
                   mapped %
                   Decide stake
                   factor

---

                  adjustment
4. Pricing        Flag             Slack (price         Dependent on a      No self-service
discrepancy       discrepancy to changes), Soccer       colleague rather    price
detected          colleague on     UI                   than able to act    correction;
                  price-changes                         directly -          must hand off
                  shift via Slack                       introduces a        to another
                  Colleague                             small delay         role/shift
                  adjusts price in                      window
                  Soccer UI
5. Suspected      Post suspect     Slack (UKI           Collaborative but   No longer has
fraud/bot         account IDs in Fraud), Threat         asynchronous -      direct Threat
activity          UKI Fraud        Metrics (via fraud   waits on fraud      Metrics
                  Slack channel team)                   team turnaround     access; relies
                  Fraud team                                                entirely on
                  investigates via                                          fraud team's
                  Threat Metrics                                            findings
                  Receive
                  findings back
                  (suspension,
                  document
                  requests)
6. Liability      Pull data from Excel, Slack           Manual and          Fully manual
reporting (busy   Slack channels                        repetitive on       compilation
days)             into Excel                            high-volume         process with
                  Compile and                           days (Premier       no automated
                  email liability                       League              reporting
                  summary to                            Saturdays)          pipeline for
                  stakeholders                                              these
                                                                            summaries
7. Shift end /    Document        Slack                 Closing the loop,   Same
handover out      open issues for                       ensuring            handover
                  next shift or                         continuity          quality
                  Melbourne                                                 dependency as
                  overnight team                                            shift start, in
                                                                            reverse

---

    Opportunity areas
       Unify profiling view (bet history + staking trends + customer risk score) to remove tool-
       switching
       Allow retrospective review/audit trail on GAM alerts, not just point-in-time action
       Automate the manual Excel liability report pipeline for high-volume days
       Give traders limited self-service price-correction capability for clear discrepancies

Racing Trader / Specialist Racing Trader
Scenario: A combined horse racing + greyhound risk shift

 Stage               Actions             Tools              Thoughts &            Pain points
                                                            feelings
 1. Shift start /      Check INT        Slack (INT desk,    Structured start-       Briefing quality
 overnight             desk Slack       daily strategy),    of-day checklist        depends on
 handover              channel for      Betfair brand       mentality               one person's
                       overnight        views                                       manual Slack
                       handover                                                     post each
                       Scan payouts                                                 morning
                       in Betfair per
                       brand
                       (~£400+) for
                       anomalies
                       Read Dennis
                       Hunter's daily
                       strategy Slack
                       briefing (new
                       accounts, max
                       bets, racing
                       retail tasks)
 2. Monitor setup      Arrange ~10-11 Global Bet            Heavily monitor-        High monitor
                       GBM monitors Monitor (GBM),          reliant - 'most bet     count required
                       (new accounts, Pricing tickers       information             because no
                       GLTL £500+,                          comes through           single
                       marks/nicknam                                                consolidated

---

                   es, max hits,                       monitors rather    racing-specific
                   retail,                             than GAM'          liability view
                   greyhound-                                             exists
                   specific,
                   international
                   racing)
                   Set up pricing
                   tickers for
                   greyhound and
                   horse racing
                   on dedicated
                   screens
3. Liability and   Review           OpenBet, Global    Confident in       GLH (new)
limit              OpenBet          Fieldbook (GFB)    OpenBet alarms;    shows
management         alarms as                           frustrated by      implausible
                   selections                          GLH's racing       figures for
                   approach lay-                       limitations        racing (e.g.
                   to-lose limits                                         £1.3 trillion
                   Decide                                                 liability) -
                   whether to                                             'essentially
                   bump limit or                                          unusable',
                   escalate for a                                         forcing
                   trading                                                continued
                   decision                                               reliance on
                   Cross-check                                            GFB
                   GFB for singles
                   net loss / place
                   market
                   exposure
4. Pricing gaps    Identify the     Competitor sites Manual               Internal pricing
                   ~50% of          (Bet365), Internal workaround         model
                   greyhound        pricing model      treated as         coverage gap
                   races where                         routine, despite   requires a
                   internal model                      being a known      manual, error-
                   fails to                            model gap          prone fallback
                                                                          for half of all

---

                  generate a                                            greyhound
                  price                                                 races
                  Manually copy
                  Bet365's price
                  for that race
                  Run an odds-
                  checker scan
                  to flag large
                  discrepancies
                  vs the model
5. Customer       Input account RITA, Looker,        Cautiously         Running two
stake factoring   ID into RITA      Bookie Bashing   optimistic about   parallel
                  for an            tool             RITA, but still    systems (RITA
                  automated                          validating it      + Looker)
                  recommendati                       against the        during trial
                  on + rationale                     legacy tool        adds duplicate
                  Cross-check                                           effort, even if
                  against Looker                                        split by
                  for the legacy                                        account ID
                  view (trial
                  period running
                  both in parallel)
                  Detect bad
                  each-way/EV-
                  positive
                  accounts via
                  Bookie
                  Bashing tool
6. Live race      Watch GAM for GAM, Pricing         Vigilant for       Domain
monitoring        double           ticker            'gamblers in the   expertise bar is
                  settlement and                     know' - requires   high; tooling
                  new account                        deep racing        doesn't
                  alerts                             domain             compensate
                  Monitor pricing                    knowledge to       for
                  ticker for sharp                   read signals       inexperience
                  price                                                 the way it

---

                        movements                                                      might in other
                        (e.g. exchange                                                 sports
                        price
                        shortening
                        ahead of
                        sportsbook
                        reaction)

    Opportunity areas
       Fix the GLH racing liability bug (or rebuild a racing-specific liability view) to restore trust
       in the consolidated tool
       Close the internal greyhound pricing model gap so manual competitor-copying isn't
       required for half of races
       Accelerate the RITA rollout for racing to retire the dual-running period with Looker
       Build a racing-specific multi-selection/coordinated-gamble defense, mirroring the
       existing single-selection OpenBet mechanism

Risk Operations Executive / Specialist (FanDuel) - SDM shift
Scenario: A Shift Duty Manager (SDM) rotation during a high-volume day (e.g. NFL Sunday)

 Stage                Actions              Tools                Thoughts &           Pain points
                                                                feelings
 1. Shift start         Open GBM at Global Bet                 Supervisory             Must maintain
                        aggregate level Monitor (GBM),         mindset -               a wide field of
                        across pre-     Databricks             watching the            view while
                        match and in-                          whole operation,        avoiding
                        play                                   not just individual     getting pulled
                        Check                                  bets                    into single
                        Databricks for                                                 alerts for too
                        real-time view                                                 long
                        of what risk
                        executives are
                        profiling vs
                        missing from
                        monitors

---

2. GAM            Monitor the      Global Alert     Triaging by          Each GAM
oversight         dedicated        Monitor (GAM),   severity - low       alert can take
                  GAM primary Amplitude             priority gets        5-15 minutes to
                  shift assignee's                  delegated via        process,
                  alert handling                    Slack, high          directly
                  Decide when                       priority (e.g.       competing with
                  to intervene                      Anomaly              the SDM's
                  directly vs                       Detection feed-      broader
                  delegate back                     beating flags)       monitoring
                  to the assigned                   gets actioned        duty
                  risk executive                    immediately

3. Layered        Confirm         Tableau, Bet      Aware of the         A customer
customer review   Intraday        Management UI     layered system's     with mixed
                  Reports 1, 2, 3 (BMUI)            blind spots and      weekly results
                  were                              actively trying to   (e.g. $250K
                  completed by                      compensate           profit over 4
                  risk executives                                        weeks) can be
                  (20-25                                                 invisible to any
                  customers                                              single weekly
                  each from Data                                         report; only a
                  team cohorts)                                          monthly view
                  Run SDM-level                                          surfaces it
                  cross-check
                  for customers
                  who fall
                  outside fixed
                  weekly
                  thresholds but
                  show
                  concerning
                  patterns
                  across multiple
                  weeks
4. Trader-note    Review trader   Slack, Bet        Values this as a     Relies on
triage            notes flowing   Management UI     genuine extra        traders
                  in from         (BMUI)            safety net           proactively

---

                      FanDuel                            beyond risk's         flagging -
                      Trading via                        own visibility        inconsistent
                      Slack                                                    and dependent
                      Click through                                            on individual
                      from a bet ID                                            trader
                      directly into                                            engagement
                      BMUI for the
                      customer
                      record
 5. Liability         Watch GLH      Global Liability    High-stakes,          Manual
 escalation           near-          Hub (GLH), Slack    compliance-           confirmation
                      continuously                       adjacent              process for
                      for threshold                      responsibility - 'a   whether
                      breaches                           safeguard to          escalations
                      ($50M/$500M                        ensure the worst      were actually
                      /$750M)                            cases are never       sent, rather
                      Confirm                            missed'               than
                      correct                                                  automated
                      escalation                                               tracking
                      communication
                      s were sent to
                      Risk
                      Leadership /
                      Risk VP

    Opportunity areas
      Automate cross-period customer pattern detection (weekly-to-monthly rollup) instead of
      relying on a human noticing the gap
      Build automated escalation-confirmation tracking to remove manual verification load
      from SDM
      Reduce average GAM alert handling time so SDMs can stay focused on broad
      situational awareness

Head of Risk Operations & Strategy
Scenario: Preparing the risk function for a new product launch (e.g. Outcome Based Pricing)

---

Stage              Actions           Tools              Thoughts &           Pain points
                                                        feelings
1. Early product     Meet with       Slack,             Proactive but          No formalised
visibility           product teams PowerPoint           reliant on product     process
                     for early                          team's                 guarantees
                     identification                     willingness to         early visibility;
                     of new product                     loop risk in early     depends on
                     types                                                     relationship
                     Assess what                                               quality with
                     risk capability                                           product
                     gaps exist
                     ahead of
                     launch
2. Strategic         Translate       PowerPoint,        Balancing long-        Manager
planning             product         Verint (resourcing range strategy         relationship is
                     roadmap into implications)         against day-to-        consultative
                     risk readiness                     day operational        only, given
                     requirements                       accountability         manager's
                     at                                 that sits solely       expanding
                     quarterly/half-                    with this role         remit - leaves
                     year/annual                                               full operational
                     horizons                                                  accountability
                     Align with Cian                                           concentrated
                     Keating and                                               here
                     Sam Trotter on
                     priorities
3. Operational       Brief team     Verint, Slack       Translating            OBP's wider
rollout              leads (Rob                         strategy into          liability
coordination         O'Brien, Beth                      operational            distribution
                     Lines-Breeze)                      reality through        across more
                     on new                             the team lead          outcomes is an
                     monitoring                         layer                  acknowledged
                     needs                                                     open problem
                     Coordinate                                                with no clear
                     with Workforce

---

                    Planning on                                                 tooling answer
                    any resourcing                                              yet
                    changes via
                    Verint
4. Cross-team       Liaise with      Slack               Orchestrating          Org-chart
coordination        football, fraud,                     many parallel          ambiguity (e.g.
                    operations,                          relationships          unclear Slack-
                    and global                           rather than a          documented
                    trading teams                        single linear          reporting lines)
                    on                                   process                complicates
                    dependencies                                                knowing who
                    Manage                                                      owns what
                    handover                                                    during cross-
                    boundary with                                               team work
                    Melbourne
                    overnight team

  Opportunity areas
    Formalise an early-warning process from product to risk for new product types, rather
    than relying on informal relationships
    Solve the OBP liability-view problem before the next wide-distribution product ships
    Clarify and maintain an accurate, single source of truth for org structure across UKI risk

---
