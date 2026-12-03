# 2026 Task Analysis (full text)

> Machine conversion of the original HTML, content not rewritten. Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml).

FLUTTER

GLOBAL SPORTSBOOK & TRADING

# 2026 RESEARCH REPORT TASK ANALYSIS

---

Seventy-seven tasks from six recorded walkthroughs, and four more reported in writing. What people do, in what order, with which tools, and where it hurts.

SpotDecideEscalateFixRecord

GST Product Design · ResearchNovember 2026

Contents

## What is inside, and how to read it

Four parts, ten sections. Every line is a link. Each section opens with a one-line takeaway and a read time, and has a Contents link back here.

Part 1**Overview**What the tasks look likepp. 3-6

**Summary**What the tasks look like, in eleven findings.2 min3**The task landscape**Seventy-seven tasks in seven kinds of work, each rated for friction.1 min5

Part 2**Task by task**How long, how often, and each task on a cardpp. 7-50

**Time and frequency**How long tasks take and how often they come.1 min7**Task profiles**Each task on one card: goal, steps, rules, friction and opportunity.40 min9

Part 3**Across the tasks**Patterns, strengths and what to changepp. 51-66

**Across the tasks**Tools, owners, handoffs, rules of thumb and recurring friction.6 min51**What already works**The parts of the work that go well.1 min63**Opportunities by task**Thirty-eight opportunities with the tasks, evidence and owners behind them.3 min64

Part 4**Evidence and next steps**What this rests on and what is still openpp. 67-74

**What we studied**Six recorded sessions, and how far each can be trusted.1 min67**Open questions and next steps**What we still don't know.1 min69**Appendix**All tools seen, tasks reported in writing and a short glossary.5 min70

### Short on time? Pick a route

#### In five minutes

6 min

Summary**p. 3**The task landscape**p. 5**Opportunities by task**p. 64**

#### To redesign a task

47 min

The task landscape**p. 5**Task profiles**p. 9**Across the tasks**p. 51**

#### To check the evidence

7 min

What we studied**p. 67**Time and frequency**p. 7**Appendix**p. 70**

Colour key: red is high friction, amber some friction, green smooth. Task codes: R is from the risk session, O from the operations session, T from the tennis session, G from the Global Sports session, U from the UKI racing session, K from the UKI Central risk session.

01

Part 1 of 4

# Overview

What the tasks look like

Contents

Summary

## Summary

2 min readTasks are chains across tools, held together by Slack, spreadsheets and experts who know the rules.

Most of this work is a chain of small decisions that cross several tools. Slack holds the chain together, spreadsheets hold what the tools don't, and people who know the rules do the rest.

**77**

#### tasks analysed

Seven from the risk session, eight from operations, fifteen from tennis and fourteen from Global Sports, nineteen from UKI racing and fourteen from UKI Central risk. Four more were reported in writing and are not rated.

**486**

#### minutes of recording

68 on the risk side, 84 on operations, 79 on tennis, 91 on Global Sports, 76 on UKI racing and 88 on UKI Central risk. Transcripts and screen share.

**18**

#### tasks with high friction

31 more have some friction, and 28 run smoothly.

### Eleven findings

#### 1. Every task ends in more tools than it starts in

A task touches about 2.9 tools on average, and the busiest touch 5. IDs and names are carried between them by hand.

#### 2. The expertise is rules, not screens

Decisions follow clear thresholds: stake factor ladders, liability levels, severity bands, service levels. 60 rules of thumb are written down in this report. A tool can hold them.

#### 3. Eighteen tasks carry the most friction

Liability alerts (R4), fixing and costing errors (O3, O4), weekend routines (O8); in tennis the alert monitor (T5), the daily schedule (T10), the weekly checklist (T12) and outrights (T13); in Global Sports cutting prices across providers (G3), re-timing golf markets (G5), settlement requests (G8) and same-game parlay builds (G13); in UKI racing removing a popular multi (U7), Rule 4 deductions (U15) and Paddy Power specials in Excel (U18); and in UKI Central risk the liabilities review (K2), removing a popular bet builder (K9) and the liability mail (K11).

#### 4. Work is handed over all day, mostly in Slack

We found 33 handoffs. Intake, forms, reminders and approvals all run there, and ownership is often just an emoji.

#### 5. Team-built tools fill the gaps

The Incident Reporter, Excel workbooks and Databricks checks are useful, and some depend on one person or one machine.

#### 6. Rare, costly cases have no tool

Undoing a dead heat, a one-sided void, and voiding combined bets in bulk. They come up rarely and cost a lot when they do.

#### 7. Spreadsheets hold what the tools don't

Tennis plans its day, week and tickets in Excel: about 700 matches a day, and about 4 hours to build tomorrow's schedule. The Tennis UI already holds much of it.

#### 8. Alerts are shared across unrelated sports

Tennis shares one alert monitor with golf, rugby and esports, risk opens each alert to see the sport, and at Global Sports one person claims every alert within about 30 seconds. Two sessions asked for the same fix.

#### 9. Every provider is a different way to change a price

Global Sports works across at least six providers. BetRadar prices are changed in an app, BetGenius needs a request form (4 to 5 minutes at best), and DL and SIS need a Slack message. At 60 to 80 changes a day, finding the route adds up.

#### 10. In UKI racing every brand is a separate job

Removing a popular multi takes about 10 minutes per brand. Each way is unticked boost by boost in OpenBet. Paddy Power specials sit in Excel templates that crash. Where the new tools have landed, people say so.

#### 11. Screens are hard to read at a glance, and some numbers mislead

UKI Central risk shows size only with an M or a K, can't filter out small combinations, and sees payouts of trillions where caps apply. The team built a browser extension to compensate. The same team pulls popular builders with Postman and GitHub, as UKI racing does for multis.

**What to do first.** Show key customer data inline, put the combined-bet ID on demand, drive voids and resettlements from a file, give each sport its own alerts, link monitors to the competitor price and the provider, and move the tennis schedule out of Excel. Those touch the most tasks, with the clearest evidence (page 64). Operations also calls compliance filtering critical, but it has not been observed yet, so shadow it early.

02

Contents

Landscape

## The task landscape

1 min readSeventy-seven tasks in seven kinds of work. Eighteen have high friction.

#### Watch and detect

Spot something that needs attention

**R1** Watch live bets for bad prices and customers**O6** Sweep for delayed events and display errors**T1** Watch the tennis bet monitors**T3** Check the server at the start of a match**T5** Watch the alert monitor for price and late-start alerts**T6** Investigate a suspended or stuck match**G2** Watch the monitors and claim alerts**G11** Check price history in DA**G13** Watch same-game parlay builds**U2** Interrogate field books for early market movers**U12** Respond to racing and running-up alerts**K1** Work the alert monitor for external alerts**K2** Review the day's football liabilities in the liabilities hub**K13** Find out who changed something

#### Decide and act

Change a limit, a price or a market

**R2** Review a customer and change their stake factor**R4** Handle a liability alert**R6** Respond to a flood of sharp bets**T2** Cut and manage live prices**T4** Match prices to competitors and sweep the sites**G3** Cut prices across feed providers**G4** Cut in-house model prices**U6** Prepare for dangerous horses: NAGME alerts, each-way mails and multi-keys**U7** Remove a popular multi from the sites**U8** Raise limits and liability for big races**U13** Trade live races and watch the monitors**K8** Slow liability growth on one multi**K9** Remove a popular bet builder from the module**K10** Unfeature a requested bet**K12** Change limits and bet delays on a market template**K14** Suspend a market in an emergency

#### Communicate and escalate

Tell the people who must know or act

**R5** Tell leadership about a large liability**O2** Escalate to the right trading team**T7** Answer brand queries**T8** Profile a suspicious customer**T9** Raise an integrity concern**T14** Raise and chase feed tickets**G8** Answer brand queries and settlement requests**G10** Profile warm customers**U9** Review retail customers, nicknames and fraud flags

#### Fix and settle

Correct what went wrong

**O1** Investigate a settlement query**O3** Fix and resettle a settlement error**G12** Handle a provider outage**U15** Apply Rule 4 deductions**K5** Respond to an automatic suspension**K7** Review every bet on a pricing error

#### Document and report

Leave a record for others and for regulators

**O4** Document and cost a settlement error**O5** Record known results and late bets**T12** Fill the weekly tournament checklist**T15** Log an error report**G9** Log an error and warn brands**G14** Hand over between shifts**U11** Run and send the end-of-day report**K11** Send the liability mail

#### Review and approve

Check a request or a pattern

**R3** Verify an account's location and devices**O7** Approve and review requests**U3** Review RITA risk reports, watchlists and accounts**U4** Run bet clearance for retail shops and phones**U5** Review double settlements over the payout threshold**K6** Review a customer from the bet monitor

#### Routine and scheduled

Repeating work on a clock

**R7** Create or tune an alert rule**O8** Routine and weekend tasks**T10** Build the daily tennis schedule**T11** Assign matches and plan the rota**T13** Create and revise outrights**G1** Set up the price management monitors**G5** Re-set and re-time feed-driven golf markets**G6** Set up and revise outrights**G7** Set up fixtures for MMA and boxing**U1** Start the shift: handover, payout checks, arbs and the greyhound model**U10** Manage bad each-way and extra-place races**U14** Manage over-round targets**U16** Compile tomorrow's races**U17** Create Sky Bet price boosts and multis**U18** Create Paddy Power racing specials in Excel**U19** Create manual markets in MPM**K3** Create and tune liability rules**K4** Create and tune anomaly detection alerts

High frictionSome frictionSmoothR tasks come from the risk session, O tasks from the operations session.

**Reading the map.** Friction is highest where a task depends on workarounds, hand-built spreadsheets or has no tool: R4, O3, O4, O8, T5, T10, T12, T13, G3, G5, G8, G13, U7, U15, U18, K2, K9 and K11. It is lowest where automation or a good form already does the work: R3, R6, O2, T2, T7, T8, T9, T15, G4, G7, G10, G14, U1, U3, U4, U6, U8, U12, U13, U16, U19, K3, K6, K8, K10, K12, K13 and K14.

03

Part 2 of 4

# Task by task

How long, how often, and each task on a card

Contents

Time

## Time and frequency

1 min readA change is quick. A late-bet report or a schedule is long. The volume is what adds up.

Only some tasks were timed by the participants. These are the ones with a number attached.

### How long tasks take

**R2** Change a stake factor

2 to 4 min

**R4** Build a combined-bet ID (workaround)

4 to 5 min

**O1** Investigate a simple settlement query

5 to 10 min

**O4** Document one settlement error

5 to 10 min

**O5** Record known results and late bets

about 30 min

**T13** Create an outright

20 to 30 min

**T13** Revise outrights after play

about 20 min

**G1** Set up the price monitors each morning

15 to 20 min

**G5** Re-time one golf tournament's markets

about 20 min

**G3** BetGenius price change (provider)

4 to 5 min

**U7** Remove a popular multi from one brand

about 10 min

**U11** Run and send the end-of-day report

about 10 min

**U17** Create Sky Bet boosts and multis

5 to 10 min

0102030 min

### How often they come, and how much

**40 to 100+**stake factor changes a day, as a team (R2)

**200 to 300**alerts a day, more on weekends (R4)

**every 10 to 20 min**an escalation on a busier day (O1)

**every 2 hours**a sweep for overdue markets (O6)

**about 700**tennis matches a day in the schedule (T10)

**about 4 hours**to build tomorrow's tennis schedule (T10)

**about 5 min**service level to pick up a brand query (T7)

**8 or 9**tennis matches traded at once (T1)

**60 to 80**price changes a day across feed providers (G3)

**15 to 20 min**to set up the price monitors each morning (G1)

**about 1 hour**a shift to re-time golf markets for three tournaments (G5)

**4 to 7**resettlements a day, about 10 on a busy day (G8)

**about 10 min**per brand to remove a popular multi (U7)

**up to 20**Rule 4 deductions after a ground change (U15)

**8 to 12**Sky Bet multis created on a typical day (U17)

**about 3 hours**a week saved by the extra-place bots (U10)

**5 for 1**alerts raised for every double settlement (K1)

**30 to 40**anomaly detection alerts live at any time (K4)

**half a day**to build a brand new alert (K4)

**1 to 4**liability mails on a busy football day (K11)

A single stake factor change is quick, but at 40 to 100+ a day the two to four minutes add up to several hours of team time. The 30 minutes for late bets is rare and heavy. In tennis, the heaviest load is not one task but the daily schedule, at about four hours. That is why file-driven voids and a schedule inside the Tennis UI ranked high. In Global Sports the load is a stream: 60 to 80 price changes a day, each through a different provider route.

04

Contents

Profiles

## Task profiles

40 min readOne card per task, with the rules the experts follow and where it hurts.

Risk tasks first (R), then operations (O), then tennis (T), Global Sports (G), UKI racing (U) and UKI Central risk (K). Each task also has a service blueprint in the Service blueprints file. Rules of thumb are what the experts told us. Friction and opportunities are drawn from what was seen.

RiskR1R2R3R4R5R6R7

OperationsO1O2O3O4O5O6O7O8

TennisT1T2T3T4T5T6T7T8T9T10T11T12T13T14T15

Global SportsG1G2G3G4G5G6G7G8G9G10G11G12G13G14

UKI racingU1U2U3U4U5U6U7U8U9U10U11U12U13U14U15U16U17U18U19

UKI CentralK1K2K3K4K5K6K7K8K9K10K11K12K13K14

Left border: red is high friction, amber some friction, green smooth.

### Risk tasks (R), FanDuel risk expert

R1

### Watch live bets for bad prices and customers

Watch and detect · Risk expert (FanDuel)

Some frictionRisk recording and transcript

Goal
:   Be first to spot a bad price, a bet that shouldn't be coming through, or a customer worth profiling, and fix it fast.

Trigger
:   Always on. Bets appear within milliseconds. Weekends and NFL Sundays are busiest, early mornings (5:30am in New York) are quiet.

Time and frequency
:   Continuous. The monitor and the alert inbox stay in view all shift. Other tools sit in tabs.

Tools
:   Bet monitorSlack

##### Rules of thumb

* A VIP or low-risk customer near their limit is a poor experience and leaves money on the table, so consider raising their stake factor.
* Restricted business coming through in red can mean the price needs moving, so tell trading.
* Nicknames mark notable customers, for example people good at catching pricing errors.

##### Steps

1. Scan the grid: state, bet type, customer ID, nickname, stake factor, liability group, bet count, share of max bet, stake, market, time to off.
2. Look for restricted customers (stake factor in red), VIPs or low-risk customers close to their limit, and anything priced oddly.
3. Choose a response: tell trading about a pricing problem, profile the customer (task R2), or raise an alert.

##### Where it hurts

* The right-click menu has 16 links to other tools, and each opens a separate tool.
* About 20 columns per bet on a dense grid, sometimes on one screen when working remotely.

##### What works

* Colour coding of stake factor and limits.
* Trading uses the same monitors, so risk doesn't have to pass on every bet.

##### Opportunity

* Show the key customer data inline and keep the links for depth.

R2

### Review a customer and change their stake factor

Decide and act · Risk expert (FanDuel)

Some frictionRisk recording and transcript

Goal
:   Take more business from good customers and restrict unprofitable ones, with the reason recorded for later.

Trigger
:   A customer stands out on the monitor: restricted, VIP near their limit, or a bet that looks wrong.

Time and frequency
:   2 to 4 minutes, longer for tricky customers. The team does 40 to 100+ a day, more on NFL Sundays.

Tools
:   Bet monitorCustomer Risk UIGeoComply (if unsure)

##### Rules of thumb

* Never raise a limit on one bet. Look for consistent limit-hitting.
* Before the event: what was the expected value at the moment of the bet? In play: how far did the price move five seconds later?
* A sudden jump in average stake, or a long gap before a bet, suggests the account changed hands.
* Apply a change to all states unless something exceptional applies.

> we wouldn't just increase limits just based off one betRisk walkthrough

##### Steps

1. Right-click the bet and open the customer in the Customer Risk UI.
2. Read the current stake factor, liability group, in-play delay (BIR) factor, lifetime metrics, trading margin and predicted future margin.
3. Read customer notes, bet notes and any automated model notes, so a deliberate decision isn't overridden.
4. Check bet history: is the customer near their limit often, or was this one big bet? Has the account changed hands?
5. If still unsure, check location and devices in GeoComply (task R3).
6. Change the stake factor along the ladder (1, 2, 4, 8, 12 and so on), set the liability group, leave the in-play delay alone, apply to all states, save.
7. Leave a customer note saying what changed and why.

##### Where it hurts

* The customer page is a separate tool even though the bet came from the monitor.
* Harder customers take longer mainly because of extra tools and history to check.
* Customer and bet notes are the only audit trail.

##### What works

* Notes give a reusable record for feedback and training.
* The fixed ladder keeps decisions simple and consistent.

##### Opportunity

* Bring the profile and history into the monitor row.
* Guide the standard checks so they are quicker to run.

R3

### Verify an account's location and devices

Review and approve · Risk expert (FanDuel)

SmoothRisk recording and transcript

Goal
:   Confirm an account hasn't changed hands or isn't linked to accounts already restricted, when the stake factor decision is unclear.

Trigger
:   A customer decision that betting history alone can't settle.

Time and frequency
:   A few minutes, as part of task R2.

Tools
:   GeoComplyCustomer Risk UI

##### Rules of thumb

* A move of a few hours away, or new devices, is not a reason alone, but adds to the picture.
* A device linked to an account that is already restricted makes the decision much quicker.

##### Steps

1. Enter the customer ID in GeoComply.
2. Look at where the account is used over the last year, on a map.
3. Look at device history: new phones or laptops, and when each was first and last seen.
4. Open anti-fraud to see accounts linked to a device.
5. Check whether any linked account is already stake-factored.

##### Where it hurts

* A separate site, with the customer ID entered again by hand.

##### What works

* Shows location, devices and links in one place. Cuts the need for a bet sample on new accounts.

##### Opportunity

* Surface 'linked to a restricted account' as a flag on the customer page.

R4

### Handle a liability alert

Decide and act · Risk expert (FanDuel), with trading

High frictionRisk recording and transcript

Goal
:   Keep exposure under the agreed ceiling of $350M without suspending markets, and make sure leadership is never surprised.

Trigger
:   An alert in the alert inbox at $50M, $100M or $150M on a combination of bets. The next alert comes at $250M and suspension at $350M.

Time and frequency
:   200 to 300 alerts a day in total, more on weekends. The target is time to claim, not time to finish.

Tools
:   Alert inbox (GAM)Liabilities HubLiability Engine toolSlackChatGPT (workaround)

##### Rules of thumb

* Avoid suspending content, because it is a poor customer experience.
* A max stake of $1 is a strong step, used to stay under $350M for as long as possible.
* Both the max stake and a suspension cover only that exact combination. Add one more leg and it becomes a new one.
* Going above $350M needs agreement from leadership.

> I think it would just be really handy to just have every single Parley ID available to us. On demandRisk walkthrough

##### Steps

1. Claim the alert. Anyone can. Every alert needs a comment.
2. Open the Liabilities Hub to see the biggest liabilities by bet type and check pricing.
3. Find the combined-bet ID: only in Liability Engine alerts, or a Slack channel for combinations over $50M. Otherwise build it in a ChatGPT prompt from every selection ID.
4. Tell trading, who check prices and adjust them. Lower prices need bigger stakes to grow the liability.
5. If needed, set a max stake (for example $1) on that exact combination and raise the next alert and suspension levels in the Liability Engine tool.
6. Tell leadership (task R5).
7. Comment on the alert (for example 'liability escalated'), mark it helpful or not, and save.

##### Where it hurts

* The combined-bet ID isn't available on demand. The workaround takes 4 to 5 minutes.
* All external alerts land in one generic desk, so people open each one to see the sport.
* External alerts have no direct links into the tools, apart from one link to MPM.
* Claiming an alert outside your own sport needs a Slack heads-up.
* The Liability Engine tool sits on a separate site.

##### What works

* The Liabilities Hub is a self-serve view that needs no alert.
* Comments and thumbs on alerts feed back into tuning the rules.

##### Opportunity

* Show the combined-bet ID on demand in the hub and monitors.
* Route alerts to sport desks and link each one into the right tool.

R5

### Tell leadership about a large liability

Communicate and escalate · Risk expert (FanDuel)

Some frictionRisk recording and transcript

Goal
:   Make sure leadership knows about large exposure before it pays out, with the numbers they need.

Trigger
:   A liability alert at the thresholds above. An example shown was an email sent when a combination reached $100M, about 24 hours earlier.

