# 2026 Research Report (full text)

> Machine conversion of the original HTML, content not rewritten. Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml).

> **Addendum, 2026-12-16.** The November survey that this text describes as "45 answers so far, still open" has closed with 50 responses (10 Nov to 1 Dec, closed 16 Dec). The first 45 are the same rows as before and no headline figure moved by more than 4 points. Final figures and the comparison with April are in `2026-11-10_ux-survey-november-2026/synthesis.md` (pending_review). Where the text below says 45, read 50. The original wording is unchanged.

FLUTTER

GLOBAL SPORTSBOOK & TRADING

# 2026 RESEARCH REPORT

---

The people who protect the sportsbook spend their day hopping between tools. The tools work. They just don't connect.

SurveyInterviewsTask walkthroughsWorkshops

Choose your role

GST Product Design · ResearchNovember 2026

Start here

## How do you want to read this? Start with your role.

It's a big report. Pick the role closest to yours and a guide will take you stop by stop. You can switch role at any time, or read everything in order.

Part 1 of 5

# Overview

The story in two pagesSummaryHealth check

01

Executive summary

## Spotting a risk takes seconds. Acting on it takes minutes.

Written for people who don't work in trading. Technical words are explained in the glossary below.

2 min readThe big picture in plain words, with the numbers that matter most. If you read one section, read this.

**Updated 26 November 2026.** This edition adds the November survey (45 answers so far, still open) and the 24 and 25 November workshops. The April headline numbers below are unchanged. The November check-in sits in the Health check, with the workshops. Where a number changed or could not be traced to the survey file, the wording says so.

Critical**66%**

#### lose 15+ minutes a day

switching between tools, re-entering data or searching for information (one combined question). A flagged bet can touch 4 to 8 tools.

Critical**57%**

#### say getting access isn't easy

The worst-rated question in the whole survey. November (45 so far): 56% still disagree.

High**42%**

#### say tool fatigue hurts their work

Missed information, pricing mistakes, decisions revisited. 'Sometimes' or 'often'. November: 31% on the same cut.

**96 + 45**survey respondents (April, and November so far)

**31**interview sessions, 30 people

**89**tools mapped

**56%**use 7+ tools every day

**16%**feel feedback leads to change

**77**tasks mapped in 6 walkthroughs

### What is going on, in plain words

#### The job

Risk teams watch live bets as they arrive. They look for wrong prices, suspiciously good customers, bots, and big combined bets that could cost tens or hundreds of millions if they all win. When they see something, they change a customer's limit, ask traders to move a price, or tell leadership.

#### The problem

The facts needed to act live in many separate tools. People log in again and again, copy and paste between screens, and keep their own workarounds going. Quiet shifts cope. Busy ones (NFL Sunday, Premier League Saturday, Cheltenham) are where things get missed.

#### Why it matters

In this business a slow or confusing tool is a financial risk, not just an annoyance. When a trader can't act fast enough, the margin impact is real and measurable.

#### The good news

Nobody is asking for brand new technology. They want existing tools to connect, load fast, remember their setup and need one login. Small wins, like a right-click from a bet into a customer record, already landed well.

**One disagreement needs a decision, not more research.** Senior leaders want fewer shifts built around watching live bet feeds. The people who actually spot risk say they still rely on those feeds. Several teams that moved to an alert-only model have moved back.

**New in this edition: tennis, Global Sports, UKI racing and UKI Central risk.** Tennis shows a third kind of work. Risk watches bets and liability, operations fixes settlement, and tennis runs a day of pricing with a daily plan kept in spreadsheets. Its biggest asks are tennis-only alerts and moving the schedule out of Excel. A fourth session, with a Global Sports trader, shows price management across many feed providers, where every provider changes a price a different way. Its biggest asks are links from the monitor to the competitor price and the provider, 'is off' on the MPM main page, and visibility of same-game parlay builds. A fifth session, with the UKI racing desk (a risk specialist, a live trader and a compiler), shows the same job done brand by brand: removing a popular multi takes about 10 minutes per brand, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel. It also shows tools landing well: the right-click from the monitors to Yoda is called a big time saver. A sixth session, with the UKI Central risk team (a team lead and two risk traders), shows how liability is reviewed and why the screens are hard to read: sizes show only as an M or a K, payouts ignore caps, a double settlement alert fires five times, and a popular builder is pulled through Postman and GitHub by one person. Across the six sessions, 18 of 77 tasks carry high friction.

Where nextThe health checkThe fourteen problemsThe recommendationsThe fifteen roles

Words you will see

Bet monitor (GBM)
:   A live feed of bets as they are placed, watched like a ticker.

Alert inbox (GAM)
:   Raises alerts that must each be claimed and handled, then they disappear.

Stake factor
:   A multiplier on a customer's betting limit. 1 is normal, 50 is a VIP, 0.01 is heavily restricted.

BIR delay
:   A short wait, typically 3 to 8 seconds, before a live bet is accepted. It stops customers exploiting a goal or other event before prices move.

Liability
:   How much the company would pay out if a set of bets all won.

Shift duty manager (SDM)
:   Responsible for coverage and escalation during a shift.

CXO
:   The customer-facing operations team (legacy name). It now sits in Trading Operations & Protection, which also holds compliance, assurance and integrity.

Over-round
:   The total of a race's implied probabilities. Above 100% is the bookmaker's margin.

Rule 4
:   A deduction applied to winning bets when a horse is withdrawn.

Multi-key
:   A risk setting put on dangerous horses so multis on them take less.

Compilation
:   Pricing tomorrow's races from scratch, by giving each horse a probability that sums to 100%.

Popular multi
:   A multi that many customers are backing, often pushed by tipsters.

Double settlement
:   A check that holds a large payout until a person confirms the settlement is right.

Liability mail
:   A mail to senior stakeholders on a busy football night, saying what the night could cost.

Last leg
:   The final selection in a multi. Late games carry the most multis running on to a last leg.

Heat map
:   A table of what the brands would lose at each scoreline of a game.

Pillars and pods
:   Since August 2026 the work is organised in five pillars. Pillar 1, Trading, works in sport-focused pods that bring risk and trading together.

Settlement
:   Deciding whether bets won or lost and paying out. Re-settlement fixes a wrong decision.

Coup
:   A coordinated gamble: many accounts backing the same outcome within seconds.

OBP
:   Outcome Based Pricing: a newer product that spreads risk across many linked outcomes.

GRAC / Anomaly Detection
:   Automated tools that spot suspicious betting patterns and can suspend a market by themselves.

02

Health check

## Where the scores are red, amber and green

Share of April survey respondents (n = 96) who agree with each statement. The small 'Nov' line under each score is the November check-in (45 answers so far, still open, preliminary). People can learn the tools and trust the data. They can't get access, can't be heard, and can't keep up with the tool load.

1 min readPeople can learn the tools and trust the data. Access and feedback are in the red. Nearly one task in four has high friction (18 of 77).

Healthy: 70% and upWatch: 40 to 69%Alert: under 40%

\*Derived: 100 minus the 46% who report a gap, so it may include neutral answers. The other seven are the share who agree with the statement. For this item, 28% agreed and 46% disagreed in April; in November 38% agreed and 38% disagreed.

### Weakest

1. **16%**Reported issues lead to change
2. **20%**Getting tool access is easy
3. **44%**Clean, clear interfaces

### Strongest

1. **90%**Easy to learn
2. **72%**Data accurate and current
3. **71%**Data consistent and trusted

Reported issues lead to change

Nov: 27%

Alert

Getting tool access is easy

Nov: 22%

Alert

Clean, clear interfaces

Nov: 47% (disagree up from 19% to 36%)

Watch

Tools reliably fast

Nov: 58%

Watch

No problem reaching historical data\*

Nov: 38% agree, 38% disagree

Watch

Data consistent and trusted

Nov: 64%

Healthy

Data accurate and current

Nov: 69%

Healthy

Easy to learn

Nov: 84%

Healthy

### How big is the load?

#### Time lost to switching, re-entering data and searching, per day

66% lose 15 minutes or more. About 1 in 6 loses over half an hour. November asked three separate questions: 73% lose 15+ minutes switching, 58% re-entering, 78% searching (45 answers, not comparable, stated not measured).

34%

48%

11%

Under 15 min (33 people, 34%)15 to 30 min (46 people, 48%)30 to 60 min (11 people, 11%)Over 1 hour (6 people, 6%)

#### Tools used every day

56% use 7 or more. 23% use 10 or more. November asked about internal tools only: 62% use 7 or more.

36%

33%

14%

9%

1 to 3 (7 people, 7%)4 to 6 (35 people, 36%)7 to 9 (32 people, 33%)10 to 12 (13 people, 14%)13 or more (9 people, 9%)

#### Separate logins needed

36% need 6 or more, and verify again and again during the day. November: 58% (45 answers, same question, likely higher).

58%

27%

9%

1 to 2 (5 people, 5%)3 to 5 (56 people, 58%)6 to 10 (26 people, 27%)11 or more (9 people, 9%)

### November check-in: the same questions, 45 people so far

Source: April survey (96) and November survey (45, 10 to 24 November, still open). Different people answered, anonymously, so this is two snapshots, not a trend. FanDuel was about 54% of April and 11% of November, and risk titles are more common in November. Gaps under about 15 points between these samples can be noise. Preliminary and unvalidated. Full comparison: survey comparison page.

| Statement | April (96) | November (45) | Reading |
| --- | --- | --- | --- |
| Getting tool access is easy (agree) | 20% | 22% | Unchanged. Still the worst-rated item. |
| Reported issues lead to change (agree) | 16% | 27% | Borderline rise, not proven. |
| Routine tasks are automated enough (agree) | 23% | 44% | Likely better. The one clear improvement. |
| Consistent layouts (disagree) | 19% | 36% | Likely worse. Agree is flat (44% and 47%): fewer people are neutral. |
| Easy to use (disagree) | 5% | 16% | Likely worse. Agree fell from 72% to 60%. |
| Data flows between tools (disagree) | 27% | 40% | Borderline worse. |
| Six or more separate logins a day | 36% | 58% | Likely higher. Cause not tested. November followed the early-November move to new platforms. |
| Easy to learn, data accurate, tools fast (agree) | 90%, 72%, 48% | 84%, 69%, 58% | No clear change. |

**What only November asks.** 67% say training prepared them, but only 40% say documentation is easy to find. 32 of 45 (71%) ask a colleague first when stuck. 44% lose 30+ minutes a day searching for information, the largest stated loss. 14 of 45 have built their own tool and 22 more would like to; many are browser extensions or scripts, not AI. All time figures are stated, not measured.

**What does not carry over.** April's three time questions were one question, and its tools count, AI question and fatigue list were asked differently, so those are shown for each wave on its own. Brazil appears for the first time (3 respondents, no interviews or walkthroughs).

