# Risk Tools Matrix (Hub page) (full text)

> Text extracted from the original PDF, content not rewritten. Status: pending_review.

Risk Tools Matrix

   Source: converted from the Figma Make prototype Research Hub v1 (GST Risk & Trading).
   Content is unchanged from the prototype.

   What the full interview set adds. This content was synthesised from 13 interviews; 31
   sessions now exist under the Interview Manifest. Gaps worth folding in:
        Tools named in the interviews but missing here: CRS (Customer Risk Settings),
        GeoComply, Liability Guard (Sportsbet), PUMP, HAROLD, Shift Radar, MPM/MSPM,
        Soccer UI, AMPS, DA, Irma, RAMP (Bet Nacional)
        GBM and GAM entries could carry the richer monitor findings, see <ac:link><ri:page
        ri:content-title="Bet Monitors: Insights from Risk Interviews" /><ac:plain-text-link-
        body><![CDATA[Bet Monitors: Insights from Risk Interviews]]></ac:plain-text-link-
        body></ac:link>

Click a column header to sort.

 Tool                 Category            Used by trader     Purpose            Pain point noted
                                          types
 Global Bet           MONITORING          Operational Risk Real-time visual     High monitor
 Monitor (GBM)                            Trader, Racing    bet monitoring      count needed (up
                                          Trader, Risk Team across              to 10-11 for
                                          Lead, FanDuel     configurable        racing) due to no
                                          Risk Ops          monitor sets per    single
                                          Executive,        sport/shift         consolidated
                                          FanDuel Team                          view
                                          Lead
 Global Alert         MONITORING/ALERTS   Operational Risk Rule-based           Every alert must
 Monitor (GAM)                            Trader, Racing    alerting for        be actioned and
                                          Trader, Risk Team liability           cannot be
                                          Lead, Risk        thresholds,         reviewed
                                          Optimisation      anomaly             retrospectively;
                                          Manager,          detection, new      less suited to
                                          FanDuel Risk Ops accounts             experienced
                                          Executive,

---

                          International Risk                        pattern-scanning
                          Manager                                   than monitors
OpenBet   CORE PLATFORM   Operational Risk Bet history,             Doesn't surface
                          Trader, Racing    customer                risk-relevant data
                          Trader, Risk Team management,             (channel, post-
                          Lead, Risk        liability               placement price
                          Operations        limits/alarms           movement,
                          Manager,                                  related bets) in
                          FanDuel Risk Ops                          one place; slow
                          Executive, Risk                           to load for high-
                          Efficiency                                bet-count
                          Specialist                                accounts
Looker    ANALYTICS       Operational Risk     Customer             Being phased out
                          Trader, Racing       profiling            for RITA in
                          Trader, Risk         dashboards:          racing; requires
                          Optimisation         staking trends,      dual-running
                          Manager,             cash-out %,          during RITA trial
                          International Risk   sport breakdown
                          Manager
Yoda      ANALYTICS       Operational Risk     Customer           Slower than
                          Trader               information:       Looker
                                               personal details,
                                               deposits, IP/login
                                               data
RITA      AI TOOL         Racing Trader,       AI-generated         Running in
                          Risk Optimisation    daily risk scoring   parallel with
                          Manager, Head        (1-100) and          Looker during
                          of Risk              account review       trial, creating
                          Operations           narrative            duplicate effort
                          (Racing)

---

Global Fieldbook   LIABILITY TRACKING     Operational Risk Consolidated           Shows all Betfair
(GFB)                                     Trader, Racing     liability view       accounts rather
                                          Trader, Risk Team across brands         than filtering by
                                          Lead,              (Paddy Power,        brand/region,
                                          International Risk Betfair, SkyBet)     requiring manual
                                          Manager,                                filtering
                                          FanDuel Risk Ops
                                          Executive
Global Liability   LIABILITY TRACKING     Risk Operations    Liability            Essentially
Hub (GLH)                                 Manager,           monitoring and       unusable for
                                          FanDuel Risk Ops   threshold-           racing
                                          Executive, Head    triggered            (implausible
                                          of Risk            escalation           figures e.g. £1.3
                                          Operations                              trillion); central to
                                          (Racing/FanDuel)                        FanDuel SDM
                                                                                  escalation
                                                                                  tracking
Slack (various     COMMUNICATION          All trader types   Price changes,       Heavy reliance
channels)                                                    fraud,               across many
                                                             escalations,         parallel channels;
                                                             handover, daily      handover/briefing
                                                             strategy, trader     quality depends
                                                             notes                on individual
                                                                                  diligence
