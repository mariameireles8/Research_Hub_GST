# RT User Experience Survey 2026, April (Hub page) (full text)

> Text extracted from the original PDF, content not rewritten. Status: pending_review.

R&T User Experience Survey 2026

  Source: converted from the Figma Make prototype Research Hub v1, User Survey view. 96
  respondents across Flutter Group: FanDuel, UKI, Global Sports, Sportsbet and
  International. April 2026.

96                 6.6/10          3.58/5          66%           57%              ~70%
Respondents        Tool efficiency System rating   Lose 15+      Say access       Using AI tools
                   score           (40% score it   min/day       isn't easy
                                   ≤3)             switching

What we found
  Authentication & login fatigue is the #1 pain point: Okta re-verification and session timeouts
  dominate frustration
  Tool fragmentation: 56% use 7+ tools daily, 66% lose 15+ min/day switching. "One stop
  shop" is the most repeated wish
  Access & onboarding: 57% disagree getting tool access is easy
  AI adoption accelerating: ~70% use ChatGPT, Codex, or Cursor

 96
 6.6/10
 3.58/5
 66%
 57%
 ~70%
 01 — Who Responded
 02 — Tool Landscape & Fragmentation
 03 — Performance & Reliability
 04 — Authentication & Login Fatigue
 05 — Usability & Experience
 06 — Data Quality & Accessibility
 07 — Access & Onboarding
 08 — Automation & Manual Work
 09 — Mental Fatigue & Cognitive Load
 10 — Personalisation & Workspace
 11 — AI Tool Adoption
 12 — Feedback Loops
 13 — The Dream State
 14 — Additional Feedback: R&T Ops Teams
 15 — Additional Feedback: Engineering Teams

---

01 — Who Responded
Themes
  FanDuel dominates sample (60%), with strong mid-tenure representation (1–3 yrs: 45%)
  Frontline Traders (60%), Managers/Leads (16%), Senior/Expert (10%), Risk/Ops (8%)
  UKI now 19% of sample: boosted by 10 new In-Play Football traders
  US sports (NBA, NFL, MLB, CBB) outweigh others. UKI Football well-represented in updated
  data

By Tenure (n=96)               By Role (n=96)                   By Division (n=96)

 Group   n         Share         Group    n        Share         Group    n          Share
<1yr     13        ████         Trader    58       █████         FanDue 58           █████
                   █ 14%                           █████         l                   █████
                                                   █████                             █████
1-3yr    42        █████
                                                   █████                             █████
                   █████
                                                   ████                              ████
                   █████
                                                   60%                               60%
                   ███
                   44%          Manag 15           █████         UKI      18         █████
                                er/Lead            █ 16%                             ███
3-7yr    32        █████
                                                                                     19%
                   █████        Senior/ 10         ████
                   ███          Expert             10%           Global/ 11          ████
                   33%                                           Flutter             █ 11%
                                Risk/Op 8          ███
7+yr     9         ████         s/Analy            8%            Sportsb 5           ██ 5%
                   9%           st                               et
                                Speciali 5         ██ 5%         Interna 4           ██
                                st                               tional              4%

---

 INSIGHT
 Sample includes UKI representation (19%). FanDuel still dominates (60%). Global and
 Sportsbet remain underrepresented.

 "Everyone has adapted their own workarounds just to get through the day"
 — Specialist Trader, Racing

 OPPORTUNITIES
   → Run targeted follow-up with Global Sports and Sportsbet to balance remaining bias
   → Segment future analysis by division to surface division-specific needs

02 — Tool Landscape & Fragmentation
Themes
  Traders use a median of 7–9 tools daily (33%), with 23% using 10+ | heavy cognitive burden
  66% lose 15+ min/day to tool switching; 18% lose 30 min or more
  41% report functional overlap: MPM vs Springbox, SUI vs MPM, GFB vs GLH
  Core stack: MPM, GBM, GFB, DA, sport models, Springbox, SUI, Slack
  36% require 6+ separate logins

Separate Logins Required        Tools Used Daily (n=96)          Time Lost Switching per
(n=96)                                                           day (n=96)
                                 Group     n        Share
 Group    n        Share                                          Group     n          Share
                                 1-3       7         ███