### Workshops, 24 and 25 November

Source: three sessions with traders from six desks, some joining remotely: 13 keep, fix and kill sheets, 12 sketches and 7 paper cockpits, as summarised in the presentation 'Design is how we listen'. Drawn, not tested. Raw sheets are held by the research owner and are not in this project, so only the presentation's figures are used here.

| Pattern | What the sheets and sketches showed | How it relates to the report |
| --- | --- | --- |
| Connect | Tabs open for one job: 4 to 12 (counted by the traders). Alert tools were on the fix list on 5 of 13 sheets. | Supports problems 2 and 3 and the 'own alerts by sport' recommendation. The walkthroughs say a flagged bet can touch 4 to 8 tools. Tabs and tools are different units and the figures come from different sources, so both are kept. |
| Simplify | Most 'kill' marks meant 'automate'. Where traders wrote who does the work, a person approves. | Supports the automation recommendations (5 and 6). |
| Follow the task | Sketches were single screens at one step of a task. Tennis traders drew the seven-step schedule on one screen inside the Tennis UI. | Gives a drawn version of the Tennis UI schedule idea. Not tested. |

**Limits.** 13 sheets from six desks, heavy on FanDuel and tennis, so not a measure of how common anything is. What remote participants wanted was not captured. Every number is stated, not measured.

### Task health, from the walkthroughs

How the 77 tasks seen and discussed in six walkthroughs rate for friction. This is the researcher's judgement from what was seen and said, not a survey score. Four more tasks reported in writing by operations are not rated. Counts depend on how finely each session was split into tasks, so treat 'x of y' as a guide, not a rate, and compare teams with care.

#### All 77 tasks

18 have high friction: R4, O3, O4, O8, T5, T10, T12, T13, G3, G5, G8, G13, U7, U15, U18, K2, K9 and K11.

18

31

28

High friction (18)Some friction (31)Smooth (28)

#### Risk (7 tasks)

One high: handling a liability alert.

1

4

2

High friction (1)Some friction (4)Smooth (2)

#### Operations (8 tasks)

Three high: fixing and resettling errors, documenting errors, and routine weekend tasks.

3

4

1

High friction (3)Some friction (4)Smooth (1)

#### Tennis (15 tasks)

Four high: the alert monitor, the daily schedule, the weekly checklist and outrights.

4

6

5

High friction (4)Some friction (6)Smooth (5)

#### Global Sports (14 tasks)

Four high: cutting prices across providers, re-timing golf markets, settlement requests and same-game parlay builds.

4

6

4

High friction (4)Some friction (6)Smooth (4)

#### UKI Racing (19 tasks)

Three high: removing a popular multi, Rule 4 deductions and Paddy Power specials in Excel.

3

7

9

High friction (3)Some friction (7)Smooth (9)

#### UKI Central Risk (14 tasks)

Three high: the liabilities review, removing a popular bet builder and the liability mail.

3

4

7

High friction (3)Some friction (4)Smooth (7)

Part 2 of 5

# Findings and actions

What is wrong, why, and what to do nextProblems and ideasThemesRecommendations

03

Pain points and opportunities

## Fourteen problems, and what each one points to

Ordered roughly by how widely they were raised.

3 min readFourteen problems. Four are critical: logins, tool hopping, manual work and slow tools.

### Where to start: reach and impact

Riskycan cause loss

49

56

Costlydaily time or quality

81113

314

12

Annoyingslows people down

12

10

7

Somea handful

Manya third to half

Mosta majority

Reach: Some means raised by a handful of interviewees. Many means roughly a third to half of survey respondents. Most means a majority or the survey's top item. Impact: Annoying slows people down. Costly loses time or quality every day. Risky can lead to missed risk or financial loss. Placement is the researcher's judgement from the evidence, to be challenged.

* 1Too many logins and re-checksCritical
* 2Every decision means hopping between toolsCritical
* 3Alerts flood in, then vanishHigh
* 4Patterns across bets are invisibleHigh
* 5People do work a system could doCritical
* 6Tools are slow or break at the worst momentCritical
* 7Getting access and getting trained is hardHigh
* 8Key knowledge lives in people's headsWatch
* 9Missing views and historyHigh
* 10People don't feel heardWatch
* 11Whole days run on spreadsheetsWatch
* 12Change lands faster than people can absorbWatch
* 13Every brand is a separate jobWatch
* 14Screens are hard to read at a glanceHigh

What hurts

What we heard

Opportunity

Critical**1. Too many logins and re-checks**

What we heardLogin fatigue is the top unprompted complaint. 36% need 6+ separate logins (58% in November), people verify 5+ times a day, and sessions time out mid-game.

OpportunityOne sign-in across all tools. Longer sessions during live events. Merge the separate FanDuel, Sportsbet and Flutter login systems. Look at passkeys.

Critical**2. Every decision means hopping between tools**

What we heard66% lose 15+ minutes a day across switching, re-entering and searching (about 23 on average, estimated from ranges). A flagged bet sends people through 4 to 8 tools. 40% see overlap between tools. A tennis trader keeps eight or more tools open at once.

OpportunityPut the customer profile, history, competitor price and next action in the monitor row. One event ID that opens the same event in every tool.

High**3. Alerts flood in, then vanish**

What we heardEach alert takes 5 to 15 minutes. Around 200 to 300 arrive a day, 10 to 15 queued at peak. Once cleared they can't be revisited. Experienced traders say the stream tells the story of the day. Tennis shares one alert monitor with Global Sports (golf, rugby, esports), and the alarm is loud.

OpportunityKeep a glanceable stream and layer alerts on top. Keep history visible. Add clear severity and a way to collapse noise at peaks. Give each sport its own alerts.

High**4. Patterns across bets are invisible**

What we heardSingle bets are well covered. Coordinated gambles, bot clusters and linked outcomes fall between tools. Alerts can lag about five minutes.

OpportunityA pattern layer that groups related bets across accounts, selections and brands.

Critical**5. People do work a system could do**

What we heard48% do repetitive manual steps (November: 44% say routine tasks are automated enough, up from 23%). Manual settlement is the top gap. Also: Slack-to-Excel liability reports, weekend content clean-up, Massachusetts notices, time-zone conversion, voiding one market at a time, 1,400+ dead-heat bets that could only be handled one by one. Tennis adds a daily schedule of about 700 matches (about 4 hours), a weekly tournament checklist and hand-built outrights. UKI racing removes a popular multi by hand at about 10 minutes per brand, and applies Rule 4 deductions by hand. UKI Central risk pulls popular bet builders through Postman and GitHub, and builds a liability mail in Excel.

OpportunityAutomate settlement and recurring reports. Upload a file to void many events. Schedule weekend clean-ups. Turn trader-built automations into supported tools.

Critical**6. Tools are slow or break at the worst moment**

What we heardOnly 48% say tools are reliably fast (58% in November, no clear change). The trading page in GTT Hub is 'not fit for use'. Soccer UI is 'excruciatingly slow'. A liability view shows impossible racing figures (£1.3 trillion).

OpportunityFix live-event speed first. Repair or rebuild the racing liability view. Refresh laptops that can't carry the tool load.

High**7. Getting access and getting trained is hard**

What we heard57% say access isn't easy, the worst-rated survey question (56% in November). In November 67% say training prepared them, but only 40% find documentation easy to find. Onboarding depends on who your manager is. Traders who joined during the alert-only period struggle to spot bad bets. A tennis trader finds the monitor labels hard to explain to the many new starters.

OpportunityOne request that grants every tool for a role. Short video walkthroughs per tool. Practice on replayed historical monitor data.

Watch**8. Key knowledge lives in people's heads**

What we heardNobody owns monitor setup. Handovers are only as good as the last writer. Reasons behind alerts sit in memory. Reporting lines in Slack didn't match reality, before the August 2026 structure.

OpportunityShareable monitor presets with a note on why each filter exists. Structured handover. One accurate source for who owns what.

High**9. Missing views and history**

What we heardNo VIP flag in the bet tool. The combined-bet ID is only in some alerts. The error log is 5 to 6 years old and its data disappears. SGx bets are over 60% of the mix with almost no visibility. A bet audit trail exists but the team didn't know. Tennis monitors show only the last 15 minutes of bets.

OpportunityShow VIP status and combined-bet ID on demand. Keep error history. Start an SGx visibility workstream. Tell teams what already exists.

Watch**10. People don't feel heard**

What we heardOnly 16% think reported issues lead to change (27% in November, borderline). 36% say issues aren't fixed in reasonable time. Tools feel built 'in secrecy'.

OpportunityDemo big releases with the people who use them. Test before building. Publish 'you said, we did' updates.

Watch**11. Whole days run on spreadsheets**

What we heardTennis plans each day, week and ticket in Excel: about 700 matches a day coloured by hand, a checklist by time of day, a weekly tournament sheet copied from websites. Building tomorrow's schedule takes about 4 hours. AI attempts miss under-age players and mix up start times. UKI racing builds Paddy Power specials in Excel templates that crash.

OpportunityUse the Tennis UI as the schedule and the feeds as the source for the weekly checklist. Check any AI output against simple rules first.

Watch**12. Change lands faster than people can absorb**

What we heardA new tennis pricing model is a couple of months old, aces and double faults became an option last week, and monitors and Fieldbook are moving from the old portal to GTT Hub. The team says it is too busy to talk about it.

OpportunitySequence changes with the people who use them. Say what is changing in the tool, not only in a banner.

Watch**13. Every brand is a separate job**

What we heardUKI racing removes a popular multi in about 10 minutes per brand, unticks each way on every price boost by hand, and sets limits brand by brand. Rule 4 deductions are applied by hand in Sky OpenBet, up to 20 after a ground change.

OpportunityMake each repeated job a single step across brands. Copy the multi-key and the extra-place stake factor bot.

High**14. Screens are hard to read at a glance**

What we heardOnly 44% find interfaces clean and clear (47% in November, but those who disagree rose from 19% to 36%). UKI Central risk sees size only as an M or a K, can't filter out small combinations, and sees payouts of trillions where caps apply. The team built a browser extension to compensate.

OpportunityAdd colour, size cues and filters to every liability list, and apply payout caps. The team's extension is a ready-made spec.

### What people need

* Log in once and stay logged in while a game is live.
* See everything about a customer or a bet in one place.
* Look back at what happened: alerts, decisions, who changed what.
* Spot patterns across many bets, not only single ones.
* Let the system do repetitive settlement, reporting and clean-up. I check it.
* Set up my screens once for my sport and restore them in one click.
* Get access and training quickly, whoever my manager is.
* Be involved before tools change, and hear what happened to my feedback.

04

Research synthesis

## Fourteen themes, with the evidence behind them