Time and frequency
:   Part of the alert response. Done each time a threshold is reached.

Tools
:   EmailSlack

##### Rules of thumb

* Leaders especially want the true price and expected margin once exposure reaches $200M to $250M.
* The worst outcome is leadership waking up to a loss they didn't know about.

##### Steps

1. Write an email, or a Slack message to a leader, naming the exact combination.
2. Include the number of bets, the amount taken, the current odds, the true price and the expected margin.
3. Make sure the right leaders have seen it.

##### Where it hurts

* Fully manual. The data is gathered from several screens by hand.

##### What works

* A clear, repeatable message format that leaders recognise.

##### Opportunity

* Draft the message automatically from the alert and the hub.

R6

### Respond to a flood of sharp bets

Decide and act · Risk and trading, with automation

SmoothRisk recording and transcript

Goal
:   Stop a flood of bets from known sharp accounts before it costs money.

Trigger
:   A tip group releases an NFL prop. Sharp accounts bet within 5 to 10 seconds.

Time and frequency
:   Seconds for the automation. A few minutes for the follow-up.

Tools
:   Bet monitorAnomaly DetectionGRACAlert inbox (GAM)Slack

##### Rules of thumb

* The rule fires when multiple accounts carrying a given nickname bet within a short window.

##### Steps

1. Several nicknamed sharp accounts bet within a short window.
2. Anomaly Detection raises an alert, and GRAC suspends the market automatically.
3. Two alerts arrive in the alert inbox: the original, and one confirming the suspension. Both go to the generic risk desk.
4. Trading adjusts the price.
5. Risk opens GRAC and reverses the mitigation action. Reopening only in the market tool would leave GRAC thinking the market is still suspended, so it would not trigger again.

##### Where it hurts

* The reversal step is easy to get wrong and adds a manual task after every event.
* Both alerts land in the generic desk.

##### What works

* On an NBA tip line before GRAC existed, about 200 bets arrived in 5 to 6 seconds. With GRAC, about 5 to 6.
* Nobody could react that fast by hand.

##### Opportunity

* Automate or prompt the reversal once trading has repriced.

R7

### Create or tune an alert rule

Routine and scheduled · Rule owner and risk experts with build access

Some frictionRisk recording and transcript

Goal
:   Catch a pattern seen in real time without flooding people with noise.

Trigger
:   A pricing error or an odd pattern spotted on the monitors.

Time and frequency
:   Reactive, then back-tested. Releasing a rule goes through one designated owner.

Tools
:   Anomaly DetectionBet monitor

##### Rules of thumb

* An alert firing every 5 to 10 minutes is not detecting anomalies, and people stop taking them seriously.

##### Steps

1. Notice something on the monitors or a pricing error.
2. Draft a rule: name, brand, data source, pattern template, automation type (such as market suspension), destination desk, Slack channels, time sensitivity, window, silencing period, alert text.
3. Write the filter logic in query style and a count threshold (for example, at least two distinct customers).
4. Back-test it for effectiveness and alert volume.
5. Send it to the owner to turn on.

##### Where it hurts

* Creating a rule means writing query-style logic.
* Access is restricted to a few people, and everything goes through one owner.
* Criteria are trial and error until back-tested.

##### What works

* Back-testing before release keeps noise low.

##### Opportunity

* A guided rule builder to open safe self-serve creation to more people.

### Operations tasks (O), Trading Operations & Protection

O1

### Investigate a settlement query

Fix and settle · Trading Operations & Protection specialist (legacy CXO)

Some frictionOps recording and transcript

Goal
:   Resolve customer escalations that customer service can't, deciding whether a market is late, wrongly settled or fine.

Trigger
:   An escalation in the customer service leaders' channel, usually posted through a Slack form.

Time and frequency
:   5 to 10 minutes for a simple case. An escalation arrives every 10 to 20 minutes on a busier day, and 2 to 3 queries can run at once.

Tools
:   SlackBet ManagementMPMResults websites

##### Rules of thumb

* If the game is finished and the market is still open, escalate without deep investigation, in the interest of time.
* A dispute gets more research before it goes to trading.

##### Steps

1. Take ownership with an emoji reaction.
2. Check wager status and settlement time in Bet Management and copy the ramp ID.
3. Open MPM first. The back end can show a market settled while the customer side is still open.
4. Check the start time and, if needed, the official results website.
5. For a dispute, compare what was settled with what the customer backed.
6. Decide: reply to the customer, escalate to trading (task O2), or treat it as an error (tasks O3 and O4).

##### Where it hurts

* The bet tool has no winners and losers per market, which the old platform had.
* The MPM page doesn't show when the market was settled, which means a trip to DA.
* The bet tool has no VIP flag.
* Ownership of a query is shown only by an emoji.

##### What works

* Bet Management is 'quite handy to get details up very quickly', especially for copying market names.
* Slack forms give the team a standard intake.

##### Opportunity

* Show winners and losers per market, settlement time and VIP status where the team already works.

O2

### Escalate to the right trading team

Communicate and escalate · Trading Operations & Protection specialist (legacy CXO)

SmoothOps recording and transcript

Goal
:   Get the right trading pod to check a market quickly.

Trigger
:   A market is open after the game finished, or a settlement looks wrong.

Time and frequency
:   A few minutes.

Tools
:   Slack workflowsMPMResults websites

##### Rules of thumb

* If unsure which team covers a sport, seeing whether the form is offered in that channel is the check.

##### Steps

1. Choose the form for the sport's pod (NBA, NFL, NHL, MLB, WNBA, college football, college basketball) or use the group-sports or tennis delay channel.
2. Paste the event, selection and MPM link.
3. Add the result from a results website to speed things up.
4. Pass the answer back to customer service.

##### Where it hurts

* People need to know which team covers which sport.

##### What works

* Pasting from MPM and the bet itself is 'very user-friendly', which makes the forms quick.

##### Opportunity

* Suggest the right pod from the event details.

O3

### Fix and resettle a settlement error

Fix and settle · Trading Operations & Protection specialist (legacy CXO)

High frictionOps recording and transcript

Goal
:   Correct a wrong settlement and pay customers properly.

Trigger
:   Trading confirms an error, or a stat change arrives.

Time and frequency
:   5 to 10 minutes for one market. A stat change can mean 7 to 8 markets, and a player wrongly set as a loser about 20.

Tools
:   MPM and MSPMBet ManagementDatabricks (check)Slack

##### Rules of thumb

* Make the fix where it will apply to every brand, if possible.

> they're kind of ones when we're presented with a bit of a rare situation like this, we kind of really need themOps walkthrough

##### Steps

1. Confirm the error with trading.
2. Fix at source. Jenkins refreshes are the recent fix. The MSPM override is the traditional one.
3. Resettle: preload each affected market, unsell, resell, and cost it again.
4. Later, run a Databricks script to check no market was missed.

##### Where it hurts

* The override only changes FanDuel brands, though errors can hit other brands.
* Dead-heat fixes can't be undone in the new platform: 1,400+ wagers, a P3-High incident still with engineering.
* A game ended early can't be set to win on one side and void on the other.
* Resettlement is one market at a time, so a missed market is easy.

##### What works

* Overrides and refreshes exist and work for the common cases.

##### Opportunity

* Resettle many markets at once from a stat change.
* Make overrides apply to every brand.
* Undo a dead heat.

O4

### Document and cost a settlement error

Document and report · Trading Operations & Protection specialist (legacy CXO)

High frictionOps recording and transcript

Goal
:   Record each error and its cost so the right people can learn and act.

Trigger
:   An error is confirmed.

Time and frequency
:   5 to 10 minutes for a single market.

Tools
:   Global FieldbookExcel macroError Logging ToolEmailMPM

##### Rules of thumb

* Only FanDuel brands are recorded.
* Only straight bets are recorded, not multis, for reporting.
* Keep the description short: 'less is more'.

##### Steps

1. Find the cost in Global Fieldbook, excluding cashed-out bets.
2. Paste the market into the Excel macro for the bet count and stake by state (one example: 15 bets, $161.25).
3. Log the error in the Error Logging Tool: class, source (manual, model or stat correction), error by, handle, unique customers, time taken.
4. The tool emails every team. A weekly digest follows each Tuesday.
5. The assurance team takes a deeper look at costly errors.

##### Where it hurts

* The error log is 5 to 6 years old and limited, and its data is wiped once the event leaves Fieldbook.
* 'Error by' isn't clearly stored anywhere.
* The macro's author left about two years ago.
* A replacement tool lost momentum.

##### What works

* Copy and paste between the tools is quick.
* The weekly digest keeps every team informed.

##### Opportunity

* A global error log that keeps its data and records multis.

O5

### Record known results and late bets

Document and report · Trading Operations & Protection specialist (legacy CXO)

Some frictionOps recording and transcript

Goal
:   Record bets placed after a result was known, report them to regulators, and void them where needed.

Trigger
:   A known result or a late-bet alert.

Time and frequency
:   About 30 minutes each.

Tools
:   Incident ReporterCustomer Risk SettingsBet ManagementDASlack

##### Rules of thumb

* SEV2 if the error is over $25,000, SEV1 over $50,000, extra care over $10,000 in a state.
* Voiding a VIP wager over $5,000 means telling the VIP manager.

> it does make the process a little bit easierOps walkthrough

##### Steps

1. Open the Incident Reporter, a five-step wizard: markets and data, incident form, compliance, proceed to void, export and send.
2. Paste the bet data, parse it, choose the error type and category, and the source of the error.
3. Add the known-result and suspension times in Eastern Time.
4. Check severity and VIP wagers (see the rules).
5. Void the cohort: export a void CSV for the BetProtect void tool, or use Bulk Actions for combined bets.
6. Post into handover for other teams.
7. Once the relevant wagers are compiled and voided, reach out to regulators where required to confirm they were handled correctly (confirmed in writing, not observed).

##### Where it hurts

* The bet tool and DA can't show Eastern Time. Suspension times need a DA ticket.
* VIP standing is one tool away, in Customer Risk Settings.
* The void tool covers single bets only. Combined bets need Bulk Actions, a burden beyond about 3 markets.
* The Incident Reporter opens at a local address, so it may run on one machine.

##### What works

* The new tool 'does make the process a little bit easier' than the old macro.
* The void CSV and cohort void are a big step up from void by time range.

##### Opportunity

* Void and resettle many events from one file, including combined bets.
* Show VIP status in the bet tool.
* Give the Incident Reporter a supported home.

O6

### Sweep for delayed events and display errors

Watch and detect · Trading Operations & Protection specialist (legacy CXO)

Some frictionOps recording and transcript

Goal
:   Find markets overdue for settlement before customers do, and catch events that shouldn't be on the site.

Trigger
:   A Slack reminder every two hours asks the team to run the UMR (Unsettled Market Report).

Time and frequency
:   Every two hours. The UMR flags markets 3 hours after the start.

Tools
:   DatabricksSlackProvider websitesFanDuel siteDA

##### Rules of thumb

* Almost no event runs longer than 3 hours, so anything later is flagged.
* A match listed with unknown players is a possible regulatory issue.

##### Steps

1. Run the UMR for the last 48 hours. It is currently a SQL script (a Databricks query built with the data team), and a more automated version is expected.
2. Look at the flagged events and bets affected.
3. Check the provider website to see if the game happened.
4. Raise delays in the tennis or group-sports channel.
5. Spot odd listings, such as a doubles match with unknown players ('TBA') and 1,000+ bets, check the live site, and tag a compliance colleague.
6. Void clear display errors on contact and create an error report.

##### Where it hurts

* Provider sites ask for extra sign-ins, which the specialist calls 'a little bit overkill'.
* Each flagged event needs a manual check.

##### What works

* The query catches feed drops and abandoned games that would otherwise be missed.

##### Opportunity

* Check provider results automatically and prefill the escalation.

O7

### Approve and review requests

Review and approve · Trading Operations & Protection specialist (legacy CXO)

Some frictionOps recording and transcript

Goal
:   Approve or reject promotions, withdrawals and flagged bets safely.

Trigger
:   A request arrives in Slack, by email, or as an alert.

Time and frequency
:   Real time for approvals. Parked bets and integrity alerts are infrequent.

Tools
:   SlackEmailSalesforceOpenBetBet Management

##### Rules of thumb

* A big deposit placed on a near-certain outcome and then withdrawn is a red flag.
* A bet placed in running is checked more carefully for out-of-sync prices.

##### Steps

1. Bet Protect Plus approvals: confirm the facts with trading (for example, a player injured before halftime), then approve.
2. Large withdrawals ($25,000 and up): review the account history for fraud signs, then reply by email.
3. Parked bets: check the timing against game start, prices, stake factor and profit and loss.
4. Integrity alerts: look at who backed an event and any links to other suspect events (training in progress).

##### Where it hurts

* One approval was missed the night before the session.
* Parked bets arrive by email with an awkward link, and only some bets come through (OpenBet, with a threshold for Evo).
* Only a few team members own approvals.

##### What works

* Approval routes are clear and fast once flagged.

##### Opportunity

* Bring approvals and parked bets into one queue with context.

O8

### Routine and weekend tasks

Routine and scheduled · Trading Operations & Protection specialist (legacy CXO)

High frictionOps recording and transcript

Goal
:   Keep the site clean, regulators informed and stat changes reflected.

Trigger
:   A schedule: weekends, daily, weekly, or a scraper alert.

Time and frequency
:   Weekly and daily. The Massachusetts notices and weekend clean-up are manual.

Tools
:   DADatabricksSlackBox score scrapers

##### Rules of thumb

* Keep the big leagues, such as the Premier League and La Liga, and unbook the lowest grades on weekends.

> it does get forgotten about a lotOps walkthrough

##### Steps

1. Weekend retail clean-up: unbook low-grade soccer events in DA, one event type at a time.
2. Massachusetts notices: a Databricks app produces a CSV of stake-factor changes, posted to the restrictions channel.
3. NBA employee 7-day check: run a query when reminded and post the results.
4. Stat changes: box score scrapers flag a change, then markets are resettled one by one.
5. Tennis permitted-events check: look for competitions not approved for some states, and review newly created tennis tournaments so they are only offered in the applicable states (confirmed in writing).
6. Test events created over a weekend: make sure they do not appear on site (reported in writing, not observed).
7. Launch preparation, such as the recent college basketball launch: the team is heavily involved (reported in writing, not observed).

##### Where it hurts

* Fully manual and easy to forget: the Massachusetts notices 'get forgotten a lot'.
* An $81K error was partly traced to too much content on site.

##### What works

* Scrapers and the Databricks app already do part of the work.

##### Opportunity

* Automate unbooking by time window, notices and stat-change resettlement.

### Tennis tasks (T), tennis trader

T1

### Watch the tennis bet monitors

Watch and detect · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   See which customers are betting on what, so prices can be cut or managed.

Trigger
:   The start of a live or pre-match shift. Always on after that.

Time and frequency
:   Continuous. Monitors show only the last 15 minutes of bets. One person watches pre-match monitors on a given day, and a trader may trade 8 or 9 matches at once.

Tools
:   Bet monitors (old IAP portal)Tennis UIBrand and competitor sites

##### Rules of thumb

* Black cells are the worrying ones.
* A max-bet monitor shows customers maxing out a market, which can mean the price is wrong.
* A lot of bets on a low-grade match is a warning of an integrity issue or a price error.
* If a price is a little off against competitors, cut or ease it.

> the monitors are very quick, information can disappear very quickly. And it can be a bit overwhelming as wellTennis walkthrough

##### Steps

1. Open the Global Bet Monitors page and the favourite monitors: the tennis in-play monitor first, then the pre-match and max-bet monitors.
2. Read each bet: brand, time, stake factor, customer group (VIP, standard, low risk, watch list, unreviewed), event, market, selection and price.
3. Look first at watch-list and unreviewed accounts, and at the price they got against competitors.
4. Look for black cells (the worrying ones) and max-bet bets, which hint at a wrong price.
5. Cut the price in the Tennis UI if it is off (task T2).

##### Where it hurts

* Monitors change over time as traders edit them, and 'do not use' monitors still sit in the favourites list.
* Information disappears within about 15 minutes and is overwhelming when busy.
* The labels are hard to explain to the many new starters.
* Monitors are moving to GTT Hub, and the old portal will be decommissioned.

##### What works

* Many monitors for different jobs.
* Brand teams also watch monitors, a backup when one person covers pre-match.

##### Opportunity

* Give monitors clear names and retire the old ones.
* Train new starters on the labels.

T2

### Cut and manage live prices

Decide and act · Tennis trader (Global Sports)

SmoothTennis recording and transcript

Goal
:   Keep prices right in play without reacting to every bet.

Trigger
:   Bets on the monitors that look wrong, or an incident in the match.

Time and frequency
:   A click. A nudge applies to every market at once, and the auto trader handles many bets.

Tools
:   Tennis UITennis Next Gen modelBet monitors

##### Rules of thumb

* Don't cut at the same moment as the auto trader, or the price is double cut. Check the incidents first.
* Game winners are the trickiest market, because sharp customers know players' serving strengths.
* Matches suspend by themselves during medical timeouts and reopen when play resumes.

> It's very quick, it works straight away.Tennis walkthrough

##### Steps

1. Filter the match list to your matches (tagged to you), in play, or by surface, gender or priced.
2. Check the state: active and displayed, the scoreboard and the incidents.
3. Nudge the match price up or down (BPA) to cut player A or B. The cut applies to every market: match, game winners, set winners, total games.
4. Move game winners with the hold-serve control.
5. If something is badly wrong, press active to suspend for everybody, or undisplay to take the match down.
6. Open the match feed (right-click) to answer a customer query about what happened.

##### Where it hurts

* A trader and the auto trader can cut at the same moment.
* Game winners are hard for a model to price.

##### What works

* One click suspends a match for everybody.
* One nudge cuts every market.
* The auto trader removes much of the reaction work.
* Aces and double faults are now a built-in option. Until last week they were a manual task.

##### Opportunity

* Show the auto trader's actions beside the nudge control.

T3

### Check the server at the start of a match

Watch and detect · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   Make sure the serving player is set correctly, because a wrong server means wrong prices.

Trigger
:   A match starting.

Time and frequency
:   A quick check on every match.

Tools
:   Tennis UITennis schedule workbook

##### Rules of thumb

* The server must match the official feed exactly.

##### Steps

1. When a match starts, check which player the ball is beside in the Tennis UI.
2. Compare it with the official feed. The umpire may pick the server, then switch.
3. Tick the SC (server check) column in the schedule workbook.

##### Where it hurts

* A manual check on every match, tracked by hand in a spreadsheet.
* In the old model the umpire could not undo a wrong first pick, so game winner prices were wrong. The new model rarely shows this.

##### What works

* Wrong servers are now rare.

##### Opportunity

* Flag a mismatch between the set server and the feed automatically.

T4

### Match prices to competitors and sweep the sites

Decide and act · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   Keep prices and content in line with competitors, and make sure everything that should be on site is.

Trigger
:   Every few minutes in play, and at set times in the setup checklist.

Time and frequency
:   Every few minutes. Content sweeps repeat through the day.

Tools
:   Brand and competitor sitesBet monitorsTennis UISlack

##### Rules of thumb

* Match the competitors and don't go much shorter, because customers take advantage of differences.
* It is hard to know who is right, so keeping in line matters more than being right.
* Leave integrity and age-restricted matches out of the comparison.

##### Steps

1. Keep the brand sites and a competitor page open.
2. Compare prices on the matches you trade, in decimal odds.
3. If ours is a little off, bring it in line.
4. Check that live matches are active and prices are moving. Look at the locks and find out why a match is suspended.
5. Compare in-play content with competitors and check the upcoming tab. If a tournament is missing on a brand, message them in Slack.

##### Where it hurts

* Manual comparison across several sites.
* It is hard to know who is right.
* One person covers pre-match monitors, so wrong prices are missed. Brands spot some.

##### What works

* Brand teams spot issues and message the traders.

##### Opportunity

* Show competitor prices beside ours in the Tennis UI.

T5

### Watch the alert monitor for price and late-start alerts

Watch and detect · Tennis trader (Global Sports)

High frictionTennis recording and transcript

Goal
:   Catch wrong prices and matches that haven't started on time.

Trigger
:   An alert in the Global Alert Monitor. Two windows: Tennis Pre and Tennis Live. Open on every shift.

Time and frequency
:   An alarm sounds for each alert, and it is loud.

Tools
:   Alert inbox (GAM)Tennis UIFeed console

##### Rules of thumb

* Lots of bets on a low-grade match is suspicious.
* A match due at 2pm that hasn't started by half past raises an alert.

