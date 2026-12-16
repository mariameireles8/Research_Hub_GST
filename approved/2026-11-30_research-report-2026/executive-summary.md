# 2026 Research Report: executive summary (full text)

> Machine conversion of the original HTML, content not rewritten. Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml).

> **Addendum, 2026-12-16.** The November survey that this text describes as "45 answers so far, still open" has closed with 50 responses (10 Nov to 1 Dec, closed 16 Dec). The first 45 are the same rows as before and no headline figure moved by more than 4 points. Final figures and the comparison with April are in `2026-11-10_ux-survey-november-2026/synthesis.md` (pending_review). Where the text below says 45, read 50. The original wording is unchanged.

FLUTTER

GLOBAL SPORTSBOOK & TRADING

# 2026 RESEARCH REPORT SUMMARY

---

What the tools cost the people who protect the sportsbook, what to fix first, and what we need you to decide.

SurveyInterviewsTask walkthroughs

GST Product Design · ResearchNovember 2026

01

Contents

Executive summary

## The short version

In this reportThe short version p. 2What we found p. 3What it costs p. 4What we recommend p. 5What we need from you p. 6How sure we are p. 7

The people who protect the sportsbook spend their day hopping between tools. The tools work. They just don't connect, and the gaps cost time, add risk and wear people down.

**66%**

#### lose 15+ minutes a day

switching, re-entering data or searching (one combined question)

**57%**

#### say access isn't easy

the worst-rated survey item

**18 of 77**

#### tasks with high friction

31 more have some

**89**

#### tools in use

42 show friction

#### The job

Risk and trading teams watch live bets, set customer limits, keep exposure under the agreed ceiling and fix settlement. A slow or confusing tool is a financial risk, not just an annoyance.

#### The problem

Every decision pulls facts from several tools, copied by hand. Slack and spreadsheets hold what the tools don't. Rare, costly cases have no tool at all.

#### The good news

Nobody is asking for new technology. People want tools that connect, load fast, remember their setup and need one login. Several quick wins already exist.

### What we ask of you

1. Agree to give each sport its own alerts, and to show key customer data and provider links inside the monitor.
2. Confirm support for the Incident Reporter (owned by Pricing Transformation) and name owners for the spreadsheets and scripts that now run daily work.
3. Back the next round: live shadowing in late November and the usage data to prove the gains.

02

Contents

Findings

## What we found

#### 1. Every decision crosses tools

66% lose 15+ minutes a day switching, re-entering data or searching, and a flagged bet can touch 4 to 8 tools. A task touches about 3 tools on average and the busiest touch 5. A Global Sports trader changes 60 to 80 prices a day, each through a different provider route. IDs and names are copied by hand.

#### 2. Alerts are shared, noisy and forgotten

200 to 300 alerts a day land in one desk, and tennis shares its monitor with golf, rugby and esports. Two sessions asked for the same fix: alerts by sport. One double settlement raises five alerts.

#### 3. Spreadsheets and Slack run the plan

Tennis builds a day's schedule of about 700 matches in Excel, about 4 hours of work. Global Sports pastes scraped prices into Excel for every outright and re-times about 40 golf markets by hand. Slack carries intake and handover.

#### 4. Rare, costly cases have no tool

A dead-heat error affected 1,400+ wagers and is still with engineering. A golf tournament cut from four rounds to three has no detection, so brands void by hand. Combined-bet voids go market by market.

#### 5. Access and trust in the tools are weak

57% say getting access isn't easy and only 16% think reported issues lead to change. Yet 90% find the tools easy to learn and 72% trust the data.

#### 6. Much already works

Colour-coded monitors, right-click links from a bet to the customer details, one-click suspends, the tennis auto trader, the new Racing UI and Slack forms. These are worth protecting.

### Survey scorecard (April, 96 people)

Share who agree. Red under 40%, amber 40 to 69%, green 70% and up. In brackets: the November check-in (45 answers so far, different people, preliminary). Colours use the April score.

Reported issues lead to change16% (27%)

Easy to learn90% (84%)

Getting tool access is easy20% (22%)

Data accurate and current72% (69%)

Clean, clear interfaces44% (47%)

Tools reliably fast48% (58%)