**Method:** interviews, survey and task walkthroughs. **Participants:** 30 people in 31 interview sessions, 96 April survey respondents plus 45 November respondents so far, 6 task walkthroughs with transcripts and screen recordings, and 3 workshop sessions. **Dates:** March to April 2026 (interviews, April survey), 16 October to 12 November 2026 (walkthroughs), 10 to 24 November 2026 (November survey, still open) and 24 to 25 November 2026 (workshops). Select a theme to open it.

4 min readFourteen themes, each backed by numbers and quotes.

Jump to1. Login and access friction2. Tool hopping3. Alert inbox versus live stream4. Patterns across bets are invisible5. Manual work a system could do6. Performance and reliability at live moments7. Knowledge lives in people, not systems8. Missing visibility and a voice in product decisions9. Rare, costly situations have no tool10. Slack is the workflow engine11. Spreadsheets hold what the tools don't12. A lot of change at once13. The same job, brand by brand14. Screens are hard to read at a glance

1Login and access friction

Prevalence

Survey: #1 unprompted complaint. 36% need 6+ logins. 57% disagree access is easy (26% strongly). November (45 so far): 58% need 6+ logins, 56% disagree access is easy.

Summary

Several login systems (FanDuel, Sportsbet, Flutter) and session timeouts force re-verification, sometimes mid-game. Getting access in the first place has no clear checklist.

Supporting evidence

> OKTA VERIFY IS AN ABSOLUTE NUISANCEFootball Trader, UKI (survey)

> Troubleshooting access for new starters has remained a pain pointTrading Manager, FanDuel (survey)

> the [FanDuel] ones are a nightmare. Like, every 5 minutes, you're essentially… on your phone.Ops walkthrough (auto transcript)

> We're very security oriented when it comes to… any websites, like, yeah, a little bit overkill.Ops walkthrough (auto transcript)

**Implication.** Single sign-on and role-based access provisioning are the cheapest way to remove daily friction. Verification prompts even on read-only result websites suggest the checks aren't matched to the risk.

2Tool hopping

Prevalence

Survey: 56% use 7+ tools daily, 66% lose 15+ min a day (switching, re-entering or searching), 40% see overlap. November: searching is the largest stated loss, 44% lose 30+ min. Interviews: 6 of 30. Tennis walkthrough: one trader keeps monitors, the Tennis UI, the alert monitor, MPM, Fieldbook, feed consoles, brand and competitor sites and Slack open at once. Global Sports walkthrough: price changes run across at least six providers, each with its own route, and the trader names 'not having it in the one place' as the toughest part. UKI racing: a right-click from the global bet monitors to Yoda is called a big time saver. UKI Central risk moves between the liabilities hub, Fieldbook, Yoda, OpenBet and MPM, and built browser extensions to add the links.

Summary

A monitor is where a decision starts, not where it's made. The facts needed to act live in separate tools. At FanDuel one chain ran monitor, competitor price, OpenBet, feed check, CRS, Tableau, GeoComply, CRS.

Supporting evidence

> Trading sheet, model, Springbox, MPM, monitors — all for the same game, all separate. Everything feels piled on.Trader, FanDuel (survey)

> the level of detail in this walkthrough is not always possible during a busy shiftUKI Central risk trader (interview note)

> Observed: the FanDuel monitor already has a right-click menu with 16 links into other tools. Each one opens a separate tool.Screen recording, risk walkthrough

> not having it in the one place is… probably the toughest partGlobal Sports walkthrough (auto transcript)

**Implication.** Bring customer profile, history, competitor price and next action into the monitor row. The small right-click into a customer record is the one integration people praised. The FanDuel monitor already links out to 16 tools, so the gap is showing key data inline, not adding links.

3Alert inbox versus live stream

Prevalence

Interviews: alert noise 8 of 30, claim-and-clear model 5 of 30. UKI Central, UKI overnight and Sportsbet have moved back toward monitors. Tennis walkthrough: the alert monitor is shared with Global Sports and the alarm is loud. At Global Sports one person on the price management shift claims every alert, within about 30 seconds, with no time limit to act, while watching about 15 sports. UKI racing: the double-settlement alerts 'used to be very painful' and are now much quieter, because the team controls what it sees. UKI Central risk: almost all bet-level alerts moved to the bet monitors a little under a year ago. A double settlement alert has no sport, so it fires into every desk: five alerts for one event.

Summary

Alerts must be claimed, take 5 to 15 minutes each, and disappear afterward. Experienced traders say reading the stream builds the context of the day. Leaders want fewer monitor-heavy shifts, while frontline staff still rely on monitors.

Supporting evidence

> GAM can create a cycle of clearing alerts rather than focusing on identifying risky betsInternational shift lead (interview note)

> monitors require the trader to actively look for bad bets among the flow, which requires a different mindset and more pattern recognition experienceUKI Central training lead (interview note)

> an alarm goes off… they're really loudTennis walkthrough (auto transcript)

> if there was anything I could change, it would just be to have these separate alertsTennis walkthrough (auto transcript)

> that GAM used to be very, very… painful point… it has got a lot quieterUKI racing walkthrough (auto transcript)

> we get 5 alerts for every double settlement that comes throughUKI Central risk walkthrough (auto transcript)

**Implication.** Treat it as monitors plus alerts, not either/or: keep the stream, layer alerts on top, keep history visible. Ops walkthrough: 200 to 300 alerts a day, all external ones landing in one generic desk.

4Patterns across bets are invisible

Prevalence

Interviews: 4 of 30 (racing, FanDuel efficiency, UKI head, UKI trader). Global Sports has no view of what customers build in same-game parlays. UKI Central risk has no way to forecast what multis running on to the next fixtures would pay out, and has to add up the same bet's liability as a single and as a builder by hand.

Summary

Single bets and single selections are covered. Coordinated gambles, bot clusters and linked outcomes (OBP) fall between tools, and alerts can lag about five minutes.

Supporting evidence

> the alerts may not fire until five minutes later by which point the liability could be tens of millions of poundsHead of Racing Risk (interview note)

> we just don't have any eyes, really, on… what they're buildingGlobal Sports walkthrough (auto transcript)

> we really don't have a good way of saying, if these 4 and 5 winUKI Central risk walkthrough (auto transcript)

**Implication.** A pattern layer is the largest unsolved gap. Risk walkthrough: on an NBA tip line before GRAC existed, about 200 bets arrived in 5 to 6 seconds. Automated suspension cut that to about 5 to 6, which shows what automation can do.

5Manual work a system could do

Prevalence

Survey: 48% do repetitive manual steps, 31% say a significant part of their day goes to tasks that could be automated. November: 44% say routine tasks are automated enough (23% in April); 14 of 45 have built their own tool. Ops walkthrough lists at least eight manual recurring tasks. Tennis walkthrough: four more routines run by hand, the daily schedule, the weekly checklist, outrights and ticket chasing. Global Sports: re-timing about 40 golf markets after each round takes about an hour a shift. UKI racing: removing a popular multi takes about 10 minutes per brand, Rule 4 deductions are applied by hand, and the end-of-day report is pasted into Excel. UKI Central risk pulls popular bet builders by hand through Postman and GitHub most weekends, and builds a liability mail in Excel before kick-off on busy football nights.

Summary

Manual settlement, hand-built liability reports, weekend content clean-up, Massachusetts customer notices, Eastern Time conversion, and voiding one market at a time.

Supporting evidence

> Settling games manually after live trades — error prone, screams for automationSenior Trader (survey)

> Excel sheets crashing, manually entering repetitive info into OpenBet for all 3 UKI brandsFootball Trader, UKI (survey)

> it just takes a bit of time to fill out this… sheetTennis walkthrough (auto transcript)

> probably about 20 minutes a task… an hour a shiftGlobal Sports walkthrough (auto transcript)

> it could take 10 minutes for, like, per brandUKI racing walkthrough (auto transcript)

> the dream scenario is that we have some admin page hereUKI Central risk walkthrough (auto transcript)

**Implication.** Automate high-volume, high-risk steps first. Bulk Actions already has a ready use case: upload a file of events and times to void in one go.

6Performance and reliability at live moments

Prevalence

Survey: only 48% agree tools are reliably fast (22% disagree). November: 58% (no clear change). 58% name slow performance as the top stressor. UKI racing: the popular-multi removal tool would not load during the demo, possibly because of a VPN or recent updates. UKI Central risk: Fieldbook breaks, or loads slowly, when sorted by P&L.

Summary

The trading page in GTT Hub, Soccer UI, a college basketball model and laptops are the named culprits. The new liability hub shows impossible racing figures (£1.3 trillion).

Supporting evidence

> Can't emphasise how slow MPM in GTT Hub is — not fit for use.Trader, FanDuel (survey)

> The CBB model consistently crashes on busy days — impossible to use at times. That's a huge risk to the business.IP Trader, UKI (survey)

> This tends to break the page sometimes, and it takes a long time to load anythingUKI Central risk walkthrough (auto transcript)

**Implication.** Slow tools are a pricing and risk liability, so live-event performance deserves its own priority.

7Knowledge lives in people, not systems

Prevalence

Interviews: nobody owns monitor setup, 4 of 30. Survey: 16% feel feedback leads to change. November: 27% (borderline rise). Tennis walkthrough: new starters find the monitor labels hard to learn, and experienced traders take the setup shift. Global Sports: new starters face many providers, and it takes 'a couple of years' to get used to it. UKI Central risk: one person knows how to pull a popular builder through Postman, and says he would be stuck if it broke.

Summary

Handover quality depends on the last writer, alert rationale lives in memory, monitor presets are shared by hand, and onboarding depends on one's manager.

Supporting evidence

> Have an introduction course on each tool when you first start using itIn-Play Football Trader, UKI (survey)

> it is kind of hard to… explain… especially when we're training up new peopleTennis walkthrough (auto transcript)

> it's quite a lot to take in… you sort of get used to it after a couple of yearsGlobal Sports walkthrough (auto transcript)

> if this ever broke, I would be definitely stuckUKI Central risk walkthrough (auto transcript)

**Implication.** Make setup a feature (shareable presets with reasons) and make onboarding structured.

8Missing visibility and a voice in product decisions

Prevalence

Survey: 46% can't reliably access historical data (38% in November), 36% say issues aren't fixed in reasonable time. Both walkthroughs name a missing view.

Summary

No VIP flag in the bet tool, the combined-bet ID only in some alerts, error-log data that expires, and SGx (60%+ of bet mix) with near-zero visibility. The ops specialist only discovered during the call that a bet audit trail already existed.

Supporting evidence

> Changes to tools are often planned in secrecy and then given to us with unrealistic launch datesIn-Play Football Trader, UKI (survey)

> I think it would just be really handy to just have every single Parley ID available to us. On demandRisk walkthrough (auto transcript)

**Implication.** Some fixes are about discoverability, not new build.

9Rare, costly situations have no tool

Prevalence