> if there was anything I could change, it would just be to have these separate alertsTennis walkthrough

##### Steps

1. Keep the alert monitor open with the Tennis Pre and Tennis Live windows.
2. When an alert fires (price may be wrong, heavy betting, or a match not started on time), look at the match.
3. Decide whether the price is wrong or the match is simply popular.
4. Act: cut, suspend, or check the feed.

##### Where it hurts

* The monitor is shared with the Global Sports team (rugby, golf, table tennis, esports), although tennis split from that team about a year and a half ago.
* The alarm is loud, and most alerts turn out fine.

##### What works

* It catches errors on prices.

##### Opportunity

* Give tennis its own alerts.
* Soften the alarm.

T6

### Investigate a suspended or stuck match

Watch and detect · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   Find out why a match is locked, and whether it is a feed, outage or event problem.

Trigger
:   A lock on a match, a stuck score or prices that aren't moving.

Time and frequency
:   Quick, and usually an injury or rain delay.

Tools
:   Feed console (for example Infront)Tennis UIBrand sitesSlack

##### Rules of thumb

* Trust only the official feeds (one each for ATP, WTA and the low-grade ITF), not public score sites.
* Suspend during medical timeouts, because sharp customers might know a player will retire.

##### Steps

1. Spot the lock or the stuck scoreboard.
2. Open the official feed and read why (injury, rain delay, medical timeout).
3. Keep it suspended. It reopens by itself when play resumes.
4. For an outage, tell the brand teams quickly and share a snippet of the monitor so they can profile accounts that bet on stale prices.
5. Post in the comms channel.

##### Where it hurts

* Three feeds to know.
* Coverage gaps early in the week on low-grade tournaments, which the feed providers say they cannot fix.
* A trader can't watch every match.

##### What works

* The feeds give a full overview and drive the trading model.
* Matches reopen automatically.

##### Opportunity

* Show the reason for a suspension in the Tennis UI incident feed.

T7

### Answer brand queries

Communicate and escalate · Tennis trader (Global Sports)

SmoothTennis recording and transcript

Goal
:   Help brand teams with settlement, missing matches and price queries inside the service level.

Trigger
:   A query in the Slack queries channel, posted through a form (brand, in play or not, query type, tournament, feed link).

Time and frequency
:   5 or 6 on the day of the session. The service level is about 5 minutes to pick up.

Tools
:   SlackMPMGlobal FieldbookFeed console

##### Rules of thumb

* The form says whether it is in play, so the person on shift knows whether it is theirs.
* A match that was never offered may have an under-18 player or no feed coverage.

> it just helps whoever's on the shift to [know]… is it theirs to pick up?Tennis walkthrough

##### Steps

1. Watch the queries channel on every shift.
2. Read the form: in play, query type, tournament and link.
3. For settlement, open MPM, find the match and see whether it has a result. Check the feed.
4. For a missing match, get it priced.
5. For a price query, check and cut if needed.
6. Reply in the thread.

##### Where it hurts

* The reasons for unsettled matches vary: feed, umpire input, rain delay.
* One person covers pre-match, so brand help matters.

##### What works

* The forms are easy to scan and prioritise.

##### Opportunity

* Show the brand's query next to the match in the Tennis UI.

T8

### Profile a suspicious customer

Communicate and escalate · Tennis trader (Global Sports)

SmoothTennis recording and transcript

Goal
:   Flag customers who beat the price or look suspicious, so brands can limit them.

Trigger
:   A bet that looks too early or too large, such as one a second before a game result.

Time and frequency
:   Quick. Used constantly.

Tools
:   Bet monitorsSlack profiling form

##### Rules of thumb

* A customer beating the timestamp may have a faster feed.
* The trader can't act on the customer. Keeping prices right is the only lever.

##### Steps

1. Spot the bet: a timestamp a second before a price change, an unusual size, or a customer far from the event's country.
2. Copy the details from the monitor into the profiling form.
3. Choose the brand.
4. Add a short comment, for example 'one second before the timestamp, beating the price change'.
5. Brand teams review the account and may limit it.

##### Where it hurts

* Details are copied from the monitor into the form by hand.

##### What works

* The form separates brands and is easy to read. Before, people sent plain messages.

##### Opportunity

* A flag-customer button on the monitor that posts the form.

T9

### Raise an integrity concern

Communicate and escalate · Tennis trader (Global Sports)

SmoothTennis recording and transcript

Goal
:   Pass suspicious betting patterns to the integrity team.

Trigger
:   A suspicious pattern, for example many accounts from one country backing an underdog to win the first set 6-3.

Time and frequency
:   Rare.

Tools
:   Bet monitorsSlack integrity channel

##### Rules of thumb

* Drop a low-grade match if it looks suspicious.

##### Steps

1. Spot the pattern on the monitors.
2. Post a short note in the integrity channel.
3. If the match is low grade, drop it from the offering.
4. The integrity team investigates.

##### Where it hurts

* It relies on a trader noticing. There is nothing more the trader can do.

##### What works

* A short note is enough to start an investigation.

##### Opportunity

* Surface unusual country clusters on the monitor.

T10

### Build the daily tennis schedule

Routine and scheduled · Tennis trader (Global Sports)

High frictionTennis recording and transcript

Goal
:   Have every match of the next day listed, priced and available to customers, and give traders one place to track a day.

Trigger
:   An email around 6pm each evening with the schedule, built by a bot that scrapes the feeds.

Time and frequency
:   About 4 hours on the late setup shift. The last build was not finished and passed to the Melbourne team. About 700 matches a day.

Tools
:   Tennis schedule workbookTennis UIBrand and competitor sitesEmail

##### Rules of thumb

* One trader per tournament type: ITFs on an early shift, challengers on an hourly shift. Don't mix high-grade and low-grade.
* Doubles aren't offered in Europe, a trading decision.
* Higher-grade matches draw more bets, so a trader with 16 high-grade matches can be as busy as one with 46 low-grade.

> it's about 4 hours I was working on it, and still… didn't… finish itTennis walkthrough

##### Steps

1. Receive the schedule email (around 6pm).
2. Go through every match: is it priced and on site?
3. For any not priced (grey), find out why: a player under 18, no coverage, or not offered (for example doubles in Europe).
4. Price by hand from competitors if needed, after checking the feed.
5. Fill in the trader timetable and the match count per trader.
6. During the day, traders colour rows: green finished, yellow in play, and tick the server check.
7. Melbourne finishes what is left.

##### Where it hurts

* Four hours of work, coloured in by hand.
* It repeats information the Tennis UI already holds.
* AI has been tried and the trader doesn't trust it: it can miss an under-age player or give the wrong start time.
* Experienced traders take the shift because newer ones struggle.

##### What works

* The schedule gives everyone an overview of the day.

##### Opportunity

* Use the Tennis UI as the schedule, with a 'not priced' filter and the reason.

T11

### Assign matches and plan the rota

Routine and scheduled · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   Spread the day's matches evenly across traders and cover each tournament type.

Trigger
:   The start of each shift, and the first items on the setup checklist.

Time and frequency
:   First thing on a shift.

Tools
:   Tennis schedule workbookRotaTennis UISlack

##### Rules of thumb

* Keep matches per trader low. The tag is the first initial plus the first two letters of the surname.

##### Steps

1. Read the Melbourne handover note in Slack.
2. Review the rota.
3. Look through the day's matches in the schedule.
4. Tick 'assign to me' in the Tennis UI to tag a match with your trader initials.
5. Filter the view to your matches.

##### Where it hurts

* The rota and the schedule are in Excel.
* AI-assisted assignments have put the wrong start times against traders.

##### What works

* Tagging filters the view to your own matches.

##### Opportunity

* Assign matches from the rota inside the Tennis UI.

T12

### Fill the weekly tournament checklist

Document and report · Tennis trader (Global Sports)

High frictionTennis recording and transcript

Goal
:   Tell brands which tournaments are coming next week and the week after, with unique IDs, so they can activate them.

Trigger
:   Weekly, on the setup shift.

Time and frequency
:   A lot of time. The trader calls it the biggest thing the team does that can't be worked around.

Tools
:   Tennis handover checklist workbookATP and ITF websitesTennis UISlack

##### Rules of thumb

* Surface matters, because the model prices clay and hard courts differently.
* Every tournament has a unique ID because grades can clash, for example W35 and W15.
* Some states can't offer some tournaments, so brands decide whether to activate.

> this is probably the biggest thing that we do… that we kind of can't really work aroundTennis walkthrough

##### Steps

1. Copy tournament names from the ATP and ITF websites into the handover checklist.
2. Fill in grade, surface, city and the unique tournament ID.
3. Create events for tournaments never played before, so the feed can fill them in.
4. Send brands a weekly snapshot.
5. Brands activate tournaments on their side.

##### Where it hurts

* Copy and paste from websites into a large sheet.
* No AI alternative yet.

##### What works

* Brands get a clear weekly snapshot.

##### Opportunity

* Generate the checklist and IDs from the feeds and push them to brands.

T13

### Create and revise outrights

Routine and scheduled · Tennis trader (Global Sports)

High frictionTennis recording and transcript

Goal
:   Offer outright markets (who wins a tournament) with prices based on competitors, and keep them current.

Trigger
:   Weekly at weekends to create. Daily after play to revise.

Time and frequency
:   20 to 30 minutes to create. About 20 minutes each day to revise. 3 tournaments this week and 5 last week.

Tools
:   MPMBrand and competitor sitesSlack

##### Rules of thumb

* Don't invent prices. Follow the competitors.
* Two people check before release.
* Few bets come on outrights, except Grand Slams a year ahead.

##### Steps

1. Create the outright in MPM using competitors' prices.
2. A second person double-checks in a dedicated Slack channel: what was done, and where results and prices came from.
3. Release it to the website.
4. After each day's play, take out anyone who lost.
5. Revise the prices to reflect the day.
6. Revise future Grand Slam outrights less often.

##### Where it hurts

* Manual and takes time out of the day.
* Settling the wrong player would be a manual error.

##### What works

* The two-person check catches mistakes.

##### Opportunity

* An outright builder that pulls competitor prices and drops eliminated players.

T14

### Raise and chase feed tickets

Communicate and escalate · Tennis trader (Global Sports)

Some frictionTennis recording and transcript

Goal
:   Get a feed provider to explain and fix problems such as missing data or a broken umpire tablet.

Trigger
:   A match that never starts in the feed, missing data, or an umpire error that settled a match wrong.

Time and frequency
:   Frequent. Providers answer quickly. Open tickets are chased at set times each day.

Tools
:   Feed provider ticket portalsTicket TrackerSlackError Logging Tool

##### Rules of thumb

* Regulatory and compliance teams need to know how it happened and how it will be prevented.
* Most causes are umpire errors, especially in low-grade tennis.

> emails would get lostTennis walkthrough

##### Steps

1. Raise an incident in the provider's ticket portal.
2. Go back and forth until it is resolved.
3. Update the Ticket Tracker.
4. Follow up on open tickets at set times in the checklist (for example 14:00, 18:00, 22:00).
5. Answer brands who chase in Slack.
6. Pass the root cause to the regulatory and compliance teams.

##### Where it hurts

* A lot of tickets, and a separate portal per provider.
* Chasing for root causes.

##### What works

* Portals respond fast and keep history. Emails used to get lost.

##### Opportunity

* One tracker for all provider tickets.

T15

### Log an error report

Document and report · Tennis trader (Global Sports)

SmoothTennis recording and transcript

Goal
:   Tell every team about an error quickly, whoever noticed it.

Trigger
:   Any issue: an umpire error, a wrong price from the feed, a manual mistake.

Time and frequency
:   Short. It doesn't need much detail up front.

Tools
:   Error Logging ToolSlack

##### Rules of thumb

* Anyone can raise one, on any shift.
* Choose all brands when unsure.
* Third party means the feeds. Manual errors are rare because little is manual, for example settling the wrong player in an outright.

> there could be an easier way, maybe with AI or somethingTennis walkthrough

##### Steps

1. Open the Error Logging Tool.
2. Choose the brands (or all), the type of error and the cause (third party, manual).
3. Write a short description.
4. Create the report. It flows to all teams.
5. Others ask for a root cause later.

##### Where it hurts

* Every team and sport uses it, and the trader feels there could be an easier way.

##### What works

* Easy to raise. Nothing more to do once it is in.

##### Opportunity

* Prefill the report from the Slack query or the ticket.

### Global Sports tasks (G), golf and MMA trader

G1

### Set up the price management monitors

Routine and scheduled · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Open the day's monitors, alerts and checkers in the right layout before watching prices.

Trigger
:   The start of a price management shift.

Time and frequency
:   15 to 20 minutes every morning.

Tools
:   Bet monitorsGlobal Alert MonitorArb checkers

##### Rules of thumb

* Split the work across two screens: in-play and pre-match on one, alerts and checkers on the other.
* Someone is always on the price management shift.

> normally it takes about 15-20 minutes to get set up properly every morningGlobal Sports walkthrough

##### Steps

1. Open the in-play monitors: the in-house aggregation and the feed aggregation.
2. Open the pre-match monitor beside them.
3. On the second screen, open the Global Alert Monitor and a couple of arb checkers.
4. Set the filters and sort so each sport is easy to find.

##### Where it hurts

* It can be messy every day, and takes 15 to 20 minutes to set up properly.
* The monitors are set up for all sports, so you filter for the sport you trade.

##### What works

* Separate feed and in-house monitors show the difference in volume between them.

##### Opportunity

* A price management option that opens the day's monitors automatically.

G2

### Watch the monitors and claim alerts

Watch and detect · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Spot wrong or stale prices and warm bets across all sports, and react quickly.

Trigger
:   A price management shift. Always on.

Time and frequency
:   Claim an alert within about 30 seconds. There is no time limit to act. A price management shift is split into about 4 and 4.5 hours.

Tools
:   Bet monitorsAlert inbox (GAM)Global FieldbookArb checkers

##### Rules of thumb

* The price management shift owns every alert, so one person claims and there is no confusion.
* A trader trading a UFC fight or a golf event claims that event's alerts.
* There is no service level to act, because once someone claims it they are already investigating.
* UKI boost alerts still come through and are escalated.

##### Steps

1. Watch the in-play and pre-match monitors across about 15 sports.
2. React to alerts in the Global Alert Monitor and claim each within about 30 seconds.
3. Check the price against competitors and decide whether to cut, suspend or escalate.
4. Run build-up checks (SNL) at set times to catch warm bets that fell across a handover.

##### Where it hurts

* Watching the bet stream across 15 sports is hard. A dedicated trader on a big event spots more.
* With no service level to act, some alerts take 10 seconds and others need a search.

##### What works

* One owner per alert avoids confusion.
* Dedicated traders on big events spot trends.

##### Opportunity

* Give each sport its own alerts.

G3

### Cut prices across feed providers

Decide and act · Global Sports trader (golf and MMA)

High frictionGlobal Sports recording and transcript

Goal
:   Correct a price when customers back it in size and a feed provider owns the market.

Trigger
:   A lot of warm bets on the same price or match.

Time and frequency
:   60 to 80 price changes a day. BetGenius takes about 4 to 5 minutes at best to action.

Tools
:   Bet monitorsMPMCTRL (BetRadar)BetGenius request formSlack provider channelsCompetitor sites

##### Rules of thumb

* Suspend rather than wait when a provider can't act in time. A table tennis match can be over in 15 minutes.
* Check dates as well as teams: the same sides can meet several times in a few months.
* Some providers can be adjusted by the team and some must be asked, so the route depends on the provider.

> it's not overly efficientGlobal Sports walkthrough

##### Steps

1. Spot the warm bets and open the market in MPM to confirm which market it is.
2. Find the same match on a competitor site and check the price, including the date and teams.
3. Work out which provider owns the price: BetGenius, BetRadar, SIS or DL.
4. For BetRadar, change the price in the CTRL app. For BetGenius, send a price-change request on a form. For DL and SIS, post in their Slack channel.
5. Where the team can change a price (for example table tennis), right-click the match, choose the market, set the price, tick and save.
6. Suspend the market while waiting for the provider, if bets are still arriving.

##### Where it hurts

* Every provider changes a price a different way, and the monitors have no link to the provider or the competitor price.
* BetGenius can't be changed by the team and is slow, so markets stay suspended meanwhile.
* At 60 to 80 changes a day, the hunt adds up.
* Sports are split across at least six providers: BetGenius, BetRadar, SIS, DL, OMG and the in-house models.

##### What works

* Slack channels for DL and SIS answer quickly, and are easier than a form.
* Table tennis prices can be changed in a few clicks in MPM.

##### Opportunity

* Right-click links from a hot bet to the competitor price, the provider and the price-adjustment screen.

G4

### Cut in-house model prices

Decide and act · Global Sports trader (golf and MMA)

SmoothGlobal Sports recording and transcript

Goal
:   Adjust prices the team sets itself: MMA, boxing and golf same-game parlays.

Trigger
:   Warm bets on an in-house market.

Time and frequency
:   A click. 'Quick enough'.

Tools
:   Pricing models (in-house)Bet monitors

##### Rules of thumb

* The in-house models are MMA, boxing and golf same-game parlay markets.
* Boxing has no feed provider, so it is fully traded live.

##### Steps

1. Open the MMA or boxing model.
2. Nudge the price whichever way you want. It reflects the 100% pricing.
3. For golf same-game parlays, trade the markets manually.

##### Where it hurts

* There is no link from the monitor to the model.

##### What works

* Nudging is quick and simple.

##### Opportunity

* A link from the monitor straight to the model.

G5

### Re-set and re-time feed-driven golf markets

Routine and scheduled · Global Sports trader (golf and MMA)

High frictionGlobal Sports recording and transcript

Goal
:   Turn golf markets back and re-time them after each round, which the feed can't do.

Trigger
:   The end of each round (rounds 2, 3 and 4), for the PGA, European (DP) and LPGA tours.

Time and frequency
:   About 20 minutes a task. About an hour a shift for three tournaments, Friday to Sunday.

Tools
:   MPM

##### Rules of thumb

* The feed can't turn a market back after the round, so it stays 'off' without a manual fix.
* This is a compliance and betting-law requirement.
* Each tour is done for rounds 2, 3 and 4.

> probably about 20 minutes a task… an hour a shiftGlobal Sports walkthrough

##### Steps

1. At the end of a round, open each feed-driven golf event: about 40 core markets for the PGA and the European Tour, about 25 for the LPGA.
2. Switch each from 'is off' back to not active (NA), because compliance and reporting rules need it.
3. Re-time every market to the start of the next round.
4. Repeat for each tournament.

##### Where it hurts

* About 40 tabs are opened one by one.
* The MPM main page has no 'is off' column and there is no bulk time changer for tee times.

##### What works

* Experienced traders in Melbourne are trained for it, and most of the sports proposition team can complete it.

##### Opportunity

* Show 'is off' on the MPM main page and add a bulk time changer.

G6

### Set up and revise outrights

Routine and scheduled · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Create outright markets for events and keep them current.

Trigger
:   A tournament coming up (set-up), and between rounds or days (revision).

Time and frequency
:   About 15 to 20 set-up and revision tasks a week.

Tools
:   MPMPrice scraperSpreadsheetsCompetitor sites

##### Rules of thumb

* For small events, clone a competitor's prices. They don't turn over enough to price from scratch.
* Matches are mostly provider-driven, so the team mostly does outrights.
* The team manages the tournament, and the provider manages the matches.

##### Steps

1. Create the tournament event in MPM, with the start time as shown on the competitor site.
2. Capture competitor prices with a scraper into a dashboard and copy them into Excel.
3. Add the team's own 100% prices.
4. Paste the prices into the MPM file and create the market. Add each-way places by hand.
5. To revise, capture again and paste into the existing file. The prices refresh.

##### Where it hurts

* A scraper, Excel and a paste into MPM, every time.

##### What works

* The new MPM is user-friendly and 'fairly self-explanatory'.

##### Opportunity

* Feed captured prices straight into the MPM file.

G7

### Set up fixtures for MMA and boxing

Routine and scheduled · Global Sports trader (golf and MMA)

SmoothGlobal Sports recording and transcript

Goal
:   Create a fight card as events and markets.

Trigger
:   A card coming up, such as the weekend's UFC card.

Time and frequency
:   A card has about 10 to 12 fights. Only 2 or 3 people do it.

Tools
:   MPMCompetitor sites

##### Rules of thumb

* Use the start time shown on the competitor site.

##### Steps

1. Set the template to match betting.
2. Go along the card, adding each fight with its date and time.
3. Create the events. They appear in MPM as fixtures.