1-2       5         ██ 5%                           7%            <15m      33         █████
                                                                                       █████
3-5       56        █████        4-6       35        █████
                                                                                       ████
                    █████                            █████
                                                                                       34%
                    █████                            ████
                    █████                            █ 36%        15-30m 46            █████
                    ███                                                                █████
                                 7-9       32        █████
                   58%                                                                 █████
                                                     █████
                                                                                       ████
6-10      26        █████                            ███
                                                                                       48%
                    █████                           33%
                    █ 27%                                         30-       11         ████
                                                                  60m                  █ 11%

---

11+       9          ████          10-12     13        ████           1hr+      6         ██ 6%
                    9%                                 █ 14%

                                   13+       9         ████
                                                       9%

 INSIGHT
 ~23 min a day lost just because of tool fragmentation. There is a real loss of time due to
 fragmented tools.

 "Trading sheet, model, Springbox, MPM, monitors — all for the same game, all
 separate. Everything feels piled on."
 — Trader, FanDuel

 "Can't have multiple excels open — causes lag. Excel tools need updating"
 — In-Play Football Trader, UKI

 OPPORTUNITIES
   → Consolidate MPM/Springbox: the most cited overlap
   → SSO as immediate priority: authentication is the highest-frequency friction point, every
   trader, every day
   → Sport-centric workspace: one login, one view per sport — eliminate the daily setup tax

03 — Performance & Reliability
Themes
  Only 48% agree tools are reliably fast — 22% actively disagree
  MPM via GTT Hub: #1 performance complaint — 'unusable', 'not fit for use'
  SUI (Soccer UI) described as 'excruciatingly slow' by UKI In-Play traders
  CBB model crashes frequently; Tableau slow; laptops can't handle multi-tool load

---

 INSIGHT
 Slow tools during live events are a pricing and risk liability. When a trader can't act fast
 enough, the margin impact is real and measurable. MPM via GTT Hub is described as 'not fit
 for use'.

 "Can't emphasise how slow MPM in GTT Hub is — not fit for use. Majority of
 football traders use the old MPM."
 — Trader, FanDuel

 "SUI is excruciatingly slow, hard to look at and difficult to see changes"
 — Senior Trader, UKI

 OPPORTUNITIES
   → Prioritise MPM/GTT Hub performance
   → Pre-load bet monitor configurations — one-click daily setup
   → SUI for UKI In-Play: urgent investigation needed — described as 'excruciatingly slow'
   during live events
   → Hardware refresh: laptops can't handle multi-tool load — this compounds every other
   performance problem

04 — Authentication & Login Fatigue
Themes
  #1 unprompted frustration across the entire survey — mentioned by the majority
  Multiple Okta instances: FD, Sportsbet, Flutter — traders verify 5+ times/day
  Session timeouts force re-auth mid-workflow during live trading
  Melbourne traders face extra friction with cross-brand Okta + VPN

 INSIGHT
 Login friction is #1 complaint, affects every trader daily, and compounds every other pain
 point. Solving auth = solving the gateway to everything.

 "Doing 5+ Okta verifies throughout the day. Would like a one-and-done login"
 — Trader, FanDuel

---

 "OKTA VERIFY IS AN ABSOLUTE NUISANCE"
 — Football Trader, UKI

 "I have to login to like 7–8 things every morning"
 — Trading Manager

 OPPORTUNITIES
   → SSO across all Flutter tools — one Okta login unlocks everything
   → Extend session timeouts — no logouts during live events
   → Consolidate FD/Sportsbet/Flutter Okta instances
   → Explore biometric/passkey to replace phone 2FA
   → Melbourne: VPN-less access for global tooling

05 — Usability & Experience
Themes
  Learnability strong: 90% agree easy to learn — tools work, just not polished
  Interface quality weaker: only 44% agree clean/clear interfaces
  78% want consistent tool behaviour — inconsistent layouts force re-learning
  UI change fatigue: UKI traders frustrated by constant interface redesigns

 INSIGHT
 90% can learn the tools. Only 44% find them well-designed. Traders have adapted to poor
 UX through workarounds and muscle memory. The cost is hidden in daily friction, errors, and
 cognitive load. Consistency (78% want it) is the fastest path to reducing this gap.

 "Too many UIs for decision making. Distracts from the actual job"
 — Trading Manager

 "Not a big fan of constant UI changes. You settle with one UI and then there's
 a new UI"
 — IP Trader, UKI

