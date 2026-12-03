# Bet Monitors: Insights from Risk Interviews (Hub page) (full text)

> Text extracted from the original PDF, content not rewritten. Status: pending_review.

Bet Monitors: Insights from Risk Interviews

    What this is: These findings come from 31 interview sessions with 30 risk people across
    FanDuel, UKI Central Risk, UKI Racing, International and Sportsbet, run for the Trader
    Types research (Mar–Apr 2026). This synthesis looks at them through one lens: the bet
    monitor.

    Read with care: the interview pages are AI-generated summaries of each call, not
    transcripts. Quotes here are exact wording from those notes, but they are the
    summariser's phrasing, not necessarily the interviewee's own words.

  The short version
  Who uses them
  What they're used for
  Pain points
  The big tension: monitors vs GAM
  Workarounds in the wild
  Design principles, from users
  Opportunities for design
  Gaps & next steps

The short version
1. Monitors are making a comeback. UKI Central went from monitors to GAM and back. Racing
   never left. International shift leads are lobbying for monitors, and UKI's overnight team (in
   Melbourne) went back to them.
2. Context over clearing alerts. Experienced traders read a stream of bets to "tell the story" of
   a day. GAM's model, where every alert must be claimed and then vanishes, feels like
   busywork to them.
3. A monitor is where a decision starts, not where it's made. Each flagged bet sends traders
   through four to eight tools before they can act.
4. Single bets are covered. Patterns aren't. Coordinated racing gambles (coups), bot clusters
   and how OBP outcomes relate all fall between the tools.
5. Leaders and frontline disagree. Heads want fewer monitor-heavy shifts. The people actually
   spotting risk still rely on monitors.
Who uses them
Monitor use tracks closely with how hands-on the role is. Of the 30 people interviewed, 12 work
in monitors every shift.

---

Brand               Hands-on, every shift    Oversight,             Not discussed,
                    (12)                     configuration or       alerting only (10)
                                             strategy (8)
FanDuel (12)        Lorcan Fitzgerald       Sean McRory (Ops        James OLeary (Sr
                    (Executive), Sean Kelly Manager), Bill          Efficiency Trader),
                    (Specialist · SDM),     Mathews (Efficiency     James O'Reilly
                    Cian Tighe (Expert ·    Manager), Annie Tran    (Product Assurance)
                    SDM), Gordon Travers (Efficiency Specialist),
                    (TL), Stephen O'Brien Neil Burke (Head of
                    (TL), Stephen Skinner Risk Ops)
                    (TL · Melbourne)
UKI Central (8)     Dylan Orr (Risk          Rob O'Brien (Ops       Sam Trotter
                    Trader), Suzanne         Manager · owns         (Optimisation &
                    Fitzsimons (Training &   monitor setup),        Insights), Beth Lines-
                    Dev)                     Andrew Shanahan        Breeze (TL), Matthew
                                             (Overnight Ops         Visintin (TL)
                                             Manager), Ronan O
                                             Neachtain (Head of
                                             Risk Ops)
UKI Racing (3)      Declan Kilkenny          Seamus Hazlett (Head –
                    (Specialist Racing       of Racing Risk)
                    Trader), Cillian
                    Landers (Racing Risk
                    TL)
International (5)   Andrew Ronan (Shift      –                      Paul McCarthy (Head
                    Lead), Conor Keogh                              of Risk), Antonio
                    (Shift Lead)                                    Sanna (TL), Tom
                                                                    Ramsey (Betfair Intl
                                                                    Risk Mgr)
Sportsbet (2)       –                        –                      Jon Maclarn (Sr
                                                                    Efficiency Analyst),
                                                                    Benjamin Lowe
                                                                    (Racing Risk TL)

---

How the relationship changes by role

 Role                                  Relationship to monitors          What they need
 Executive / Trader                    Scans the stream all shift and    Speed, a clear signal, fast
                                       acts on individual bets and       routes into customer history.
                                       customers.
 Shift Lead / SDM                      Owns coverage for the shift.      Confidence nothing is being
                                       Runs broad "all" or "catch-all"   missed, visibility of the team's
                                       views and steps back from         work, triage.
                                       individual bets.
 Team Lead / Ops Manager               Keeps monitors open for           Configuration they can share,
                                       oversight. Often the person       feedback loops, consistency
                                       who configures and shares         across sites.
                                       them.
 Efficiency / Insights                 Doesn't watch monitors. Builds Data on what the monitors
                                       the alert rules, backtests them caught and missed.
                                       and tunes the noise.
 Head of                               Treats monitors as a cost or   Automation, specialisation,
                                       strategy question and wants to KPIs.
                                       move away from monitor-
                                       heavy shifts.