##### Where it hurts

* None raised: 'fairly straightforward'.

##### What works

* Quick and self-explanatory.

##### Opportunity

* Little needed.

G8

### Answer brand queries and settlement requests

Communicate and escalate · Global Sports trader (golf and MMA)

High frictionGlobal Sports recording and transcript

Goal
:   Help brands with price queries and settlement discrepancies, and resettle where a result was wrong.

Trigger
:   A query in the Slack queries workflow, or a settlement request in the settlement channel with an MPM link.

Time and frequency
:   4 to 7 resettlements a day, about 10 on a busy day, 10 to 15 after an outage. A batch of six requests in a row is common.

Tools
:   SlackMPMResults websitesError Logging Tool

##### Rules of thumb

* Check the date and teams: the same sides can meet several times in a few months.
* Use several sources, because they differ by sport.
* Once brands have settled, you can't void.

> not having it in the one place is… probably the toughest partGlobal Sports walkthrough

##### Steps

1. Read the request: sport, competition, who raised it and the MPM link.
2. Double-check the result against more than one source: a web search and a couple of result providers. For esports, search the match in the stats app.
3. If the settled result is wrong, open the market in MPM and unresolve it.
4. Change the result and update.
5. Resettle, so brands can make sure it feeds through.
6. Write a short error log and tell brands.

##### Where it hurts

* Results are found by hand, with different sources per sport.
* Requests come in batches, market after market.
* There is no direct result link, and no link from the market to the error log.

##### What works

* The forms are quick to read and respond to.

##### Opportunity

* Direct result links.
* Open the error log pre-filled from an MPM market.

G9

### Log an error and warn brands

Document and report · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Tell every brand about an error quickly, with a stronger warning for costly ones.

Trigger
:   A resettlement or a significant error.

Time and frequency
:   Short.

Tools
:   Error Logging ToolSlack

##### Rules of thumb

* Send to everyone unless it only affects FanDuel.
* For a possible six-figure error, or anything brands must react to quickly, also use trading comms.
* Send a message even when it isn't an error, if brands must act: for example a golf tournament cut from four rounds to three.

##### Steps

1. Open the Error Logging Tool and pick the brands. Usually all brands, so they are aware.
2. Fill in the event, the provider and a brief message, for example 'resettled, 3 total points'.
3. Send. It goes out to the selected brands.
4. For a major error, also post in the trading comms channel so brands react straight away.

##### Where it hurts

* The event details aren't filled in from MPM.
* Nothing detects a shortened tournament, so brands void by hand. Once settled, it can't be undone. Last week no action came and a nudge was needed.

##### What works

* Once sent, nothing else is needed.

##### Opportunity

* Pre-fill from MPM.
* Detect a shortened tournament.

G10

### Profile warm customers

Communicate and escalate · Global Sports trader (golf and MMA)

SmoothGlobal Sports recording and transcript

Goal
:   Give brands context on customers who beat the price, so they can decide how much leeway to give.

Trigger
:   A warm bet, for example backing 3.2 where an exchange has 3.5, or a trend with a VIP customer.

Time and frequency
:   Short.

Tools
:   Bet monitorsSlack profile channel

##### Rules of thumb

* VIP customers have stake factors 20 to 50 times a standard customer's, so a trend of warm bets matters.
* A trend can mean someone has taken over the account.

##### Steps

1. Spot the warm bet on the monitor and check the liability group and watch-list tags.
2. Compare with an exchange price.
3. Post the details in the Group Sports profile channel.
4. Brands build the case on whether the customer is genuine.

##### Where it hurts

* Watching the bet stream across 15 sports makes patterns harder to spot than on one sport.

##### What works

* A dedicated trader on a big event spots more customers.

##### Opportunity

* A flag-customer button on the monitor.

G11

### Check price history in DA

Watch and detect · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Confirm what happened to a price, and when, to answer a query or log an error.

Trigger
:   A query such as 'why did the price go from 1/10 to 3/1 and back?'.

Time and frequency
:   Quick, but 'if you're doing it 50 times a day it adds up'.

Tools
:   DASlackError Logging Tool

##### Rules of thumb

* Brands, not the team, refresh events and fix margination. The team diagnoses and reports back.

##### Steps

1. Copy the match from the MPM link and open it in DA.
2. Read the price history and the timestamps.
3. If it looks like a problem, copy it and ask the provider what happened.
4. Use the timestamps for outages, match finish times and error costs.
5. Report back to the brand, who action it themselves.

##### Where it hurts

* Hopping between MPM and DA for each match, with no link.

##### What works

* DA shows the price history clearly.

##### Opportunity

* Auto-links from MPM to DA and Fieldbook.

G12

### Handle a provider outage

Fix and settle · Global Sports trader (golf and MMA)

Some frictionGlobal Sports recording and transcript

Goal
:   Stop stale prices going out when a provider stops updating, and bring sports back safely.

Trigger
:   Prices stop updating for a provider.

Time and frequency
:   Re-release within about 10 to 15 minutes after the issue resolves.

Tools
:   Grafana alertMPMKill switchSlack

##### Rules of thumb

* Sense-check prices before re-releasing.
* Sports can creep in play with stale prices if nobody is on the ball.

##### Steps

1. For BetRadar, an alert system (Grafana) detects latency, suspends markets automatically and reactivates them when prices update.
2. For a long outage, keep suspending every market going in play, across all sports, through MPM.
3. Use the kill switch if everything is affected. It works by sport.
4. When the issue resolves, sense-check prices and re-release the sports within 10 to 15 minutes.
5. Tell brands in the comms channel.

##### Where it hurts

* The kill switch is by sport, not by provider, so a BetRadar issue means suspending everything, European basketball included.
* A long outage means manual suspension, all the time.

##### What works

* The BetRadar auto-suspend 'used to be worse': markets lock and reactivate by themselves.

##### Opportunity

* A provider-level kill switch.

G13

### Watch same-game parlay builds

Watch and detect · Global Sports trader (golf and MMA)

High frictionGlobal Sports recording and transcript

Goal
:   Spot risk in the combinations customers build, and check the price is right.

Trigger
:   The build-up to a fight or a golf round, and live golf.

Time and frequency
:   Fieldbook checks about three times a week, more before fights.

Tools
:   Liabilities HubGlobal FieldbookBrand and competitor sitesAlert inbox (GAM)

##### Rules of thumb

* Customers back the same side repeatedly (for example overs for a player) if they think the course plays tougher than forecast.

> we just don't have any eyes, really, on… what they're buildingGlobal Sports walkthrough

##### Steps

1. Keep the Liabilities Viewer on the side screen, set to SGM or SGM+ for the golf tournament and round.
2. Look for liability building on a combination.
3. To check the price of a combination, build it again by hand on a brand website.
4. Use Fieldbook for the potential payout, noting that it has no price changes.

##### Where it hurts

* No view of what customers build, or the prices they take.
* Fieldbook shows payout but not price changes, so correlation can't be checked.
* The only way to check a combination is to build it on a brand website.
* Alerts are about liability build-up, with no price.

##### What works

* The Liabilities Viewer is a handy tool for liability building up.

##### Opportunity

* A monitor for same-game parlay builds, linked to Fieldbook and liability.

G14

### Hand over between shifts

Document and report · Global Sports trader (golf and MMA)

SmoothGlobal Sports recording and transcript

Goal
:   Tell the next shift what is outstanding, three times a day.

Trigger
:   The end of a shift: morning to afternoon, afternoon to evening, then Melbourne.

Time and frequency
:   A small handover.

Tools
:   Slack workflowSpreadsheets

##### Rules of thumb

* There is always someone on the price management shift and on the sports proposition shift.
* Shifts run roughly 7:30 to 3, 3 to 10:30, then Melbourne for 8 hours.

##### Steps

1. Send the handover through a Slack workflow, with a snippet of the feed and in-house aggregation monitors.
2. Add any settlement that must be done overnight, such as golf, with reminders.
3. Add planned outages for the next morning.
4. Add the rest to the sports proposition task list. Melbourne has designated, experienced traders for golf.

##### Where it hurts

* A lot lands on Melbourne because of US finishing times.

##### What works

* Often not much to hand over. Most of the sports proposition team can complete golf tasks.

##### Opportunity

* None raised.

### UKI racing tasks (U), risk specialist, live trader and compiler

U1

### Start the shift: handover, payout checks, arbs and the greyhound model

Routine and scheduled · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   Take the overnight handover, confirm nothing large happened overnight, and set up the morning.

Trigger
:   The start of the 7am risk shift.

Time and frequency
:   Starts at 7am. The shift runs through the day.

Tools
:   SlackOpenBet trading interfaceArb monitorGlobal FieldbookRacing Auto Trader and Auto Traders UI

##### Rules of thumb

* Take the handover sign-off before anything else.
* Shorten prices to minimise arbs, to limit accounts.

##### Steps

1. Read the sign-off from the international racing team in Slack, including any open bet verification payouts.
2. Check each brand in the trading interface for large payouts or late bets overnight.
3. Help trading with the arb monitor while they tidy up races: shorten prices that show positive or negative arbs.
4. Switch off the greyhound model for certain meetings in the Auto Traders UI, where races are open.
5. Set up the bet monitors and the live chat for the day.

##### Where it hurts

* None raised: the start of the shift runs smoothly.

##### What works

* A clear sign-off in Slack from the previous team.

##### Opportunity

* None raised.

U2

### Interrogate field books for early market movers

Watch and detect · UKI racing risk specialist

Some frictionUKI racing recording and transcript

Goal
:   Find new or bad accounts behind an early move in a horse's price.

Trigger
:   A horse that has shortened early, for example from 7 or 8 to 1 into 3 to 1 between 6am and the morning.

Time and frequency
:   Through the early morning, when most information enters the market.

Tools
:   Global FieldbookBet monitors

##### Rules of thumb

* Early morning market movers are the ones to look at.
* New accounts and known bad accounts come first.

##### Steps

1. Pick a race that is just off, or one where a horse has moved.
2. Open the field book for the race.
3. Filter by time and look at the newer and the bad accounts behind the move.
4. Decide whether to act on the accounts or the price.

##### Where it hurts

* It is a manual scan of the field book, race by race.

##### What works

* The field book shows who backed what, and when.

##### Opportunity

* Surface new and bad accounts behind a price move automatically.

U3

### Review RITA risk reports, watchlists and accounts

Review and approve · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   Review the day's risk reports and decide actions on customers.

Trigger
:   The start of the day, and whenever a second opinion is needed.

Time and frequency
:   Report generation can take a little while.

Tools
:   RITAIRMAYoda

##### Rules of thumb

* Watchlist and restricted customers come first.
* Use RITA or IRMA when you want a second opinion on an account.

##### Steps

1. Open RITA, filter by horse racing and select the customers.
2. Read the expected margin, risk scores and watchlist reviews (the old Looker reports).
3. Pick up a few, review them in the inbox and action them.
4. For a second opinion on one account, drop its ID into RITA or IRMA: revenue by sport, an AI report, recommended stake factors, bet history and stake factor changes.

##### Where it hurts

* A new report can take a while to generate.

##### What works

* The risk team holds the top places on RITA actions and finds it a useful second opinion.

##### Opportunity

* None raised.

U4

### Run bet clearance for retail shops and phones

Review and approve · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   Approve or decline bets that shops and phone customers ask for.

Trigger
:   A live chat message or call from a shop asking for bet approval.

Time and frequency
:   Constant through the day, from 7:30am.

Tools
:   Agent workspace (live chat)Bet monitorsPhones

##### Rules of thumb

* Some very sharp customers are restricted to win only, or to SP only.

##### Steps

1. Log in to the bet clearance live chat and the phones at the start of the shift.
2. Take approval requests from shops and district managers.
3. Call a shop when a sharp customer's bet shortens the price and ask them to get permission before laying more.
4. Decide whether to lay the next bet or all bets going forward.

##### Where it hurts

* None raised.

##### What works

* Direct contact with shops keeps the team on top of sharp customers.

##### Opportunity

* None raised.

U5

### Review double settlements over the payout threshold

Review and approve · UKI racing risk specialist

Some frictionUKI racing recording and transcript

Goal
:   Make sure a large payout is correct before it is pushed through.

Trigger
:   A settlement block on a payout over about 50,000, shown as a warning in the Global Alert Monitor.

Time and frequency
:   Quicker in the week. Much busier at weekends and on high-profile days.

Tools
:   Global Alert MonitorOpenBet trading interface and settlement

##### Rules of thumb

* A payout over the threshold is blocked until it has been double-checked.
* The overnight team can clear a block, for example one blocked at 450 and pushed through at 5.01.

> that GAM used to be very, very… painful point… it has got a lot quieterUKI racing walkthrough

##### Steps

1. See the warning on the alert in the Global Alert Monitor.
2. Open the trading interface and the settlement screen.
3. Double-check the settlement. The block stops tricasts and late bets going through.
4. Push the settlement through once it is confirmed.

##### Where it hurts

* The alert used to be a very painful point. It is much quieter now that the team can control what it sees.
* A few high-confidence bets still pop up, which is a pain when similar ones repeat.

##### What works

* The settlement block is a helpful risk tool that stops things that can go wrong.

##### Opportunity

* Stop high-confidence bets from alerting at all.

U6

### Prepare for dangerous horses: NAGME alerts, each-way mails and multi-keys

Decide and act · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   Reduce risk on horses that look dangerous tomorrow.

Trigger
:   NAGME alerts, which list runners for the trainers to watch from the previous day.

Time and frequency
:   Each morning.

Tools
:   NAGME alertsEmailRacing UIOpenBet

##### Rules of thumb

* Put the multi-key on the same horses everywhere, once.
* The multi-key is about risk margin.

##### Steps

1. Read the NAGME alerts for the horses to watch.
2. Send the bad each-way mails in the morning.
3. For horses that look dangerous, apply a multi-key: open the winner each way book, pick the horse, add the multi-key and save.
4. Do it once in the winner each way market. It applies across all brands.

##### Where it hurts

* None raised.

##### What works

* One multi-key covers every brand.

##### Opportunity

* None raised.

U7

### Remove a popular multi from the sites

Decide and act · UKI racing risk specialist

High frictionUKI racing recording and transcript

Goal
:   Take a popular multi off the sites when it is building momentum and the team doesn't want to lay more.

Trigger
:   A popular multi that is over a threshold, for example one with 372 bets and a big price, going off soon. Mostly at festivals and weekends, when tipsters push multis.

Time and frequency
:   About 10 minutes per brand. Each brand is done by hand.

Tools
:   Popular multis on sitePostman and GitHubPopular configs

##### Rules of thumb

* Remove a popular multi when it is over a threshold we are not comfortable laying and is building momentum.
* Tipping lines and Twitter tipsters drive these, mainly at festivals and weekends.

> it could take 10 minutes for, like, per brandUKI racing walkthrough

##### Steps

1. Spot the multi on the list of popular multis and decide it is over the threshold.
2. Load the popular multi removal in Postman, through GitHub, in the popular configs.
3. Remove the multi by brand, one brand at a time.
4. Check it has gone from each site.

##### Where it hurts

* It is very time-consuming, at about 10 minutes per brand, and every brand is done manually.
* The demonstration failed: environments and sign-ins did not load, possibly because of a VPN or recent updates.
* It has to be done before the race goes off.

##### What works

* The multi can be removed from any site.

##### Opportunity

* Remove a popular multi across all brands in one step.

U8

### Raise limits and liability for big races

Decide and act · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   Let more business on higher-quality races, because pricing confidence is higher.

Trigger
:   Race cards for future days, about 48 hours out, when the day-of-race books come in from operations.

Time and frequency
:   Each day for the next days' races.

Tools
:   Destination Admin (DA)Racing UISlack (private channel)

##### Rules of thumb

* Class 1 and 2 races get higher limits. Class 3 races stay low because pricing confidence is lower 48 hours out.
* Different categories apply for group races and Classes 1 to 4.

##### Steps

1. Look at the race cards for Saturday, about 48 hours out, and the class of each race.
2. In Destination Admin, choose the brands (Betfair, Sky Bet, Paddy Power), horse racing and the meeting.
3. Raise the limits and the liability limits for the high-profile races, for example limits of 2,000 to 3,000 and a liability of 100,000.
4. Pass the message on in the ops private channel, where operations sign off that books are live and mappings are correct.

##### Where it hurts

* None raised.

##### What works

* Limits are set by the team that knows the racing.

##### Opportunity

* None raised.

U9

### Review retail customers, nicknames and fraud flags

Communicate and escalate · UKI racing risk specialist

Some frictionUKI racing recording and transcript

Goal
:   Keep track of sharp customers and suspicious accounts.

Trigger
:   A new account hitting the maximum, a customer consistently beating the price, or a new account that looks wrong.

Time and frequency
:   Throughout the day.

Tools
:   ePass retail promotionsRITA, IRMA and YodaSlack

##### Rules of thumb

* Notes and master profiles are shared across the racing team, not outside it, for data protection.
* Fraud is a growing concern in risk.

##### Steps

1. Review shop customers, add master profiles and a risk note, for example a newcomer for a certain trainer.
2. Add nicknames to customers connected to stables or in the know.
3. For a suspect new account, open Yoda: the email may not match the name, or look like spam.
4. Raise it in Slack for the fraud team, who link it to other accounts, cards and emails.

##### Where it hurts

* Yoda holds the detail, so opening it takes time for each account, though the right-click from the monitor helps.

##### What works

* Risk notes help the next person who takes a call from the same customer.

##### Opportunity

* None raised.

U10

### Manage bad each-way and extra-place races

Routine and scheduled · UKI racing risk specialist

Some frictionUKI racing recording and transcript

Goal
:   Cut risk on each-way markets that are priced too tight, and on extra-place races.

Trigger
:   A race where the place over-round is below the threshold, and the extra-place races each evening.

Time and frequency
:   The day before, for tomorrow's races. A bot runs at 7pm for extra-place races. The bot saved about 3 hours a week.

Tools
:   Bad each-way sheet (Excel)Destination AdminMarket stake factor bot

##### Rules of thumb

* A race is a bad each-way race if the place over-round is under 100% per place: under 200% for 2 places, 300% for 3, 400% for 4.
* Cut the market stake factor to 0.25 for extra-place races.

##### Steps

1. When traders put in tomorrow's prices, review the races and add the bad each-way ones to the sheet.
2. A bot cuts the place liability: for example from 2,000 or 3,000 down to 500 and 500, and saves it.
3. At 7pm a bot goes through all extra-place races and cuts the market stake factor from 1.0 to 0.25.
4. Traders manage the races manually on the day.

##### Where it hurts

* Doing it by hand per brand would take a long time: tomorrow had 16 extra-place races.
* Some of it still needs manual management on the day.

##### What works

* The bots remove most of the work and were identified in a team working group in the year.

##### Opportunity

* Extend the bots to the remaining manual steps.

U11

### Run and send the end-of-day report

Document and report · UKI racing risk specialist

Some frictionUKI racing recording and transcript

Goal
:   Tell directors how the day went: events and overall margin.

Trigger
:   The end of the day.

Time and frequency
:   About 10 minutes. Quicker on a quiet day, longer on a festival or weekend day.

Tools
:   OpenBet office reportsEnd-of-day figures template (Excel)Outlook

##### Rules of thumb

* The report goes to directors in the company.

##### Steps

1. Run the figures for each brand in the OpenBet office reports: sport bets settled, broken down by sport, horse racing first.
2. Generate the report and open the Excel end-of-day template.
3. Put the figures into the template, then press the button that generates the email.
4. Add key customer notes and operational issues to the email, and send.

##### Where it hurts

* Figures are put into the template by hand, for each brand.
* It takes longer on busy days.

##### What works

* The template generates the email.

##### Opportunity

* Generate the figures and the email without the paste step.

U12

### Respond to racing and running-up alerts

Watch and detect · UKI racing risk specialist

SmoothUKI racing recording and transcript

Goal
:   React when a selection or a multi is building liability.

Trigger
:   A running-up multi monitor hit, or a racing alert when a selection reaches 50% of the liability in a race.

Time and frequency
:   A few minutes.

Tools
:   Running-up multi monitorsRacing alert monitorsSlackGlobal Fieldbook

##### Rules of thumb

* For ante-post, raise limits at selection level. On the day, raise them at event level.
* A running-up alert can be a tipster having a good day, so check whether it is many bets or one.

##### Steps

1. See the alert, for example a 50 each-way accumulator for 339,000 that had won the first three legs.
2. Tell the trader and post in the UKI comms Slack channel for the racing team.
3. Check in Fieldbook whether it is numerous bets or one: single net loss, on-demand liability and biggest payouts, by brand or by selection.
4. For an ante-post selection that is popular, raise the limit at selection level and cut the price after laying.