---

 OPPORTUNITIES
   → Mandate our shared design system: consistent layouts and patterns across all products
   and update MPM, GFB, SUI and DA
   → Creating one system for the trader to set up their space, tools and configure it to their
   role
   → Further research into time to complete task in MPM and SUI

06 — Data Quality & Accessibility
Themes
  Data accuracy strong, 72% agree data is accurate and current
  Historical data gap: 46% cannot reliably access historical data when they need it
  Data consistency trusted by 71% but 27% report data does not flow smoothly between tools
  Data exists scattered across tools

 INSIGHT
 Traders trust the data but can't always get to it. 46% can't access historical data when
 needed. 27% are re-entering data between tools manually. Sentiment: the system is accurate
 but hard to use, spread across tools, requiring memorising which tool holds what.

 "Lot of hunting for information that isn't easy to find"
 — Trader, FanDuel

 "Finding event IDs — if I'm in DA I need to go elsewhere"
 — Senior Trader

 OPPORTUNITIES
   → Resolve historical data access: 46% can't get historical context when needed
   → Universal event ID navigation: one click should open the same event across GFB, MPM,
   ELT and GBM — today traders manually re-search across 4+ tools
   → Eliminate manual data re-entry: 27% are copy-pasting between tools — each instance is
   an error risk and a time sink

07 — Access & Onboarding
Themes

---

 57% disagree getting access is easy, worst-rated question in the entire survey
 Only 20% agree. 26% strongly disagree — systemic failure
 No clear checklist, 'raising a million tickets' with no confidence

INSIGHT
Worst-rated area. Gaining access to tools is slow, hard to do.

 "Troubleshooting access for new starters has remained a pain point"
 — Trading Manager, FanDuel

 "Have an introduction course on each tool when you first start using it"
 — In-Play Football Trader, UKI

OPPORTUNITIES
  → Role-based access: one ticket provisions all tools for a given role — eliminate the manual
  access process
  → Structured tool induction for every core tool: video walkthroughs, not word-of-mouth —
  onboarding quality should not depend on who your manager is

08 — Automation & Manual Work
Themes
 48% of users say they regularly perform repetitive manual steps a system could handle
 Manual market settlement: #1 gap — 'error prone and screams for automation'
 Prop pricing entry heavily manual: hand-entering from one app into models
 Multi-brand OpenBet entry across 3 UKI brands is repetitive and crash-prone
 31% agree a significant part of their day goes to automatable tasks — representing clear
 efficiency loss

---

 INSIGHT
 48% of traders are performing work that a system could do. Manual settlement is the most
 cited example: it happens at the highest-risk moment, immediately after live trading, when
 errors are most costly. Every manual step that a system could own is a reliability risk.

 "Settling games manually after live trades — error prone, screams for
 automation"
 — Senior Trader

 "Excel sheets crashing, manually entering repetitive info into OpenBet for all 3
 UKI brands"
 — Football Trader, UKI

 OPPORTUNITIES
   → Auto-settlement: the highest-ROI automation target — high volume, error-prone,
   happening at peak cognitive load. A system should own this.
   → Prop pricing pipelines: traders are manually entering numbers that already exist in
   upstream systems — eliminate this loop entirely
   → One-click monitor config restore: 5–20 minutes of daily setup per trader, compounded
   across the team, is a measurable capacity loss
   → Formalize trader-built automations into production tools: traders are already solving this
   themselves — capture, review and scale those solutions

09 — Mental Fatigue & Cognitive Load
Themes
  91% experience tool fatigue at least occasionally — only 9% say 'never'
  42% say tool fatigue directly affects output quality — missed information, pricing errors,
  revisited decisions
  Top stressors: slow performance (58%), re-entering data across tools (50%), can't find things
  quickly (41%)
  Slack noise is recurring: too many channels, alerts burying important signals
  Hardware limitations compound fatigue — laptops can't handle the tool load

 INSIGHT