Ops walkthrough: three gaps named. Dead-heat undo, one-side voids for games ended early, and resettling many markets from one stat change. Global Sports: a golf tournament cut from four rounds to three has no detection. Brands void by hand, and settled bets can't be undone.

Summary

Some situations are rare, so they rarely reach a roadmap, yet each one is expensive and leaves the team exposed. In the new platform a dead-heat settlement can't be undone, so 1,400+ wagers could only be handled one by one, and the incident (P3-High, 'no scalable way to proactively correct the affected EVO population') was still with engineering. Games called off early can't be set to win on one side and void on the other. One stat change can mean resettling 7 to 8 markets by hand, or about 20 if a player was wrongly set as a loser.

Supporting evidence

> there's no option here to, like, undo a dead heat… traditionally in OpenBet, you could go, like, state by state and do it. But we can't do it through Evo.Ops walkthrough (auto transcript)

> they're not so much ones we use every day, but… when we're presented with a bit of a rare situation like this, we kind of really need themOps walkthrough (auto transcript)

> situations like that kind of leave us a bit exposedOps walkthrough (auto transcript)

> we don't have anything in place to detect that, so the brands actually have to do that manuallyGlobal Sports walkthrough (auto transcript)

**Implication.** Judge these gaps by cost per incident, not by how often they come up. A short list of rare, high-cost situations would give the platform team a clear backlog.

10Slack is the workflow engine

Prevalence

Observed in the 84-minute ops screen recording and again in the tennis recording. Nobody raised it as a complaint, so this is an observation, not a finding. The tennis session adds three more Slack forms: queries, comms and profiling. The Global Sports session adds provider requests (DL and SIS channels), brand queries, settlement requests, customer profiling and a handover workflow three times a day. Operations confirmed in writing that request-driven work (bet history, open wagers, price and line history, Datadog IDs, settlement blocks, resettlement unblocks) arrives in a private channel and other tagged channels, so its frequency and duration can't be counted from the tools. UKI racing: operations sign-offs, such as books live and limits raised, run in a private Slack channel.

Summary

Intake, routing, reminders, approvals and handover all run through Slack. One sidebar section shows more than 25 channels, with forms for FanDuel escalations, group-sports settlement delays, incident intake and Bet Protect submissions. Bots post error reports, a two-hourly reminder to run the delayed-event query, and large-withdrawal reviews. Ownership of an escalation is shown with an emoji reaction. It is fast and familiar, but status lives in message threads, and one incident thread reached 115 replies.

Supporting evidence

> It's just eyes on it, just let someone know, yeah, I'm looking into your escalation.Ops walkthrough (auto transcript)

> Observed: a P3-High incident on dead-heat resettlement, 1,400+ wagers affected, 115 replies, status 'With Engineering'.Screen recording, Slack

> with the workflows… they can be prioritizedTennis walkthrough (auto transcript)

**Implication.** Treat the Slack workflows as part of the product. Linking tickets into the tools, or showing their status in one view, would keep the speed and cut the thread-hunting.

11Spreadsheets hold what the tools don't

Prevalence

Tennis walkthrough: the schedule, setup checklist, handover checklist, ticket tracker and rota are all Excel. The risk and operations sessions also lean on Excel (a macro workbook, liability reports). The Global Sports session adds a sports proposition task list and a scraper pasted into Excel for every outright. UKI racing: Paddy Power specials, the bad each-way sheet, over-round sheets and the end-of-day report are all Excel, and the specials 'can crash a lot'. UKI Central risk builds the liability mail from an Excel template, with figures pasted in from Fieldbook, the liabilities hub, a Looker table and a script.

Summary

The day's plan lives in spreadsheets: about 700 matches a day coloured by hand, a task checklist by time of day, a weekly tournament sheet copied from websites, a ticket tracker and the rota. The Tennis UI already holds most of the same facts. AI has been tried for the schedule and the rota, and the trader doesn't trust it: it can miss an under-age player or give the wrong start time.

Supporting evidence

> it just takes a bit of time to fill out this… sheetTennis walkthrough (auto transcript)

> I don't really trust it, so that's why I… I don't like using it.Tennis walkthrough (auto transcript)

> Observed: about 700 matches in one day's schedule, and a 4-hour build passed to the next team unfinished.Screen recording and transcript

> Observed: outright prices are scraped from a competitor, copied into Excel with the team's own 100% prices, then pasted into the MPM file.Global Sports walkthrough and screen recording

> the Excel sheets are… can be quite troublesome… they can crash a lotUKI racing walkthrough (auto transcript)

> there's always a mad scramble in the last 5 minutes to get it out on timeUKI Central risk walkthrough (auto transcript)

**Implication.** Treat the spreadsheets as a list of missing features. Most of what they hold could come from the Tennis UI and the feeds.

12A lot of change at once

Prevalence

Observed in the tennis walkthrough. Not raised as a complaint. UKI racing: the team starts testing the new GBP tools on Monday 9 November, and says that since the migration to GTT Hub there have been 'an awful lot of positives'. UKI Central risk started Batch 1 testing in the new platform in the week of 9 November, with no real customers yet, and says the Fieldbook bet view is missing there.

Summary

A new pricing model (Tennis Next Gen) has been fully used for only a couple of months. Aces and double faults moved from a manual task to a built-in option last week. Monitors and Fieldbook are moving from the old portal to GTT Hub, with banners warning that the old portal will be decommissioned. AI scheduling is being tried. The trader says the team is too busy to talk about it.

Supporting evidence

> we've only been using this for, like, the past couple of months fullyTennis walkthrough (auto transcript)

> That used to be a manual process up until actually last weekTennis walkthrough (auto transcript)

> We kind of just do it.Tennis walkthrough (auto transcript)

> since the migration to GTT Hub, there's been an awful lot of positivesUKI racing walkthrough (auto transcript)

> the Batch 1 testing for us has just started this weekUKI Central risk walkthrough (auto transcript)

**Implication.** Sequence changes with the people who absorb them, and say what is changing in the tool itself. A banner alone doesn't tell people what to do.

13The same job, brand by brand

Prevalence

UKI racing walkthrough: Paddy Power, Betfair and Sky Bet each need their own pass for several routine jobs. UKI Central risk needs three anomaly alerts to suspend across three brands, because there is no multi-brand option yet.

Summary

Removing a popular multi takes about 10 minutes per brand. Each way is unticked on every price boost, one by one, in OpenBet. Limits and liability are set brand by brand in Destination Admin. Paddy Power specials and Sky Bet boosts use different tools. Where one step covers every brand, such as a multi-key put on once, the team says so, and the bots that cut stake factors for extra-place races saved about 3 hours a week.

Supporting evidence

> you have to do each brand, manually as wellUKI racing walkthrough (auto transcript)

> if there's 50 races on today, you'll have to create 50 individual [boosts]UKI racing walkthrough (auto transcript)

> time-consuming, because we're tending to offer a lot more extra place racesUKI racing walkthrough (auto transcript)

> if you wanted to suspend across all three, you'd need to make 3 alerts with the same kind of logic in itUKI Central risk walkthrough (auto transcript)

**Implication.** Look for the jobs that repeat per brand and make each one a single step. The multi-key and the stake factor bot are the pattern to copy.

14Screens are hard to read at a glance

Prevalence

Survey: only 44% find interfaces clean and clear. November: 47% agree, 36% disagree (19% in April). UKI Central risk walkthrough: size shows only as an M or a K, small combinations can't be filtered out, and payouts ignore caps.

Summary

The tools do the job, but people struggle to find the number that matters. In the liabilities hub, an M can hide in a column of figures, a payout sort is full of lottery-style bets, and a bet that could pay at most a million shows as trillions. The team built a browser extension for colour coding and quick links, and it was not working on the day. The same readability problem shows up in the new platform's early testing.

Supporting evidence

> they're really functional, but just not pretty to look atUKI Central risk walkthrough (auto transcript)

> there's no indication of which numbers are bigger than othersUKI Central risk walkthrough (auto transcript)

> it can be hard to spot, like, what's a K and what's an M unless you go through every single lineUKI Central risk walkthrough (auto transcript)

**Implication.** Treat readability as a feature: colour, size cues and filters on every list, and payouts after caps. The team's browser extension is a ready-made spec.

### Insights to opportunities

Impact and effort are the researcher's judgement, to be validated with engineering. They are not research findings.

| Insight | Opportunity | Impact | Effort |
| --- | --- | --- | --- |
| Login friction is the top complaint, daily, for everyone | SSO, longer live-event sessions, merge login systems | High | Med |
| Acting on a bet needs 4 to 8 tools | Customer profile, history and next action in the monitor row. One event ID across tools | High | High |
| Alerts vanish, streams carry context | Stream with alerts layered on top and visible history | High | High |
| Coups, bot clusters and linked outcomes go unseen | Pattern grouping layer | High | High |
| Manual settlement and bulk voids are error-prone | Auto-settlement. File-based bulk void | High | Med |
| Combined-bet ID and VIP flag missing on demand | Surface them in monitors and the bet tool | Med | Low |
| Setup and knowledge sit in heads | Shareable monitor presets with reasons. Structured handover | Med | Low |
| Access and onboarding are the worst-rated | One request per role. Short video walkthroughs | Med | Low |
| Slow tools during live events | Fix the trading page and Soccer UI first | High | Med |
| Only 16% see change from feedback | Demos with users. 'You said, we did' | Med | Low |
| Rare, costly situations have no tool (dead-heat undo, one-side void) | Build a short backlog ranked by cost per incident | High | Med |
| Slack carries intake, routing and reminders, with status buried in threads | Link Slack tickets into the tools, or show their status in one view | Med | Med |

### User segments

Survey role shares are the only size data. Interview-only roles are not sized.

| Segment | Characteristics | Key needs | Size |
| --- | --- | --- | --- |
| Frontline traders and risk executives | Hands-on every shift. 12 of 30 interviewees work in monitors every shift | Speed, a clear signal, fast route into customer history | 60% of survey |
| Shift leads and SDMs | Own coverage. Broad 'all' views | Triage, confidence nothing is missed, visibility of team work | Within 16% managers and leads |
| Team leads and ops managers | Configure and share monitors | Shareable setup, feedback loops, consistency | Within 16% |
| Efficiency and insights | Build and tune alert rules. Don't watch monitors | Data on what monitors caught and missed | About 8% |
| Heads and senior experts | Treat monitors as a cost question | Automation, specialisation, KPIs | About 10% |
| Trading Operations & Protection (settlement, compliance) | Merged team with many manual tasks | Bulk actions, audit history, automation | Not sized |
| Racing specialists | Monitor-reliant, high domain bar | Racing liability view, pricing model coverage | Not sized |

Recommendations

## Remove the friction people feel every day, then connect the tools

For product teams: use these results to decide what to fix first, and bring design in early, before tools change, not after.

01

High priority

#### Remove daily friction first