November check-in: access is unchanged (22%). Routine tasks automated is the one clear improvement (23% to 44%). Layouts and ease of use look worse (more people disagree), and six or more logins a day rose from 36% to 58%. Searching for information is the largest stated time loss (44% lose 30+ minutes). Preliminary: see the Health check in the full report.

### Task friction, 77 tasks from six walkthroughs

18

31

28

**High friction (18):** mostly manual, hand-built work: removing popular multis and builders, Rule 4 deductions, Excel specials and schedules, the liability mail, price cuts across providers, and alert handling. **Some (31)**, **smooth (28)**. Ratings are the researcher's judgement.

03

Contents

Impact

## What it costs

We have no usage data yet, so these are what people told us and showed us, with simple arithmetic on their numbers. We have not put a money figure on any of it.

#### Time

* A stake factor decision takes 2 to 4 minutes, and the team makes 40 to 100+ a day. That is roughly 1 to 7 hours of team time a day.
* Tennis spends about 4 hours a day building the next day's schedule, and a trader passed it on unfinished.
* Global Sports spends 15 to 20 minutes a morning setting up its monitors, and about an hour a shift re-timing golf markets.
* UKI racing spends about 10 minutes per brand removing a popular multi, and applies up to 20 Rule 4 deductions by hand after a ground change.
* UKI Central risk pastes a liability mail together in the last five minutes before kick-off.
* Combined-bet IDs take a 4 to 5 minute workaround.

#### Risk

* Exposure is capped by agreement, and the ID needed to manage a big combination isn't on demand.
* A dead-heat error hit 1,400+ wagers, with no way to undo it at scale.
* A 20-event outage once meant voiding market by market.
* Wrong prices are caught late when one person covers pre-match.
* A shortened golf tournament is voided by hand, and settled bets can't be undone.

#### People

* New starters struggle to read the monitors and the labels.
* Experienced traders carry the heavy shifts, such as the setup shift.
* Teams feel unheard: 16% see change from feedback.
* A lot of change at once: a new pricing model, new portals and AI trials.

**What we don't know.** How many alerts each person handles, how long each task takes in practice, how often the rare cases happen, and how much request-driven work arrives, because it comes through private channels. Collecting this is already under way, with Strategic Insights as the likely source.

04

Contents

Recommendations

## What we recommend

Priority and owners are suggestions: impact and effort are the researcher's judgement, and owners follow the August 2026 pillar missions. Confirm with each lead.

| # | Priority | Action | Why | Likely owner |
| --- | --- | --- | --- | --- |
| 1 | High | Remove daily friction: single sign-on, role-based access, live-event speed | Raised by the most people. 57% say access isn't easy. | R&T Product, IT, Performance Excellence |
| 2 | High | Put the next action next to the bet: show key customer data inline | The monitor already has 16 links, so the job is showing data. Global Sports also wants links to the competitor price and the provider. | R&T Product, Pillar 1 pods |
| 3 | High | Decide monitors versus alerts: a stream with alerts layered on top | Leaders and frontline disagree. Teams that tried alert-only moved back. | Pillar 1 pod leads, R&T leadership |
| 4 | High | Give each sport its own alerts | Two sessions asked for it. Tennis shares one monitor with unrelated sports, and one Global Sports person claims every alert. | R&T Product, Global Sports, Pillar 1 |
| 5 | Medium | Automate repeat work with most risk: file-driven voids, weekend tasks, notices | Manual settlement is the top gap. Dead-heat undo, one-sided voids and shortened tournaments are the costly rare cases. Golf re-timing takes about an hour a shift. | Pricing Transformation, Pillar 2 |
| 6 | Medium | Move planning off spreadsheets: the tennis schedule and checklist | About 4 hours a day for the schedule. The tool already holds most of it. | Pricing Transformation, tennis team |
| 7 | Medium | Start a pattern-detection workstream | Coordinated bets and linked outcomes fall between tools. | R&T Product, Risk Intelligence |
| 8 | Lower | Fix discoverability and feedback: handover, presets, 'you said, we did' | Cheap, and it builds trust. Change lands faster than people absorb it. | Performance Excellence, R&T Product |

### A suggested order

#### Now