---

 42% of traders say tool fatigue directly degrades their output: errors, missed signals, revisited
 decisions. Cognitive overload is not a wellbeing footnote — it is an operational risk.

 "MPM is completely unsuitable for live trading due to lag — it leads to many
 avoidable errors."
 — Trading Manager

 "The CBB model consistently crashes on busy days — impossible to use at
 times. That's a huge risk to the business."
 — IP Trader, UKI

 OPPORTUNITIES
   → Notification tiers: separate critical trading alerts from informational Slack — traders are
   drowning in noise from both equally
   → 'Focus mode' for live trading windows: suppress all non-critical alerts, protect attention
   at high-stakes moments
   → Audit and rationalise Slack channels: consolidate, archive stale channels, enforce signal-
   to-noise standards
   → Embed cognitive load as a design criterion: every tool review should include a fatigue
   impact assessment, not just a feature checklist

10 — Personalisation & Workspace
Themes
  78% say personalisation is moderately important to essential
  Preferred: 'set preferences, system adapts' — smart defaults, not blank canvas
  Most willing to invest 30+ min, once off, if it brings long-term value
  Sport-specific config is top ask, tools grouped by the sport you trade
  Saveable bet monitor filters and custom workspace layouts frequently requested

How Important is Personalisation? (n=96)

 Group                            n                                Share
Essential                         9                                 ████ 9%

---

Very                             33                                ██████████████ 34%

Moderate                         33                                ██████████████ 34%

Slightly                         17                                ███████ 18%

Not                              4                                 ██ 4%

 INSIGHT
 Traders want defaults for their role/sport with ability to tweak. The 'set preferences and
 system adapts' model mirrors consumer apps and would be familiar and low-friction.

 "I consider a personalised trading setup essential — every trader works
 differently"
 — Specialist Trader

 "There should be a way to save the customised setup and load it each day"
 — Trader, FanDuel

 OPPORTUNITIES
   → Role+sport workspace presets: 'FanDuel NBA Trader' loads the right tools
   → Saved filter configs in monitors and MPM — one-click daily setup
   → Workspace snapshots: save layout, restore with one action
   → 'Setup wizard' for new traders: choose sport, get tailored workspace

11 — AI Tool Adoption
Themes
  ~70% of traders using AI tools, adoption organic and accelerating
  ChatGPT most used, then Codex, Cursor, Flint, Claude
  FanDuel ~75% AI adoption vs UKI ~20%, significant division gap
  Traders self-building personal Codex-based pricing tools and scrapers
  Shadow AI risk: unvetted code, inconsistent pricing logic, no institutional capture

---

~75%                    ~20%                    #1                      #2
FanDuel adoption        UKI adoption            ChatGPT (most used)     Codex

INSIGHT
Opportunity and risk in equal measure. Traders are already building AI tools that work, and
that's the problem. Without governance, pricing logic lives in unvetted personal scripts.

 "I use Codex — drive automation on trading tools. Makes me better at my job"
 — Expert Trader, FanDuel

 "Custom AI apps the trading team has built for pricing and research"
 — Trading Manager

OPPORTUNITIES
  → 'AI for Trading' programme: audit, review and formalise the best trader-built automations
  — they've already done the R&D, capture it before it's lost
  → Internal AI tool library: a curated, reviewed marketplace of trader-built tools prevents
  duplication and raises the quality floor
  → Targeted AI enablement for UKI: 20% vs 75% adoption is not a preference gap — it's a
  training and access gap that needs a dedicated program
  → Governance now, not later: code review for pricing tools, data access policies, and model
  documentation — shadow AI in a regulated industry is a compliance risk

12 — Feedback Loops
Themes
 Only 16% feel issues reported lead to meaningful change
 Traders feel excluded from product decisions, tools built 'in secrecy'
 No consistent feedback channel across tools
 Slow iteration: small requests take months
 37% say reported issues are not resolved within a reasonable timeframe

INSIGHT

---

 Traders feel excluded from product entirely. Tools built in isolation; they would like to be part
 of the process and have releases shared with them.

 "Changes to tools are often planned in secrecy and then given to us with
 unrealistic launch dates"
 — In-Play Football Trader, UKI

 "The feedback from the people using tools should be most important"
 — In-Play Football Trader, UKI

 "Small feature requests seem to take ages"
 — Trading Manager

 OPPORTUNITIES
   → For big releases have a demo with the users
   → Ensuring all products are user tested before being built
   → Regular and formalized user feedback surveys, sessions to capture usability issues
   → Product to prioritize and share updates on improvements