Single sign-on, role-based access, and live-event speed on the worst tools. Raised by the most people and compounds every other pain (themes 1 and 6).

Likely owner: R&T Product, IT, and Performance Excellence for onboarding and access.

02

High priority

#### Put the next action next to the bet

Bring profile, history, competitor price and combined-bet ID into the monitor. Tool hopping is the biggest time cost (themes 2, 8 and 14). The FanDuel monitor already has 16 right-click links, so the job is showing key data inline. Global Sports adds links to the competitor price and the provider. UKI Central risk adds colour, size cues, a bet-count filter and payout caps in the liabilities hub.

Likely owner: R&T Product, with the Pillar 1 pods.

03

High priority

#### Decide monitors versus alerts

Design a stream with alerts layered on top. Put leaders and frontline in one room to agree it (theme 3).

Likely owner: Pillar 1 pod leads and R&T leadership.

04

High priority

#### Give each sport its own alerts

Risk opens each alert to see the sport, and tennis shares one alert monitor with golf, rugby and esports, with a loud alarm. Two sessions asked for the same thing: route alerts by sport (theme 3).

Likely owner: R&T Product, with Global Sports and the Pillar 1 pods.

05

Medium

#### Automate repeat work with most risk

Start with settlement and file-based bulk voids, then weekend tasks and customer notices (theme 5). Close the rare but costly gaps too: dead-heat undo and one-side voids (theme 9). Tennis outrights and ticket chasing are next. For golf, show 'is off' on the MPM main page and add a bulk time changer. UKI racing adds removing a popular multi across brands and applying Rule 4 deductions (theme 13). UKI Central risk adds an admin page to remove popular bet builders.

Likely owner: Pricing Transformation, with Pillar 2.

06

Medium

#### Move planning off spreadsheets

The tennis day runs on a schedule of about 700 matches, a time-of-day checklist and a weekly tournament sheet. Use the Tennis UI and the feeds as the source, and check any AI output against simple rules first (theme 11). The Global Sports outright work, a scraper pasted into Excel every time, points the same way. So do the Paddy Power specials templates, which crash.

Likely owner: Pricing Transformation, with the tennis team.

07

Medium

#### Start a pattern-detection workstream

The largest gap and the largest effort. Begin with racing coups and OBP (theme 4). Global Sports can't see what customers build in same-game parlays, and UKI Central risk can't forecast multis running on to the next fixtures.

Likely owner: R&T Product, with Risk Intelligence in Strategic Insights.

08

Lower, but cheap

#### Fix discoverability and feedback

Tell teams what already exists, add structured handover and shareable presets, publish 'you said, we did' updates, and sequence change with the people who absorb it (themes 7, 8 and 12). Treat the Slack workflows as part of the product (theme 10).

Likely owner: Performance Excellence and R&T Product.

**A trust point to settle before building recommendations 5 and 6**

In the workshops, traders were ready to hand over preparation, but nobody answered 'who notices when it is wrong?' (empty on all 7 canvases), nobody chose 'it does it, I can undo', and the trust stickers were not used. Where traders wrote who does the work, a person approves. This reads from handwriting on a few canvases and the dial was talked through, not tested. The design question is how a trader sees what the system prepared and spots a wrong result. The order and wording of the recommendations are unchanged.

Part 3 of 5

# People and work

Who they are and how the work flowsPersonasJourneysTask flows

05

Personas

## Fifteen roles, one shared frustration

Drawn from the journey maps, interview synthesis, survey and the six task walkthroughs. Each card shows where the role sits in the August 2026 structure. These fifteen are built from this research only. The older persona cards in the Research Hub, from a specialist who has since left the company, are not used. Lighter badges mean thinner evidence.

3 min readFifteen roles, one shared frustration.

Jump toOperational Risk TraderRacing Trader / SpecialistFanDuel Risk Ops Executive / ExpertShift Duty Manager / Shift LeadTeam Lead / Operations ManagerRisk Efficiency / Insights SpecialistHead of Risk Operations and StrategyTrading Operations & Protection SpecialistFrontline TraderTrader building with AITennis Trader (Global Sports)Global Sports Trader (golf and MMA)Racing Risk Specialist (UKI)Racing Compilation and Extra-Markets Trader (UKI)UKI Central Risk Lead and Alert Builder

### Operational Risk Trader

UKI Central, sportsbook

Journey map and walkthrough

Watches football and other monitors on two screens, profiles customers, sets stake factors, flags wrong prices and suspected fraud.

**Tools:** Bet monitors, alert inbox, OpenBet, Looker, Yoda, Slack, Excel, Soccer UI

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* Two or three tools per customer decision
* Alerts can't be revisited
* Can't fix a price directly, must ask a colleague
* No direct access to the fraud investigation tool
* Liability summaries compiled by hand in Excel

---

##### What they need

* One profiling view
* Look-back on alerts
* Limited self-serve price correction
* Automated liability reports

### Racing Trader / Specialist

UKI Racing, and Sportsbet racing

Journey map and walkthrough

Runs a horse racing and greyhound shift on 10 to 11 monitors, manages lay-to-lose limits, watches price moves for informed money.

**Tools:** Bet monitors, pricing tickers, OpenBet, Global Fieldbook, RITA, Looker, Bookie Bashing tool

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* No single racing liability view, so many monitors
* New liability hub shows impossible figures
* Internal model fails on about 50% of greyhound races, so prices are copied by hand from Bet365
* Running RITA and Looker side by side doubles effort
* Coordinated multi-horse gambles can't be shut off

---

##### What they need

* A trusted racing liability view
* Full greyhound pricing coverage
* Finish the RITA rollout
* Coup defence across selections

### FanDuel Risk Ops Executive / Expert

FanDuel, Dublin and Melbourne

Walkthrough and interviews

Reviews bets and customers all shift. The team makes 40 to 100+ stake-factor decisions a day, more on NFL Sundays. Claims and handles liability alerts.

**Tools:** Bet monitor and alert inbox (always on screen), Customer Risk UI, GeoComply, Liability Hub and Engine (in tabs), GRAC, Slack

**New structure:** Pillar 1, Trading. Risk now works inside the sport pods.

##### What hurts

* A decision takes 2 to 4 minutes, longer when extra tools are needed
* Combined-bet ID not on demand (workaround takes 4 to 5 minutes)
* Alerts all land in one generic desk, so people open each to see the sport
* External alerts have no direct links into the tools
* Alert creation limited to one owner

---

##### What they need

* Combined-bet ID everywhere
* Alerts split by sport desk
* Customer view without leaving the monitor

### Shift Duty Manager / Shift Lead

FanDuel SDM, and International shift leads

Journey mapped (FanDuel). International: interviews only

Owns coverage for the shift. Watches the whole operation, delegates alerts, checks layered customer reports, confirms liability escalations were sent.

**Tools:** Bet monitor (aggregate views), alert inbox, Databricks, Amplitude, Tableau, Bet Management UI, Liability Hub

**New structure:** Not shown on the chart. Likely a pod lead (Pillar 1) or Pillar 2. Confirm.

##### What hurts

* Each alert takes 5 to 15 minutes and competes with the wider watch
* Customers with mixed weekly results can hide across reports
* Escalation confirmation is checked by hand
* International: alert-first desks, lobbying for monitors

---

##### What they need

* Faster alert handling
* Automatic cross-week pattern detection
* Automatic escalation tracking

### Team Lead / Operations Manager

UKI, FanDuel, International

Interviews only

Keeps monitors open for oversight, often builds and shares monitor setups, runs handover and coverage.

**Tools:** Bet monitors, Verint, Slack, Excel

**New structure:** Pod lead (Pillar 1) or Pillar 2 manager. Formal people management moves to Performance Excellence.

##### What hurts

* Nobody formally owns monitor setup
* Presets are shared by hand
* Reasons behind alerts live in memory
* Melbourne runs 8+ monitors, Dublin 3 to 4

---

##### What they need

* Shareable shift presets
* A record of why each filter exists
* Feedback loop across Dublin, Melbourne and Malta

### Risk Efficiency / Insights Specialist

FanDuel, UKI, Sportsbet

Interviews only

Doesn't watch monitors. Builds alert rules, backtests them, tunes out noise, builds standard metrics.

**Tools:** Databricks, Anomaly Detection, GRAC, Looker, Tori Tool, Codex, GBP / Evo

**New structure:** Pricing Transformation (Pillar 4) or Risk Intelligence in Strategic Insights (Pillar 3). Confirm.

##### What hurts

* Generic thresholds create floods of alerts
* Anomaly Detection configuration not yet mature
* Bet history in the replacement platform not at parity yet

---

##### What they need

* Data on what monitors caught and missed
* Feedback on which alerts were useful

### Head of Risk Operations and Strategy

UKI Central, and heads at other brands

Journey mapped

Prepares the function for product launches, turns roadmaps into resourcing, briefs team leads, coordinates across football, fraud, operations and global trading.

**Tools:** Slack, PowerPoint, Verint

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* No formal process gives early sight of new products
* Liability across many linked outcomes (OBP) has no answer yet
* Unclear who owns what across teams
* Wants fewer monitor-heavy shifts, which frontline disagrees with

---

##### What they need

* Early-warning process from product
* Single source of truth on structure
* Automation, specialisation, KPIs

### Trading Operations & Protection Specialist

FanDuel, settlements and compliance (legacy CXO)

Walkthrough

Handles settlement delays and disputes, known results and late bets, error reports, real-time approvals and large-withdrawal reviews. Part of Trading Operations & Protection, which merged legacy customer ops (CXO) with compliance, assurance and integrity. Also filters and monitors what reaches the site: keeping test events off, checking new tennis tournaments are offered only in the applicable states, and preparing for launches. Described in writing as critical, but not observed.

**Tools:** Bet management tool, MPM, Product Catalogue, Fieldbook, Error Logging Tool, Incident Reporter, DA, Databricks, Slack, Catalogue Validation (in MSPM)

**New structure:** Pillar 2, Trading Operations & Protection (Operations and Assurance). The legacy CXO name is retired.

##### What hurts

* Bet tool lacks winner/loser view, VIP flag and Eastern Time
* Error log is old, limited, and its data expires
* Dead-heat fixes impossible in the new platform
* Many weekend tasks fully manual
* Still new to the compliance process after the restructure (reported in writing)

---

##### What they need

* Bulk void and resettle from a file
* Audit history of each bet
* Automation for repeat tasks

### Frontline Trader

FanDuel, UKI in-play football, others

Survey only (60% of respondents)

Prices and trades markets. Median 7 to 9 tools a day, with 23% using 10 or more.

**Tools:** Pricing and trading models, MPM, Springbox, Soccer UI, Excel, Slack

**New structure:** Pillar 1, Trading, in a sport pod.

##### What hurts