##### Where it hurts

* None raised.

##### What works

* The monitors alerted two runners before the end, in time to tell the trader.

##### Opportunity

* None raised.

U13

### Trade live races and watch the monitors

Decide and act · UKI racing live trader

SmoothUKI racing recording and transcript

Goal
:   Keep prices right on the meetings being traded, using the information in the bets.

Trigger
:   A live trading shift. Most information arrives between about 9am and 12 noon.

Time and frequency
:   Continuous. A quiet day shows all meetings. A busy day, such as Cheltenham, is filtered to own meetings.

Tools
:   Racing UIBet monitorsGlobal FieldbookBetfair ExchangeRacing Auto Trader

##### Rules of thumb

* Clients play warm early, when the market is less liquid.
* A selection with a large best odds guaranteed liability can cost far more than the stake, so the starting price matters.

##### Steps

1. Trade the meetings in the Racing UI. Core pricing there feeds the other brands.
2. Use the nudges in the UI to differentiate a brand, for example taking more margin where a brand has an extra place offer.
3. Watch the monitors: the warm customers' monitor, the retail monitor and the marks. Nearly every bet on the marks monitor needs a second look.
4. If best odds guaranteed exposure is large, use the Betfair Exchange to try to move the starting price.
5. Let the Racing Auto Trader cut prices: it gives every bet a risk score and cuts a selection when enough warm bets cross a threshold.

##### Where it hurts

* On a busy day the noise needs filtering to your own meetings.

##### What works

* The new Racing UI, when fully functional, is a fantastic piece of kit.
* The global bet monitors let you right-click to Yoda, the market and the selection.

##### Opportunity

* None raised.

U14

### Manage over-round targets

Routine and scheduled · UKI racing live trader

Some frictionUKI racing recording and transcript

Goal
:   Keep each race's margin on target, and competitive.

Trigger
:   Each race. Targets are set by class of race and competitor offers.

Time and frequency
:   Ongoing. Actuals should be within about 1 or 2% of target.

Tools
:   Over-round sheets (Excel)Racing rat (target over-rounds)Racing UI

##### Rules of thumb

* Take less margin when pricing confidence is higher, for example a televised race.
* Always look competitive: targets follow what competitors offer.

##### Steps

1. Read the target over-rounds, built from the number of runners, race class and destination.
2. Compare targets on the left with actuals on the right, and keep them within about 1 or 2%.
3. Set target over-rounds in the racing rat.

##### Where it hurts

* The racing rat is a heritage tool that won't be here much longer. It was a major issue, and the new one is in testing.
* The sheet was built by a colleague and is not read from competitors.

##### What works

* The sheet shows targets against actuals at a glance.

##### Opportunity

* Complete the replacement for the racing rat.

U15

### Apply Rule 4 deductions

Fix and settle · UKI racing live trader

High frictionUKI racing recording and transcript

Goal
:   Apply the Rule 4 deduction when a horse is withdrawn.

Trigger
:   A non-runner. It can come any time, even one minute before the race jumps.

Time and frequency
:   One deduction per non-runner. A change of ground can mean 20 non-runners, so 20 manual entries.

Tools
:   Sky OpenBet

##### Rules of thumb

* Rule 4 deductions are applied manually in Sky OpenBet.

> it's just painful instances of it, and it can be one minute before the race jumpsUKI racing walkthrough

##### Steps

1. See the withdrawal.
2. Apply the Rule 4 deduction manually in Sky OpenBet.
3. Repeat for each non-runner, while still actively trading.

##### Where it hurts

* It is painful: up to 20 deductions during busy periods, with no roadmap to automate it.
* The winner each way reduction could be mirrored, but that is not feasible right now.

##### What works

* None raised.

##### Opportunity

* Apply Rule 4 deductions automatically, mirroring the winner each-way reduction.

U16

### Compile tomorrow's races

Routine and scheduled · UKI racing compilation trader

SmoothUKI racing recording and transcript

Goal
:   Price up all of tomorrow's races.

Trigger
:   A compilation shift: one person covers 9 to 6, the other 11 to 8. Aim to have tomorrow's racing live before 5pm.

Time and frequency
:   Two people split the meetings. The aim is live before 5pm.

Tools
:   Racing UIRacing pricing databaseRace post

##### Rules of thumb

* Everything must total 100%.
* Unexposed horses, such as in maiden hurdles, are harder to price.
* Lower-grade meetings are priced by one person.

##### Steps

1. Look at the race post in the morning to see tomorrow's meetings, and split them between the two compilers.
2. Open the race in the Racing UI and click Compile to open the pricing database.
3. Assign each horse a probability so the race adds to 100%. Shorten horses that are too big.
4. Submit the 100% prices. A National Hunt model's prices populate too.
5. Margined prices combine both sets and competitors' prices, with an over-round set by the quality of the race, for example 114% for an ITV race.
6. Populate the Racing UI. Tick live and general prices so they go on site.

##### Where it hurts

* None raised.

##### What works

* The new pricing database.

##### Opportunity

* None raised.

U17

### Create Sky Bet price boosts and multis

Routine and scheduled · UKI racing compilation trader

Some frictionUKI racing recording and transcript

Goal
:   Offer boosted prices through the day: multis, in-race boosts and daily specials.

Trigger
:   First thing each morning, again in the afternoon and in the evening for tomorrow.

Time and frequency
:   5 to 10 minutes in the morning and afternoon. 8 to 12 multis a day. A single boost is quick, but every race needs one.

Tools
:   Betting opportunities toolPrice Boost tool (GTT Hub)Sky OpenBet

##### Rules of thumb

* Only one price boost is offered per race at a time.
* The strategy is win only on price boosts.
* There is one bumper boost every day, and a super boost at weekends.

> if there's 50 races on today, you'll have to create 50 individual [boosts]UKI racing walkthrough

##### Steps

1. For multis, use the betting opportunities tool: pick the meeting, the winner each way market and the favourite, add two ticks to the 100% price and click Create.
2. For in-race boosts, open the Price Boost tool, pick the racecourse, add the current favourite, edit the wording and save.
3. In Sky OpenBet, undisplay and deactivate the old boost for the race.
4. Untick each way on each boost, one by one.

##### Where it hurts

* With 50 races on, you create 50 individual boosts and untick each way on every one in OpenBet.
* The tool is quick, but the per-race work adds up.

##### What works

* The Sky Bet tool is quick and user-friendly, much more so than the Excel route for Paddy Power.

##### Opportunity

* Create boosts in bulk and untick each way automatically.

U18

### Create Paddy Power racing specials in Excel

Routine and scheduled · UKI racing compilation trader

High frictionUKI racing recording and transcript

Goal
:   Create tomorrow's racing specials for Paddy Power.

Trigger
:   Each day, for the next day's racing.

Time and frequency
:   Longer than the Sky Bet tool.

Tools
:   Excel templatesMPM

##### Rules of thumb

* Add one nudge for Paddy Power, where Sky Bet gets two.
* Try not to run the same doubles on Paddy Power and Sky Bet.

> the Excel sheets are… can be quite troublesome… they can crash a lotUKI racing walkthrough

##### Steps

1. Open the saved Excel template and name it, for example Friday's racing specials.
2. Pick the date and horse racing, find the racecourse and add each favourite and its time.
3. Add the selection names by copy and paste.
4. Click Add to Sheet, then upload to MPM and add one nudge for Paddy Power.
5. Keep the doubles slightly different from Sky Bet's where possible.

##### Where it hurts

* The Excel sheets can crash a lot and give far more trouble than the Sky Bet tool.
* They are not as streamlined, so the work takes longer.
* The team hopes a project will pick this up next year.

##### What works

* Saved templates make a start easier.

##### Opportunity

* Replace the Paddy Power Excel templates with a tool like the Sky Bet one.

U19

### Create manual markets in MPM

Routine and scheduled · UKI racing compilation trader

SmoothUKI racing recording and transcript

Goal
:   Offer extra markets that no feed provides.

Trigger
:   Every day for meeting spreads and the favourites index. Ad hoc for high-profile National Hunt specials.

Time and frequency
:   Daily.

Tools
:   MPM

##### Rules of thumb

* Offer a meeting spread for every UK and Irish meeting.

##### Steps

1. For every UK and Irish meeting, create a meeting spread: a total winning distance market with bands such as under 34, 34 to 51 and over 51.
2. Create a favourites index market: points for each favourite that wins or places.
3. Create ad hoc National Hunt specials for high-profile horses.

##### Where it hurts

* None raised.

##### What works

* MPM handles the manual creation.

##### Opportunity

* None raised.

### UKI Central risk tasks (K), team lead and risk traders

K1

### Work the alert monitor for external alerts

Watch and detect · UKI Central risk team lead

Some frictionUKI Central risk recording and transcript

Goal
:   Review the alerts that still come through the alert monitor: anomaly detection, liability alerts and double settlements.

Trigger
:   An alert in the Global Alert Monitor. Almost all bet-level alerts moved to the bet monitors a little under a year ago.

Time and frequency
:   Not timed. The alert monitor was empty during the session, so the full workflow was not shown.

Tools
:   Alert inbox (GAM)SlackLiabilities Hub

##### Rules of thumb

* Bet-level alerting lives in the bet monitors. The alert monitor keeps the external alerts, plus one or two things the monitors can't filter.
* A decent chunk of liability alerts are false positives: the rule worked as set, but the threshold is probably too loose.
* The racing desk uses it less. Alerts back up and then get cleared in one go.

> we get 5 alerts for every double settlement that comes through, which obviously isn't perfect eitherUKI Central risk walkthrough

##### Steps

1. Claim the alert as soon as it appears.
2. Review it. For an unusual price, ask the relevant trading team in Slack whether the price is right. For customer behaviour, such as many max bets in quick succession, review the customer and change their stake factor or book factor.
3. For a liability alert, follow the steps written into the rule: a quick sense check at the lower levels, and flagging to a team lead or the risk director at the higher ones.
4. Mark it with a category, for example liability reviewed with no action, or refer to team lead.

##### Where it hurts

* The alert has no sport, so the alert monitor can't send a double settlement to the right desk. It fires into every desk instead, so one double settlement raises five alerts.
* Splitting the shifts by football and sports means no single desk can own them without the risk of being missed.
* Many liability alerts need no action.

##### What works

* The rules spell out for the trader what to do at each step.

##### Opportunity

* Send double settlement alerts only to the right sport desk.

K2

### Review the day's football liabilities in the liabilities hub

Watch and detect · UKI Central risk team lead

High frictionUKI Central risk recording and transcript

Goal
:   Spot liability worth acting on, and check that the prices behind it are sensible.

Trigger
:   Several times a day, most of all on busy football days. Outrights and long-running markets are filtered out with a seven-day window.

Time and frequency
:   Every day, several times a day.

Tools
:   Liabilities HubGlobal FieldbookBrand and competitor sites

##### Rules of thumb

* Sort multis by bet count. A payout sort is full of lottery-style bets at huge prices.
* A popular multi at a short price is not notable from a liability view.
* If a request bet has a far bigger price than the same bet built on the site, the price is probably wrong.

> there's no indication of which numbers are bigger than othersUKI Central risk walkthrough

##### Steps

1. Filter to events in the next 7 days, to hide outrights that have sat there for weeks.
2. Check multis, sorted by bet count rather than payout. Look at the most popular ones against their price.
3. Check singles, sorted by payout. Requested bets and novelty specials show up here.
4. Check same-game multis, sorted by payout.
5. For a bet typed up by hand, build it as a bet builder on the site. If the builder price is far lower, ask football traders to review the price.
6. Note anything for the liability mail.

##### Where it hurts

* Numbers are hard to read: only an M or a K tells you the size, so an M can hide in a column of figures. A colour-coding extension helps but was not working that day.
* You can't filter out combinations with only a few bets, which Fieldbook can do.
* The liability engine ignores payout caps, so a bet can show 7 trillion pounds when the customer would get at most 1 million.
* Liability on the same bet as a single selection and as a builder has to be added up by hand.
* There is no way to forecast how multis running on to the next fixtures would pay out.

##### What works

* The hub covers all the brands, and the team is moving more work into it.

##### Opportunity

* Apply payout caps, add colour coding and a minimum bet-count filter.
* Add what-if forecasting for multis running on to the next fixtures.

K3

### Create and tune liability rules

Routine and scheduled · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Alert on liability that matters, with the right threshold for each kind of market.

Trigger
:   A new product or a pricing bug, and now and then a review of the whole framework.

Time and frequency
:   Most weeks none. About 100 rules were created in one go when the team moved to the new hub.

Tools
:   Liabilities Hub

##### Rules of thumb

* Rules follow sport, grade of competition (tier 1 is about the top 50, tier 2 the rest) and market type (core or non-core).
* Always add subclass filters, because one bet at a million to one would otherwise trigger an alert.
* Start low and stretch, rather than set it high and never see it fire.
* Exclusions hide a selection without deleting the rule. Clear them out over time.

##### Steps

1. Define the rule: sport, tier, core or non-core market and the threshold. This is the hard part.
2. Create it in the hub with the standard fields and sport filters.
3. Sense-check it with the rest of the leadership team.
4. Start with a low threshold, watch how often it fires, then stretch it.

##### Where it hurts

* Many fields are the same on every rule, but there is no template to pre-fill them.

##### What works

* Creating a rule is simple. Defining it is the effort.

##### Opportunity

* A template for new rules.

K4

### Create and tune anomaly detection alerts

Routine and scheduled · UKI Central risk trader and alert builder

Some frictionUKI Central risk recording and transcript

Goal
:   Alert, or suspend, when bets or prices look unusual.

Trigger
:   Trader feedback about recurring poor business, such as a few bets in quick succession that turn out to be known results, late bets or a wrong price.

Time and frequency
:   Half a day or less for a brand new alert. About 30 to 40 alerts are live. Not a monthly job.

Tools
:   Anomaly Detection UIDatabricksSlackAI agent

##### Rules of thumb

* Brand matters only for a local suspension. To suspend on three brands, you need three alerts.
* Suspending is a yes or no choice. No means it only warns the trader.
* Test new alerts in a Slack channel first, and tighten the thresholds.
* Exclude markets where recreational betting is expected, such as the 15 minutes before kick-off.

> it's quite hard to see, as you can see here, like, all these alerts that are liveUKI Central risk walkthrough

##### Steps

1. Open the anomaly detection tool and copy an existing alert if there is a similar one, since there is no duplicate button.
2. Set the name, brand, data source, what to alert on (bets, events, multis, windowed liabilities or price jumps) and whether it should suspend automatically.
3. Set where it goes (Slack, the alert monitor or both), the time window, the silencing period and the time sensitivity.
4. Write the filter, like a where clause, and the logic, for example 5 bets from 5 customers.
5. Use Databricks to check the thresholds, then send it to a test Slack channel and watch how often it fires before going live.

##### Where it hurts

* You can only filter the list by brand and name, so you can't see which alerts go to which desk or Slack channel.
* Old alerts stay in the list.
* The front end is on the poor side, and a multi-brand option is only a month or two old.
* An AI agent to help write alerts is new and little used.

##### What works

* The team splits the alert building across more people, which helps.

##### Opportunity

* Create one alert across several brands.
* Filter alerts by desk or Slack channel.

K5

### Respond to an automatic suspension

Fix and settle · UKI Central risk trader and alert builder

Some frictionUKI Central risk recording and transcript

Goal
:   Check a suspended market, fix the price if it is wrong, and put the market back.

Trigger
:   An alert in Slack, for example three restricted or max bets from new customers on a cards market.

Time and frequency
:   Not timed.

Tools
:   SlackMPMGRAC UI

##### Rules of thumb

* Most automatic suspensions are lifted in MPM, because traders find it easier than opening another tool.
* The automation tool only reverts, and is brand specific. It can't change a price.

##### Steps

1. Read the alert in Slack and click the link to MPM.
2. Check whether the price is right against the industry.
3. Change the price in MPM if it is wrong.
4. Revert the suspension, in MPM or in the automation tool.

##### Where it hurts

* How long a suspension lasts is hard to see. Downtime is patched together and hard to measure.
* The automation tool is underused on the UKI side, because traders can do it all in MPM.

##### What works

* The automation tool gives a better log of who changed what and when.

##### Opportunity

* Show suspension downtime, and who lifted it.

K6

### Review a customer from the bet monitor

Review and approve · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Decide whether a customer needs a stake factor change, and leave context for the next person.

Trigger
:   A bet on the monitor that needs a second look, for example a customer on the marks monitor.

Time and frequency
:   Not timed. The monitors move fast.

Tools
:   Bet monitorsOpenBet customer viewYodaBetfair Exchange link

##### Rules of thumb

* A price much bigger than the exchange means the customer was right and the price needs a review.
* Hide noise on the monitor without changing the monitor's own filters.

##### Steps

1. Right-click the bet and jump to the customer view in OpenBet.
2. Scroll through their bet history and decide whether to change the stake factor or the liability group.
3. Leave a comment for the next person who looks at the account.
4. Use the link to the Betfair Exchange to check whether our price was far too big.
5. Filter or exclude noise, for example novelty specials, and export bets to a CSV when the monitors move too fast to review.

##### Where it hurts

* The market link goes to MPM, but not to OpenBet, for a one-brand suspension.
* Several links, such as the DA ones and the error logging tool, are rarely used.

##### What works

* Right-click links to OpenBet, MPM, the liabilities and the exchange, and a CSV export, save a lot of time.

##### Opportunity

* None raised.

K7

### Review every bet on a pricing error

Fix and settle · UKI Central risk team lead

Some frictionUKI Central risk recording and transcript

Goal
:   Find all the customers on a wrong price and limit the damage.

Trigger
:   A selection that has taken a lot of bets and turns out to be a pricing error.

Time and frequency
:   Daily use of the tool. Errors vary.

Tools
:   Global FieldbookYodaBet monitors

##### Rules of thumb

* Block withdrawals when there is a significant error and the bet hasn't settled yet.
* Operations use the same page to reprice, void and run resettlement calculations.

##### Steps

1. Open the singles net loss page and click the bet count on the selection.
2. Filter to our own destinations.
3. Review each customer, and change stake factors if needed.
4. Open the customer's account in Yoda through the links added by a browser extension.
5. If the bet has not settled yet, suspend the account or block withdrawals so funds can't leave.

##### Where it hurts

* The page breaks when sorted by P&L and loads slowly.
* This bet view is missing in the new platform, and the team says it will need it.

##### What works

* Described as the most important tool: it gives a quick route to review every customer, and an automation already blocks withdrawals in some cases.

##### Opportunity

* Keep this bet view in the new platform.

K8

### Slow liability growth on one multi

Decide and act · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Cap how much one specific combination can win, without suspending anything.

Trigger
:   A bet builder or multi that is growing liability on the team's brands while global pricing is fine.

Time and frequency
:   Not timed.

Tools
:   OpenBet risky payouts toolLiabilities Hub

##### Rules of thumb

* Cap rather than suspend, because customers back parts of the combination organically and the same selections appear in other bets.
* Event-level limits are too high for builders, so a cap on the group is the lever.

##### Steps

1. Find the selections in OpenBet and put them all in one colour group.
2. Open the risky payouts limits tool.
3. Set the maximum a bet with all those legs can win, for example 1,000.

##### Where it hurts

* None raised.

##### What works

* It lowers limits for one group of selections without touching anything else.

##### Opportunity

* None raised.

K9

### Remove a popular bet builder from the module

Decide and act · UKI Central risk team lead

High frictionUKI Central risk recording and transcript

Goal
:   Take a popular builder off the page when it is at a liability the team no longer wants to lay.

Trigger
:   A popular builder at, for example, 5 million liability. Mostly weekends and busier days.

Time and frequency
:   Most weekends at least once, and sometimes five or six in a row. Quicker once you have the ID and are logged in.

Tools
:   Popular builders pagePostmanGitHub

##### Rules of thumb

* Only the top five show, so pulling one promotes the sixth.
* The list used to work for the first ten, and now takes 50.

> if this ever broke, I would be definitely stuckUKI Central risk walkthrough

##### Steps

1. Copy the builder's ID from the page.
2. Open the Postman collection and the GitHub repository.
3. Paste the ID into a file in the repository, with a date so it can be overwritten later.
4. Commit the change and open a pull request. No one approves it, so merge anyway.
5. Check the builder drops off the page. The next one moves up into the top five.

##### Where it hurts