* Take the five decisions
* Name owners
* Start the access and onboarding fixes
* Collect the usage data

#### Next

* Combined-bet ID on demand
* Alerts by sport
* Customer data inline
* File-driven voids

#### Later

* Pattern detection
* Dead-heat undo
* Schedule inside the Tennis UI
* Outright builder

05

Contents

Decisions

## What we need from you

| Decision | Our suggestion | Why |
| --- | --- | --- |
| Monitors versus alerts | Keep the live stream and layer alerts on top, rather than choosing one. | Leaders and frontline disagree. Several teams moved back to monitors. |
| Alerts by sport | Route alerts to sport desks, starting with tennis. | Two sessions asked for it. Alert routing is already being split. |
| Owners for team-built tools | Confirm hosting and support for the Incident Reporter, which Pricing Transformation owns and which becomes the operations team's main route. Name owners for the Excel workbooks and the unsettled-market report script. | They are useful, and some run on one machine. |
| Which rare cases first | Rank dead-heat undo, one-sided voids and combined-bet bulk voids by cost per incident. | They are rare and costly, and need engineering. |
| The tennis schedule | Test using the Tennis UI as the schedule, with the Tennis Next Gen team. | It takes about 4 hours a day and repeats what the tool holds. |

### What happens next

#### Late November

Live shadowing: a busy risk shift with senior NFL traders, an operations shift, and a live tennis shift.

#### This month

Collect usage data: alerts per day, decisions per day, report and ticket volumes. Confirm owners with the pillar leads.

#### December

Replace stated times with measured ones, add the other global sports, and report back with before-and-after measures.

06

Contents

Evidence

## How sure we are

| Source | What | How far to trust it |
| --- | --- | --- |
| Survey, two waves | 96 people in April 2026 and 45 so far in November 2026 (still open). | Strong for April headline scores. April mix, coded from free text: about 54% FanDuel (up to 67%), 17% UKI, 11% International and Global, 5% Sportsbet. November: 11% FanDuel, 36% UKI, 24% Sportsbet, 27% International and Global, but small groups. Different people and some different questions, so two snapshots, not a trend. |
| Workshops | Three sessions on 24 and 25 November: 13 sheets, 12 sketches, 7 paper cockpits, six desks. | Drawn, not tested. Heavy on FanDuel and tennis. Whether people trust automation was talked through, not tested. |
| Interviews | 31 sessions with 30 people across five desks. | Summarised, not word for word. |
| Task walkthroughs | Six with transcripts: risk, operations, tennis, Global Sports, UKI racing and UKI Central risk, 486 minutes. | Strong. One person each, apart from the two UKI desks, groups of three. The Global Sports trader was not on a price management shift that day. |
| Written reply from operations | Says the task list is broadly right. Adds compliance work and confirms the Incident Reporter and the unsettled-market report. | Reported, not observed. |
| Tools and structure | A 27-tool matrix and the August 2026 redesign deck. | Tool statuses and owners are suggestions. |

### Limits to keep in mind

* Friction ratings, impact and effort are the researcher's judgement, not measures.
* Operations calls compliance filtering critical (test events, new tennis tournaments by state, launches), but it was reported in writing and not observed.
* No usage data yet: time per task and alert volumes come from what people said.
* Ten people were observed narrating their work, six of them in two group sessions. FanDuel is 2 of the 10, against about 54% to 67% of April survey respondents and 11% of November. Other desks and sports may differ.
* Task counts depend on how finely each session was split, so 'x of y' is a guide.
* Sessions were narrated at moderate pace, so real shifts may run faster.

### Where to find the detail

| If you want to know | Look in |
| --- | --- |
| Why a finding is true, with quotes | Research report: Themes, and Problems and ideas |
| Who the users are and how a day flows | Research report: Personas and Journeys |
| Exactly how a task is done, step by step | Task analysis: Task profiles |
| Which tools hurt and which work | Research report: Tool matrix |
| What to change, and who owns it | Task analysis: Opportunities by task |
| Each task as a step-by-step map: who does what, with which product, and where it hurts | Service blueprints |

FLUTTER

GLOBAL SPORTSBOOK & TRADING

## THANK YOU

---

Questions or corrections?

Research owner · Product Designer