* Trading page in GTT Hub 'not fit for use'
* Soccer UI very slow in live play
* Manual settlement and manual prop price entry
* Constant interface redesigns in UKI

---

##### What they need

* One stop shop by sport
* Auto-settlement
* Saved workspace
* SGx visibility

### Trader building with AI

Across brands. 14 of 45 November respondents have built their own tool

Survey only

Uses ChatGPT, Codex or Cursor to build personal pricing tools and scrapers.

**Tools:** ChatGPT, Codex, Cursor, Claude, internal AI apps

**New structure:** Pillar 1 traders. AI enablement sits with Performance Excellence, and builds with Pricing Transformation.

##### What hurts

* Unvetted code and inconsistent pricing logic
* No central capture of what works
* Only 40% say documentation is easy to find (November)

---

##### What they need

* A reviewed internal tool library
* Governance now
* Documentation they can find

### Tennis Trader (Global Sports)

Tennis desk, with a Melbourne overnight team

Walkthrough

Trades tennis live and pre-match, one tournament type per trader. Also takes turns on a setup shift that builds tomorrow's schedule, fills the weekly tournament checklist and creates outrights.

**Tools:** Bet monitors (IAP portal), Tennis UI and Next Gen model, Global Alert Monitor, MPM, Global Fieldbook, feed consoles, Slack forms, Excel schedule and checklists

**New structure:** Pillar 1, Trading. The tennis team split from Global Sports about a year and a half ago. Not shown as its own pod on the chart. Confirm.

##### What hurts

* The alert monitor is shared with Global Sports (golf, rugby, esports) and the alarm is loud
* Building tomorrow's schedule takes about 4 hours and isn't always finished
* The weekly tournament checklist is copied by hand from the ATP and ITF sites
* Outrights take 20 to 30 minutes to create and 20 minutes a day to revise
* Monitors show only the last 15 minutes and are hard to learn

---

##### What they need

* Tennis-only alerts
* The Tennis UI as the schedule, not a spreadsheet
* A generated tournament checklist
* Clear monitor names and training for new starters

### Global Sports Trader (golf and MMA)

Global Sports desk, with a Melbourne overnight team

Walkthrough

Specialises in golf and MMA for about half the week, and covers two operational shifts the rest of the time: price management (monitors, alerts and price changes across feed providers) and sports proposition (market revision, outrights, fixtures, settlement requests and outages).

**Tools:** Global Bet Monitors, Global Alert Monitor, MPM, DA, Global Fieldbook, Liabilities Viewer, Error Logging Tool, in-house MMA and boxing models, provider tools (CTRL, a request form, Slack channels), Excel task list and price scraper, Slack workflows

**New structure:** Pillar 1, Trading (Global Sports). Not shown as its own pod on the chart. Confirm.

##### What hurts

* Setting up the monitors takes 15 to 20 minutes every morning
* Every feed provider changes a price a different way, at 60 to 80 changes a day
* No link from a monitor to the competitor price or the provider
* Re-timing about 40 golf markets by hand takes about an hour a shift
* Results for settlement requests are hunted across sources
* No view of what customers build in same-game parlays

---

##### What they need

* Right-click links from the monitor to the competitor price, the provider and MPM
* A one-click price management view
* 'Is off' and bulk times in MPM
* A same-game parlay monitor

### Racing Risk Specialist (UKI)

UKI racing desk, 7am risk shift

Walkthrough

Works the 7am racing risk shift: overnight handover, field books, RITA reviews, bet clearance for shops, double settlements, multi-keys, limits for big races, fraud flags and the end-of-day report.

**Tools:** Global Bet Monitors, Global Alert Monitor, Global Fieldbook, RITA, IRMA, Yoda, Destination Admin, OpenBet, Postman and GitHub, Slack, Excel

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* Removing a popular multi takes about 10 minutes per brand, through Postman and GitHub
* The end-of-day figures are pasted into Excel by hand
* Double-settlement alerts for high-confidence bets still pop up
* Fraud checks need Yoda, one account at a time

---

##### What they need

* Remove a popular multi across brands in one step
* An end-of-day report that builds itself
* Stop high-confidence bets from alerting

### Racing Compilation and Extra-Markets Trader (UKI)

UKI racing desk, two compilers (9 to 6 and 11 to 8)

Walkthrough

Prices tomorrow's races from scratch on a compilation shift, and creates price boosts, multis, specials and manual markets for Sky Bet and Paddy Power.

**Tools:** Racing UI and pricing database, Price Boost tool, betting opportunities tool, Excel specials templates, MPM, OpenBet

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* Paddy Power specials are built in Excel templates that crash a lot
* 50 races mean 50 price boosts, each unticked for each way by hand in OpenBet
* Rule 4 deductions are applied by hand in Sky OpenBet, up to 20 after a ground change

---

##### What they need

* A Paddy Power tool like the Sky Bet one
* Bulk boosts that untick each way automatically
* Automatic Rule 4 deductions

### UKI Central Risk Lead and Alert Builder

UKI Central risk, football and sports shifts

Walkthrough

Leads or works the UKI Central football and sports risk shifts: alerts, liability reviews, customer and price checks, suspensions, and the liability mail on busy football nights. Also builds and tunes anomaly detection alerts and liability rules.

**Tools:** Global Bet Monitors, Global Alert Monitor, Liabilities Hub, Anomaly Detection UI, GRAC, Global Fieldbook, Yoda, OpenBet, MPM, Postman and GitHub, Excel, Slack

**New structure:** Not covered by the August 2026 FanDuel chart. Confirm.

##### What hurts

* A double settlement alert fires into every desk, five alerts for one event
* The liabilities hub shows sizes only as an M or a K, ignores payout caps and can't filter small combinations
* The liability mail is pasted into Excel, with a rush before kick-off
* Popular bet builders are pulled through Postman and GitHub, by one person
* Alerts can't be duplicated or filtered by desk or channel

---

##### What they need

* Alerts that know their sport
* Readable, capped liability numbers with a bet-count filter
* A liability mail built from the tools
* An admin page for popular builders
* What-if forecasting for multis

06

Journey maps

## A shift, stage by stage

Ten mapped journeys. The CXO, tennis, Global Sports, UKI racing and UKI Central risk journeys follow their recordings. Red-tinted cells are where it hurts. Still unmapped: team leads, risk efficiency, International shift leads and the UKI overnight team.

3 min readFollow ten journeys stage by stage and see where the pain clusters.

**Scenario.** A typical pre-match to in-play shift, such as a Premier League Saturday.

Stage 1Shift start and handover

What they doCheck rota. Read overnight handover from Melbourne. Open Slack channels for price changes, fraud and escalations.

ToolsVerint, Slack

How it feels*Orienting: needs to know what happened overnight and what's already flagged.*

Pain pointHandover depends on what the overnight team chose to flag. No single source of truth.

Stage 2Monitor setup

What they doArrange monitors across two screens: football, retail, delay beaters, new customers, max bets, in-play, player props. Cross-check the alert queue.

ToolsBet monitors, alert inbox

How it feels*Methodical but reactive.*

Pain pointThe alert inbox forces every alert to be processed with no way to revisit it. Monitors support pattern scanning.

Stage 3Customer profiling

What they doSpot a notable or max bet. Open the customer in OpenBet. Check staking trends and cash-out rate in Looker, or Yoda for more detail. Decide a stake factor change.

ToolsOpenBet, Looker, Yoda

How it feels*Time-pressured. 'OpenBet gives enough info for most profiling needs.'*

Pain pointTwo or three tools per decision. Yoda is slower than Looker.

Stage 4Pricing discrepancy

What they doFlag to a colleague on the price-changes shift. They fix the price.

ToolsSlack, Soccer UI

How it feels*Dependent on someone else.*

Pain pointNo self-serve price correction, so a small delay window opens.

Stage 5Suspected fraud or bots

What they doPost suspect account IDs in the fraud Slack channel. Fraud team investigates. Wait for findings.

ToolsSlack, Threat Metrics (via fraud)

How it feels*Collaborative but asynchronous.*

Pain pointNo direct access to the investigation tool any more.

Stage 6Liability reporting (busy days)

What they doPull data from Slack into Excel. Compile and email a liability summary.

ToolsExcel, Slack

How it feels*Manual and repetitive.*

Pain pointFully manual with no automated pipeline.

Stage 7Shift end

What they doDocument open issues for the next shift or the Melbourne overnight team.

ToolsSlack

How it feels*Closing the loop.*

Pain pointSame handover dependency, in reverse.

#### Opportunity areas

* Unify the profiling view: bet history, staking trends and customer risk score
* Allow retrospective review and an audit trail on alerts, not only point-in-time action
* Automate the Excel liability report on high-volume days
* Give traders limited self-serve price correction for clear discrepancies

07

Task flows

## How the work actually gets done

From six walkthroughs: a FanDuel risk expert (NFL) and a FanDuel Trading Operations & Protection specialist, both on 16 October 2026, a tennis trader on 2 November 2026, a Global Sports trader on 3 November 2026, a UKI racing group on 5 November 2026, and a UKI Central risk group on 12 November 2026. Shaded notes mark friction.

4 min readTwenty-two step-by-step workflows with every friction point flagged.

**What already works.** Not everything hurts. The walkthroughs praised the bet management tool for fast copy and paste of market names, the Slack workflow forms that route settlement tickets to the right trading pod ('very user-friendly'), the new Incident Reporter (easier than the old macro), the newer automated settlement tool for bulk voids ('big developments'), and the risk team's customer notes, which give a reusable audit trail for training. The Fieldbook macro tool is still used two years after its author left, which says it fills a real need.

### Seen on screen: one settlement error, start to finish

Slack escalationBet ManagementMPMMSPM overrideSlack ticket formGlobal FieldbookExcel macroError Logging ToolOutlook email

Eight different tools, with Slack used twice, in a narrated walkthrough, so real shifts may run faster.

* **The browser is the home screen.** A bookmark bar of 16 or more links (MyApps, TOP, GTT, MSPM, DA, CO Hub, CXO Task Library, Radar, Confluence and more) sits above about 10 open tabs. There is no single entry point.
* **Slack is the workflow engine.** More than 25 channels in one sidebar section, with forms for escalations, settlement delays, incident intake and approvals.
* **Several tools are team-built.** The Incident Reporter (owned by Pricing Transformation) opens at a local address, the macro workbook was written by someone who left two years ago, and a Databricks query drives the delayed-event sweep.
* **More sign-ins appear mid-task.** The internal tools sign-in at about the 5-minute mark and a separate tennis data console login at about 37 minutes, on top of the verification prompts the specialist describes.

### Seen on screen: a tennis trader's day

Bet monitorsTennis UIAlert monitorFeed consoleSlack formsSchedule workbookHandover checklistTicket portalError Logging Tool

The tools one tennis trader moves through in a 79-minute session, on one wide screen.