What they're used for
Monitors do six jobs. Only some of them produce an action straight away.

 Job                                                    In practice

 1. Spot sharp & suspicious customers                   Feed-beaters, people betting from inside the
                                                        venue (court-siders), bot clusters, new
                                                        accounts, max-bet hitters, EV bots, accounts
                                                        changing hands. This is the core job
                                                        everywhere.
 2. Set stake factors & limits                          Review notable and max bets, check customer
                                                        history, then raise or lower limits. UKI and
                                                        FanDuel do this daily.

---

 3. Watch liability building                             Parlays, multis and racing liability by race,
                                                         escalated at set thresholds (e.g. $250K →
                                                         $500K → $1M at International).
 4. Catch price & market errors                          Price errors against competitors, translation
                                                         errors that show up as unusual volume, broken
                                                         markets.
 5. Read the market                                      Racing gambles, exchange prices moving
                                                         before the sportsbook reacts, pricing calls
                                                         made with trading.
 6. Situational awareness                                Context that informs later decisions without
                                                         needing action. Shift leads also use it to keep
                                                         an eye on the team's coverage.

  "Some monitor information does not require immediate action, but it gives
  context that informs later decisions" — Declan Kilkenny, UKI Racing (from
  interview notes)
Pain points
Ordered by how many interviewees raised each one.
1. Alert noise & fatigue 8 PEOPLE · EVERY BRAND
Generic thresholds such as "any selection over 100K" generated a flood of alerts. Other
examples: the 350 pre-event vs 100 in-play alert imbalance, Spanish court-case accounts rising
from about 20 to about 90 a month, and an auto stake factor model built for UKI that over-flags
Brazilian accounts. Monitors have their own version of the problem: clutter when bet types get
mixed.
Tran, Sanna, Ronan, Keogh, Lowe, Maclarn, Skinner, Tighe

  "too many alerts would leave the team actioning alerts all day" — Annie Tran,
  FanDuel
2. Spotting a bet means jumping between tools 6 PEOPLE
A flagged bet starts a chain of tools. At FanDuel: monitor → competitor price → OpenBet → feed
check → CRS → Tableau → GeoComply → CRS. At UKI: GBM → OpenBet → Looker → Yoda →

---

Slack. One liability escalation took Gordon Travers through six or more tools and a screenshot
taken by hand. On a busy shift the full workflow often doesn't happen.
Fitzgerald, Travers, Orr, Ronan, Mathews, Kelly

  "the level of detail in this walkthrough is not always possible during a busy
  shift" — Dylan Orr, UKI Central
3. GAM's claim-and-clear model loses context 5 PEOPLE
Every alert has to be claimed and actioned, and then it disappears, so there's no looking back at
it. Each one takes 5–15 minutes and pulls the shift duty manager (SDM) away from monitors, and
10–15 alerts can be queued at peak.
Ronan, Keogh, S. O'Brien, Kilkenny, Landers

  GAM "can create a cycle of clearing alerts rather than focusing on identifying
  risky bets" — Conor Keogh, International
4. Patterns across bets are invisible 4 PEOPLE
Tools handle single bets and single selections well, but not patterns across many of them.
Coordinated gambles across horses, accounts and brands placed within seconds can't be
caught or shut off, and alerts lag about 5 minutes. Liability is shown line by line, so the
relationship between OBP outcomes is invisible.
Hazlett, Mathews, O Neachtain, Orr

  "the alerts may not fire until five minutes later by which point the liability could
  be tens of millions of pounds" — Seamus Hazlett, UKI Racing
5. Gaps in the liability views 4 PEOPLE
The liability view (GFB) can't separate International from UKI Betfair accounts, and some
licences don't show at all. The Global Liability Hub is "essentially unusable for racing" because
of bugs (£1.3 trillion phantom liability). The OBP liability problem above applies here too.
Ronan, Keogh, Landers, O Neachtain
6. Nobody owns monitor setup 4 PEOPLE
Setup sits with whoever picks it up. In Dublin it's whoever chooses to own it; in Melbourne it's
the Efficiency team. Rob O'Brien curates UKI's monitors and shares them by hand. The reasons
behind alerts live in people's memories.

---

Tighe, R. O'Brien, Shanahan, Mathews
7. Misses, peaks and the skills gap 4 PEOPLE
The standard monitors miss some high-risk customers. NFL Sunday overwhelms the stream.
There's a risk of leaning on anomaly detection instead of watching. Traders who joined during
the GAM period struggle to find bad bets themselves, and watching a stream all day is tiring.
Kelly, Tighe, Skinner, Fitzsimons

  "monitors require the trader to actively look for bad bets among the flow, which
  requires a different mindset and more pattern recognition experience" —
  Suzanne Fitzsimons, UKI Central