* Postman is the only use the trader has for it, and if it broke he would be stuck.
* You wait to log in to GitHub with two-factor sign-in, and Postman has to be opened.
* The approval rules have no approver, so the team bypasses them.
* There is no admin page where you can remove a builder.

##### What works

* Once set up, pulling several at once is easy.

##### Opportunity

* An admin page to remove a popular builder.

K10

### Unfeature a requested bet

Decide and act · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Take a heavily backed request-a-bet off the top of the page so liability grows more slowly.

Trigger
:   A featured request-a-bet that has hit liability thresholds.

Time and frequency
:   Rare.

Tools
:   Price boost tool

##### Rules of thumb

* Removing it from view slows liability without stopping customers who back it from a tipster.

##### Steps

1. Open the tool and find the game.
2. Find the request-a-bet selection.
3. Unfeature it, so it leaves the customer's line of sight.

##### Where it hurts

* The trader opened the wrong tool in the demo and had to look for the right one.

##### What works

* It slows liability without suspending anything.

##### Opportunity

* None raised.

K11

### Send the liability mail

Document and report · UKI Central risk trader

High frictionUKI Central risk recording and transcript

Goal
:   Tell senior stakeholders what a busy football night could cost, with running commentary.

Trigger
:   A busy football evening or a big sporting night, sent as close to kick-off as possible.

Time and frequency
:   One mail per kick-off time: 3 or 4 on a busy Saturday, one on a night when all the games are together. Prep starts hours earlier, then a last-minute rush.

Tools
:   Liability mail workbook (Excel)Global FieldbookLiabilities HubLooker tableEmail

##### Rules of thumb

* Send close to kick-off so the figures are accurate: a million at 7:30 can be two million at kick-off.
* One mail per game start time.
* The last leg matters most: late games carry the largest figures.

> there's always a mad scramble in the last 5 minutes to get it out on timeUKI Central risk walkthrough

##### Steps

1. Start the Excel template early in the day, with the fixture, a short narrative and the commercial offers.
2. Fill in the biggest liabilities from Fieldbook (singles net loss) and the hub.
3. Add the current-day P&L from a special Looker table, and the accumulator exposure from a script.
4. Add the heat map for the game, the last-leg view, and the top same-game builders copied from the SGM view.
5. Update the figures just before kick-off and send.

##### Where it hurts

* Figures come from several sources, and some from scripts outside the tools.
* No matter how much is prepared, there is a rush in the last five minutes.
* Figures are pasted in by hand.
* There is no good forecast for multis running on to the next fixtures, so the mail can only say losses will compound.

##### What works

* The template generates the mail in the same format every time.

##### Opportunity

* Build the mail from the tools instead of pasting into Excel.

K12

### Change limits and bet delays on a market template

Decide and act · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Tighten a market that performs badly, for example one that attracts late bets.

Trigger
:   A market performing poorly, such as an in-play market that gets late bets from people at the game.

Time and frequency
:   Rare, and mostly by senior people.

Tools
:   Global Type Hierarchy (GTH)

##### Rules of thumb

* Limits scale by the event: a game in for 1,000 late to lose makes this market 100.
* A change here is global, so tell the other brands first. Most traders don't have access.

##### Steps

1. Find the market template, by browsing the hierarchy or searching by name or market type ID.
2. Edit the late-to-lose, least and most stake and liability limit, or a competition's default bet delay.
3. Save, after clearing the change with other brands.

##### Where it hurts

* None raised: the edit is simple. Gathering the data to decide is the hard part.

##### What works

* A simple tool with a big impact.

##### Opportunity

* None raised.

K13

### Find out who changed something

Watch and detect · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Work out who did something, and when, to follow up.

Trigger
:   A selection with a nudge it shouldn't have, or a suspension nobody can explain.

Time and frequency
:   Very occasional. A handful of times.

Tools
:   Audit UIMPM

##### Rules of thumb

* Widen the date range if nothing shows.

##### Steps

1. Put the event or match ID in the audit tool.
2. Read the updates and interactions from traders, with times.
3. Follow up with the person.

##### Where it hurts

* None raised.

##### What works

* It identifies who did it and when.

##### Opportunity

* None raised.

K14

### Suspend a market in an emergency

Decide and act · UKI Central risk team lead

SmoothUKI Central risk recording and transcript

Goal
:   Stop a flood of bets on a wrong price.

Trigger
:   A market flooding in that is clearly wrong, such as a 500 to 1 shot that should be evens.

Time and frequency
:   Rare.

Tools
:   MPMBet monitorsSlack

##### Rules of thumb

* Risk shouldn't suspend globally, because it is a UKI risk team. Flag to football or sports first.
* Risk can suspend locally for UKI brands, but not for another brand's markets.
* A suspension in MPM is global.

##### Steps

1. Spot the flood on the bet monitor.
2. Flag it to football or the sports team in Slack.
3. If it is a complete emergency, suspend the market in MPM.

##### Where it hurts

* No quick link to suspend on a single brand in OpenBet.

##### What works

* Global suspension in MPM is quick.

##### Opportunity

* None raised.

05

Part 3 of 4

# Across the tasks

Patterns, strengths and what to change

Contents

Across

## Across the tasks

6 min readThe same few patterns of friction show up in many tasks.

### Which tools each task needs

| Task | Slack | Bet monitor | Customer Risk UI | GeoComply | Alert inbox (GAM) | Liabilities Hub | Liability Engine | Anomaly Det. and GRAC | Bet Management | MPM and MSPM | Global Fieldbook | Excel macro | Error Logging Tool | Incident Reporter | Databricks | DA | Email | Tennis UI | Spreadsheets | Feeds, portals and tour sites | Brand and competitor sites | Pricing models (in-house) | Racing UI, boost and pricing tools | OpenBet | RITA, IRMA and Yoda | Postman and GitHub | GTT Hub admin tools (GTH, Audit UI) | Tools |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **R1** Watch live bets for bad prices and customers |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **R2** Review a customer and change their stake factor |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **R3** Verify an account's location and devices |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **R4** Handle a liability alert |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **R5** Tell leadership about a large liability |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **R6** Respond to a flood of sharp bets |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **R7** Create or tune an alert rule |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **O1** Investigate a settlement query |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **O2** Escalate to the right trading team |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **O3** Fix and resettle a settlement error |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **O4** Document and cost a settlement error |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **O5** Record known results and late bets |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **O6** Sweep for delayed events and display errors |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **O7** Approve and review requests |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **O8** Routine and weekend tasks |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T1** Watch the tennis bet monitors |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T2** Cut and manage live prices |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T3** Check the server at the start of a match |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T4** Match prices to competitors and sweep the sites |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T5** Watch the alert monitor for price and late-start alerts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T6** Investigate a suspended or stuck match |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T7** Answer brand queries |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T8** Profile a suspicious customer |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **T9** Raise an integrity concern |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **T10** Build the daily tennis schedule |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **T11** Assign matches and plan the rota |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T12** Fill the weekly tournament checklist |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T13** Create and revise outrights |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **T14** Raise and chase feed tickets |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **T15** Log an error report |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G1** Set up the price management monitors |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G2** Watch the monitors and claim alerts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **G3** Cut prices across feed providers |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **G4** Cut in-house model prices |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G5** Re-set and re-time feed-driven golf markets |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **G6** Set up and revise outrights |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **G7** Set up fixtures for MMA and boxing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G8** Answer brand queries and settlement requests |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **G9** Log an error and warn brands |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G10** Profile warm customers |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **G11** Check price history in DA |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **G12** Handle a provider outage |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **G13** Watch same-game parlay builds |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **G14** Hand over between shifts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U1** Start the shift: handover, payout checks, arbs and the greyhound model |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 |
| **U2** Interrogate field books for early market movers |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U3** Review RITA risk reports, watchlists and accounts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U4** Run bet clearance for retail shops and phones |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U5** Review double settlements over the payout threshold |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U6** Prepare for dangerous horses: NAGME alerts, each-way mails and multi-keys |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U7** Remove a popular multi from the sites |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U8** Raise limits and liability for big races |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U9** Review retail customers, nicknames and fraud flags |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U10** Manage bad each-way and extra-place races |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U11** Run and send the end-of-day report |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U12** Respond to racing and running-up alerts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U13** Trade live races and watch the monitors |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **U14** Manage over-round targets |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U15** Apply Rule 4 deductions |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **U16** Compile tomorrow's races |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **U17** Create Sky Bet price boosts and multis |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U18** Create Paddy Power racing specials in Excel |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **U19** Create manual markets in MPM |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **K1** Work the alert monitor for external alerts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **K2** Review the day's football liabilities in the liabilities hub |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **K3** Create and tune liability rules |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **K4** Create and tune anomaly detection alerts |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **K5** Respond to an automatic suspension |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **K6** Review a customer from the bet monitor |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **K7** Review every bet on a pricing error |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| **K8** Slow liability growth on one multi |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **K9** Remove a popular bet builder from the module |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **K10** Unfeature a requested bet |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **K11** Send the liability mail |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| **K12** Change limits and bet delays on a market template |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| **K13** Find out who changed something |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2 |
| **K14** Suspend a market in an emergency |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 3 |

Solid dot: used in every run of the task. Ring: used when needed.

### Where each task sits in the new structure

August 2026 structure. A suggested mapping from each pillar's responsibilities. Confirm with the pillar leads.

| Task | Pillar now | Note |
| --- | --- | --- |
| R1 Watch live bets for bad prices and customers | Pillar 1, Trading | Sport pods, with risk and trading together. |
| R2 Review a customer and change their stake factor | Pillar 1, Trading | Customer decisions move inside the pods. |
| R3 Verify an account's location and devices | Pillar 1, Trading | Integrity questions go to Pillar 2. |
| R4 Handle a liability alert | Pillar 1, Trading | Splitting alerts into sport desks fits the pod model. |
| R5 Tell leadership about a large liability | Pillar 1, Trading | Not stated in the deck. Likely pod leads. Confirm. |
| R6 Respond to a flood of sharp bets | Pillar 1, Trading | Automation is built with Pricing Transformation. |
| R7 Create or tune an alert rule | Unclear | Could sit in Pillar 1, with Risk Intelligence, or with Pricing Transformation. Confirm. |
| O1 Investigate a settlement query | Pillar 2, Trading Operations & Protection | Post-match settlement is now in its remit. |
| O2 Escalate to the right trading team | Pillar 2, Trading Operations & Protection | Routes work to the sport pods. |
| O3 Fix and resettle a settlement error | Pillar 2, Trading Operations & Protection | Needs trading in the pods to confirm the fix. |
| O4 Document and cost a settlement error | Pillar 2, Trading Operations & Protection | Operations and Assurance, with the assurance specialist. |
| O5 Record known results and late bets | Pillar 2, Trading Operations & Protection | Compliance and integrity sit in the same team. |
| O6 Sweep for delayed events and display errors | Pillar 2, Trading Operations & Protection | Real-time outage and incident management is in its remit. |
| O7 Approve and review requests | Pillar 2, Trading Operations & Protection | Compliance and integrity. |
| O8 Routine and weekend tasks | Pillar 2, Trading Operations & Protection | With Pricing Transformation for automation. |
| T1 Watch the tennis bet monitors | Pillar 1, Trading (tennis desk) | Not shown as its own pod on the chart. Confirm. |
| T2 Cut and manage live prices | Pillar 1, Trading (tennis desk) | Pricing is the core of the pod's mission. |
| T3 Check the server at the start of a match | Pillar 1, Trading (tennis desk) | With the Tennis Next Gen team for any tooling. |
| T4 Match prices to competitors and sweep the sites | Pillar 1, Trading (tennis desk) | Brand sites are run by the brands. |
| T5 Watch the alert monitor for price and late-start alerts | Pillar 1, Trading (tennis desk) | The alert monitor is a shared platform tool. |
| T6 Investigate a suspended or stuck match | Pillar 1, Trading (tennis desk) | Feed providers are external. |
| T7 Answer brand queries | Pillar 1, Trading (tennis desk) | Brands raise queries. Settlement checks touch Pillar 2. |
| T8 Profile a suspicious customer | Pillar 1, Trading (tennis desk) | Brand teams act on the flag. |
| T9 Raise an integrity concern | Pillar 1, Trading (tennis desk) | Integrity sits in Pillar 2. |
| T10 Build the daily tennis schedule | Pillar 1, Trading (tennis desk) | A setup shift. Candidate for Pricing Transformation. |
| T11 Assign matches and plan the rota | Pillar 1, Trading (tennis desk) | Performance Excellence handles formal people planning. |
| T12 Fill the weekly tournament checklist | Pillar 1, Trading (tennis desk) | Candidate for Pricing Transformation. |
| T13 Create and revise outrights | Pillar 1, Trading (tennis desk) | Candidate for Pricing Transformation. |
| T14 Raise and chase feed tickets | Pillar 1, Trading (tennis desk) | Root causes go to regulatory and compliance in Pillar 2. |
| T15 Log an error report | Pillar 1, Trading (tennis desk) | The Error Logging Tool is used by every team. |
| G1 Set up the price management monitors | Pillar 1, Trading (Global Sports) | Candidate for R&T Product. |
| G2 Watch the monitors and claim alerts | Pillar 1, Trading (Global Sports) | The alert monitor is a shared platform tool. |
| G3 Cut prices across feed providers | Pillar 1, Trading (Global Sports) | Feed providers are external. |
| G4 Cut in-house model prices | Pillar 1, Trading (Global Sports) | In-house models are built with the pod. |
| G5 Re-set and re-time feed-driven golf markets | Pillar 1, Trading (Global Sports) | MPM is core platform, and compliance reporting sits in Pillar 2. |
| G6 Set up and revise outrights | Pillar 1, Trading (Global Sports) | Candidate for Pricing Transformation. |
| G7 Set up fixtures for MMA and boxing | Pillar 1, Trading (Global Sports) | Little needed. |
| G8 Answer brand queries and settlement requests | Pillar 1, Trading (Global Sports) | Brands raise requests. Settlement touches Pillar 2. |
| G9 Log an error and warn brands | Pillar 1, Trading (Global Sports) | The Error Logging Tool is used by every team. |
| G10 Profile warm customers | Pillar 1, Trading (Global Sports) | Brand teams act on the flag. |
| G11 Check price history in DA | Pillar 1, Trading (Global Sports) | Brands refresh events and fix margination. |
| G12 Handle a provider outage | Pillar 1, Trading (Global Sports) | Grafana alerting and the kill switch are platform tools. |
| G13 Watch same-game parlay builds | Pillar 1, Trading (Global Sports) | Risk Intelligence could help. |
| G14 Hand over between shifts | Pillar 1, Trading (Global Sports) | Handover runs on a Slack workflow. |
| U1 Start the shift: handover, payout checks, arbs and the greyhound model | Not on the August 2026 FanDuel chart (UKI) | Confirm where UKI racing sits. |
| U2 Interrogate field books for early market movers | Not on the August 2026 FanDuel chart (UKI) | Risk Intelligence could help. |
| U3 Review RITA risk reports, watchlists and accounts | Not on the August 2026 FanDuel chart (UKI) | RITA is led by a risk team lead. |
| U4 Run bet clearance for retail shops and phones | Not on the August 2026 FanDuel chart (UKI) | Retail contact stays with risk. |
| U5 Review double settlements over the payout threshold | Not on the August 2026 FanDuel chart (UKI) | The settlement block is a platform tool. |
| U6 Prepare for dangerous horses: NAGME alerts, each-way mails and multi-keys | Not on the August 2026 FanDuel chart (UKI) | Confirm where UKI racing sits. |
| U7 Remove a popular multi from the sites | Not on the August 2026 FanDuel chart (UKI) | Candidate for R&T Product. |
| U8 Raise limits and liability for big races | Not on the August 2026 FanDuel chart (UKI) | Operations signs off books and mappings. |
| U9 Review retail customers, nicknames and fraud flags | Not on the August 2026 FanDuel chart (UKI) | The fraud team acts on the flag. |
| U10 Manage bad each-way and extra-place races | Not on the August 2026 FanDuel chart (UKI) | Built with the automation team. |
| U11 Run and send the end-of-day report | Not on the August 2026 FanDuel chart (UKI) | Candidate for Pricing Transformation. |
| U12 Respond to racing and running-up alerts | Not on the August 2026 FanDuel chart (UKI) | Confirm where UKI racing sits. |
| U13 Trade live races and watch the monitors | Not on the August 2026 FanDuel chart (UKI) | The Racing UI is core platform. |
| U14 Manage over-round targets | Not on the August 2026 FanDuel chart (UKI) | A replacement for the racing rat is in testing. |
| U15 Apply Rule 4 deductions | Not on the August 2026 FanDuel chart (UKI) | No automation roadmap yet. |
| U16 Compile tomorrow's races | Not on the August 2026 FanDuel chart (UKI) | The pricing database is core platform. |
| U17 Create Sky Bet price boosts and multis | Not on the August 2026 FanDuel chart (UKI) | Candidate for Pricing Transformation. |
| U18 Create Paddy Power racing specials in Excel | Not on the August 2026 FanDuel chart (UKI) | A project may pick this up next year. |
| U19 Create manual markets in MPM | Not on the August 2026 FanDuel chart (UKI) | Little needed. |
| K1 Work the alert monitor for external alerts | Not on the August 2026 FanDuel chart (UKI) | The alert monitor is a shared platform tool. |
| K2 Review the day's football liabilities in the liabilities hub | Not on the August 2026 FanDuel chart (UKI) | Risk Intelligence could help. |
| K3 Create and tune liability rules | Not on the August 2026 FanDuel chart (UKI) | Built by the risk leadership team. |
| K4 Create and tune anomaly detection alerts | Not on the August 2026 FanDuel chart (UKI) | Alert building is shared across the team. |
| K5 Respond to an automatic suspension | Not on the August 2026 FanDuel chart (UKI) | The automation tool is a platform tool. |
| K6 Review a customer from the bet monitor | Not on the August 2026 FanDuel chart (UKI) | Links come from the monitors. |
| K7 Review every bet on a pricing error | Not on the August 2026 FanDuel chart (UKI) | The same view serves operations. |
| K8 Slow liability growth on one multi | Not on the August 2026 FanDuel chart (UKI) | An OpenBet tool. |
| K9 Remove a popular bet builder from the module | Not on the August 2026 FanDuel chart (UKI) | No admin page yet. |
| K10 Unfeature a requested bet | Not on the August 2026 FanDuel chart (UKI) | Rare. |
| K11 Send the liability mail | Not on the August 2026 FanDuel chart (UKI) | Candidate for Pricing Transformation. |
| K12 Change limits and bet delays on a market template | Not on the August 2026 FanDuel chart (UKI) | Senior people only. |
| K13 Find out who changed something | Not on the August 2026 FanDuel chart (UKI) | Rare. |
| K14 Suspend a market in an emergency | Not on the August 2026 FanDuel chart (UKI) | Flagging to football comes first. |

### Who hands work to whom