* **Spreadsheets run the plan.** The day's schedule (about 700 matches), the setup checklist, the weekly handover checklist, the ticket tracker and the rota all live in Excel.
* **Two homes for the monitors.** Tennis still uses monitors on the old portal, which shows a banner saying it will be decommissioned as monitors move to GTT Hub. Global Fieldbook shows a similar banner.
* **Slack forms do the routing.** Brand queries, comms and customer profiling each have a form, and the form's fields decide who picks it up.
* **GTT Hub is a launcher for 24 apps** in five groups: Product Catalog, Risk & Trading, Racing, Global Sports and Other Apps. The Tennis UI sits in Global Sports.

### Seen on screen: the risk workstation

Bet monitorCustomer Risk UIGeoComplyAlert MonitorLiabilities HubLiability Engine toolAnomaly DetectionGRAC

The path a risk expert walked in a 68-minute session, on one ultrawide screen.

* **The monitor is already a launcher.** Its right-click menu has 19 entries: star bet, copy value, copy main fields, and 16 links into other tools (BMUI, kill switch, DA, MPM, MSPM, three Global Fieldbook views, customer nicknaming, customer dashboard, error logging, event history, Customer Risk UI, Betfair Exchange, GeoComply). Each link opens a separate tool.
* **The grid carries a lot, in colour.** About 20 columns per bet, with stake factor in red (restricted) or green (raised), liability group, bet counts and max-bet percentages.
* **Eight shortcuts sit in tab groups:** Comps, DA, KS (kill switch), GAM, GFB, GLM, CRUI and GeoComply.
* **Different homes.** GAM, the liabilities hub, anomaly detection, GRAC and MPM live in GTT Hub. The Liability Engine tool is a separate site.
* **Alert rules are code-like.** The anomaly editor takes query-style filters, a count threshold, a time window and an automation type such as market suspension, with a destination desk. That fits why few people create them.

**FanDuel risk expert.** The most frequent risk task. The goal is to take more business from good customers and restrict unprofitable ones, with the reason recorded for later.

Takes 2 to 4 minutes40 to 100+ times a day across the teamMore on NFL Sundays

1. Spot a customer on the bet monitor. Columns show stake factor, liability group (such as arbitrage, high risk, VIP, low risk, super whale) and how close the bet is to the customer's maximum. Stake factor cells are colour-coded: red for restricted, green for raised.

   Tool: Bet monitor
2. Open the customer in the Customer Risk UI, one of 16 tool links in the monitor's right-click menu. See stake factor, group, in-play delay setting, lifetime metrics, trading margin and predicted future margin.

   Tool: Customer Risk UI

   A separate tool and page, even though the bet came from the monitor.
3. Read existing customer notes, bet notes and any automated model changes, to avoid overriding a deliberate decision.

   Tool: Customer Risk UI
4. Check bet history. Before the event: what their expected value was at the moment of the bet. In play: how the price moved five seconds later. Are they hitting limits consistently, or is this one big bet? Has the account changed hands?

   Tool: Bet history, Risk Metrics
5. If still unsure, check location and devices, and whether a device is linked to accounts already restricted. GeoComply shows a map of where the account is used, its device history and a link graph of connected accounts.

   Tool: GeoComply, anti-fraud

   Harder customers take longer mainly because of extra tools, not the decision itself.
6. Change the stake factor along a fixed ladder (1, 2, 4, 8, 12 and so on), set the group, leave the in-play delay alone, apply to all states (the form has a column per state and an all-instances option), save.

   Tool: Customer Risk UI
7. Leave a note on the customer saying what changed and why. A bet note instead attaches a comment to one specific bet, with a link. Together they are the audit trail used for later review and training.

   Tool: Customer notes

#### Ideas raised

* Show profile, history and the next action inside the monitor row
* Right-click from a bet into the customer record (landed well where it exists)

### Other recurring operations tasks

Real-time approvals (Bet Protect Plus)

Approve promotion claims in real time, including customers in states where it isn't permitted (Massachusetts, Connecticut, Virginia). Confirm with trading, for example that a player was injured before halftime.

One approval was missed the night before the call. Only a few team members own it.

Large withdrawal review

Review withdrawals such as $25,000 for fraud signals, for example a big deposit placed on a near-certain outcome and withdrawn.

Handled by email and Salesforce. New to the team.

Unsettled market report (UMR)

Currently a SQL script, a Databricks query built with the data team, run by the team every two hours on a Slack reminder. A more automated version is expected. It flags genuinely overdue markets, 3 hours after the start, then the team checks provider sites. It caught an event with unknown players ('TBA') and over 1,000 bets, a possible regulatory issue.

Heavy logins on first use. The issue was raised manually.

Weekend retail clean-up

Each weekend, unbook low-grade soccer events in DA, one event type at a time, to keep the site uncluttered. An $81K error was partly traced to too much content.

Fully manual. Wish: auto-disable by time window and event grade, Friday to Sunday.

Massachusetts stake-factor notices

A regulator wants customers told when their stake factor changes. A Databricks app produces a CSV, which is posted to a comms channel.

'Gets forgotten a lot.' Wish: fully automated.

Stat-change resettlement

Box score scrapers flag NBA and NHL stat changes. Each means resettling several markets by hand.

Wish: a tool that resets all linked markets from the stat change and costs them.

Integrity alerts (IBA)

Investigate possible match-fixing reported by governing bodies: who backed it, past links, shared locations.

Team still being trained. Not shown in detail.

Parked-bet alerts

High-stake bets flagged for approval. Check timing against game start, prices, stake factor and profit and loss.

Only some bets come through (OpenBet, with a threshold for Evo). Arrives as an email with an awkward link, and opening it is a struggle on busy shifts.

NBA employee 7-day check

A reminder in the integrity channel asks the team to run a query on NBA employees' betting over the last 7 days. Results are posted with notes on accounts removed from the employees list and no longer stake-factored.

A weekly manual run. Not shown in detail.

Permitted-events checks (tennis)

Tennis has so many competitions that new ones may not be approved for some states, such as New York. The team checks every day.

Process still new to the team, run over Zoom. Not shown in detail.

Newly created tennis tournaments (reported)

New tennis tournaments are reviewed so they are only offered in the applicable states. Confirmed in writing by the specialist.

Reported, not observed.

Keeping test events off site (reported)

Over a weekend a number of test events were created, and it was the team's job to make sure they didn't appear on site.

Reported, not observed.

Launch preparation (reported)

The team is heavily involved in preparing launches, such as the recent college basketball launch. The specialist wasn't directly involved.

Reported, not observed.

Part 4 of 5

# Tools

What they use and how it feelsTool matrix

08

Tool matrix

## 89 tools, and what each one costs people

27 tools come from the risk tools matrix and 62 were added from the task walkthroughs. Search, filter by category or source, or click a column heading to sort. Status is the researcher's reading of the pain point noted: Friction, Working well, or No signal.

Friction: 42Working well: 26No signal: 21

2 min read89 tools: 42 with friction, 26 working well and 21 with no signal.

All categoriesAI toolAlertsAnalyticsAnalytics and reportingAutomationCommunicationCore platformCustomer riskData providerFraudLiability trackingMonitoringMonitoring and alertsPlatform migrationPricing fallbackReferenceReportingReporting and schedulingScheduling
All sourcesMatrixWalkthroughsBoth
Showing 8 of 89 tools, worst first

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Global Bet Monitor (GBM) Both | Friction | Monitoring | Operational risk trader, racing trader, team lead, FanDuel executive, tennis trader, Global Sports trader, UKI Central risk team | Real-time visual bet monitoring across configurable monitor sets per sport or shift. The FanDuel monitor colour-codes stake factor and limits and has a right-click menu of 16 tool links | High monitor count needed (up to 10 to 11 for racing) because there is no single consolidated view. Each of the 16 menu links opens a separate tool. Global Sports watches about 15 sports in one stream and spends 15 to 20 minutes a morning setting up its monitors. UKI racing praises the right-click link to Yoda. Tennis monitors show only the last 15 minutes of bets and still run on the old portal, which is being decommissioned as monitors move to GTT Hub |
| Global Alert Monitor (GAM) Both | Friction | Monitoring and alerts | Risk trader, racing trader, team lead, optimisation manager, FanDuel executive, International risk manager | Rule-based alerts for liability thresholds, anomalies, new accounts | Every alert must be actioned and can't be reviewed later. Less suited to experienced pattern scanning than monitors. External alerts land in one generic desk and have no direct links into the tools. Tennis shares one alert monitor with Global Sports and finds the alarm very loud. UKI racing says the double-settlement alerts 'used to be very painful' and are now much quieter |
| OpenBet Both | Friction | Core platform | Risk trader, racing trader, team lead, ops manager, FanDuel executive, efficiency specialist | Bet history, customer management, liability limits and alarms | Doesn't surface risk-relevant data (channel, post-bet price movement, related bets) in one place. Slow for high-bet-count accounts. UKI racing applies Rule 4 deductions by hand in Sky OpenBet, up to 20 after a ground change, and unticks each way on every price boost one by one |
| Looker Both | Friction | Analytics | Risk trader, racing trader, optimisation manager, International risk manager | Customer profiling dashboards: staking trends, cash-out %, sport mix | Being phased out for RITA in racing, so dual-running during the trial. UKI racing says RITA now carries the old Looker reports, so check whether the trial is over. UKI Central risk uses a special Looker table for current-day P&L in its liability mail |
| Yoda Both | Friction | Analytics | Risk trader, UKI racing risk specialist, UKI Central risk team | Customer information: personal details, deposits, IP and login data | Slower than Looker. UKI racing calls the right-click link from the global bet monitors to Yoda a big time saver. UKI Central risk adds quick links from Fieldbook through a browser extension |
| RITA Both | Friction | AI tool | Racing trader, optimisation manager, head of racing risk ops, UKI racing risk specialist | AI daily risk score (1 to 100) and account review narrative | Running in parallel with Looker during trial, creating duplicate effort. UKI racing now holds the top places for RITA actions and values it as a second opinion, though a new report can take a while |
| Global Fieldbook (GFB) Both | Friction | Liability tracking | Risk trader, racing trader, team lead, International risk manager, FanDuel executive, UKI Central risk team | Consolidated liability view across brands (Paddy Power, Betfair, Sky Bet) | Shows all Betfair accounts, not filtered by brand or region, so manual filtering. Used to cost errors. Tennis uses it to look back past the monitors' 15 minutes and for the Singles Net Loss report. Moving from the old portal to GTT Hub. Global Sports uses it about three times a week for build-up checks, but it shows no price changes. UKI racing checks single net loss and on-demand liability by selection. UKI Central risk calls it the most important tool, but it breaks or loads slowly when sorted by P&L |
| Global Liability Hub (GLH) Both | Friction | Liability tracking | Ops manager, FanDuel executive, head of risk ops, UKI Central risk team | Liability monitoring and threshold-triggered escalation (shown on screen as Global Liabilities Hub UI) | Unusable for racing (implausible figures such as £1.3 trillion), but working for FanDuel NFL, where the risk expert uses its Liabilities Viewer daily. Central to FanDuel escalation tracking. UKI Central risk: sizes show only as an M or a K, payouts ignore caps (trillions where a cap applies), small combinations can't be filtered out, and there is no what-if forecasting |