The big tension: monitors vs GAM
GAM was meant to replace monitors. In practice, most teams have ended up somewhere in
between.

 Team                                           Journey
 UKI Central                                    Monitors → GAM → back to monitors. GAM
                                                kept for liability alerts and double settlement.
 UKI Racing                                     Monitors. Never fully adopted GAM.
 UKI Overnight                                  GAM → back to GBMs, set up by Rob O'Brien.
 International                                  GAM primary on every desk. Shift leads
                                                lobbying product for monitors.
 FanDuel                                        GBM for bets, GAM for alerts. Melbourne runs
                                                8+ monitors vs Dublin 3–4. Leadership wants
                                                to "move away from monitor-heavy" shifts.
 Sportsbet                                      GAM migration → brought back local Liability
                                                Guard.

 Why traders prefer monitors                    Why GAM still matters
    They can scan visually and skip what           It brings the relevant information straight to
    doesn't need checking                          the trader, which helps newer traders
    They build up the context of the day           It records who did what, for audit

---

   Nothing disappears, so they can look back        Liability threshold escalations run through it
   One bet type per monitor makes it easy to        It scales without relying on one person's eye
   read

 "GAM and monitors work best in conjunction" — Stephen Skinner, FanDuel
Workarounds in the wild
These show where the tools fall short.
  Extra rolling-window monitors to catch what standard ones miss
  A Databricks dashboard of what monitors did and didn't pick up
  Check-all-then-uncheck-all to force GFB bets to appear
  Chrome auto-translate on Bet Nacional tools
                                    👀                  ✅
  Emoji acknowledgement in Slack: when looking, when done
  Phone for quick competitor price checks
  Manually copying Bet365 prices for about 50% of greyhound races
  Personal monitors kept running throughout the GAM era
  Liability reports assembled from Slack into Excel
Design principles, from users
  One bet type per monitor with no mixing (Skinner)
  Pre-filtered per shift, cutting what isn't needed (S. O'Brien)
  Colour-coding for priority types: OBP, cash-out, near start time
  Primary and secondary screens to show priority (Kilkenny)
  Broad and narrow views together, e.g. the all-master monitor plus the narrower Actions
  Monitor (Fitzgerald)
  Act from the stream: right-click into a CRS note landed well (Tran)
  Only show bets worth checking (Fitzgerald)
Opportunities for design
 Opportunity                     What it means                    Evidence
 1. Close the gap between        Bring the customer's profile,    Tool-hopping (6 people), Tran,
 spotting a bet and acting on it bet history, competitor price    Fitzgerald, Orr
                                 and the next action into the
                                 monitor row. The small right-

---

                               click-into-CRS integration
                               shows how much even a little
                               of this helps.
2. Keep the stream, and make Stop treating monitors and        The comeback across 5
alerts something you can     GAM as either/or. Keep a          brands, Keogh, Ronan, Skinner
look back on                 glanceable stream, layer alerts
                             on top of it, and let the history
                             stay visible instead of
                             vanishing once an alert is
                             cleared.
3. Add a pattern layer         Group related bets across      Hazlett, Mathews, O
                               accounts, selections and       Neachtain, Orr. Links directly
                               brands, so bot clusters, coups to OBP.
                               and OBP outcome
                               relationships show up as one
                               thing, not as many separate
                               rows.
4. Make monitor setup a        Shareable presets for each       Tighe, R. O'Brien, Shanahan,
feature                        shift, a record of why each      Mathews
                               filter or alert exists, and a
                               feedback loop between
                               Dublin, Melbourne and Malta.
5. Help newer traders learn to Give them support while they Fitzsimons, O'Reilly, Burke
read the stream                learn: simulated training on
                               historical monitor data, and
                               guidance that gradually falls
                               away as they gain experience.
6. Design for peak load        NFL Sunday, college              Kelly, S. O'Brien, Skinner
                               basketball and Cheltenham
                               are the real test. Triage, the
                               ability to collapse noise, and a
                               clear severity hierarchy matter
                               most at those peaks.

Gaps & next steps

---

  Sportsbet is thin. Only 2 interviews, and neither discusses monitors. Alan Quinn was
  recommended for a walkthrough of the tools.
  UKI frontline is light. Dylan Orr is the only UKI Central trader.
  No screens. A screen-share of real monitor layouts would make this concrete. Declan
  Kilkenny was recommended.
  Notes, not transcripts. Validate key quotes against the recordings before using them in front
  of senior stakeholders.
  No usage data. Monitor counts, alert volumes and handling times would back up the
  qualitative picture.
  Leaders vs frontline. This disagreement needs a decision, not just more research.
Synthesised from the 31 interview pages under Interview Manifest (interviews by George
Jezard, Mar–Apr 2026). Oct 2026.

---