| From | To | Via | What is passed | Friction |
| --- | --- | --- | --- | --- |
| Risk | Trading | Slack, shared monitors | Pricing concerns and liability alerts | August 2026 redesign: risk and trading integrate inside sport pods. On 16 October the two were still separate. |
| Customer service | Trading Operations & Protection | Slack form in the escalation channel | Settlement queries and disputes | Ownership shown only by an emoji. |
| Trading Operations & Protection | Sport trading pods | Slack workflow form per sport, or the group-sports and tennis channels | Event, selection, MPM link, result | Staff must know which team covers which sport. |
| Trading Operations & Protection | Assurance and all teams | Error report email and a weekly Tuesday digest | Costed errors | The log's data is wiped when the event leaves Fieldbook. |
| Trading Operations & Protection | VIP manager | Direct message | VIP wagers voided over $5,000 | VIP status is one tool away. |
| Risk | Leadership | Email or Slack | Large liabilities with odds, true price and margin | Manual, and checked by hand that it was sent. |
| Overnight (Melbourne) | Dublin team | Handover notes in Slack, at 8am | What happened and what is flagged | Quality depends on what the last person wrote. |
| Trading Operations & Protection | Compliance colleague | Tag in Slack | Suspect listings such as a 'TBA' event | Ad hoc, by name. |
| Trading Operations & Protection | Engineering | Incident intake form in Slack | Platform gaps such as dead-heat resettlement | One thread reached 115 replies. |
| Risk | Rule owner | Request to turn on a back-tested alert | New alert rules | Everything goes through one person. |
| Brand teams | Tennis trader | Slack queries form | Settlement, missing matches and price queries | Service level of about 5 minutes. One person covers pre-match. |
| Tennis trader | Brand teams | Slack comms form | Outages, injuries and missing tournaments | Manual, and brands must activate tournaments themselves. |
| Tennis trader | Brand teams | Weekly tournament snapshot from the handover checklist | Upcoming tournaments with grade, surface and unique ID | Copied by hand from tour websites. |
| Tennis trader | Brand teams | Slack profiling form | Customers who beat the price or look suspicious | Details are copied from the monitor. |
| Tennis trader | Integrity team | Note in the integrity channel | Suspicious betting patterns | Relies on a trader noticing. |
| Tennis trader | Feed providers | Provider ticket portal | Missing data and umpire errors | A separate portal per provider, with chasing. |
| Setup shift | Traders | Schedule workbook and match tags | The day's matches and who trades them | Built by hand over about 4 hours. |
| Melbourne | Dublin tennis team | Handover note in Slack | What happened overnight and what is left in the schedule | Unfinished schedule work passes between teams. |
| Brand teams | Global Sports desk | Slack queries workflow and settlement request channel (with an MPM link) | Price queries and settlement discrepancies | Batches of requests, with results hunted across sources by hand. |
| Global Sports desk | Feed providers | CTRL app (BetRadar), request form (BetGenius), Slack channels (DL, SIS) | Price changes the team can't make itself | A different route per provider. BetGenius takes about 4 to 5 minutes at best. |
| Global Sports desk | Brand teams | Error Logging Tool, trading comms and the profile channel | Errors, warnings and context on warm customers | Brands void by hand after a shortened tournament, and nothing detects it. |
| Price management shift | Next shift, then Melbourne | Slack workflow, three times a day | Outstanding issues, settlement reminders, planned outages and monitor snippets | A lot lands on Melbourne because of US finishing times. |
| Trading Operations & Protection | Regulators | Direct outreach, where required | Confirmation that known-result wagers were handled correctly | Confirmed in writing, not observed. |
| International racing team | UKI racing risk | Slack sign-off at 7am | Overnight handover, including open bet verification payouts | A clear sign-off. |
| Operations | UKI racing risk and trading | Private Slack channel | Day-of-race books live, mappings checked and limits raised | Sign-offs live in a private channel. |
| Retail shops | UKI racing risk | Live chat and phone | Bet approval requests and calls about sharp customers | Constant through the day. |
| UKI racing risk | Fraud team | Raised in Slack | Suspect accounts to link to other accounts, cards and emails | Detail sits in Yoda. |
| UKI racing risk | Racing trading | Verbally and in the UKI comms channel | Big accumulators, popular selections and liability | Fast, but not recorded anywhere. |
| UKI racing risk | Directors | End-of-day email | The day's events, margin and key customer notes | About 10 minutes, with figures pasted in by hand. |
| UKI Central risk | Football and sports trading | Slack | Price checks for alerts, errors and wrong prices | Risk shouldn't suspend globally, so flagging comes first. |
| UKI Central risk | Senior stakeholders | Liability mail | What a busy football night could cost, with commentary | Pasted into Excel, with a rush before kick-off. |
| UKI Central risk | Operations | The Fieldbook bet view | Repricing, voids and resettlement calculations | The same page serves both teams. |
| Traders | Alert builders | Feedback in conversation | Recurring patterns of poor business | Alerts are built from trader feedback. |

### Rules of thumb the experts follow

| Rule | What it says | Tasks |
| --- | --- | --- |
| Stake factor | 1 is the default limit. 2 doubles it, 50 is a VIP, 0.01 is 1% of the limit. The internal ladder is 1, 2, 4, 8, 12. | R2 |
| Liability groups | Arber, High Risk, VIP, Low Risk, Super Whale, Tipping Service, Unreviewed, Standard. | R1 R2 |
| In-play delay (BIR) | Typically 3 to 8 seconds before a live bet is accepted. | R2 |
| Raising a limit | Look for consistent limit-hitting, not one big bet. Check notes first, and whether the account changed hands. | R2 |
| Liability alerts | Alerts at $50M, $100M and $150M. Next alert at $250M. Suspension at $350M, which is also the agreed ceiling. | R4 |
| Max stake | $1 on an exact combination, used to stay under the ceiling. | R4 |
| Alert KPI | Time to claim, not time to finish. | R4 |
| Sharp tip flood | Sharp accounts bet within 5 to 10 seconds. The rule fires on at least two distinct customers in a short window. | R6 R7 |
| Alert noise | An alert firing every 5 to 10 minutes isn't detecting anomalies. | R7 |
| Settlement query | If the game is finished and the market is open, escalate without deep investigation. | O1 |
| Overdue market | Flag events 3 hours after the start. The report runs every 2 hours. | O6 |
| Error severity | SEV2 over $25,000. SEV1 over $50,000. Extra care over $10,000 in a state. | O5 |
| VIP void | Voiding a VIP wager over $5,000 means telling the VIP manager. | O5 |
| Large withdrawal | A $25,000 withdrawal is reviewed for fraud signs. | O7 |
| What is recorded | Only FanDuel brands, and only straight bets, in the error log. | O4 |
| Worrying bets | Black cells on the tennis monitors are the worrying ones. A max-bet monitor shows customers maxing out a market. | T1 |
| Cutting a price | Don't cut at the same moment as the auto trader, or the price is double cut. Check the incidents first. | T2 |
| Matching competitors | Keep in line with competitors and don't go much shorter. It is hard to know who is right. | T2 T4 |
| Trusted sources | Trust only the official feeds (ATP, WTA, ITF), not public score sites. | T6 |
| Medical timeouts | Matches stay suspended during medical timeouts, and reopen when play resumes. | T2 T6 |
| Server check | The serving player must match the official feed exactly at the start of a match. | T3 |
| Brand queries | Pick up a brand query within about 5 minutes. The form says whether it is in play. | T7 |
| One trader per tournament type | Don't mix high-grade and low-grade tennis on one trader. | T10 T11 |
| Doubles in Europe | Doubles are not offered in Europe, a trading decision. | T10 |
| Tournament IDs | Every tournament has a unique ID, because grades can clash (W35 and W15). | T12 |
| Outrights | Take prices from competitors. A second person checks before release. | T13 |
| Error reports | Anyone can raise one on any shift. Choose all brands when unsure. | T15 |
| Claiming alerts | Claim an alert within about 30 seconds. There is no service level to act. | G2 |
| Who owns alerts | The price management shift owns every alert. Whoever trades a UFC fight or a golf event claims its alerts. | G2 |
| Provider can't act in time | Suspend rather than wait. A table tennis match can be over in 15 minutes. | G3 |
| Compare dates as well as teams | The same sides can meet several times in a few months, so check the date when comparing a result or a price. | G3 G8 |
| Golf markets after a round | Turn feed-driven golf markets back from 'is off' to not active and re-time them, for compliance and reporting. | G5 |
| Small events | Clone a competitor's prices for small events. They don't turn over enough to price from scratch. | G6 |
| Resettlement | Unresolve in MPM, change the result, update, resettle, then log the error and tell brands. Once brands have settled, you can't void. | G8 |
| Error reports | Send to every brand unless it only affects FanDuel. For a possible six-figure error, also use trading comms. | G9 |
| Re-releasing after an outage | Sense-check prices before re-releasing sports, within about 10 to 15 minutes of the fix. | G12 |
| VIP trends | VIP customers have stake factors 20 to 50 times a standard customer's, so a trend of warm bets matters. | G10 |
| Settlement block | A payout over about 50,000 is blocked and double-checked before it is pushed through. | U5 |
| Bad each-way race | A race is bad each-way if the place over-round is under 100% per place: under 200% for 2 places, 300% for 3, 400% for 4. | U10 |
| Extra-place races | A bot cuts the market stake factor from 1.0 to 0.25 for extra-place races at 7pm. | U10 |
| Limits by race class | Class 1 and 2 races get higher limits. Class 3 stays low because pricing confidence is lower 48 hours out. | U8 |
| Ante-post limits | Raise limits at selection level for ante-post, and at event level on the day. | U12 |
| Multi-keys | Put a multi-key on the same dangerous horses once, in the winner each way market. It applies to every brand. | U6 |
| Sharp customers | The sharpest customers can be restricted to win only, or to SP only. | U4 |
| Margin by race | Take less margin where pricing confidence is higher, for example 114% on a televised race. | U14 U16 |
| Price boosts | Offer one price boost per race at a time, win only. One bumper boost a day, and a super boost at weekends. | U17 |
| Rule 4 | Apply the Rule 4 deduction manually in Sky OpenBet for each non-runner. | U15 |
| Popular multis | Take a popular multi off when it is over a threshold we are not comfortable laying and is building momentum. | U7 |
| Liability alert framework | Rules follow sport, tier (1 is about the top 50 competitions) and core or non-core markets, at high thresholds. Many fire as false positives. | K1 K3 |
| Double settlement alerts | A double settlement alert fires into every desk, so five alerts per event, so none is missed. | K1 |
| Start low, then stretch | Start new alert thresholds low and stretch them, rather than set them high and never see them fire. | K3 K4 |
| Test before live | Send a new alert to a test Slack channel and watch how often it fires before it goes live. | K4 |
| Risk and global suspensions | UKI risk flags to football or sports first and suspends locally. A global suspension only in a real emergency. | K14 |
| Sort multis by bet count | A payout sort fills with lottery-style bets at huge prices, so sort by bet count. | K2 |
| Check by building it | If a requested bet was typed up by hand, build it as a bet builder on the site and compare the price. | K2 |
| Liability mail timing | Send the mail as close to kick-off as possible, one mail per kick-off time, so the figures are accurate. | K11 |
| Block withdrawals | On a significant error that hasn't settled, suspend the account or block withdrawals so funds can't leave. | K7 |
| Cap, don't suspend | Cap what one combination can win rather than suspend, so everyday bets stay available. | K8 |
| Template changes are global | A change to a market template affects every brand, so tell the other brands first. | K12 |
| Popular builders | Pull a popular builder when its liability is too big. Only the top five show, so the sixth moves up. | K9 |

### Friction that repeats across tasks

| Pattern | What it looks like | Tasks |
| --- | --- | --- |
| Carrying IDs and names between tools | Event, selection, ramp and customer IDs are copied from tool to tool by hand. | R2 R4 O1 O2 O3 O4 |
| The data you need is one tool away | VIP status, winners and losers, settlement time, the combined-bet ID, Eastern Time. | R2 R4 O1 O5 |
| Manual counting and converting | Bet counts by state, Eastern Time, resettling market by market, building a combined-bet ID. | R4 O3 O4 O5 O8 |
| Rare, costly cases with no tool | Dead-heat undo, one side win and one side void, combined-bet voids. | O3 O5 |
| Hand-built tools on a single machine | The Incident Reporter (owned by Pricing Transformation) opens locally, the macro's author left, and checks run as scripts. | O4 O5 O6 |
| Sign-ins and checks mid-task | Verification prompts, a separate tennis console, and 'a little bit overkill' checks on read-only sites. | O1 O6 |
| Status lives in Slack threads | Ownership is an emoji, and one incident thread had 115 replies. | R4 O1 O2 O3 |
| Spreadsheets hold what the tools don't | The tennis day runs on a schedule of about 700 matches, a checklist by time of day, a weekly tournament sheet, a ticket tracker and the rota. Global Sports, UKI racing and UKI Central risk run outrights, specials, reports and the liability mail from Excel. | T3 T10 T11 T12 T14 G6 G14 U11 U14 U18 K11 |
| Alerts shared across unrelated sports | Tennis shares one alert monitor with Global Sports, risk opens each alert to see the sport, and at Global Sports one person claims every alert. At UKI Central risk, a double settlement alert can't name its sport, so it fires into every desk, five alerts for one event. | R4 T5 G2 U5 K1 |
| Change lands faster than people absorb it | A new pricing model, a built-in aces option last week, and monitors and Fieldbook moving to GTT Hub. | T1 T2 T5 |
| Each provider is a different route | A price is changed in an app for one provider, on a form for another and in Slack for a third. | G3 G8 G12 |
| Every brand is a separate job | A popular multi takes about 10 minutes per brand to remove. Each way is unticked boost by boost. Limits are set brand by brand. | U7 U8 U10 U17 |
| Screens are hard to read at a glance | Only an M or a K shows the size of a number, there is no colour, and small combinations can't be filtered out. The team built a browser extension to fix it. | K2 K6 K7 |
| Knowledge sits with one person | Postman is used for one job, by one person, who says he'd be stuck if it broke. | K9 |

06

Contents

Strengths

## What already works

1 min readColour, notes, automation, forms and checklists already do real work.

A fair report names what already goes well. These strengths are worth protecting when anything changes.

#### Bet monitor

* Colour coding of stake factor and limits.
* A right-click menu that reaches 16 tools.
* Shared with trading, and watched by brand teams too.

#### Customer notes

* A reusable audit trail for review and training.
* Bet notes pin a comment to one bet.

#### Automation

* GRAC cut a flood of about 200 bets to about 5 or 6.
* The UMR and the Massachusetts app already do part of the work.
* The tennis auto trader and the built-in aces option remove manual steps.

#### Forms and tools for operations

* Bet Management is quick for copy and paste.
* Slack forms are 'very user-friendly'.
* The Incident Reporter 'does make the process a little bit easier'.

#### Tennis tools

* One click suspends a match for everybody, and one nudge cuts every market.
* Slack forms for queries, comms and profiling are easy to scan.
* Feed ticket portals reply fast, and are better than email.

#### Planning aids

* The setup checklist gives a reference of tasks.
* A bot builds most of the daily schedule and emails it.

#### UKI Central risk tools

* Bet monitors are the main way to spot trouble, with right-click links to OpenBet, MPM, the liabilities and the exchange.
* Fieldbook is called the most important tool, with a quick route to review every customer on a bad price.
* The risky payouts tool caps one combination without touching anything else.
* Rules and alerts are tested in a Slack channel before they go live.

#### UKI racing tools

* Right-click from the global bet monitors to Yoda, the market and the selection saves a lot of time.
* The new Racing UI and pricing database, and the quick Sky Bet boost tool.
* Bots for bad each-way and extra-place races saved about 3 hours a week.
* Since the move to GTT Hub, 'an awful lot of positives'.

07

Contents

Opportunities

## Opportunities by task

3 min readThirty-eight opportunities. The ones touching the most tasks, with the clearest evidence, come first.

Impact and effort are the researcher's judgement, to be checked with engineering. Effort colours run the other way: red is high effort.

| Opportunity | Tasks | Evidence | Impact | Effort | Likely owner |
| --- | --- | --- | --- | --- | --- |
| Show key customer data inline in the monitor, keeping links for depth | R1 R2 R3 | The menu already has 16 links. A decision takes 2 to 4 minutes and the team makes 40 to 100+ a day. | High | Med | R&T Product, with the Pillar 1 pods |
| Combined-bet ID on demand, alerts routed to sport desks, and a link from each alert into its tool | R4 | A 4 to 5 minute workaround. 200 to 300 alerts a day. | High | Med | R&T Product |
| Void and resettle many events from one file, including combined bets | O3 O5 | A 20-event outage once meant every market one by one. Bulk Actions is a burden beyond about 3 markets. | High | Med | R&T Product, with Pillar 2 |
| Undo a dead heat, and set one side win and one side void | O3 | 1,400+ wagers, a P3-High incident still with engineering. | High | High | R&T Product and engineering |
| A global error log that keeps its data and records multis | O4 | 5 to 6 years old. Data wiped when the event leaves Fieldbook. | Med | Med | R&T Product, with Pillar 2 |
| Automate the routine tasks: unbooking by time window, Massachusetts notices, stat-change resettlement | O8 O3 | Fully manual and easy to forget. | Med | Med | Pricing Transformation, with Pillar 2 |
| Show VIP status, winners and losers, settlement time and Eastern Time where the team works | O1 O5 | Raised several times in the ops session. | Med | Low | R&T Product |
| A guided alert rule builder | R7 R6 | Rules are query-style and only a few people can create them. | Med | High | R&T Product, with Risk Intelligence |
| Draft leadership messages from the alert and track that they were sent | R5 | Fully manual. | Med | Low | Pricing Transformation |
| Give the team-built tools a supported home | O4 O5 O6 | The Incident Reporter now has an owner (Pricing Transformation) and becomes the main route, but opens locally. The macro's author left two years ago. | Med | Low | Pricing Transformation and R&T Product |
| Lighter sign-ins for read-only result websites | O1 O6 | 'A little bit overkill'. | Med | Low | IT and security, outside R&T |
| One queue for approvals, parked bets and reviews, with context | O7 | One approval was missed. Parked bets arrive by email. | Med | Med | Pillar 2, with R&T Product |
| Give tennis its own alerts, separate from Global Sports | T5 G2 | Shared monitor, a loud alarm, mostly false alerts. The trader's first change. | High | Med | R&T Product, with Global Sports |
| Use the Tennis UI as the daily schedule, with a 'not priced' filter and the reason | T3 T10 T11 | About 4 hours a day for about 700 matches. The UI already knows each match's state. | High | Med | Pricing Transformation, with the tennis team |
| Generate the weekly tournament checklist and IDs from the feeds | T12 | The biggest manual task. Copied from websites, with no AI alternative yet. | High | Med | Pricing Transformation |
| Show the auto trader's actions beside the nudge control | T2 | A trader and the auto trader can cut at the same moment. | Med | Low | R&T Product, with the Tennis Next Gen team |
| An outright builder that pulls competitor prices and drops eliminated players | T13 | 20 to 30 minutes to create and about 20 a day to revise. | Med | Med | Pricing Transformation |
| One tracker for provider tickets, with the error report prefilled | T14 T15 | Many tickets in separate portals, with chasing for root causes. | Med | Low | Pricing Transformation |
| A flag-customer button on the monitor that posts the profiling form | T8 | Details are copied from the monitor into the form by hand. | Med | Low | R&T Product |
| Clear monitor names and training for new starters | T1 | Old monitors linger, and the labels are hard to explain. | Med | Low | Performance Excellence |
| Right-click links from a hot bet to the competitor price, the provider and the price-adjustment screen | G3 | 60 to 80 price changes a day, each a manual hunt across tools and providers. | High | Med | R&T Product |
| A price management option that opens the day's monitors automatically | G1 | 15 to 20 minutes to set up every morning. | Med | Low | R&T Product |
| Show 'is off' on the MPM main page and add a bulk time changer | G5 | About an hour a shift on golf re-timing, with about 40 tabs. Would roughly halve the time. | High | Low | R&T Product (MPM backlog) |
| Open the error log pre-filled from an MPM market | G8 G9 | Event details are typed in again. Resettlements run 4 to 7 a day. | Med | Low | R&T Product |
| Direct result links for settlement requests | G8 | Different sources per sport, found by web search. Requests come in batches of six. | Med | Med | R&T Product, with Global Sports |
| A monitor for same-game parlay builds, linked to Fieldbook and liability | G13 | No view of what customers build or the prices they take. The only check is to rebuild it on a brand site. | High | High | R&T Product, with Risk Intelligence |
| A provider-level kill switch | G12 | The kill switch is by sport, so a BetRadar issue means suspending everything. | Med | Med | R&T Product |
| Remove a popular multi across all brands in one step | U7 | About 10 minutes per brand, through Postman and GitHub, with environment problems on the day. | High | Med | R&T Product |
| Apply Rule 4 deductions automatically, mirroring the winner each-way reduction | U15 | Up to 20 non-runners, applied by hand in Sky OpenBet, as little as a minute before the race. | High | High | R&T Product and engineering |
| Replace the Paddy Power specials Excel templates with a tool like the Sky Bet one | U18 | The sheets crash a lot and take longer than the Sky Bet tool. | High | Med | Pricing Transformation |
| Create price boosts in bulk and untick each way automatically | U17 | 50 races means 50 boosts, each unticked by hand in OpenBet. | Med | Low | Pricing Transformation |
| Send double settlement alerts only to the right sport desk | K1 | The alert has no sport, so it fires into every desk: five alerts for one event. | High | Med | R&T Product |
| Apply payout caps in the liabilities hub, and add colour coding and a minimum bet-count filter | K2 | Payouts show trillions where caps apply, sizes are hard to read, and small combinations can't be filtered out. | High | Low | R&T Product |
| Forecast multis running on to the next fixtures | K2 K11 | No way to say what liability would be if the next favourites also win. Mails can only say losses will compound. | Med | High | R&T Product with Risk Intelligence |
| An admin page to remove a popular bet builder, instead of Postman and GitHub | K9 | A messy path with two-factor sign-in, a bypassed approval, and one person who knows it. | High | Med | R&T Product |
| Build the liability mail from the tools instead of pasting into Excel | K11 | Figures from several sources and a last-minute rush before kick-off. | High | Med | Pricing Transformation |
| A template for new rules, a duplicate button, and filters by desk or Slack channel | K3 K4 | Fields repeat on every rule, alerts are copied by hand, and you can't see where each one goes. | Med | Low | R&T Product |
| Create one alert across several brands | K4 | Three brands need three alerts with the same logic. | Med | Low | R&T Product |