13 — The Dream State
Themes
  'One stop shop' — the single most repeated phrase across all responses
  Sport-centric workflows: choose sport, get model + monitors + MPM + fieldbook
  SGx/SGP visibility: 60%+ bet mix, near-zero visibility — strategic blind spot
  Smarter automation: auto-settlement, dynamic limits, auto-pricing from sharps
  Connected tools: trading sheet → model → MPM → dashboards, all linked

---

 INSIGHT
 Traders aren't asking for new technology — they're asking for existing tools to connect, load
 fast, remember state, and require one login. Consolidation, connection, automation.

 "Everything connected. Trading sheet + monitors + model. All linked to
 dashboards"
 — Senior Trading Manager

 "SGx = 60%+ bet mix but next to no visibility on bets and prices taken"
 — VP of Trading

 "Just tools that talk to each other. Everything feels piled on top"
 — Trader, FanDuel

 OPPORTUNITIES
   → SGx visibility: 60%+ of bet volume with near-zero risk visibility is a business risk, not a
   product backlog item — it needs a dedicated workstream now
   → Close the loop: share these findings with traders, publish a roadmap response, commit to
   'you said, we did' updates — trust is what needs rebuilding

14 — Additional Feedback: R&T Ops Teams
Feedback received anonymously across 3 sessions in April '25, Nov '25 and April '26

Current pain points                               What teams are asking for
  We're constantly switching between tools           As many tools as possible
  and there's a lack of communication                integrated/streamlined so traders can keep
  between them.                                      multiple views active.
  Lack of synchronisation between internal           We want a seamless, identical experience
  platforms.                                         regardless of location or birthright.
  Jumping around to different UIs to do              Multi app UI personalisation would bring us
  actions — anything avoiding manual                 a lot of benefits.
  navigation would help.                             Connecting all internal applications so that
  Logins not automated between hubs.                 you search one ID — GFB + MPM etc.

---

  Can get confusing where everything is —        Bringing all tools into one place (inc IAP,
  finding what you're looking for makes me       Openbet etc.) would bring us the most
  avoid using the tools.                         immediate value.
  One of the bigger pain points is the lack of   One single hub for all trading applications
  sync between tools.                            — integrating all trading apps to IAP or
  Small BAU improvements to tools are            GTThub.
  difficult to prioritize.                       Better integration between tooling would
  The number of logins at the start of the day   decrease time to action.
  is what slows me down.                         I could see immediate benefits on
  Not enough room for BAU improvements.          Customer Profiling and Liability
  Small feature requests seem to take            Management.
  excessively long.
15 — Additional Feedback: Engineering Teams
Feedback received through interviews
Visibility & Cross-Team Alignment

  "Since we don't have visibility into what other teams are building, there have
  been times when we only learned about other team's work by chance."
  — PO, GBP

  "The lack of cross-team alignment and early involvement of the frontend team
  forces us to work reactively."
  — Software Eng, GPD
Capability Ownership & Resourcing

  "To evolve capabilities properly, we need a dedicated team to handle capability
  work and tech debt and a proper roadmap."
  — Software Eng, Risk

  "It's a current inefficiency that we don't have the resources for a dedicated
  team working on shared capabilities."
  — EM FE, Risk

---

Standardisation & Strategy Clarity

  "It would be great to see standardization and centralized access, processes
  and applications to ensure we are not adjusting or changing elements each
  time they are enabled due to the difference between teams/brands and
  processes."
  — Delivery Lead

  "I cannot understand why FanDuel has dedicated time (10% allocation in each
  team) to operational excellence and to work on all the proposals of 'FD Hub
  Strategy' which aims to improve the FanDuel Hub, and GST no — specially
  because GxE belongs to GST, they should be the main drivers."
  — Product Manager, FD
Duplication & Reinventing the Wheel

  "There is a sense we are reinventing the wheel, rebuilding components that
  have already been built before."
  — EM FE, Global Sports

  "The trading experience was always treated as isolated parts. Traders have to
  work with scattered 'mushroom' applications."
  — EM FE, GPD

---