Verint             SCHEDULING             Risk Team Lead,    Automated shift      ~75% of trading
                                          Head of Risk       rota / rolling 7-8   teams use this
                                          Operations &       week rotation        system; week-to-
                                          Strategy                                week fine-tuning
                                                                                  still manual
Excel              REPORTING/SCHEDULING   Operational Risk   Liability report     Fully manual
                                          Trader, Racing     compilation; daily   liability report
                                          Risk Team Lead,    task list            compilation on
                                          FanDuel Team       assignment           high-volume
                                          Lead                                    days

---

Threat Metrics   FRAUD                 Fraud team           Bot account         Risk team no
                                       (referenced by       cluster             longer has direct
                                       Operational Risk     investigation       access; relies on
                                       Trader)              (shared             fraud team's
                                                            IP/email/card)      findings
Tableau          ANALYTICS/REPORTING   Risk Operations      Day-to-day          Preferred over
                                       Manager,             performance         OpenBet for
                                       FanDuel Risk Ops     monitoring and      high-bet-count
                                       Executive, Head      customer            account review
                                       of Risk              dashboards          due to load
                                       Operations                               speed
                                       (FanDuel)
Anomaly          ALERTS                Risk Optimisation    Automated           Configuration
Detection                              Manager, Risk        detection feeding   work is a current
                                       Efficiency           into GAM for        strategic key
                                       Specialist,          feed-               result, not yet
                                       International Risk   beating/exploit     fully mature
                                       Manager              patterns
Global Risk      ALERTS                Risk Optimisation    New alert type /    Newer tool, part
Automation                             Manager,             suspension          of current
Centre (GRAC)                          FanDuel Risk Ops     capture and         strategic build-
                                       Executive            review              out
PowerPoint       REPORTING             Risk Optimisation    Strategy/KPI        N/A -
                                       Manager, Head        documentation;      presentation
                                       of Risk              monthly trading     layer
                                       Operations &         and risk reports
                                       Strategy,            to commercial
                                       International Risk   stakeholders
                                       Manager
Databricks       ANALYTICS             Risk Efficiency      One-click           Used to build
                                       Specialist,          reporting,          standardised
                                       FanDuel Risk Ops     dashboard           metrics to
                                       Executive            creation, real-     eliminate

---

                                                             time profiling    duplication
                                                             visibility        across reports
Amplitude          ANALYTICS            FanDuel Risk Ops Near-real-time        Replaced a
                                        Executive        dashboards            system with an
                                                         feeding into          hour's data delay
                                                         Slack
Bet                CORE PLATFORM        FanDuel Risk Ops Customer lookup N/A - improves
Management UI                           Executive        directly from a    trader-note triage
(BMUI)                                                   bet ID in a trader speed
                                                         note
Liability Engine   LIABILITY TRACKING   FanDuel Team         V2                Recently
                                        Lead                 (OpenBet/sports   replaced
                                                             book) liability   OpenBet alarm
                                                             alarm and         trackers; required
                                                             suspension        relearning within
                                                             threshold         weeks of go-live
                                                             management
IGT / V1 Hub       CORE PLATFORM        FanDuel Team         V1 retail alarm   N/A - retail-
                                        Lead                 management        specific
Grafana            MONITORING           International Risk   Rejected bet       N/A
                                        Manager              tracking for feed-
                                        (PokerStars),        beating/bot
                                        Racing/Sports        detection
                                        context              (PokerStars)
Tori Tool          LIABILITY TRACKING   Risk Efficiency      Combination-      Example of a UKI
                                        Specialist           level liability   tool successfully
                                        (Sportsbet           management        adopted cross-
                                        adoption)            (UKI-originated   brand
                                                             tool)

---

Bookie Bashing     ANALYTICS            Racing Trader     EV-positive bet    N/A
tool                                                      detection and
                                                          bad each-way
                                                          account
                                                          identification
Competitor sites   PRICING FALLBACK     Racing Trader     Manual price-      Required for
(Bet365)                                                  copying fallback   ~50% of
                                                          when internal      greyhound races
                                                          greyhound          - a significant
                                                          pricing model      model gap
                                                          fails
GBP / Evo          PLATFORM MIGRATION   Risk Efficiency   Target platform    Migration in
                                        Specialist        replacing          progress; bet-
                                                          OpenBet            history risk
                                                                             functionality not
                                                                             yet at parity
Codex              AI TOOL              Risk Efficiency   AI-assisted        Early-stage
                                        Specialist        prototyping for    exploration
                                                          future tooling
                                                          concepts

---