**Source.** Matrix means the tool is on the risk tools matrix, Walkthroughs means it was first seen in a task walkthrough, and Both means the walkthroughs add detail to a matrix tool. GTT Hub hosts GAM, the Global Liabilities Hub UI (GLHUI), Anomaly Detection (ADUI), GRAC and MPM. The GBP Liability Engine UI is a separate site. The GTT Hub app menu lists 24 apps in five groups: Product Catalog (7), Risk & Trading (9), Racing (3), Global Sports (3) and Other Apps (2). Eight more tools are named on the matrix page without any detail: Liability Guard (Sportsbet), PUMP, HAROLD, Shift Radar, Soccer UI, AMPS, Irma and RAMP (Bet Nacional). More walkthroughs are being added, and each one adds rows here.

Part 5 of 5

# Evidence

What to trust and what to checkEvidence and gaps

09

Evidence and gaps

## How much weight this can carry

Methodology notes, open questions, and what to check before presenting.

2 min readWhat you can trust, and what to check before presenting.

#### What this is based on

* Research hub overview, Risk and Trading.
* Risk journey maps, synthesised from 13 interviews.
* Bet monitor synthesis: 31 sessions with 30 people across FanDuel, UKI Central, UKI Racing, International and Sportsbet (March to April 2026).
* R&T user experience survey, 96 respondents, April 2026 (the first 96 of 99 rows; three responses from 8 July were left out on purpose).
* R&T user experience survey, November 2026 version, 45 respondents so far (10 to 24 November, still open). New and unvalidated; some questions differ from April.
* Workshops, 24 and 25 November 2026: 13 keep, fix and kill sheets, 12 sketches, 7 paper cockpits, six desks. Source: the presentation 'Design is how we listen'. Raw sheets held by the research owner.
* R&T redesign deck (August 2026), with the new org chart and team missions, and the risk tools matrix.
* Who was in the walkthroughs: risk (FanDuel, NFL), 1 person, 7 tasks; operations (FanDuel), 1 person, 8 tasks; tennis, 1 person, 15 tasks; Global Sports (golf and MMA), 1 person, 14 tasks; UKI racing, 3 people, 19 tasks; UKI Central risk, 3 people, 14 tasks. In all, 10 people and 486 minutes.
* Each rated task also has a service blueprint (steps, products, backstage, pains and opportunities by step) in the Service blueprints file. Pains and opportunities are placed on the step where they fit best, by the researcher.
* Task walkthrough recordings: six with transcripts (two on 16 October, one each on 2, 3, 5 and 12 November 2026), with more being added.
* Zoom recording of the risk walkthrough: 68 minutes of ultrawide shared-screen video, sampled about once a minute with key screens read closely, plus a second transcript.
* Zoom recording of the ops walkthrough: 84 minutes of shared-screen video, sampled about once a minute with key screens read closely, plus a second transcript.

#### Methodology notes

* Interview pages are AI-generated summaries, not transcripts. Quotes marked 'interview note' are the summariser's wording. Check against recordings before showing senior stakeholders.
* Walkthrough quotes come from automatic transcripts, which contain mis-hearings.
* April survey mix, coded from free-text labels: about 54% FanDuel (up to 67% counting 12 responses with no brand named), 17% UKI, 11% International, Global Sports and Group functions, 5% Sportsbet. November mix: 11% FanDuel, 36% UKI, 24% Sportsbet, 27% International, Global and Group. November groups are small (UKI 16, Sportsbet 11, International and Global 12, FanDuel 5, 3 respondents in Brazil). Division-level claims are weaker than headline ones. The earlier '60% FanDuel and 19% UKI' could not be traced to the survey file and is no longer used.
* The earlier AI adoption split by brand is not used: the coding of the April free text could not be found. The November survey asks a different question (who built or set up their own tool): 14 of 45 have, 22 more would like to, 9 do not plan to. Many of those tools are browser extensions or scripts, not AI. The two questions cannot be compared.
* Figures are observations. Readings such as 'the tool is badly designed' are interpretation.
* For CXO, the operations walkthrough and its screen recording are the only source.
* Operations replied in writing to the task list. It was 'broadly right', and the reply added compliance work, confirmed the Incident Reporter's owner and role, confirmed the UMR as a SQL script, and said request-driven work can't be given a frequency. The additions are reported, not observed.
* The UKI Central risk session was a group of three. The alert monitor was empty, so its workflow was described, not shown. One person said the racing desk lets alerts back up, while the racing walkthrough said its double-settlement alert has become much quieter. Both views are recorded.
* The UKI racing session was a group of three, so voices overlap and the transcript has gaps where people talked over one another. The popular multi removal was described, not shown, because the tool would not load.
* The Global Sports session covers one trader who specialises in golf and MMA and covers two operational shifts. Other Global Sports traders, and the sports not shown (rugby, table tennis, esports, cycling), may differ. The trader was not on a price management shift that day, so a few steps were described rather than done.
* The tennis session covers one trader, three years in the team, who often takes the setup shift. Other tennis traders, and the other global sports, may differ.
* Task counts depend on how finely each session was split into tasks, so 'x of y tasks' is a guide, not a rate. Compare desks with care. The ratings are one person's judgement.
* Weighting: FanDuel is 2 of the 10 walkthrough participants but about 54% to 67% of April survey respondents (11% of November), and the two UKI desks are 6 of 10 against 17% of April respondents (36% of November). Findings that come mostly from UKI, such as brand-by-brand work, may weigh less on other desks.
* November survey: anonymous, so we cannot tell whether the same people answered both waves. Still open, so numbers will change. Verdicts such as 'likely worse' come from a simple two-share comparison, unweighted, and about one in eighteen may be a false alarm. Time figures are stated, not measured.
* Workshops: drawn, not tested. Thirteen sheets from six desks, heavy on FanDuel and tennis. The trust gap reads from handwriting on a few canvases. What remote participants wanted was not captured.
* The video review covers the shared screen only. Moments between samples were not seen. The gallery video, which shows faces, was not analysed, so nothing here rests on facial expression or tone.
* Severity ratings (Critical, High, Watch), tool statuses and the reach and impact matrix are the researcher's judgement, not research findings. Green, amber and red bands on survey scores use fixed thresholds (70 and 40).

#### Questions for further research

* How long do key tasks take, and how many alerts per shift? There is no usage data yet. Strategic Insights, the single source of truth for trading performance, is the likely place to ask.
* Do UKI racing and UKI Central risk see the alert monitor the same way? Ask both.
* When will UKI Central risk move into the new platform, and will the Fieldbook bet view be there?
* How will UKI racing's work change after the move to the new tools? Walk through the same tasks before and after.
* Is the Looker-to-RITA trial over for racing? UKI racing describes RITA as in use and carrying the old Looker reports.
* How often is a golf tournament shortened, and who detects it? A cut from four rounds to three had no detection, and brands void by hand.
* Can the monitors carry right-click links to the competitor price and the provider? Ask R&T Product how feasible this is.
* Do rugby, table tennis, esports and cycling work the same way? Tennis, golf and MMA are covered. The rest of Global Sports is not.
* Is the Tennis UI the right home for the daily schedule and the weekly checklist? Ask the Tennis Next Gen team.
* Live shadowing: two senior NFL traders (Dublin and US) were offered, and a Dublin visit is being planned. Other teams still have to go through the same walkthrough exercise.
* What do real monitor layouts look like? Screen-shares were recommended, not captured.
* What does each division need? Sportsbet and International are thin, and only one UKI Central trader was interviewed.
* Has the move to sport pods changed who claims and handles liability alerts, and who answers a flood of sharp bets?
* Where is the Incident Reporter hosted, and who supports it? Its owner is confirmed (Pricing Transformation), and it will be the operations team's main point of contact.
* How do the compliance tasks work step by step (test events, new tennis tournaments by state, launches), and how often? The specialist is new to them, so ask a colleague who runs them.
* Why does the alert-only model fail experienced traders, and could a hybrid work for newer ones?
* Which of the 62 tools added from the walkthroughs matter most? More walkthroughs are due this week and will add more.
* Who notices when automation is wrong? The workshop left this blank on all 7 canvases. Test it with a prototype before building recommendations 5 and 6.
* What do the self-built tools do, and which should become shared? 14 of 45 November respondents have built one. The free text is not yet coded.
* Is 'frontline traders, 60% of survey' a role share? The April file, coded by title, gives about 79% trader titles (including senior and specialist) and 17% managers, leads and heads. Whoever coded the segment sizes can confirm. Not changed in this edition.
* How were the earlier April brand split and AI adoption split coded? Neither can be traced to the survey file. Nobody is known to hold the coding.
* Did the early-November move to new platforms lower ease of use? The timing matches, but it is untested. Compare with the rollout dates.
* Brazil: 3 November respondents, no interviews or walkthroughs. Who is the right trading or risk lead there to host a walkthrough? Role to confirm.

#### Check before you present

* The August 2026 redesign puts risk and trading together inside sport pods. On 16 October the risk expert said the change was still weeks away. Confirm what has landed before presenting.
* Escalation thresholds differ by source: $50M, $100M, $150M alert levels in the walkthrough; $50M, $500M, $750M in the SDM journey. Confirm which tool or desk each applies to.
* UKI Central risk began Batch 1 testing in the new platform in the week of 9 November, with no real customers yet.
* UKI racing starts testing the new GBP tools on Monday 9 November, so what the walkthrough shows is how they work today.
* Monitors and Fieldbook were moving from the old portal to GTT Hub on 2 November, so screens and access differ between people.
* The new structure comes from an internal deck marked Private & Confidential. Team and role names are used here. Individual names and email lists are not.
* Tool names from transcripts may be misspelled.

**Review status.** Headline figures were checked against the survey report, the interview synthesis and the tool matrix. Tool names were checked on screen in the recordings. For CXO, the operations walkthrough and its screen recording are the only source. Team names and ownership follow the August 2026 R&T redesign deck. Corrected in this edition: the Liability Hub is unusable for racing only, the historical-data gauge is a derived figure, one mis-heard quote, names removed, and several colours darkened for readability.

FLUTTER

GLOBAL SPORTSBOOK & TRADING

## THANK YOU

---

Questions?

Research owner · Product Designer


GST Product Design · ResearchPrepared 2 November 2026. Figures are quoted as the sources give them.

**Full report**Starting point

Tip: press J or K