Owners are suggestions from the pillar missions in the August 2026 deck. Pricing Transformation takes rapid-iteration, smaller projects, and R&T Product owns the core platform. Confirm with each lead.

08

Part 4 of 4

# Evidence and next steps

What this rests on and what is still open

Contents

Method

## What we studied

1 min readSix recorded sessions give strong evidence for most tasks, and thinner evidence for a few.

#### Risk session

16 October 2026, 68 minutes. One FanDuel risk expert working on NFL, on one ultrawide screen. Customer profiling, liability alerts, anomaly detection and GRAC. Transcript and screen share.

#### Operations session

16 October 2026, 84 minutes. One Trading Operations & Protection specialist from the legacy CXO team, now merged with compliance. Settlement queries, error reports, late bets, approvals and routine tasks. Transcripts and screen share.

#### Tennis session

2 November 2026, 79 minutes. One tennis trader (Global Sports), three years in the team, who often takes the setup shift. Live and pre-match trading, alerts, feeds, queries, the daily schedule, the weekly checklist, outrights, tickets and error reports. Transcript and screen share.

#### Global Sports session

3 November 2026, 91 minutes. One Global Sports trader who specialises in golf and MMA and covers the price management and sports proposition shifts. Price changes across feed providers, alerts, outrights, fixtures, settlement requests, error reports, outages and handover. Transcript and screen share.

#### UKI racing session

5 November 2026, 76 minutes. A group session with three people from the UKI racing desk: a risk specialist, a live trader and a compilation trader. Risk shift, live trading, compilation, price boosts and specials, limits, settlements and reports. Transcript and screen share.

#### UKI Central risk session

12 November 2026, 88 minutes. A group session with three people from the UKI Central risk team: a team lead, a risk trader, and a risk trader who builds alerts. Alerts, liabilities, anomaly detection, Fieldbook, bet monitors, limits and the liability mail. Transcript and screen share.

### Sessions at a glance

| Session | Desk | People | Date | Minutes | Tasks rated |
| --- | --- | --- | --- | --- | --- |
| Risk | FanDuel risk (NFL) | 1 | 16 October | 68 | 7 |
| Operations | FanDuel Trading Operations & Protection | 1 | 16 October | 84 | 8 |
| Tennis | Tennis desk | 1 | 2 November | 79 | 15 |
| Global Sports | Global Sports (golf and MMA) | 1 | 3 November | 91 | 14 |
| UKI racing | UKI racing desk | 3 | 5 November | 76 | 19 |
| UKI Central risk | UKI Central risk | 3 | 12 November | 88 | 14 |
| **Total** |  | **10** |  | **486** | **77** |

FanDuel is 2 of the 10 people but about 54% to 67% of April survey respondents (11% of November). The two UKI desks are 6 of 10 people against 17% of April respondents (36% of November).

### How the tasks were built

* The operations specialist replied in writing to the task list: it was broadly right, and the reply added compliance work, confirmed the Incident Reporter's owner and role, confirmed the UMR as a SQL script, and said request-driven work cannot be given a frequency.
* All six transcripts were read in full. The screen share was sampled about once a minute and key screens read closely, to confirm tool names, steps and thresholds.
* Times and thresholds are the participants' own words. Nothing was timed live.
* For operations, the walkthrough and its screen recording are the only source.
* The service blueprints place each pain and opportunity on the step where it fits best. That placement is the researcher's judgement, not something participants said.
* Team names and ownership come from the August 2026 R&T redesign deck. Individual names are not used.
* Friction ratings (high, some, smooth) are the researcher's judgement from what was seen and said, not a measure. Nobody else has rated the same tasks.
* Task counts depend on how finely each session was split into tasks, so 'x of y tasks' is a guide, not a rate. Compare desks with care.

### How far to trust it

| Evidence | Confidence | What it covers |
| --- | --- | --- |
| Done or shown step by step on screen | High | R1, R2, R3, O1, O2, O4, O5, O6, T1, T2, T6, T7, T8, T10, T12, T14, T15, G1, G2, G3, G4, G6, G7, G8, G9, G10, G11, G14, K2, K3, K4, K5, K6, K7, K8, K9, K11, K12, K13, U1, U2, U3, U4, U5, U6, U8, U9, U10, U11, U12, U13, U14, U16, U17, U19 |
| Described, and shown in part | Medium | R4, R5, R6, R7, O3, O7, O8, T3, T4, T5, T9, T11, T13, G5, G12, G13, K1, K10, K14, U7, U15, U18 |
| Reported in writing, not observed | Low | C1 to C3 and A1, listed in the appendix and not rated |

### Limits

* Ten people, six of them in two group sessions. Risk and operations are on FanDuel, tennis and Global Sports serve several brands, and the two UKI desks are separate teams. Other desks and sports may work differently.
* The risk session ran at a quiet hour, so no live alert was worked from claim to finish. Tennis was a live day, but not every task happened during it.
* Sessions were narrated, so real shifts may run faster. The gallery video, which shows faces, was not analysed.
* Transcripts are automatic and mis-hear tool names. Names here were checked on screen.
* C1 to C3 and A1 were reported in writing by someone new to the process. The Global Sports trader was not on a price management shift that day, so a few steps were described rather than done.

09

Contents

Next steps

## Open questions and next steps

1 min readEighteen questions that live shadowing and a few short chats could close.

* **How often do the rare cases come up?** Dead heats, games ended early and large combined-bet voids. A cost per incident would rank them.
* **Will the move to sport pods change R4 and R6?** The August 2026 redesign integrates risk and trading in each pod. On 16 October the risk expert said the change was still weeks away.
* **Where is the Incident Reporter hosted, and who supports it?** Its owner is confirmed (Pricing Transformation), and it will be the operations team's main point of contact.
* **How do the compliance tasks work step by step, and how often?** Test events, new tennis tournaments by state and launches (C1 to C3). The specialist is new to them, so ask a colleague who runs them, and plan to shadow.
* **Who holds the volumes?** Strategic Insights is the single source of truth for trading performance. Start with Risk Intelligence and Trading Intelligence.
* **Do racing and UKI Central risk see the alert monitor the same way?** The UKI Central team says racing alerts back up and are cleared in one go. UKI racing says the double-settlement alert has become much quieter. Ask both.
* **How will UKI racing's work change after the move to the new tools?** The team starts testing the GBP tools on Monday 9 November. Walk through the same tasks before and after, to measure the difference.
* **How do the other UKI desks work?** Greyhounds and Sky Bet operations were mentioned but not shown. UKI Central football traders and the UKI overnight team were not part of the session.
* **When will UKI Central risk move into the new platform?** Batch 1 testing started the week of 9 November with no real customers yet, and the team says the Fieldbook bet view is missing there.
* **Do other Global Sports traders work the same way?** Golf and MMA are covered. Rugby, table tennis, esports and cycling are not, and the trader noted dedicated traders on big events.
* **How often is a tournament shortened, and who detects it?** A golf event cut from four rounds to three had no detection, and brands void by hand.
* **Can a monitor link to the competitor price and the provider?** Ask R&T Product how feasible the right-click links are.
* **Is the Tennis UI the right home for the daily schedule and the weekly checklist?** Ask the Tennis Next Gen team.
* **How long do the tennis routines really take?** Only the schedule (about 4 hours) and outrights (20 to 30 minutes) were timed.
* **Do other desks work the same way?** UKI, Sportsbet and International were not part of these sessions.
* **Live shadowing.** Two senior NFL traders (Dublin and US) were offered, and an operations visit is being planned. A live shift would show claiming and working a real alert, which the quiet risk session didn't.
* **What is the Comps tab group** on the risk screen? It was not discussed.

10

Contents

Appendix

## Appendix

5 min readEvery tool seen, tasks reported in writing, and a short glossary.

### All 71 tools and systems seen

| Tool | Used for | Tasks |
| --- | --- | --- |
| Slack | Intake, forms, reminders, approvals, handover | R1 R4 R5 R6 O1 O2 O3 O5 O6 O7 O8 T4 T6 T7 T8 T9 T11 T12 T13 T14 T15 G2 G3 G8 G9 G10 G11 G12 G14 U1 U3 U8 U9 U12 K1 K4 K5 K14 |
| Bet monitor (Global Bet Monitor) | Live bets, with a right-click menu to 16 tools | R1 R2 R6 R7 T1 T2 T4 T8 T9 G1 G2 G3 G4 G10 G14 U1 U2 U4 U9 U12 U13 K6 K7 K14 |
| Customer Risk UI (Customer Risk Settings) | Stake factor, liability group, BIR factor, linked accounts, notes, risk metrics | R2 R3 O5 |
| GeoComply | Location map, device history, linked accounts | R2 R3 |
| Alert inbox (Global Alert Monitor, GAM) | Claim, comment and clear alerts | R4 R6 T5 G1 G2 G13 U5 K1 |
| Liabilities Hub (GLHUI) | Self-serve view of the biggest liabilities | R4 G13 K1 K2 K3 K8 K9 K11 |
| Liability Engine UI tool | Alert and suspension thresholds, max stakes (separate site) | R4 |
| Anomaly Detection (ADUI) | Pattern rules and alerts | R6 R7 K1 K4 K5 |
| GRAC | Automated market suspensions and reversals | R6 K5 |
| Bet Management (BMUI) | Bet details, manual settlement, unsettle, audit panel | O1 O3 O5 |
| MPM (Manual Product Management) | Market status, settlement, BIR delay, start time, outrights | O1 O2 O3 O4 T7 T13 G3 G5 G6 G7 G8 G12 U18 U19 K5 K13 K14 |
| MSPM | Manual actions, activity log, event refresh, catalogue validation, override | O3 |
| Jenkins | Refreshes that amend settlement | O3 |
| Global Fieldbook | Cost of affected bets, look-back past the monitors, Singles Net Loss report | O4 T7 G2 G13 U1 U2 U12 U13 K2 K7 K11 |
| Excel macro workbook | Bet count and stake by state | O4 |
| Error Logging Tool | Records settlement errors and emails teams | O4 T14 T15 G8 G9 G11 |
| Incident Reporter (built by Pricing Transformation) | Documents known results and pricing issues, void CSV. The team's main route going forward | O5 |
| BetProtect void tool | Cohort voids from a CSV | O5 |
| Bulk Actions UI | Bulk void and resettle, one event and market at a time | O5 |
| DA | Event booking, market management, event history, unbooking, price history | O5 O6 O8 G11 U8 U10 |
| Databricks | UMR query, Massachusetts app, check scripts | O3 O6 O8 K4 |
| Provider websites and feed consoles (for example Infront) | Official results and feeds, separate sign-ins | O1 O2 O6 T2 T3 T5 T6 T7 |
| Brand sites (FanDuel, Paddy Power) | Checks what customers can see and compares prices | O6 T1 T2 T4 T6 T10 T13 |
| Outlook and email | Leadership messages, error reports, reviews, the daily schedule email | R4 R5 O4 O7 T10 U6 U11 |
| Salesforce | Large-withdrawal reviews | O7 |
| OpenBet | Parked-bet alerts and checks | O7 |
| Product Catalogue | Market details, risk management, racing, selections | O1 |
| V2 Kill Switch | Reached from the monitor menu | R1 |
| Customer Nicknaming and Customer Dashboard | Reached from the monitor menu | R1 |
| Betfair Exchange | Link from the monitor menu | R1 U13 K6 |
| ChatGPT | Workaround to build a combined-bet ID | R4 |
| Box score scrapers | Flag NBA and NHL stat changes | O8 |
| Tennis UI (TUI) | Match list, scoreboard, incidents, nudges, hold serve, suspend, trader tags, match feed | T1 T2 T3 T4 T5 T6 T10 T11 T12 |
| Tennis Next Gen (pricing model and auto trader) | Prices tennis markets and cuts them automatically | T2 |
| Singles Net Loss (Global Fieldbook report) | Bets and losses over the last 24 hours | T1 |
| Competitor sites (for example Bet365) | Price comparison and outright prices | T2 T4 T10 T13 G3 G6 G7 G13 |
| Feed provider ticket portals | Raise and track incidents with feed providers | T14 |
| Tennis schedule workbook (Excel) | The day's matches, colour coding, trader tags, server check | T3 T10 T11 |
| Tennis handover checklist workbook (Excel) | Weekly tournament list with IDs, sent to brands | T12 |
| Tennis setup checklist workbook | Task list by day and time with priorities | T10 T14 |
| Schedule bot and uploader | Scrapes feeds and emails the schedule, adds tournaments | T10 |
| Slack workflow forms (queries, comms, profiling) | Route brand queries, outage comms and customer profiling | T4 T7 T8 T9 G3 G8 G10 G14 |
| Tour websites (ATP, WTA, ITF) | Source for tournament names and grades | T12 |
| Sports proposition task list (Excel) | Standard weekly tasks for the shift: golf re-timing, build-up checks, outright revisions and settlements | G5 G6 G14 |
| Price scraper and outright price sheet | A scraper captures competitor prices, copied to Excel with the team's own 100% prices, then pasted into MPM | G6 |
| DA price history (Latest State page) | Price history, timestamps and an event's lay-to-lose and liability limit | G11 |
| Provider price tools: CTRL (BetRadar), BetGenius request form, Slack channels (DL, SIS) | How a price is changed at each feed provider | G3 |
| In-house models (MMA, boxing, golf same-game parlays) | Prices the team sets itself, with a nudge control | G4 |
| Grafana auto-suspend for BetRadar | Suspends and reactivates markets when provider prices stop updating | G12 |
| Arb checkers and US exchange comparisons | Price comparison beside the monitors | G1 G2 |
| Results sites and the esports stats app | Sources to confirm a result | G8 |
| IMG Arena stream | A second stream for fights and golf leaderboards | G2 |
| Racing UI and the racing pricing database (GTT Hub) | Core race pricing, nudges by brand, a Compile button that opens the pricing database | U6 U8 U10 U13 U14 U16 U17 |
| Racing Auto Trader (RAT) and the Auto Traders UI | Risk-scores every bet and cuts prices automatically. The greyhound model is switched on and off per meeting. A replacement is in testing | U1 U13 U14 |
| Over-round sheets (Excel) | Target against actual over-round by race, built by a colleague | U14 |
| Bad each-way sheet and the market stake factor bot | The sheet lists bad each-way races. A bot cuts place liability, and at 7pm cuts the stake factor for extra-place races | U10 |
| Price Boost tool and the betting opportunities tool (Sky Bet) | Create price boost multis and in-race boosts | U17 K10 |
| Paddy Power specials workbook (Excel) | Saved templates for racing specials, uploaded to MPM | U18 |
| OpenBet (trading interface and office reports) | Brand checks, settlement blocks, Rule 4 deductions, boosts and reports | U1 U4 U5 U6 U11 U15 U17 K6 K8 |
| RITA, IRMA and Yoda | Customer risk profiling, an AI report, recommended stake factors and account details | U3 U9 K6 K7 |
| Postman and GitHub (popular multi removal) | Remove a popular multi from each brand through the popular configs | U7 K9 |
| Agent workspace (live chat) and retail phones | Bet clearance for shops | U4 |
| End-of-day figures template (Excel) | Figures from the OpenBet reports pasted in, then an email is generated | U11 |
| NAGME alerts | Runners for the trainers to watch | U6 |
| OpenBet risky payouts limits tool | Groups selections and caps what a combination can win | K8 |
| Global Type Hierarchy (GTH) | Market template limits, late-to-lose and competition bet delays | K12 |
| Audit UI | Who changed what, and when, for an event | K13 |
| Chrome extensions (colour coding and quick links) | Team-built: colour-codes liability figures and adds links to Yoda | K2 K7 |
| Liability mail workbook (Excel) | Template that turns pasted figures into the stakeholder mail | K11 |
| Accumulator exposure script and the current-day P&L Looker table | Scheduled figures for the liability mail | K11 |
| AI agent for building alerts | A new helper for writing anomaly detection alerts | K4 |

### Tasks reported in writing by operations (not rated)

The operations specialist replied in writing that the task list was broadly right, and added these. They are reported, not observed, so they have no friction rating, timing or quote. The specialist is new to the compliance process after the restructure.

| Task | What was reported | Tools |
| --- | --- | --- |
| C1 Keep test events and wrong listings off site | Over a weekend a number of test events were created, and the team had to make sure they did not appear on site. Described in writing as critical. | Not stated |
| C2 Check new tennis tournaments by state | Newly created tennis tournaments are reviewed so they are only offered in the applicable states. Confirmed in writing, and seen in part in the recording. | Not stated |
| C3 Prepare for launches | The team is heavily involved in launches such as the recent college basketball launch. The specialist was not directly involved. | Not stated |
| A1 Request-driven work | Customer bet history, open wagers, price and line history, Datadog IDs, settlement blocks, unblocking resettlements and OBP resettlements. They arrive in a private channel and other channels the team is tagged into, so no meaningful frequency or duration can be given. | Slack |

### Glossary

| Term | Meaning |
| --- | --- |
| Stake factor | A multiplier on a customer's betting limit. |
| Liability | What the company would pay if a set of bets all won. |
| Combined bet (parlay) | A bet with several selections. Each combination has a liability ID. |
| BIR delay | The short wait before a live bet is accepted. |
| GAM | Global Alert Monitor, the alert inbox. |
| GRAC | Global Risk Automation Center, which suspends markets automatically. |
| MPM and MSPM | Tools for market status, settlement and overrides. |
| UMR | Unsettled Market Report. Currently a SQL script the team runs every two hours to find potentially delayed or unsettled bets. A more automated version is expected. |
| CXO | The customer-facing operations team (legacy name). It now sits in Trading Operations & Protection, with compliance, assurance and integrity. |
| Pillars and pods | Since August 2026 the work is organised in five pillars. Pillar 1, Trading, works in sport-focused pods that bring risk and trading together. |
| Known result | A bet placed after the result was already known. |
| Resettle | Correct a wrong settlement: preload, unsell, resell. |
| IAP portal | The older portal that hosts the bet monitors. It is being decommissioned as monitors move to GTT Hub. |
| Tennis UI (TUI) | The tennis trading tool in GTT Hub, for match lists, nudges, suspensions and the match feed. |
| Nudge (BPA) | A one-click cut of the match price for player A or player B. It applies to every market. |
| Auto trader | The part of the Tennis Next Gen model that cuts prices by itself when bets arrive. |
| Outright | A market on who wins a whole tournament. |
| Setup shift | A shift that builds tomorrow's schedule and handles the weekly tournament checklist, outrights and tickets. |
| Price management (PM) shift | A shift that watches the monitors and alerts and changes prices across all sports. |
| Sports proposition (SP) shift | A shift of market revision, set-up, queries, settlements and outages. |
| Is off | A flag on an event that says it has started. It is shown inside each event in MPM, not on the main page. |
| Same-game parlay (SGP) | A bet that combines selections from one match or event. |
| Feed provider | A company that supplies prices and results, such as BetGenius, BetRadar, SIS or DL. |
| UKI racing | The UK and Ireland racing desk for Paddy Power, Betfair and Sky Bet: risk, live trading and compilation. |
| Compilation | Pricing tomorrow's races from scratch, by assigning each horse a probability that sums to 100%. |
| Over-round | The total of the prices' implied probabilities. Above 100% is the bookmaker's margin. |
| Rule 4 | A deduction applied to winning bets when a horse is withdrawn. |
| Multi-key | A risk setting put on dangerous horses so multis on them take less. |
| NAGME alerts | Runners for the trainers to watch from the previous day. |
| Popular multi | A multi that many customers are backing, often pushed by tipsters. |
| Risky payouts limits tool | An OpenBet tool that caps how much a group of selections can win. |
| Anomaly detection and GRAC | Alerts built from bet and price patterns. GRAC is the version that can suspend automatically. |
| Liability mail | A mail to senior stakeholders on a busy football night, saying what the night could cost. |
| Heat map | A table of what the brands would lose at each scoreline of a game. |
| Last leg | The final selection in a multi. Late games carry the most multis running on to a last leg. |

FLUTTER

GLOBAL SPORTSBOOK & TRADING

## THANK YOU

---

Questions or corrections?

Research owner · Product Designer

maria.meireles@flutter.com
