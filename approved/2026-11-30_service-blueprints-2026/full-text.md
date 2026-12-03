# 2026 Service Blueprints (full text)

> Machine conversion of the original HTML (print view of all blueprints), content not rewritten. Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml).

R1 · Watch and detect · Risk expert (FanDuel)

## Watch live bets for bad prices and customers

Some frictionEvidence: High3 steps · 2 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk expert (FanDuel)**

#### Goal

Be first to spot a bad price, a bet that shouldn't come through, or a customer worth profiling, and fix it fast.

#### Trigger

Always on. Bets appear within milliseconds. Weekends and NFL Sundays are busiest.

#### Time and frequency

Continuous. Monitor and alert inbox in view all shift.

#### Products used in this task · 2

Bet monitorevery stepSlackstep 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Scan the grid | 2Spot what matters | 3Choose a response |
| Products usedTools touched at this step | Bet monitor | Bet monitor | Bet monitorSlack |
| CustomerThe bettor | Places a bet. It appears on the monitor within milliseconds. | A good customer hitting their limit gets a poor experience. | Unknown |
| Line of interaction |  | | |
| Expert actionsRisk expert | Scan state, bet type, customer ID, nickname, stake factor, liability group, bet count, share of max bet, stake, market, time to off. | Look for restricted customers (stake factor in red), VIPs or low-risk customers close to their limit, and odd prices. | Tell trading about a price, profile the customer (R2), or raise an alert. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Trading watches the same monitors. | Unknown | Trading checks and moves the price. |
| Pain points | About 20 columns per bet on a dense grid, sometimes on one screen when remote. | Unknown | Right-click menu has 16 links, and each opens a separate tool. |
| Opportunities | Unknown | Unknown | Show key customer data inline, keep the links for depth. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A VIP or low-risk customer near their limit is a poor experience and leaves money on the table.
* Restricted business coming through in red can mean the price needs moving, so tell trading.
* Nicknames mark notable customers, for example people good at catching pricing errors.

#### What already works, protect it

* Colour coding of stake factor and limits.
* Trading uses the same monitors, so risk doesn't pass on every bet.

R2 · Decide and act · Risk expert (FanDuel)

## Review a customer and change their stake factor

Some frictionEvidence: High7 steps · 3 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk expert (FanDuel)**

#### Goal

Take more business from good customers and restrict unprofitable ones, with the reason recorded.

#### Trigger

A customer stands out on the monitor: restricted, VIP near their limit, or a bet that looks wrong.

#### Time and frequency

2 to 4 min each. 40 to 100+ a day as a team, more on NFL Sundays.

#### Products used in this task · 3

Bet monitorstep 1Customer Risk UIsteps 1, 2, 3, 4, 6, 7GeoComplystep 5

"we wouldn't just increase limits just based off one bet"Risk walkthrough

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Open the customer | 2Read the profile | 3Read the notes | 4Check bet history | 5Check location (if unsure) | 6Change the stake factor | 7Leave a note |
| Products usedTools touched at this step | Bet monitorCustomer Risk UI | Customer Risk UI | Customer Risk UI | Customer Risk UI | GeoComply | Customer Risk UI | Customer Risk UI |
| CustomerThe bettor | Unknown | Unknown | Unknown | Unknown | Unknown | Their betting limit rises or falls, across every state. | Unknown |
| Line of interaction |  | | | | | | |
| Expert actionsRisk expert | Right-click the bet and open the customer in the Customer Risk UI. | Stake factor, liability group, in-play delay (BIR), lifetime metrics, trading margin, predicted future margin. | Customer, bet and automated model notes, so a deliberate decision isn't overridden. | Near the limit often, or one big bet? Has the account changed hands? | Check location and devices (task R3). | Move along the ladder (1, 2, 4, 8, 12), set liability group, leave BIR alone, apply to all states, save. | Say what changed and why. |
| Line of visibility |  | | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Automated model notes from earlier decisions. | Unknown | Unknown | Unknown | Note is reused for feedback and training. |
| Pain points | The customer page is a separate tool even though the bet came from the monitor. | Unknown | Customer and bet notes are the only audit trail. | Harder customers take longer, mainly because of extra tools and history. | Unknown | Unknown | Unknown |
| Opportunities | Bring the profile and history into the monitor row. | Unknown | Unknown | Guide the standard checks so they are quicker to run. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Never raise a limit on one bet. Look for consistent limit-hitting.
* Pre-event: expected value at the moment of the bet. In play: how far did the price move five seconds later?
* A sudden jump in average stake, or a long gap before a bet, suggests the account changed hands.
* Apply a change to all states unless something exceptional applies.

#### What already works, protect it

* Notes give a reusable record for feedback and training.
* The fixed ladder keeps decisions simple and consistent.

R3 · Review and approve · Risk expert (FanDuel)

## Verify an account's location and devices

SmoothEvidence: High5 steps · 2 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk expert (FanDuel)**

#### Goal

Confirm an account hasn't changed hands or isn't linked to accounts already restricted.

#### Trigger

A customer decision that betting history alone can't settle.

#### Time and frequency

A few minutes, as part of R2.

#### Products used in this task · 2

GeoComplysteps 1, 2, 3, 4Customer Risk UIstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Enter the customer ID | 2Read the location map | 3Read device history | 4Open anti-fraud | 5Check linked accounts |
| Products usedTools touched at this step | GeoComply | GeoComply | GeoComply | GeoComply | Customer Risk UI |
| CustomerThe bettor | Unknown | Location history from their devices. | Unknown | Unknown | Unknown |
| Line of interaction |  | | | | |
| Expert actionsRisk expert | Type the customer ID into GeoComply. | Where the account was used over the last year. | New phones or laptops, first and last seen. | See accounts linked to a device. | Is any linked account already stake-factored? |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | A separate site, with the customer ID entered again by hand. | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Surface 'linked to a restricted account' as a flag on the customer page. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A move of a few hours away, or new devices, is not a reason alone, but adds to the picture.
* A device linked to an already restricted account makes the decision much quicker.

#### What already works, protect it

* Location, devices and links in one place.
* Cuts the need for a bet sample on new accounts.

R4 · Decide and act · Risk expert (FanDuel), with trading

## Handle a liability alert

High frictionEvidence: Medium7 steps · 6 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk expert (FanDuel), with trading**

#### Goal

Keep exposure under the agreed $350M ceiling without suspending markets, and never surprise leadership.

#### Trigger

Alert at $50M, $100M or $150M on a combination. Next alert at $250M, suspension at $350M.

#### Time and frequency

200 to 300 alerts a day, more at weekends. KPI is time to claim, not time to finish.

#### Products used in this task · 6

Alert inbox (GAM)steps 1, 7Slacksteps 1, 3, 4, 6Liabilities Hubstep 2Liability Enginesteps 3, 5ChatGPTstep 3Emailstep 6

"I think it would just be really handy to just have every single Parley ID available to us. On demand"Risk walkthrough

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Claim the alert | 2Open the Liabilities Hub | 3Find the combined-bet ID | 4Tell trading | 5Cap the exposure | 6Tell leadership | 7Close the alert |
| Products usedTools touched at this step | Alert inbox (GAM)Slack | Liabilities Hub | Liability EngineSlackChatGPT | Slack | Liability Engine | EmailSlack | Alert inbox (GAM) |
| CustomerThe bettor | Many customers back the same combination, building liability. | Unknown | Unknown | Price on the combination may shorten. | Can still bet the combination, but only up to $1. Suspension is avoided. | Unknown | Unknown |
| Line of interaction |  | | | | | | |
| Expert actionsRisk expert | Anyone can claim. Every alert needs a comment. | See the biggest liabilities by bet type and check pricing. | Only in Liability Engine alerts or a Slack channel for >$50M. Otherwise build it with ChatGPT from every selection ID. | Pass the combination to trading. | Set a max stake (e.g. $1) on the exact combination; raise the next alert and suspension levels. | Escalate the exposure (task R5). | Comment (e.g. 'liability escalated'), mark helpful or not, save. |
| Line of visibility |  | | | | | | |
| Backstage and supportOther teams, providers, automation | Liability rule fires the alert. | Unknown | Unknown | Trading checks prices and adjusts them. Lower prices need bigger stakes to grow liability. | Unknown | Leadership is informed. | Feedback tunes the alert rules. |
| Pain points | All external alerts land in one generic desk, so people open each one to see the sport.Claiming outside your own sport needs a Slack heads-up. | External alerts have no direct links into the tools, apart from one link to MPM. | The combined-bet ID isn't available on demand. The workaround takes 4 to 5 minutes. | Unknown | The Liability Engine tool sits on a separate site. | Unknown | Unknown |
| Opportunities | Route alerts to sport desks. | Link each alert into the right tool. | Show the combined-bet ID on demand in the hub and monitors. | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Avoid suspending content: a poor customer experience.
* A $1 max stake is a strong step to stay under $350M for as long as possible.
* Max stake and suspension cover only that exact combination. Add a leg and it's a new one.
* Going above $350M needs leadership agreement.

#### What already works, protect it

* Liabilities Hub is self-serve and needs no alert.
* Comments and thumbs on alerts feed back into tuning the rules.

R5 · Communicate and escalate · Risk expert (FanDuel)

## Tell leadership about a large liability

Some frictionEvidence: Medium3 steps · 4 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk expert (FanDuel)**

#### Goal

Make sure leadership knows about large exposure before it pays out, with the numbers they need.

#### Trigger

A liability alert at the thresholds. Example: an email when a combination reached $100M.

#### Time and frequency

Part of the alert response, each time a threshold is reached.

#### Products used in this task · 4

Emailsteps 1, 3Slacksteps 1, 3Liabilities Hubstep 2Alert inbox (GAM)step 2

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Write the message | 2Add the numbers | 3Confirm it landed |
| Products usedTools touched at this step | EmailSlack | Liabilities HubAlert inbox (GAM) | EmailSlack |
| CustomerThe bettor | Unknown | Number of customers and amount staked on the combination. | Unknown |
| Line of interaction |  | | |
| Expert actionsRisk expert | Email, or Slack a leader, naming the exact combination. | Number of bets, amount taken, current odds, true price, expected margin. | Make sure the right leaders have seen it. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Leadership decides on going above the ceiling. |
| Pain points | Fully manual. | Data gathered from several screens by hand. | Checked by hand that it was sent. |
| Opportunities | Unknown | Draft the message automatically from the alert and the hub. | Track that the message was sent and seen. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Leaders want the true price and expected margin once exposure reaches $200M to $250M.
* The worst outcome is leadership waking up to a loss they didn't know about.

#### What already works, protect it

* A clear, repeatable message format that leaders recognise.

R6 · Decide and act · Risk and trading, with automation

## Respond to a flood of sharp bets

SmoothEvidence: Medium5 steps · 5 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Risk and trading, with automation**

#### Goal

Stop a flood of bets from known sharp accounts before it costs money.

#### Trigger

A tip group releases an NFL prop. Sharp accounts bet within 5 to 10 seconds.

#### Time and frequency

Seconds for the automation, a few minutes for follow-up.

#### Products used in this task · 5

Bet monitorstep 1Anomaly Detectionstep 2GRACsteps 2, 5Alert inbox (GAM)step 3Slackstep 4

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Sharp bets arrive | 2Automation fires | 3Alerts land | 4Trading reprices | 5Reverse the mitigation |
| Products usedTools touched at this step | Bet monitor | Anomaly DetectionGRAC | Alert inbox (GAM) | Slack | GRAC |
| CustomerThe bettor | A tip group releases a prop; followers bet within 5 to 10 seconds. | Market suspended. No more bets taken. | Unknown | Unknown | Market reopens at the new price. |
| Line of interaction |  | | | | |
| Expert actionsRisk and trading | Several nicknamed sharp accounts bet within a short window. | Anomaly Detection raises an alert; GRAC suspends the market. | Two alerts arrive: the original and a suspension confirmation. | Trading adjusts the price. | Reverse in GRAC, not just in the market tool, or GRAC won't trigger again. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Automated suspension, no human needed. | Unknown | Trading moves the price. | Unknown |
| Pain points | Unknown | Unknown | Both alerts land in the generic risk desk. | Unknown | The reversal is easy to get wrong and adds a manual task after every event. |
| Opportunities | Unknown | Unknown | Route to the sport desk. | Unknown | Automate or prompt the reversal once trading has repriced. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The rule fires when multiple accounts carrying a given nickname bet within a short window.

#### What already works, protect it

* Before GRAC, about 200 bets arrived in 5 to 6 seconds on an NBA tip. With GRAC, about 5 to 6.
* Nobody could react that fast by hand.

R7 · Routine and scheduled · Rule owner and risk experts with build access

## Create or tune an alert rule

Some frictionEvidence: Medium5 steps · 3 products

User type · Risk trader · FanDuel · NFL

### The Risk Expert

Protects the business from bad prices and costly customers. Watches live bets all shift, decides who gets more or less limit, and makes sure leadership is never surprised by a big liability.

"we wouldn't just increase limits just based off one bet"

##### Context

One ultrawide screen. Busiest on weekends and NFL Sundays. The team makes 40 to 100+ stake factor changes a day.

##### Cares about

Taking more business from good customers while keeping exposure under the $350M ceiling.

##### Biggest frustration

The data for a decision is always one tool away, and the combined-bet ID takes a 4 to 5 minute workaround.

##### Lives in

SlackBet monitorAlert inbox (GAM)Customer Risk UIGeoComply

In this task: **Rule owner and risk experts with build access**

#### Goal

Catch a pattern seen in real time without flooding people with noise.

#### Trigger

A pricing error or an odd pattern spotted on the monitors.

#### Time and frequency

Reactive, then back-tested. Release goes through one owner.

#### Products used in this task · 3

Bet monitorstep 1Anomaly Detectionsteps 2, 3, 4Slackstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Notice the pattern | 2Draft the rule | 3Write the logic | 4Back-test | 5Send to the owner |
| Products usedTools touched at this step | Bet monitor | Anomaly Detection | Anomaly Detection | Anomaly Detection | Slack |
| BrandBrand teams and sites | Unknown | Rule is set per brand. | Unknown | Unknown | Unknown |
| Line of interaction |  | | | | |
| Expert actionsRule owner and risk experts with build access | Spot something on the monitors or a pricing error. | Name, brand, data source, pattern, automation type, desk, Slack channels, time sensitivity, window, silencing, alert text. | Query-style filter logic and a count threshold (e.g. at least two distinct customers). | Test for effectiveness and alert volume. | The owner turns it on. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | One designated rule owner releases every rule. |
| Pain points | Unknown | Unknown | Creating a rule means writing query-style logic. | Criteria are trial and error until back-tested. | Access restricted to a few people; everything goes through one owner. |
| Opportunities | Unknown | Unknown | A guided rule builder for safe self-serve creation. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* An alert firing every 5 to 10 minutes isn't detecting anomalies, and people stop taking them seriously.

#### What already works, protect it

* Back-testing before release keeps noise low.

O1 · Fix and settle · Trading Operations & Protection specialist

## Investigate a settlement query

Some frictionEvidence: High6 steps · 5 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Resolve escalations customer service can't, deciding whether a market is late, wrongly settled or fine.

#### Trigger

An escalation in the customer service leaders' channel, via a Slack form.

#### Time and frequency

5 to 10 min simple. One every 10 to 20 min on a busy day; 2 to 3 at once.

#### Products used in this task · 5

Slacksteps 1, 6Bet Managementsteps 2, 5MPMsteps 3, 5DAstep 3Results websitesstep 4

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Take ownership | 2Check the wager | 3Open MPM | 4Check the result | 5Compare (disputes) | 6Decide |
| Products usedTools touched at this step | Slack | Bet Management | MPMDA | Results websites | Bet ManagementMPM | Slack |
| CustomerThe bettor | Complains to customer service about a bet. | Unknown | Unknown | Unknown | Unknown | Gets an answer through customer service. |
| Line of interaction |  | | | | | |
| Expert actionsTrading Operations & Protection specialist | React with an emoji on the escalation. | Wager status and settlement time; copy the ramp ID. | Back end can show settled while the customer side is still open. | Start time and, if needed, the official results website. | Compare what was settled with what the customer backed. | Reply to the customer, escalate to trading (O2), or treat as an error (O3, O4). |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Customer service leaders post via a Slack form. | Unknown | Unknown | Unknown | Unknown | Trading pod, or the error process. |
| Pain points | Ownership of a query is shown only by an emoji. | No winners and losers per market, which the old platform had.No VIP flag in the bet tool. | MPM doesn't show when the market settled, so a trip to DA. | Extra sign-ins on read-only result sites. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown | Show winners and losers, settlement time and VIP status where the team already works. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* If the game is finished and the market is still open, escalate without deep investigation.
* A dispute gets more research before it goes to trading.

#### What already works, protect it

* Bet Management is 'quite handy to get details up very quickly'.
* Slack forms give a standard intake.

O2 · Communicate and escalate · Trading Operations & Protection specialist

## Escalate to the right trading team

SmoothEvidence: High4 steps · 4 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Get the right trading pod to check a market quickly.

#### Trigger

A market open after the game finished, or a settlement that looks wrong.

#### Time and frequency

A few minutes.

#### Products used in this task · 4

Slack workflowssteps 1, 2MPMstep 2Results websitesstep 3Slackstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Pick the pod | 2Fill the form | 3Add the result | 4Close the loop |
| Products usedTools touched at this step | Slack workflows | MPMSlack workflows | Results websites | Slack |
| CustomerThe bettor | Unknown | Unknown | Unknown | Gets an answer through customer service. |
| Line of interaction |  | | | |
| Expert actionsTrading Operations & Protection specialist | Choose the form for the sport's pod, or the group-sports or tennis delay channel. | Paste event, selection and MPM link. | Paste the result from a results website to speed things up. | Pass the answer back to customer service. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Trading pod checks the market. |
| Pain points | People need to know which team covers which sport. | Unknown | Unknown | Unknown |
| Opportunities | Suggest the right pod from the event details. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* If unsure which team covers a sport, check whether the form is offered in that channel.

#### What already works, protect it

* Pasting from MPM and the bet is 'very user-friendly', so the forms are quick.

O3 · Fix and settle · Trading Operations & Protection specialist

## Fix and resettle a settlement error

High frictionEvidence: Medium4 steps · 6 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Correct a wrong settlement and pay customers properly.

#### Trigger

Trading confirms an error, or a stat change arrives.

#### Time and frequency

5 to 10 min per market. A stat change can mean 7 to 8 markets; a player wrongly set as a loser about 20.

#### Products used in this task · 6

Slackstep 1MSPMstep 2Jenkinsstep 2MPMstep 3Bet Managementstep 3Databricksstep 4

"they're kind of ones when we're presented with a bit of a rare situation like this, we kind of really need them"Ops walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Confirm the error | 2Fix at source | 3Resettle | 4Check nothing was missed |
| Products usedTools touched at this step | Slack | MSPMJenkins | MPMBet Management | Databricks |
| CustomerThe bettor | Unknown | Unknown | Paid correctly once resettled. | Unknown |
| BrandBrand teams and sites | Unknown | Override only changes FanDuel brands, though errors can hit other brands. | Unknown | Unknown |
| Line of interaction |  | | | |
| Expert actionsTrading Operations & Protection specialist | Confirm with trading. | Jenkins refresh (recent fix) or MSPM override (traditional). | For each market: preload, unsell, resell, cost again. | Later, run a Databricks script. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Trading pod confirms, or a stat change arrives. | Engineering incident for platform gaps. | Unknown | Script built with the data team. |
| Pain points | Unknown | Dead-heat fixes can't be undone: 1,400+ wagers, a P3-High incident.A game ended early can't be set win on one side, void on the other. | One market at a time, so a missed market is easy. | Unknown |
| Opportunities | Unknown | Make overrides apply to every brand.Undo a dead heat; one side win, one side void. | Resettle many markets at once from a stat change. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Make the fix where it will apply to every brand, if possible.

#### What already works, protect it

* Overrides and refreshes exist and work for the common cases.

O4 · Document and report · Trading Operations & Protection specialist

## Document and cost a settlement error

High frictionEvidence: High5 steps · 5 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Record each error and its cost so the right people can learn and act.

#### Trigger

An error is confirmed.

#### Time and frequency

5 to 10 min per market.

#### Products used in this task · 5

Global Fieldbookstep 1MPMstep 2Excel macrostep 2Error Logging Toolstep 3Emailsteps 4, 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Find the cost | 2Count by state | 3Log the error | 4Notify | 5Deeper review |
| Products usedTools touched at this step | Global Fieldbook | MPMExcel macro | Error Logging Tool | Email | Email |
| CustomerThe bettor | Unknown | Their bets counted by state. | Unknown | Unknown | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Only FanDuel brands recorded. | Unknown | Unknown |
| Line of interaction |  | | | | |
| Expert actionsTrading Operations & Protection specialist | Cost in Global Fieldbook, excluding cashed-out bets. | Paste the market into the Excel macro for bet count and stake by state (e.g. 15 bets, $161.25). | Class, source (manual, model, stat), error by, handle, unique customers, time taken. | The tool emails every team; a weekly digest every Tuesday. | Costly errors get a deeper look. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | All teams receive the report and digest. | Assurance team reviews costly errors. |
| Pain points | Unknown | The macro's author left about two years ago. | The log is 5 to 6 years old and its data is wiped once the event leaves Fieldbook.'Error by' isn't clearly stored anywhere. Multis aren't recorded. | Unknown | A replacement tool lost momentum. |
| Opportunities | Unknown | Give team-built tools a supported home. | A global error log that keeps its data and records multis. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Only FanDuel brands are recorded.
* Only straight bets, not multis.
* Keep the description short: 'less is more'.

#### What already works, protect it

* Copy and paste between the tools is quick.
* The weekly digest keeps every team informed.

O5 · Document and report · Trading Operations & Protection specialist

## Record known results and late bets

Some frictionEvidence: High7 steps · 8 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Record bets placed after a result was known, report them to regulators, and void them where needed.

#### Trigger

A known result or a late-bet alert.

#### Time and frequency

About 30 min each.

#### Products used in this task · 8

Incident Reportersteps 1, 2Bet Managementsteps 2, 3DAstep 3Customer Risk UIstep 4BetProtect void toolstep 5Bulk Actionsstep 5Slackstep 6Emailstep 7

"it does make the process a little bit easier"Ops walkthrough

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Open the Incident Reporter | 2Load the bets | 3Add the times | 4Check severity and VIPs | 5Void the cohort | 6Hand over | 7Confirm with regulators |
| Products usedTools touched at this step | Incident Reporter | Incident ReporterBet Management | DABet Management | Customer Risk UI | BetProtect void toolBulk Actions | Slack | Email |
| CustomerThe bettor | Unknown | Placed a bet after the result was known. | Unknown | Unknown | Late bets voided and stakes returned. | Unknown | Unknown |
| Line of interaction |  | | | | | | |
| Expert actionsTrading Operations & Protection specialist | Five-step wizard: markets and data, form, compliance, void, export and send. | Paste and parse bet data; choose error type, category and source. | Known-result and suspension times in Eastern Time. | Apply the severity bands; check VIP wagers. | Export a void CSV for BetProtect, or use Bulk Actions for combined bets. | Post into handover for other teams. | Where required, confirm wagers were handled correctly (reported in writing). |
| Line of visibility |  | | | | | | |
| Backstage and supportOther teams, providers, automation | Built and owned by Pricing Transformation, and the team's main route going forward (confirmed in writing). | Unknown | DA ticket needed for suspension times. | VIP manager told about VIP voids over $5,000. | Unknown | Other teams informed. | Regulators. |
| Pain points | Opens at a local address, so it may run on one machine. | Unknown | Bet tool and DA can't show Eastern Time. | VIP standing is one tool away. | Void tool covers single bets only. Bulk Actions is a burden beyond about 3 markets. | Unknown | Unknown |
| Opportunities | Give the Incident Reporter a supported home. | Unknown | Show Eastern Time where the team works. | Show VIP status in the bet tool. | Void and resettle many events from one file, including combined bets. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* SEV2 over $25,000, SEV1 over $50,000, extra care over $10,000 in a state.
* Voiding a VIP wager over $5,000 means telling the VIP manager.

#### What already works, protect it

* The Incident Reporter is easier than the old macro.
* Void CSV and cohort void are a big step up from void by time range.

O6 · Watch and detect · Trading Operations & Protection specialist

## Sweep for delayed events and display errors

Some frictionEvidence: High6 steps · 6 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Find markets overdue for settlement before customers do, and catch events that shouldn't be on site.

#### Trigger

A Slack reminder every two hours to run the Unsettled Market Report (UMR).

#### Time and frequency

Every two hours. UMR flags markets 3 hours after the start.

#### Products used in this task · 6

Slacksteps 1, 4, 5Databrickssteps 1, 2Provider websitesstep 3Brand sitesstep 5DAstep 6Error Logging Toolstep 6

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Run the UMR | 2Review flagged events | 3Check the provider | 4Raise delays | 5Spot odd listings | 6Void and report |
| Products usedTools touched at this step | SlackDatabricks | Databricks | Provider websites | Slack | Brand sitesSlack | DAError Logging Tool |
| CustomerThe bettor | Unknown | Waiting on an unsettled bet. | Unknown | Unknown | Sees and bets on a listing that shouldn't be there. | Bets on display errors voided. |
| Line of interaction |  | | | | | |
| Expert actionsTrading Operations & Protection specialist | Last 48 hours. A SQL script in Databricks. | Look at flagged events and affected bets. | Did the game happen? | Post in the tennis or group-sports channel. | E.g. a 'TBA' doubles match with 1,000+ bets. Check the live site, tag compliance. | Void clear display errors and create an error report. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Data team built the query; a more automated version is expected. | Unknown | Unknown | Trading pods settle. | Compliance colleague, tagged by name. | Unknown |
| Pain points | Unknown | Unknown | Extra sign-ins: 'a little bit overkill'.Each flagged event needs a manual check. | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Check provider results automatically.Lighter sign-ins for read-only sites. | Prefill the escalation. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Almost no event runs longer than 3 hours, so anything later is flagged.
* A match listed with unknown players is a possible regulatory issue.

#### What already works, protect it

* The query catches feed drops and abandoned games that would otherwise be missed.

O7 · Review and approve · Trading Operations & Protection specialist

## Approve and review requests

Some frictionEvidence: Medium4 steps · 5 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Approve or reject promotions, withdrawals and flagged bets safely.

#### Trigger

A request in Slack, by email, or as an alert.

#### Time and frequency

Real time for approvals. Parked bets and integrity alerts infrequent.

#### Products used in this task · 5

Slackstep 1Salesforcestep 2Emailsteps 2, 3OpenBetstep 3Bet Managementsteps 3, 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Promotion approvals | 2Large withdrawals | 3Parked bets | 4Integrity alerts |
| Products usedTools touched at this step | Slack | SalesforceEmail | OpenBetBet ManagementEmail | Bet Management |
| CustomerThe bettor | Waits on a promotion payout. | Withdrawal released or held. | Bet waits for acceptance. | Unknown |
| Line of interaction |  | | | |
| Expert actionsTrading Operations & Protection specialist | Bet Protect Plus: confirm facts with trading (e.g. injury before halftime), then approve. | $25,000 and up: review account history for fraud signs, reply by email. | Check timing against game start, prices, stake factor and P&L. | Who backed an event and links to other suspect events (training in progress). |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Trading confirms the facts. | Unknown | Unknown | Integrity team. |
| Pain points | One approval was missed the night before the session. | Unknown | Parked bets arrive by email with an awkward link; only some bets come through. | Only a few team members own approvals. |
| Opportunities | Unknown | Unknown | Unknown | One queue for approvals, parked bets and reviews, with context. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A big deposit placed on a near-certain outcome then withdrawn is a red flag.
* A bet placed in running is checked carefully for out-of-sync prices.

#### What already works, protect it

* Approval routes are clear and fast once flagged.

O8 · Routine and scheduled · Trading Operations & Protection specialist

## Routine and weekend tasks

High frictionEvidence: Medium5 steps · 5 products

User type · Trading Operations & Protection · legacy CXO

### The Ops & Protection Specialist

Fixes what went wrong after the whistle: settlement queries, costed errors, late bets and approvals. Keeps customers paid correctly and regulators informed.

"it does get forgotten about a lot"

##### Context

An escalation every 10 to 20 minutes on a busy day, often 2 to 3 at once. Now merged with compliance, and new to that work.

##### Cares about

Paying customers properly and leaving a record that assurance and regulators can trust.

##### Biggest frustration

Rare, costly cases have no tool, and team-built tools depend on one person or one machine.

##### Lives in

SlackMPMBet ManagementDADatabricks

In this task: **Trading Operations & Protection specialist**

#### Goal

Keep the site clean, regulators informed and stat changes reflected.

#### Trigger

A schedule (weekends, daily, weekly) or a scraper alert.

#### Time and frequency

Weekly and daily. Massachusetts notices and weekend clean-up are manual.

#### Products used in this task · 5

DAsteps 1, 5Databrickssteps 2, 3Slacksteps 2, 3Box score scrapersstep 4MPMstep 4

"it does get forgotten about a lot"Ops walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Weekend clean-up | 2Massachusetts notices | 3NBA employee check | 4Stat changes | 5Compliance checks |
| Products usedTools touched at this step | DA | DatabricksSlack | DatabricksSlack | Box score scrapersMPM | DA |
| CustomerThe bettor | Fewer low-grade events on site. | Unknown | Unknown | Bets resettled after a stat correction. | Only sees events allowed in their state. |
| Line of interaction |  | | | | |
| Expert actionsTrading Operations & Protection specialist | Unbook low-grade soccer, one event type at a time. | Databricks app makes a CSV of stake-factor changes; post to the restrictions channel. | 7-day check: run a query when reminded and post results. | Scrapers flag a change; resettle markets one by one. | Tennis permitted events by state; test events off site; launch prep (reported in writing). |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Massachusetts regulator. | Unknown | Unknown | Compliance. |
| Pain points | Fully manual. An $81K error was partly traced to too much content on site. | 'Gets forgotten a lot'. | Unknown | Unknown | Unknown |
| Opportunities | Automate unbooking by time window. | Automate the notices. | Unknown | Automate stat-change resettlement. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Keep the big leagues (Premier League, La Liga) and unbook the lowest grades at weekends.

#### What already works, protect it

* Scrapers and the Databricks app already do part of the work.

T1 · Watch and detect · Tennis trader (Global Sports)

## Watch the tennis bet monitors

Some frictionEvidence: High5 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

See which customers are betting on what, so prices can be cut or managed.

#### Trigger

Start of a live or pre-match shift. Always on after that.

#### Time and frequency

Continuous. Monitors show the last 15 min. A trader may trade 8 or 9 matches at once.

#### Products used in this task · 3

Bet monitors (IAP)steps 1, 2, 3, 4Competitor sitesstep 3Tennis UIstep 5

"the monitors are very quick, information can disappear very quickly. And it can be a bit overwhelming as well"Tennis walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open the monitors | 2Read each bet | 3Prioritise accounts | 4Look for warnings | 5Act |
| Products usedTools touched at this step | Bet monitors (IAP) | Bet monitors (IAP) | Bet monitors (IAP)Competitor sites | Bet monitors (IAP) | Tennis UI |
| CustomerThe bettor | Unknown | Bets placed across brands. | Unknown | Unknown | Price moves. |
| BrandBrand teams and sites | Unknown | Brand shown on each bet. | Unknown | Brand teams watch monitors too. | Unknown |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | Global Bet Monitors page; in-play first, then pre-match and max-bet. | Brand, time, stake factor, customer group, event, market, selection, price. | Watch-list and unreviewed accounts first, and the price they got vs competitors. | Black cells and max-bet bets that hint at a wrong price. | Cut the price if it's off (task T2). |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | 'Do not use' monitors still sit in favourites.Monitors are moving to GTT Hub; the old portal will go. | Labels are hard to explain to the many new starters. | Unknown | Information disappears within ~15 min and is overwhelming when busy. | Unknown |
| Opportunities | Give monitors clear names and retire the old ones. | Train new starters on the labels. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Black cells are the worrying ones.
* A max-bet monitor shows customers maxing out a market: maybe a wrong price.
* Lots of bets on a low-grade match warns of integrity or price error.
* A lot of bets on a low-grade match is a warning of an integrity issue or a price error.
* If a price is a little off against competitors, cut or ease it.

#### What already works, protect it

* Many monitors for different jobs.
* Brand teams also watch monitors, a backup when one person covers pre-match.

T2 · Decide and act · Tennis trader (Global Sports)

## Cut and manage live prices

SmoothEvidence: High6 steps · 2 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Keep prices right in play without reacting to every bet.

#### Trigger

Bets that look wrong, or an incident in the match.

#### Time and frequency

A click. A nudge applies to every market at once.

#### Products used in this task · 2

Tennis UIevery stepTennis Next Gen auto traderstep 3

"It's very quick, it works straight away."Tennis walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Filter your matches | 2Check the state | 3Nudge the price | 4Move game winners | 5Suspend or undisplay | 6Answer queries |
| Products usedTools touched at this step | Tennis UI | Tennis UI | Tennis UITennis Next Gen auto trader | Tennis UI | Tennis UI | Tennis UI |
| CustomerThe bettor | Unknown | Unknown | Prices change across match, game, set and totals markets. | Unknown | Match suspended or removed for every customer. | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Unknown | Unknown | Brand asked what happened in the match. |
| Line of interaction |  | | | | | |
| Expert actionsTennis trader | By tag, in play, surface, gender or priced. | Active and displayed, scoreboard, incidents. | Nudge (BPA) to cut player A or B across every market. | Use the hold-serve control. | If badly wrong: press active to suspend, or undisplay to take it down. | Open the match feed (right-click) to explain what happened. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Tennis Next Gen model and auto trader price and cut automatically. | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | A trader and the auto trader can cut at the same moment. | Game winners are hard for a model to price. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Show the auto trader's actions beside the nudge control. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Don't cut at the same moment as the auto trader, or the price is double cut. Check incidents first.
* Game winners are trickiest: sharp customers know serving strengths.
* Matches suspend themselves in medical timeouts and reopen when play resumes.

#### What already works, protect it

* One click suspends for everybody.
* One nudge cuts every market.
* The auto trader removes much reaction work.
* Aces and double faults now built in.

T3 · Watch and detect · Tennis trader (Global Sports)

## Check the server at the start of a match

Some frictionEvidence: Medium3 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Make sure the serving player is set correctly, because a wrong server means wrong prices.

#### Trigger

A match starting.

#### Time and frequency

A quick check on every match.

#### Products used in this task · 3

Tennis UIstep 1Feed consolestep 2Tennis schedule workbookstep 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Check the UI | 2Compare with the feed | 3Tick the sheet |
| Products usedTools touched at this step | Tennis UI | Feed console | Tennis schedule workbook |
| CustomerThe bettor | Unknown | A wrong server means wrong game-winner prices. | Unknown |
| Line of interaction |  | | |
| Expert actionsTennis trader | Which player is the ball beside? | The umpire may pick the server, then switch. | Tick the SC (server check) column. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Umpire input via the official feed. | Unknown |
| Pain points | Unknown | Unknown | A manual check on every match, tracked by hand in a spreadsheet. |
| Opportunities | Unknown | Flag a mismatch between set server and feed automatically. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The server must match the official feed exactly.

#### What already works, protect it

* Wrong servers are now rare.

T4 · Decide and act · Tennis trader (Global Sports)

## Match prices to competitors and sweep the sites

Some frictionEvidence: Medium5 steps · 4 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Keep prices and content in line with competitors, and everything that should be on site, on site.

#### Trigger

Every few minutes in play, and set times in the setup checklist.

#### Time and frequency

Every few minutes. Content sweeps through the day.

#### Products used in this task · 4

Brand sitessteps 1, 4, 5Competitor sitessteps 1, 2Tennis UIsteps 3, 4Slackstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open the sites | 2Compare prices | 3Bring in line | 4Check live matches | 5Sweep content |
| Products usedTools touched at this step | Brand sitesCompetitor sites | Competitor sites | Tennis UI | Tennis UIBrand sites | Brand sitesSlack |
| CustomerThe bettor | Unknown | Unknown | Gets a price in line with the market. | Unknown | Finds the match they want, or doesn't. |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Unknown | Brand told a tournament is missing; brands also spot issues. |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | Brand sites and a competitor page. | On your matches, in decimal odds. | If ours is a little off, adjust. | Active and moving? Look at locks, find out why. | In-play vs competitors; upcoming tab. If a tournament is missing on a brand, message them. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Manual comparison across several sites. Hard to know who is right. | Unknown | One person covers pre-match, so wrong prices are missed. | Unknown |
| Opportunities | Unknown | Show competitor prices beside ours in the Tennis UI. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Match competitors and don't go much shorter: customers exploit differences.
* Hard to know who is right, so keeping in line matters more than being right.
* Leave integrity and age-restricted matches out.

#### What already works, protect it

* Brand teams spot issues and message the traders.

T5 · Watch and detect · Tennis trader (Global Sports)

## Watch the alert monitor for price and late-start alerts

High frictionEvidence: Medium4 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Catch wrong prices and matches that haven't started on time.

#### Trigger

An alert in GAM: Tennis Pre and Tennis Live windows, open every shift.

#### Time and frequency

An alarm sounds for each alert, and it is loud.

#### Products used in this task · 3

Alert inbox (GAM)steps 1, 2Tennis UIsteps 2, 3, 4Feed consolestep 4

"if there was anything I could change, it would just be to have these separate alerts"Tennis walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Keep the monitor open | 2Alert fires | 3Diagnose | 4Act |
| Products usedTools touched at this step | Alert inbox (GAM) | Alert inbox (GAM)Tennis UI | Tennis UI | Tennis UIFeed console |
| CustomerThe bettor | Unknown | Heavy betting on one match triggers it. | Unknown | Price corrected or match suspended. |
| Line of interaction |  | | | |
| Expert actionsTennis trader | Tennis Pre and Tennis Live windows. | Wrong price, heavy betting, or a late start. Look at the match. | Is the price wrong, or the match just popular? | Cut, suspend, or check the feed. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Alert rules. | Unknown | Unknown |
| Pain points | Shared with Global Sports (rugby, golf, table tennis, esports), though tennis split off ~18 months ago. | The alarm is loud, and most alerts turn out fine. | Unknown | Unknown |
| Opportunities | Give tennis its own alerts. | Soften the alarm. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Lots of bets on a low-grade match is suspicious.
* A 2pm match not started by 2:30 raises an alert.

#### What already works, protect it

* It catches errors on prices.

T6 · Watch and detect · Tennis trader (Global Sports)

## Investigate a suspended or stuck match

Some frictionEvidence: High5 steps · 4 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Find out why a match is locked: a feed, outage or event problem.

#### Trigger

A lock, a stuck score, or prices not moving.

#### Time and frequency

Quick, usually injury or rain.

#### Products used in this task · 4

Tennis UIsteps 1, 3Feed consolestep 2Slacksteps 4, 5Bet monitors (IAP)step 4

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Spot the lock | 2Read the feed | 3Hold | 4Outage: warn brands | 5Post in comms |
| Products usedTools touched at this step | Tennis UI | Feed console | Tennis UI | SlackBet monitors (IAP) | Slack |
| CustomerThe bettor | Can't bet on a locked match. | Unknown | Market reopens automatically. | Customers who bet stale prices get profiled. | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Brands profile accounts. | Brands informed. |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | Lock or stuck scoreboard. | Why? Injury, rain delay, medical timeout. | Keep it suspended; it reopens when play resumes. | Tell brands fast and share a monitor snippet so they can profile stale-price bettors. | Post in the comms channel. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Feed providers (one each for ATP, WTA, ITF). | Unknown | Unknown | Unknown |
| Pain points | A trader can't watch every match. | Three feeds to know. Coverage gaps early in the week that providers say they can't fix. | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Show the suspension reason in the Tennis UI incident feed. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Trust only the official feeds (ATP, WTA, ITF), not public score sites.
* Suspend during medical timeouts: sharp customers might know a player will retire.

#### What already works, protect it

* Feeds give a full overview and drive the model.
* Matches reopen automatically.

T7 · Communicate and escalate · Tennis trader (Global Sports)

## Answer brand queries

SmoothEvidence: High6 steps · 5 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Help brand teams with settlement, missing matches and price queries inside the service level.

#### Trigger

A query in the Slack queries channel via a form.

#### Time and frequency

5 or 6 on the session day. Pick up within about 5 min.

#### Products used in this task · 5

Slacksteps 1, 2, 6MPMstep 3Feed consolestep 3Global Fieldbookstep 3Tennis UIsteps 4, 5

"it just helps whoever's on the shift to [know]… is it theirs to pick up?"Tennis walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Watch the channel | 2Read the form | 3Settlement | 4Missing match | 5Price query | 6Reply |
| Products usedTools touched at this step | Slack | Slack | MPMFeed consoleGlobal Fieldbook | Tennis UI | Tennis UI | Slack |
| CustomerThe bettor | Raises a question with the brand. | Unknown | Unknown | Match appears on site. | Unknown | Unknown |
| BrandBrand teams and sites | Brand posts a form: brand, in play, type, tournament, feed link. | Unknown | Unknown | Unknown | Unknown | Brand gets the answer. |
| Line of interaction |  | | | | | |
| Expert actionsTennis trader | Every shift. | In play, type, tournament, link. | Find the match in MPM; result? Check the feed. | Get it priced. | Check and cut if needed. | Reply in the thread. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Reasons for unsettled matches vary: feed, umpire, rain. | Unknown | Unknown | One person covers pre-match, so brand help matters. |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown | Show the brand's query next to the match in the Tennis UI. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The form says whether it's in play, so the person on shift knows if it's theirs.
* A match never offered may have an under-18 player or no coverage.

#### What already works, protect it

* The forms are easy to scan and prioritise.

T8 · Communicate and escalate · Tennis trader (Global Sports)

## Profile a suspicious customer

SmoothEvidence: High5 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Flag customers who beat the price or look suspicious, so brands can limit them.

#### Trigger

A bet too early or too large, e.g. one second before a game result.

#### Time and frequency

Quick. Used constantly.

#### Products used in this task · 3

Bet monitors (IAP)step 1Slack workflowssteps 2, 3, 4Slackstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Spot the bet | 2Copy to the form | 3Choose the brand | 4Comment | 5Brand acts |
| Products usedTools touched at this step | Bet monitors (IAP) | Slack workflows | Slack workflows | Slack workflows | Slack |
| CustomerThe bettor | Beats the price, maybe with a faster feed. | Unknown | Unknown | Unknown | May be limited. |
| BrandBrand teams and sites | Unknown | Unknown | Routed to the right brand. | Unknown | Brand reviews and may limit. |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | Timestamp a second before a price change, unusual size, or far from the event's country. | Copy details from the monitor. | Pick the customer's brand. | E.g. 'one second before the timestamp'. | Brand reviews the account. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Details copied from the monitor into the form by hand. | Unknown | Unknown | Unknown |
| Opportunities | Unknown | A flag-customer button on the monitor that posts the form. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A customer beating the timestamp may have a faster feed.
* The trader can't act on the customer. Keeping prices right is the only lever.

#### What already works, protect it

* The form separates brands and is easy to read. Before, people sent plain messages.

T9 · Communicate and escalate · Tennis trader (Global Sports)

## Raise an integrity concern

SmoothEvidence: Medium4 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Pass suspicious betting patterns to the integrity team.

#### Trigger

A suspicious pattern, e.g. many accounts from one country backing an underdog 6-3 in the first set.

#### Time and frequency

Rare.

#### Products used in this task · 3

Bet monitors (IAP)step 1Slacksteps 2, 4Tennis UIstep 3

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Spot the pattern | 2Post a note | 3Drop the match | 4Integrity investigates |
| Products usedTools touched at this step | Bet monitors (IAP) | Slack | Tennis UI | Slack |
| CustomerThe bettor | Cluster of accounts backing the same outcome. | Unknown | Match removed from the offer. | Unknown |
| Line of interaction |  | | | |
| Expert actionsTennis trader | On the monitors. | Short note in the integrity channel. | If low grade, drop it from the offering. | Hand-off complete. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Integrity team (Pillar 2) investigates. |
| Pain points | Relies on a trader noticing. | Unknown | Unknown | Unknown |
| Opportunities | Surface unusual country clusters on the monitor. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Drop a low-grade match if it looks suspicious.

#### What already works, protect it

* A short note is enough to start an investigation.

T10 · Routine and scheduled · Tennis trader (Global Sports), setup shift

## Build the daily tennis schedule

High frictionEvidence: High7 steps · 8 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports), setup shift**

#### Goal

Have every match tomorrow listed, priced and available, with one place to track the day.

#### Trigger

An email around 6pm with the bot-built schedule.

#### Time and frequency

About 4 hours for ~700 matches. Last build passed unfinished to Melbourne.

#### Products used in this task · 8

Emailstep 1Schedule botstep 1Tennis schedule workbooksteps 2, 5, 6Tennis UIsteps 2, 3, 4Brand sitesstep 2Feed consolestep 3Competitor sitesstep 4Slackstep 7

"it's about 4 hours I was working on it, and still… didn't… finish it"Tennis walkthrough

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Receive the email | 2Check every match | 3Find why unpriced | 4Price by hand | 5Plan the traders | 6Track the day | 7Hand to Melbourne |
| Products usedTools touched at this step | EmailSchedule bot | Tennis schedule workbookTennis UIBrand sites | Tennis UIFeed console | Competitor sitesTennis UI | Tennis schedule workbook | Tennis schedule workbook | Slack |
| CustomerThe bettor | Unknown | Unknown | Some matches aren't offered at all. | Match becomes available to bet. | Unknown | Unknown | Unknown |
| Line of interaction |  | | | | | | |
| Expert actionsTennis trader | Schedule arrives around 6pm. | Priced and on site? | Under-18 player, no coverage, or not offered (e.g. doubles in Europe). | From competitors, after checking the feed. | Fill the trader timetable and match count. | Colour rows: green finished, yellow in play; tick server check. | Melbourne finishes what's left. |
| Line of visibility |  | | | | | | |
| Backstage and supportOther teams, providers, automation | A bot scrapes the feeds and builds the schedule. | Unknown | Unknown | Unknown | Unknown | Unknown | Melbourne team picks up unfinished work. |
| Pain points | Unknown | It repeats information the Tennis UI already holds. | Unknown | Unknown | AI has been tried and isn't trusted: it can miss an under-age player or a start time. | Coloured in by hand. | Four hours, still unfinished. Experienced traders take the shift because newer ones struggle. |
| Opportunities | Unknown | Use the Tennis UI as the schedule, with a 'not priced' filter and reason. | Unknown | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* One trader per tournament type. Don't mix high- and low-grade.
* Doubles aren't offered in Europe.
* 16 high-grade matches can be as busy as 46 low-grade.

#### What already works, protect it

* The schedule gives everyone an overview of the day.
* A bot builds most of it and emails it.

T11 · Routine and scheduled · Tennis trader (Global Sports)

## Assign matches and plan the rota

Some frictionEvidence: Medium5 steps · 4 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Spread the day's matches evenly and cover each tournament type.

#### Trigger

Start of each shift; first items on the setup checklist.

#### Time and frequency

First thing on a shift.

#### Products used in this task · 4

Slackstep 1Rota (Excel)step 2Tennis schedule workbookstep 3Tennis UIsteps 4, 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Read the handover | 2Review the rota | 3Scan the schedule | 4Tag matches | 5Filter to mine |
| Products usedTools touched at this step | Slack | Rota (Excel) | Tennis schedule workbook | Tennis UI | Tennis UI |
| Expert actionsTennis trader | Melbourne's note. | Who's on. | The day's matches. | Tick 'assign to me' to tag a match with your initials. | Filter the view to your matches. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Melbourne overnight team. | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | The rota and the schedule are in Excel. | Unknown | AI-assisted assignments have put wrong start times against traders. | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Assign matches from the rota inside the Tennis UI. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Keep matches per trader low. Tag = first initial + first two letters of surname.

#### What already works, protect it

* Tagging filters the view to your own matches.

T12 · Document and report · Tennis trader (Global Sports), setup shift

## Fill the weekly tournament checklist

High frictionEvidence: High5 steps · 5 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports), setup shift**

#### Goal

Tell brands which tournaments are coming in the next two weeks, with unique IDs, so they can activate them.

#### Trigger

Weekly, on the setup shift.

#### Time and frequency

A lot. 'The biggest thing we do that we can't work around.'

#### Products used in this task · 5

Tour websitesstep 1Tennis handover checklist workbooksteps 1, 2Tennis UIstep 3Slackstep 4Brand sitesstep 5

"this is probably the biggest thing that we do… that we kind of can't really work around"Tennis walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Copy tournaments | 2Add details | 3Create new events | 4Send the snapshot | 5Brands activate |
| Products usedTools touched at this step | Tour websitesTennis handover checklist workbook | Tennis handover checklist workbook | Tennis UI | Slack | Brand sites |
| CustomerThe bettor | Unknown | Unknown | Unknown | Unknown | Tournaments offered where their state allows. |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Receive the weekly snapshot. | Brands activate tournaments, state by state. |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | From ATP and ITF websites into the checklist. | Grade, surface, city, unique tournament ID. | For first-time tournaments, so the feed can fill them. | Weekly snapshot to brands. | Out of the trader's hands. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Feed populates the matches. | Unknown | Unknown |
| Pain points | Copy and paste from websites into a large sheet. | Unknown | Unknown | No AI alternative yet. | Unknown |
| Opportunities | Generate the checklist and IDs from the feeds. | Unknown | Unknown | Push the checklist to brands automatically. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Surface matters: clay and hard courts are priced differently.
* Every tournament has a unique ID because grades clash (W35, W15).
* Some states can't offer some tournaments, so brands decide.

#### What already works, protect it

* Brands get a clear weekly snapshot.

T13 · Routine and scheduled · Tennis trader (Global Sports)

## Create and revise outrights

High frictionEvidence: Medium6 steps · 3 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Offer outright markets priced from competitors, and keep them current.

#### Trigger

Weekly at weekends to create; daily after play to revise.

#### Time and frequency

20 to 30 min to create, ~20 min a day to revise. 3 to 5 tournaments a week.

#### Products used in this task · 3

MPMsteps 1, 3, 4, 5, 6Competitor sitessteps 1, 5Slackstep 2

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Create the outright | 2Second check | 3Release | 4Drop losers | 5Revise prices | 6Grand Slams |
| Products usedTools touched at this step | MPMCompetitor sites | Slack | MPM | MPM | MPMCompetitor sites | MPM |
| CustomerThe bettor | Unknown | Unknown | Can bet on who wins the tournament. | Unknown | Prices update daily. | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Outright appears on brand sites. | Unknown | Unknown | Unknown |
| Line of interaction |  | | | | | |
| Expert actionsTennis trader | In MPM, using competitors' prices. | A second person checks in a dedicated channel. | Publish to the website. | After each day's play. | Reflect the day's play. | Revise future Grand Slam outrights less often. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Second trader verifies sources and prices. | Unknown | Unknown | Unknown | Unknown |
| Pain points | Manual, and takes time out of the day. | Unknown | Unknown | Settling the wrong player would be a manual error. | Unknown | Unknown |
| Opportunities | An outright builder that pulls competitor prices. | Unknown | Unknown | Drop eliminated players automatically. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Don't invent prices. Follow the competitors.
* Two people check before release.
* Few bets on outrights, except Grand Slams a year ahead.

#### What already works, protect it

* The two-person check catches mistakes.

T14 · Communicate and escalate · Tennis trader (Global Sports)

## Raise and chase feed tickets

Some frictionEvidence: High6 steps · 4 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Get a feed provider to explain and fix problems like missing data or a broken umpire tablet.

#### Trigger

A match never starts in the feed, missing data, or an umpire error that settled wrong.

#### Time and frequency

Frequent. Chased at set times daily.

#### Products used in this task · 4

Provider ticket portalssteps 1, 2, 4Ticket Tracker (sheet)step 3Slackstep 5Error Logging Toolstep 6

"emails would get lost"Tennis walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Raise the ticket | 2Work it | 3Update the tracker | 4Chase | 5Answer brands | 6Report root cause |
| Products usedTools touched at this step | Provider ticket portals | Provider ticket portals | Ticket Tracker (sheet) | Provider ticket portals | Slack | Error Logging Tool |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Unknown | Brands chase for answers. | Unknown |
| Line of interaction |  | | | | | |
| Expert actionsTennis trader | In the provider's portal. | Back and forth until resolved. | Log in the Ticket Tracker. | At set times (14:00, 18:00, 22:00). | Brands chase in Slack. | Pass to regulatory and compliance. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Feed provider. | Provider investigates. | Unknown | Unknown | Unknown | Regulatory and compliance (Pillar 2). |
| Pain points | A separate portal per provider. | Unknown | Unknown | A lot of tickets, and chasing for root causes. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | One tracker for all provider tickets. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Regulatory and compliance need to know how it happened and how it will be prevented.
* Most causes are umpire errors, especially in low-grade tennis.

#### What already works, protect it

* Portals respond fast and keep history. Emails used to get lost.

T15 · Document and report · Tennis trader (Global Sports)

## Log an error report

SmoothEvidence: High5 steps · 2 products

User type · Tennis trader · Global Sports · 3 years in the team

### The Tennis Trader

Keeps about 700 tennis matches a day priced, on site and in line with competitors, trading 8 or 9 live at once while answering the brands.

"it's about 4 hours I was working on it, and still… didn't… finish it"

##### Context

Live, pre-match and setup shifts, often the setup shift. Hands over to Melbourne overnight.

##### Cares about

Keeping prices in line with the market, because it's hard to know who is right.

##### Biggest frustration

The day runs on spreadsheets the Tennis UI already half holds. Tomorrow's schedule takes about 4 hours.

##### Lives in

Tennis UISlackFeed consoleBet monitors (IAP)Competitor sites

In this task: **Tennis trader (Global Sports)**

#### Goal

Tell every team about an error quickly, whoever noticed it.

#### Trigger

Any issue: umpire error, wrong feed price, a manual mistake.

#### Time and frequency

Short.

#### Products used in this task · 2

Error Logging Toolsteps 1, 2, 3, 4Slackstep 5

"there could be an easier way, maybe with AI or something"Tennis walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open the tool | 2Classify | 3Describe | 4Create | 5Root cause later |
| Products usedTools touched at this step | Error Logging Tool | Error Logging Tool | Error Logging Tool | Error Logging Tool | Slack |
| BrandBrand teams and sites | Unknown | All brands when unsure. | Unknown | Brands receive the report. | Unknown |
| Line of interaction |  | | | | |
| Expert actionsTennis trader | Error Logging Tool. | Brands (or all), error type, cause (third party, manual). | A short description. | It flows to all teams. | Others ask for root cause. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | All teams notified. | Compliance and assurance follow up. |
| Pain points | Unknown | Unknown | Every team uses it, and the trader feels there could be an easier way. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Prefill the report from the Slack query or the ticket. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Anyone can raise one, on any shift.
* Choose all brands when unsure.
* Third party means the feeds.

#### What already works, protect it

* Easy to raise. Nothing more to do once it's in.

G1 · Routine and scheduled · Global Sports trader (golf and MMA)

## Set up the price management monitors

Some frictionEvidence: High4 steps · 3 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Open the day's monitors, alerts and checkers in the right layout before watching prices.

#### Trigger

Start of a price management shift.

#### Time and frequency

15 to 20 min every morning.

#### Products used in this task · 3

Bet monitorsteps 1, 2, 4Alert inbox (GAM)step 3Arb checkersstep 3

"it normally takes about 15-20 minutes to get set up properly every morning"Global Sports walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Open in-play monitors | 2Open pre-match | 3Second screen | 4Filter and sort |
| Products usedTools touched at this step | Bet monitor | Bet monitor | Alert inbox (GAM)Arb checkers | Bet monitor |
| Expert actionsGlobal Sports trader | In-house aggregation and feed aggregation. | Beside them. | Global Alert Monitor and a couple of arb checkers. | So each sport is easy to find. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Messy every day; 15 to 20 min to set up.Monitors are set up for all sports, so you filter. |
| Opportunities | Unknown | Unknown | Unknown | A price management option that opens the day's monitors automatically. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Two screens: in-play and pre-match on one, alerts and checkers on the other.
* Someone is always on price management.

#### What already works, protect it

* Separate feed and in-house monitors show the volume difference.

G2 · Watch and detect · Global Sports trader (golf and MMA)

## Watch the monitors and claim alerts

Some frictionEvidence: High4 steps · 6 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Spot wrong or stale prices and warm bets across all sports, and react quickly.

#### Trigger

A price management shift. Always on.

#### Time and frequency

Claim within ~30 s. No limit to act. Shift split into ~4 and 4.5 hours.

#### Products used in this task · 6

Bet monitorstep 1IMG Arena streamstep 1Alert inbox (GAM)step 2Arb checkersstep 3Competitor sitesstep 3Global Fieldbookstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Watch the stream | 2Claim the alert | 3Check and act | 4Build-up checks |
| Products usedTools touched at this step | Bet monitorIMG Arena stream | Alert inbox (GAM) | Arb checkersCompetitor sites | Global Fieldbook |
| CustomerThe bettor | Bets across 15 sports, all brands. | Unknown | Price cut, or market suspended. | Unknown |
| Line of interaction |  | | | |
| Expert actionsGlobal Sports trader | In-play and pre-match across about 15 sports. | Within about 30 seconds. | Price vs competitors; cut, suspend or escalate. | SNL checks at set times to catch warm bets across a handover. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Next shift relies on it. |
| Pain points | Watching 15 sports is hard. A dedicated trader on a big event spots more. | Unknown | No service level to act: some alerts take 10 seconds, others need a search. | Unknown |
| Opportunities | Unknown | Give each sport its own alerts. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The price management shift owns every alert: one person claims, no confusion.
* Whoever trades a UFC fight or golf event claims its alerts.
* UKI boost alerts still come through and are escalated.
* A trader trading a UFC fight or a golf event claims that event's alerts.
* There is no service level to act, because once someone claims it they are already investigating.

#### What already works, protect it

* One owner per alert avoids confusion.
* Dedicated traders on big events spot trends.

G3 · Decide and act · Global Sports trader (golf and MMA)

## Cut prices across feed providers

High frictionEvidence: High6 steps · 6 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Correct a price when customers back it in size and a feed provider owns the market.

#### Trigger

A lot of warm bets on the same price or match.

#### Time and frequency

60 to 80 changes a day. BetGenius takes 4 to 5 min at best.

#### Products used in this task · 6

Bet monitorstep 1MPMsteps 1, 3, 5, 6Competitor sitesstep 2CTRL (BetRadar)step 4BetGenius request formstep 4Slackstep 4

"it's not overly efficient"Global Sports walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Spot warm bets | 2Check the competitor | 3Find the provider | 4Request the change | 5Change it directly | 6Suspend if needed |
| Products usedTools touched at this step | Bet monitorMPM | Competitor sites | MPM | CTRL (BetRadar)BetGenius request formSlack | MPM | MPM |
| CustomerThe bettor | Backs a price in size. | Unknown | Unknown | Unknown | Gets the corrected price. | Market suspended. Can't bet. |
| Line of interaction |  | | | | | |
| Expert actionsGlobal Sports trader | Open the market in MPM to confirm which it is. | Same match, same date and teams. | BetGenius, BetRadar, SIS or DL? | BetRadar: CTRL app. BetGenius: request form. DL and SIS: Slack. | Where allowed (e.g. table tennis): right-click, set price, save. | While waiting, if bets keep coming. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | At least six providers: BetGenius, BetRadar, SIS, DL, OMG, in-house. | Provider changes the price. | Unknown | Unknown |
| Pain points | Unknown | Monitors have no link to the competitor price. | Every provider changes a price a different way. | BetGenius can't be changed by the team and is slow. | Unknown | Markets stay suspended while BetGenius acts. At 60 to 80 a day, the hunt adds up. |
| Opportunities | Unknown | Right-click from a hot bet to the competitor price. | Link to the provider and its price-adjustment screen. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Suspend rather than wait when a provider can't act in time; table tennis can be over in 15 min.
* Check dates as well as teams.
* Route depends on the provider.

#### What already works, protect it

* Slack channels for DL and SIS answer quickly.
* Table tennis prices change in a few clicks in MPM.

G4 · Decide and act · Global Sports trader (golf and MMA)

## Cut in-house model prices

SmoothEvidence: High3 steps · 2 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Adjust prices the team sets itself: MMA, boxing and golf same-game parlays.

#### Trigger

Warm bets on an in-house market.

#### Time and frequency

A click. 'Quick enough'.

#### Products used in this task · 2

Bet monitorstep 1In-house modelsevery step

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Open the model | 2Nudge | 3Golf SGPs |
| Products usedTools touched at this step | Bet monitorIn-house models | In-house models | In-house models |
| CustomerThe bettor | Unknown | Price changes. | Same-game parlay prices change. |
| Line of interaction |  | | |
| Expert actionsGlobal Sports trader | MMA or boxing model. | Either way. It reflects the 100% pricing. | Trade the markets manually. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | No link from the monitor to the model. | Unknown | Unknown |
| Opportunities | A link from the monitor straight to the model. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* In-house models: MMA, boxing, golf same-game parlays.
* Boxing has no feed provider, so it's fully traded live.

#### What already works, protect it

* Nudging is quick and simple.

G5 · Routine and scheduled · Global Sports trader (golf and MMA)

## Re-set and re-time feed-driven golf markets

High frictionEvidence: Medium4 steps · 1 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Turn golf markets back and re-time them after each round, which the feed can't do.

#### Trigger

End of rounds 2, 3 and 4 for PGA, European (DP) and LPGA tours.

#### Time and frequency

~20 min a task. ~1 hour a shift for three tournaments, Friday to Sunday.

#### Products used in this task · 1

MPMevery step

"probably about 20 minutes a task… an hour a shift"Global Sports walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Open each event | 2Switch back | 3Re-time | 4Repeat |
| Products usedTools touched at this step | MPM | MPM | MPM | MPM |
| CustomerThe bettor | Unknown | Unknown | Markets show the next round correctly. | Unknown |
| Line of interaction |  | | | |
| Expert actionsGlobal Sports trader | ~40 core markets for PGA and DP, ~25 for LPGA. | From 'is off' to not active (NA). | Every market to the next round's start. | For each tournament. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Compliance and reporting rules (Pillar 2) require it. | Unknown | Melbourne picks up late US finishes. |
| Pain points | About 40 tabs opened one by one. No 'is off' column on the MPM main page. | Unknown | No bulk time changer for tee times. | Unknown |
| Opportunities | Show 'is off' on the MPM main page. | Unknown | Add a bulk time changer: would roughly halve the time. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The feed can't turn a market back after the round, so it stays 'off'.
* A compliance and betting-law requirement.
* This is a compliance and betting-law requirement.
* Each tour is done for rounds 2, 3 and 4.

#### What already works, protect it

* Melbourne traders are trained; most of the sports proposition team can do it.

G6 · Routine and scheduled · Global Sports trader (golf and MMA)

## Set up and revise outrights

Some frictionEvidence: High5 steps · 4 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Create outright markets and keep them current.

#### Trigger

An upcoming tournament (set-up), between rounds or days (revision).

#### Time and frequency

15 to 20 set-up and revision tasks a week.

#### Products used in this task · 4

MPMsteps 1, 4, 5Competitor sitesstep 1Price scrapersteps 2, 5Spreadsheetssteps 2, 3

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Create the event | 2Capture prices | 3Add own prices | 4Create the market | 5Revise |
| Products usedTools touched at this step | MPMCompetitor sites | Price scraperSpreadsheets | Spreadsheets | MPM | Price scraperMPM |
| CustomerThe bettor | Unknown | Unknown | Unknown | Outright available to bet. | Prices update between rounds. |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Appears on brand sites. | Unknown |
| Line of interaction |  | | | | |
| Expert actionsGlobal Sports trader | Start time as shown on the competitor site. | Scraper into a dashboard, copy into Excel. | The team's 100% prices. | Paste into MPM; add each-way places by hand. | Capture again and paste; prices refresh. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | A scraper, Excel and a paste into MPM, every time. | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Feed captured prices straight into the MPM file. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Small events: clone a competitor's prices.
* The team manages the tournament; the provider manages the matches.
* For small events, clone a competitor's prices. They don't turn over enough to price from scratch.
* Matches are mostly provider-driven, so the team mostly does outrights.
* The team manages the tournament, and the provider manages the matches.

#### What already works, protect it

* The new MPM is 'fairly self-explanatory'.

G7 · Routine and scheduled · Global Sports trader (golf and MMA)

## Set up fixtures for MMA and boxing

SmoothEvidence: High3 steps · 2 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Create a fight card as events and markets.

#### Trigger

A card coming up, such as the weekend's UFC card.

#### Time and frequency

10 to 12 fights a card. Only 2 or 3 people do it.

#### Products used in this task · 2

MPMevery stepCompetitor sitesstep 2

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Set the template | 2Add each fight | 3Create events |
| Products usedTools touched at this step | MPM | MPMCompetitor sites | MPM |
| CustomerThe bettor | Unknown | Unknown | Fights available to bet. |
| Line of interaction |  | | |
| Expert actionsGlobal Sports trader | Match betting. | Along the card, with date and time. | They appear in MPM as fixtures. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | Only 2 or 3 people know how. | Unknown |
| Opportunities | Unknown | Unknown | Little needed. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Use the start time shown on the competitor site.

#### What already works, protect it

* Quick and self-explanatory. 'Fairly straightforward'.

G8 · Communicate and escalate · Global Sports trader (golf and MMA)

## Answer brand queries and settlement requests

High frictionEvidence: High6 steps · 5 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Help brands with price queries and settlement discrepancies, and resettle where a result was wrong.

#### Trigger

A query in the Slack workflow, or a settlement request with an MPM link.

#### Time and frequency

4 to 7 resettlements a day, ~10 busy, 10 to 15 after an outage. Batches of six.

#### Products used in this task · 5

Slackstep 1MPMsteps 1, 3, 4, 5Results websitesstep 2Esports stats appstep 2Error Logging Toolstep 6

"not having it in the one place is… probably the toughest part"Global Sports walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Read the request | 2Verify the result | 3Unresolve | 4Correct | 5Resettle | 6Log and tell brands |
| Products usedTools touched at this step | SlackMPM | Results websitesEsports stats app | MPM | MPM | MPM | Error Logging Tool |
| CustomerThe bettor | Thinks their bet settled wrong. | Unknown | Unknown | Unknown | Paid correctly. | Unknown |
| BrandBrand teams and sites | Brand raises the query or settlement request. | Unknown | Unknown | Unknown | Brands check the resettlement feeds through. | Brands notified. |
| Line of interaction |  | | | | | |
| Expert actionsGlobal Sports trader | Sport, competition, who raised it, MPM link. | Web search and a couple of result providers; esports stats app. | Open the market in MPM and unresolve it. | Change the result and update. | So brands can make sure it feeds through. | Short error log. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Requests come in batches, market after market. | Results found by hand, with different sources per sport. | Unknown | Unknown | Unknown | No link from the market to the error log. |
| Opportunities | Unknown | Direct result links. | Unknown | Unknown | Unknown | Open the error log pre-filled from the MPM market. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Check the date and teams.
* Use several sources: they differ by sport.
* Once brands have settled, you can't void.

#### What already works, protect it

* The forms are quick to read and respond to.

G9 · Document and report · Global Sports trader (golf and MMA)

## Log an error and warn brands

Some frictionEvidence: High4 steps · 3 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Tell every brand about an error quickly, with a stronger warning for costly ones.

#### Trigger

A resettlement or significant error.

#### Time and frequency

Short.

#### Products used in this task · 3

Error Logging Toolsteps 1, 2, 3MPMstep 2Slackstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Pick brands | 2Fill details | 3Send | 4Escalate major errors |
| Products usedTools touched at this step | Error Logging Tool | Error Logging ToolMPM | Error Logging Tool | Slack |
| CustomerThe bettor | Unknown | Unknown | Unknown | Bets on a shortened tournament voided by hand. |
| BrandBrand teams and sites | All brands, unless FanDuel only. | Unknown | Brands receive the warning. | Brands react straight away; they void by hand. |
| Line of interaction |  | | | |
| Expert actionsGlobal Sports trader | Usually all. | Event, provider, brief message ('resettled, 3 total points'). | Goes to the selected brands. | Also post in trading comms. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Event details aren't filled in from MPM. | Unknown | Nothing detects a shortened tournament. Once settled, it can't be undone. Last week a nudge was needed. |
| Opportunities | Unknown | Pre-fill from MPM. | Unknown | Detect a shortened tournament. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Send to everyone unless it only affects FanDuel.
* Possible six-figure error: also use trading comms.
* Message even when it isn't an error, if brands must act (e.g. golf cut to three rounds).

#### What already works, protect it

* Once sent, nothing else is needed.

G10 · Communicate and escalate · Global Sports trader (golf and MMA)

## Profile warm customers

SmoothEvidence: High4 steps · 3 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Give brands context on customers who beat the price, so they can decide how much leeway to give.

#### Trigger

A warm bet (3.2 where an exchange has 3.5), or a VIP trend.

#### Time and frequency

Short.

#### Products used in this task · 3

Bet monitorstep 1Arb checkersstep 2Slacksteps 3, 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Spot the warm bet | 2Compare | 3Post | 4Brand decides |
| Products usedTools touched at this step | Bet monitor | Arb checkers | Slack | Slack |
| CustomerThe bettor | Backs a price better than the market. | Unknown | Unknown | May be limited, or given leeway. |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Brands decide if the customer is genuine. |
| Line of interaction |  | | | |
| Expert actionsGlobal Sports trader | Check liability group and watch-list tags. | With an exchange price. | In the Group Sports profile channel. | Brands build the case. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Patterns are harder to spot across 15 sports. | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | A flag-customer button on the monitor. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* VIP stake factors are 20 to 50 times a standard customer's, so a trend matters.
* A trend can mean someone took over the account.

#### What already works, protect it

* A dedicated trader on a big event spots more customers.

G11 · Watch and detect · Global Sports trader (golf and MMA)

## Check price history in DA

Some frictionEvidence: High5 steps · 4 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Confirm what happened to a price, and when, to answer a query or log an error.

#### Trigger

A query like 'why did the price go from 1/10 to 3/1 and back?'.

#### Time and frequency

Quick, but 'if you're doing it 50 times a day it adds up'.

#### Products used in this task · 4

MPMstep 1DAsteps 1, 2Slacksteps 3, 5Error Logging Toolstep 4

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open in DA | 2Read history | 3Ask the provider | 4Use timestamps | 5Report back |
| Products usedTools touched at this step | MPMDA | DA | Slack | Error Logging Tool | Slack |
| BrandBrand teams and sites | Brand asks about a price move. | Unknown | Unknown | Unknown | Brand refreshes events or fixes margination. |
| Line of interaction |  | | | | |
| Expert actionsGlobal Sports trader | Copy the match from the MPM link. | Price history and timestamps. | If it looks like a problem. | For outages, finish times, error costs. | Brand actions it. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Provider explains. | Unknown | Unknown |
| Pain points | Hopping between MPM and DA, with no link. | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Auto-links from MPM to DA and Fieldbook. | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Brands, not the team, refresh events and fix margination. The team diagnoses and reports.

#### What already works, protect it

* DA shows the price history clearly.

G12 · Fix and settle · Global Sports trader (golf and MMA)

## Handle a provider outage

Some frictionEvidence: Medium5 steps · 4 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Stop stale prices going out when a provider stops updating, and bring sports back safely.

#### Trigger

Prices stop updating for a provider.

#### Time and frequency

Re-release within 10 to 15 min after the fix.

#### Products used in this task · 4

Grafana auto-suspendstep 1MPMsteps 2, 4Kill switchstep 3Slackstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Auto-suspend | 2Manual suspend | 3Kill switch | 4Re-release | 5Tell brands |
| Products usedTools touched at this step | Grafana auto-suspend | MPM | Kill switch | MPM | Slack |
| CustomerThe bettor | Markets lock briefly. | Can't bet in play. | Whole sports go dark, including unaffected ones. | Markets return. | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Unknown | Unknown | Brands informed. |
| Line of interaction |  | | | | |
| Expert actionsGlobal Sports trader | Grafana detects BetRadar latency, suspends, reactivates on update. | Long outage: suspend every market going in play. | If everything is affected. Works by sport. | Sense-check prices; re-release within 10 to 15 min. | Post in the comms channel. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Automated monitoring. | Unknown | Unknown | Provider confirms fix. | Unknown |
| Pain points | Unknown | A long outage means manual suspension, all the time. | By sport, not provider: a BetRadar issue suspends everything, European basketball included. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | A provider-level kill switch. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Sense-check prices before re-releasing.
* Sports can creep in play with stale prices if nobody's on it.

#### What already works, protect it

* BetRadar auto-suspend 'used to be worse': markets lock and reactivate themselves.

G13 · Watch and detect · Global Sports trader (golf and MMA)

## Watch same-game parlay builds

High frictionEvidence: Medium4 steps · 4 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Spot risk in the combinations customers build, and check the price is right.

#### Trigger

Build-up to a fight or golf round, and live golf.

#### Time and frequency

Fieldbook checks ~3 times a week, more before fights.

#### Products used in this task · 4

Liabilities Hubsteps 1, 2Alert inbox (GAM)step 2Brand sitesstep 3Global Fieldbookstep 4

"we just don't have any eyes, really, on… what they're building"Global Sports walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Set the viewer | 2Watch liability | 3Rebuild it | 4Check payout |
| Products usedTools touched at this step | Liabilities Hub | Liabilities HubAlert inbox (GAM) | Brand sites | Global Fieldbook |
| CustomerThe bettor | Unknown | Builds their own combination. | Unknown | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | Brand site used as a pricing check. | Unknown |
| Line of interaction |  | | | |
| Expert actionsGlobal Sports trader | Liabilities Viewer on the side screen, SGM or SGM+, by tournament and round. | Look for liability building on a combination. | Build the combination by hand on a brand website. | Fieldbook for potential payout. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | No view of what customers build or prices they take. Alerts show liability, not price. | The only way to check a combination. | No price changes, so correlation can't be checked. |
| Opportunities | Unknown | A monitor for same-game parlay builds, linked to Fieldbook and liability. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Customers back the same side repeatedly (e.g. overs for a player) if they think the course plays tougher.

#### What already works, protect it

* The Liabilities Viewer is handy for liability building up.

G14 · Document and report · Global Sports trader (golf and MMA)

## Hand over between shifts

SmoothEvidence: High4 steps · 3 products

User type · Global Sports trader · golf and MMA specialist

### The Global Sports Trader

Watches prices across about 15 sports and at least six feed providers, builds golf and fight markets, and resettles when a result is wrong.

"not having it in the one place is… probably the toughest part"

##### Context

Covers price management and sports proposition shifts (about 7:30 to 3, or 3 to 10:30, then Melbourne). 60 to 80 price changes a day.

##### Cares about

Catching wrong or stale prices before customers do, and claiming every alert within about 30 seconds.

##### Biggest frustration

Every provider is a different way to change a price, and nothing is in one place.

##### Lives in

MPMSlackBet monitorCompetitor sitesAlert inbox (GAM)

In this task: **Global Sports trader (golf and MMA)**

#### Goal

Tell the next shift what's outstanding, three times a day.

#### Trigger

End of a shift: morning to afternoon, afternoon to evening, then Melbourne.

#### Time and frequency

A small handover. Shifts ~7:30 to 3, 3 to 10:30, then Melbourne 8 hours.

#### Products used in this task · 3

Slacksteps 1, 2, 3Bet monitorstep 1Spreadsheetsstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Send the handover | 2Overnight settlements | 3Planned outages | 4Task list |
| Products usedTools touched at this step | SlackBet monitor | Slack | Slack | Spreadsheets |
| Expert actionsGlobal Sports trader | Slack workflow with a snippet of the monitors. | E.g. golf, with reminders. | For the next morning. | The rest to the sports proposition task list. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Melbourne settles overnight. | Unknown | Melbourne's designated golf traders. |
| Pain points | Unknown | Unknown | Unknown | A lot lands on Melbourne because of US finishing times. |
| Opportunities | Unknown | Unknown | Unknown | None raised. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Always someone on price management and sports proposition.
* There is always someone on the price management shift and on the sports proposition shift.
* Shifts run roughly 7:30 to 3, 3 to 10:30, then Melbourne for 8 hours.

#### What already works, protect it

* Often little to hand over.
* Most of the sports proposition team can complete golf tasks.

U1 · Routine and scheduled · UKI racing risk specialist

## Start the shift: handover, payout checks, arbs and the greyhound model

SmoothEvidence: High5 steps · 6 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Take the overnight handover, confirm nothing large happened overnight, and set up the morning.

#### Trigger

The start of the 7am risk shift.

#### Time and frequency

Starts at 7am. The shift runs through the day.

#### Products used in this task · 6

Slackstep 1OpenBetstep 2Arb monitorstep 3Bet monitorsteps 3, 5Racing Auto Traderstep 4Agent workspacestep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Read the sign-off | 2Check each brand | 3Help with arbs | 4Switch off greyhound model | 5Set up monitors and chat |
| Products usedTools touched at this step | Slack | OpenBet | Arb monitorBet monitor | Racing Auto Trader | Bet monitorAgent workspace |
| Expert actionsUKI racing risk specialist | Read the sign-off from the international racing team in Slack, including any open bet verification payouts. | Check each brand in the trading interface for large payouts or late bets overnight. | Help trading with the arb monitor while they tidy up races: shorten prices that show positive or negative arbs. | Switch off the greyhound model for certain meetings in the Auto Traders UI, where races are open. | Set up the bet monitors and the live chat for the day. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | The international racing team signs off the overnight handover. | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Take the handover sign-off before anything else.
* Shorten prices to minimise arbs, to limit accounts.

#### What already works, protect it

* A clear sign-off in Slack from the previous team.

U2 · Watch and detect · UKI racing risk specialist

## Interrogate field books for early market movers

Some frictionEvidence: High4 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Find new or bad accounts behind an early move in a horse's price.

#### Trigger

A horse that has shortened early, for example from 7 or 8 to 1 into 3 to 1 between 6am and the morning.

#### Time and frequency

Through the early morning, when most information enters the market.

#### Products used in this task · 2

Global Fieldbookevery stepBet monitorstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Pick a race | 2Open the field book | 3Filter and scan accounts | 4Decide |
| Products usedTools touched at this step | Global Fieldbook | Global Fieldbook | Global Fieldbook | Global FieldbookBet monitor |
| Expert actionsUKI racing risk specialist | Pick a race that is just off, or one where a horse has moved. | Open the field book for the race. | Filter by time and look at the newer and the bad accounts behind the move. | Decide whether to act on the accounts or the price. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | It is a manual scan of the field book, race by race. | Unknown |
| Opportunities | Unknown | Unknown | Surface new and bad accounts behind a price move automatically. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Early morning market movers are the ones to look at.
* New accounts and known bad accounts come first.

#### What already works, protect it

* The field book shows who backed what, and when.

U3 · Review and approve · UKI racing risk specialist

## Review RITA risk reports, watchlists and accounts

SmoothEvidence: High4 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Review the day's risk reports and decide actions on customers.

#### Trigger

The start of the day, and whenever a second opinion is needed.

#### Time and frequency

Report generation can take a little while.

#### Products used in this task · 2

RITAevery stepIRMAstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Open RITA | 2Read the reports | 3Review and action | 4Get a second opinion |
| Products usedTools touched at this step | RITA | RITA | RITA | RITAIRMA |
| Expert actionsUKI racing risk specialist | Open RITA, filter by horse racing and select the customers. | Read the expected margin, risk scores and watchlist reviews (the old Looker reports). | Pick up a few, review them in the inbox and action them. | For a second opinion on one account, drop its ID into RITA or IRMA: revenue by sport, an AI report, recommended stake factors, bet history and stake factor changes. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | A new report can take a while to generate. |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Watchlist and restricted customers come first.
* Use RITA or IRMA when you want a second opinion on an account.

#### What already works, protect it

* The risk team holds the top places on RITA actions and finds it a useful second opinion.

U4 · Review and approve · UKI racing risk specialist

## Run bet clearance for retail shops and phones

SmoothEvidence: High4 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Approve or decline bets that shops and phone customers ask for.

#### Trigger

A live chat message or call from a shop asking for bet approval.

#### Time and frequency

Constant through the day, from 7:30am.

#### Products used in this task · 2

Agent workspacesteps 1, 2, 4Phonessteps 1, 3

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Log in to chat and phones | 2Take approval requests | 3Call a shop | 4Decide on the next bet |
| Products usedTools touched at this step | Agent workspacePhones | Agent workspace | Phones | Agent workspace |
| CustomerThe bettor | A shop asks for approval of a bet. | Unknown | Unknown | Unknown |
| BrandBrand teams and sites | Unknown | Unknown | The shop is asked to get permission before laying more. | Unknown |
| Line of interaction |  | | | |
| Expert actionsUKI racing risk specialist | Log in to the bet clearance live chat and the phones at the start of the shift. | Take approval requests from shops and district managers. | Call a shop when a sharp customer's bet shortens the price and ask them to get permission before laying more. | Decide whether to lay the next bet or all bets going forward. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Some very sharp customers are restricted to win only, or to SP only.

#### What already works, protect it

* Direct contact with shops keeps the team on top of sharp customers.

U5 · Review and approve · UKI racing risk specialist

## Review double settlements over the payout threshold

Some frictionEvidence: High4 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Make sure a large payout is correct before it is pushed through.

#### Trigger

A settlement block on a payout over about 50,000, shown as a warning in the Global Alert Monitor.

#### Time and frequency

Quicker in the week. Much busier at weekends and on high-profile days.

#### Products used in this task · 2

Alert inbox (GAM)step 1OpenBetsteps 2, 3, 4

"that GAM used to be very, very… painful point… it has got a lot quieter"UKI racing walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1See the warning | 2Open settlement | 3Double-check the payout | 4Push it through |
| Products usedTools touched at this step | Alert inbox (GAM) | OpenBet | OpenBet | OpenBet |
| CustomerThe bettor | Unknown | Unknown | Unknown | A large payout waits for the check, then is paid. |
| Line of interaction |  | | | |
| Expert actionsUKI racing risk specialist | See the warning on the alert in the Global Alert Monitor. | Open the trading interface and the settlement screen. | Double-check the settlement. The block stops tricasts and late bets going through. | Push the settlement through once it is confirmed. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | The settlement block stops tricasts and late bets going through. | Unknown | The overnight team can clear a block. |
| Pain points | The alert used to be a very painful point. It is much quieter now that the team can control what it sees.A few high-confidence bets still pop up, which is a pain when similar ones repeat. | Unknown | Unknown | Unknown |
| Opportunities | Stop high-confidence bets from alerting at all. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A payout over the threshold is blocked until it has been double-checked.
* The overnight team can clear a block, for example one blocked at 450 and pushed through at 5.01.

#### What already works, protect it

* The settlement block is a helpful risk tool that stops things that can go wrong.

U6 · Decide and act · UKI racing risk specialist

## Prepare for dangerous horses: NAGME alerts, each-way mails and multi-keys

SmoothEvidence: High4 steps · 3 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Reduce risk on horses that look dangerous tomorrow.

#### Trigger

NAGME alerts, which list runners for the trainers to watch from the previous day.

#### Time and frequency

Each morning.

#### Products used in this task · 3

NAGME alertsstep 1Emailstep 2OpenBetsteps 3, 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Read NAGME alerts | 2Send each-way mails | 3Apply a multi-key | 4Do it once for all brands |
| Products usedTools touched at this step | NAGME alerts | Email | OpenBet | OpenBet |
| Expert actionsUKI racing risk specialist | Read the NAGME alerts for the horses to watch. | Send the bad each-way mails in the morning. | For horses that look dangerous, apply a multi-key: open the winner each way book, pick the horse, add the multi-key and save. | Do it once in the winner each way market. It applies across all brands. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Put the multi-key on the same horses everywhere, once.
* The multi-key is about risk margin.

#### What already works, protect it

* One multi-key covers every brand.

U7 · Decide and act · UKI racing risk specialist

## Remove a popular multi from the sites

High frictionEvidence: Medium4 steps · 3 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Take a popular multi off the sites when it is building momentum and the team doesn't want to lay more.

#### Trigger

A popular multi that is over a threshold, for example one with 372 bets and a big price, going off soon. Mostly at festivals and weekends, when tipsters push multis.

#### Time and frequency

About 10 minutes per brand. Each brand is done by hand.

#### Products used in this task · 3

Brand sitessteps 1, 4Postmansteps 2, 3GitHubstep 2

"it could take 10 minutes for, like, per brand"UKI racing walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Spot the multi and decide | 2Load Postman and GitHub | 3Remove it brand by brand | 4Check each site |
| Products usedTools touched at this step | Brand sites | PostmanGitHub | Postman | Brand sites |
| CustomerThe bettor | Unknown | Unknown | Unknown | The multi disappears from the site. |
| BrandBrand teams and sites | Unknown | Unknown | Each brand is removed separately. | Unknown |
| Line of interaction |  | | | |
| Expert actionsUKI racing risk specialist | Spot the multi on the list of popular multis and decide it is over the threshold. | Load the popular multi removal in Postman, through GitHub, in the popular configs. | Remove the multi by brand, one brand at a time. | Check it has gone from each site. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | The demonstration failed: environments and sign-ins did not load, possibly because of a VPN or recent updates. | It is very time-consuming, at about 10 minutes per brand, and every brand is done manually. | It has to be done before the race goes off. |
| Opportunities | Unknown | Unknown | Remove a popular multi across all brands in one step. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Remove a popular multi when it is over a threshold we are not comfortable laying and is building momentum.
* Tipping lines and Twitter tipsters drive these, mainly at festivals and weekends.

#### What already works, protect it

* The multi can be removed from any site.

U8 · Decide and act · UKI racing risk specialist

## Raise limits and liability for big races

SmoothEvidence: High4 steps · 3 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Let more business on higher-quality races, because pricing confidence is higher.

#### Trigger

Race cards for future days, about 48 hours out, when the day-of-race books come in from operations.

#### Time and frequency

Each day for the next days' races.

#### Products used in this task · 3

Racing UIstep 1DAsteps 2, 3Slackstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Look at race cards | 2Choose brand and meeting | 3Raise limits and liability | 4Pass on the message |
| Products usedTools touched at this step | Racing UI | DA | DA | Slack |
| Expert actionsUKI racing risk specialist | Look at the race cards for Saturday, about 48 hours out, and the class of each race. | In Destination Admin, choose the brands (Betfair, Sky Bet, Paddy Power), horse racing and the meeting. | Raise the limits and the liability limits for the high-profile races, for example limits of 2,000 to 3,000 and a liability of 100,000. | Pass the message on in the ops private channel, where operations sign off that books are live and mappings are correct. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Operations signs off that books are live and mappings are correct. |
| Pain points | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Class 1 and 2 races get higher limits. Class 3 races stay low because pricing confidence is lower 48 hours out.
* Different categories apply for group races and Classes 1 to 4.

#### What already works, protect it

* Limits are set by the team that knows the racing.

U9 · Communicate and escalate · UKI racing risk specialist

## Review retail customers, nicknames and fraud flags

Some frictionEvidence: High4 steps · 4 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Keep track of sharp customers and suspicious accounts.

#### Trigger

A new account hitting the maximum, a customer consistently beating the price, or a new account that looks wrong.

#### Time and frequency

Throughout the day.

#### Products used in this task · 4

ePassstep 1Bet monitorstep 2Yodastep 3Slackstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Review shop customers | 2Add nicknames | 3Open Yoda | 4Raise it for fraud |
| Products usedTools touched at this step | ePass | Bet monitor | Yoda | Slack |
| Expert actionsUKI racing risk specialist | Review shop customers, add master profiles and a risk note, for example a newcomer for a certain trainer. | Add nicknames to customers connected to stables or in the know. | For a suspect new account, open Yoda: the email may not match the name, or look like spam. | Raise it in Slack for the fraud team, who link it to other accounts, cards and emails. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | The fraud team links the account to other accounts, cards and emails. |
| Pain points | Unknown | Unknown | Yoda holds the detail, so opening it takes time for each account, though the right-click from the monitor helps. | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Notes and master profiles are shared across the racing team, not outside it, for data protection.
* Fraud is a growing concern in risk.

#### What already works, protect it

* Risk notes help the next person who takes a call from the same customer.

U10 · Routine and scheduled · UKI racing risk specialist

## Manage bad each-way and extra-place races

Some frictionEvidence: High4 steps · 4 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Cut risk on each-way markets that are priced too tight, and on extra-place races.

#### Trigger

A race where the place over-round is below the threshold, and the extra-place races each evening.

#### Time and frequency

The day before, for tomorrow's races. A bot runs at 7pm for extra-place races. The bot saved about 3 hours a week.

#### Products used in this task · 4

Spreadsheetsstep 1Market stake factor botsteps 2, 3DAstep 2Racing UIstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Review tomorrow's races | 2Bot cuts place liability | 3Bot cuts stake factor at 7pm | 4Manage on the day |
| Products usedTools touched at this step | Spreadsheets | Market stake factor botDA | Market stake factor bot | Racing UI |
| Expert actionsUKI racing risk specialist | When traders put in tomorrow's prices, review the races and add the bad each-way ones to the sheet. | A bot cuts the place liability: for example from 2,000 or 3,000 down to 500 and 500, and saves it. | At 7pm a bot goes through all extra-place races and cuts the market stake factor from 1.0 to 0.25. | Traders manage the races manually on the day. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | A bot cuts the place liability. | A bot cuts the market stake factor at 7pm. | Unknown |
| Pain points | Unknown | Unknown | Doing it by hand per brand would take a long time: tomorrow had 16 extra-place races. | Some of it still needs manual management on the day. |
| Opportunities | Unknown | Unknown | Extend the bots to the remaining manual steps. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A race is a bad each-way race if the place over-round is under 100% per place: under 200% for 2 places, 300% for 3, 400% for 4.
* Cut the market stake factor to 0.25 for extra-place races.

#### What already works, protect it

* The bots remove most of the work and were identified in a team working group in the year.

U11 · Document and report · UKI racing risk specialist

## Run and send the end-of-day report

Some frictionEvidence: High4 steps · 3 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

Tell directors how the day went: events and overall margin.

#### Trigger

The end of the day.

#### Time and frequency

About 10 minutes. Quicker on a quiet day, longer on a festival or weekend day.

#### Products used in this task · 3

OpenBetstep 1Spreadsheetssteps 2, 3Emailsteps 3, 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Run figures per brand | 2Fill the template | 3Generate the email | 4Add notes and send |
| Products usedTools touched at this step | OpenBet | Spreadsheets | SpreadsheetsEmail | Email |
| Expert actionsUKI racing risk specialist | Run the figures for each brand in the OpenBet office reports: sport bets settled, broken down by sport, horse racing first. | Generate the report and open the Excel end-of-day template. | Put the figures into the template, then press the button that generates the email. | Add key customer notes and operational issues to the email, and send. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Directors receive the email. |
| Pain points | It takes longer on busy days. | Figures are put into the template by hand, for each brand. | Unknown | Unknown |
| Opportunities | Unknown | Generate the figures and the email without the paste step. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* The report goes to directors in the company.

#### What already works, protect it

* The template generates the email.

U12 · Watch and detect · UKI racing risk specialist

## Respond to racing and running-up alerts

SmoothEvidence: High4 steps · 4 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing risk specialist**

#### Goal

React when a selection or a multi is building liability.

#### Trigger

A running-up multi monitor hit, or a racing alert when a selection reaches 50% of the liability in a race.

#### Time and frequency

A few minutes.

#### Products used in this task · 4

Bet monitorstep 1Slackstep 2Global Fieldbookstep 3DAstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1See the alert | 2Tell trader and channel | 3Check in Fieldbook | 4Raise ante-post limit |
| Products usedTools touched at this step | Bet monitor | Slack | Global Fieldbook | DA |
| Expert actionsUKI racing risk specialist | See the alert, for example a 50 each-way accumulator for 339,000 that had won the first three legs. | Tell the trader and post in the UKI comms Slack channel for the racing team. | Check in Fieldbook whether it is numerous bets or one: single net loss, on-demand liability and biggest payouts, by brand or by selection. | For an ante-post selection that is popular, raise the limit at selection level and cut the price after laying. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | The racing team sees it in the UKI comms channel. | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* For ante-post, raise limits at selection level. On the day, raise them at event level.
* A running-up alert can be a tipster having a good day, so check whether it is many bets or one.

#### What already works, protect it

* The monitors alerted two runners before the end, in time to tell the trader.

U13 · Decide and act · UKI racing live trader

## Trade live races and watch the monitors

SmoothEvidence: High5 steps · 4 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing live trader**

#### Goal

Keep prices right on the meetings being traded, using the information in the bets.

#### Trigger

A live trading shift. Most information arrives between about 9am and 12 noon.

#### Time and frequency

Continuous. A quiet day shows all meetings. A busy day, such as Cheltenham, is filtered to own meetings.

#### Products used in this task · 4

Racing UIsteps 1, 2Bet monitorstep 3Betfair Exchangestep 4Racing Auto Traderstep 5

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Trade in the Racing UI | 2Nudge by brand | 3Watch the monitors | 4Use the exchange | 5Auto trader cuts |
| Products usedTools touched at this step | Racing UI | Racing UI | Bet monitor | Betfair Exchange | Racing Auto Trader |
| Expert actionsUKI racing live trader | Trade the meetings in the Racing UI. Core pricing there feeds the other brands. | Use the nudges in the UI to differentiate a brand, for example taking more margin where a brand has an extra place offer. | Watch the monitors: the warm customers' monitor, the retail monitor and the marks. Nearly every bet on the marks monitor needs a second look. | If best odds guaranteed exposure is large, use the Betfair Exchange to try to move the starting price. | Let the Racing Auto Trader cut prices: it gives every bet a risk score and cuts a selection when enough warm bets cross a threshold. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | On a busy day the noise needs filtering to your own meetings. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Clients play warm early, when the market is less liquid.
* A selection with a large best odds guaranteed liability can cost far more than the stake, so the starting price matters.

#### What already works, protect it

* The new Racing UI, when fully functional, is a fantastic piece of kit.
* The global bet monitors let you right-click to Yoda, the market and the selection.

U14 · Routine and scheduled · UKI racing live trader

## Manage over-round targets

Some frictionEvidence: High3 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing live trader**

#### Goal

Keep each race's margin on target, and competitive.

#### Trigger

Each race. Targets are set by class of race and competitor offers.

#### Time and frequency

Ongoing. Actuals should be within about 1 or 2% of target.

#### Products used in this task · 2

Over-round sheetssteps 1, 2Racing Auto Traderstep 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Read target over-rounds | 2Compare to actuals | 3Set targets in the rat |
| Products usedTools touched at this step | Over-round sheets | Over-round sheets | Racing Auto Trader |
| Expert actionsUKI racing live trader | Read the target over-rounds, built from the number of runners, race class and destination. | Compare targets on the left with actuals on the right, and keep them within about 1 or 2%. | Set target over-rounds in the racing rat. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | The sheet was built by a colleague and is not read from competitors. | Unknown | The racing rat is a heritage tool that won't be here much longer. It was a major issue, and the new one is in testing. |
| Opportunities | Unknown | Unknown | Complete the replacement for the racing rat. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Take less margin when pricing confidence is higher, for example a televised race.
* Always look competitive: targets follow what competitors offer.

#### What already works, protect it

* The sheet shows targets against actuals at a glance.

U15 · Fix and settle · UKI racing live trader

## Apply Rule 4 deductions

High frictionEvidence: Medium3 steps · 1 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing live trader**

#### Goal

Apply the Rule 4 deduction when a horse is withdrawn.

#### Trigger

A non-runner. It can come any time, even one minute before the race jumps.

#### Time and frequency

One deduction per non-runner. A change of ground can mean 20 non-runners, so 20 manual entries.

#### Products used in this task · 1

OpenBetevery step

"it's just painful instances of it, and it can be one minute before the race jumps"UKI racing walkthrough

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1See the withdrawal | 2Apply Rule 4 | 3Repeat per non-runner |
| Products usedTools touched at this step | OpenBet | OpenBet | OpenBet |
| CustomerThe bettor | Unknown | Winning bets are reduced by the Rule 4 deduction. | Unknown |
| Line of interaction |  | | |
| Expert actionsUKI racing live trader | See the withdrawal. | Apply the Rule 4 deduction manually in Sky OpenBet. | Repeat for each non-runner, while still actively trading. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | It is painful: up to 20 deductions during busy periods, with no roadmap to automate it.The winner each way reduction could be mirrored, but that is not feasible right now. | It is painful: up to 20 deductions during busy periods, with no roadmap to automate it. |
| Opportunities | Unknown | Apply Rule 4 deductions automatically, mirroring the winner each-way reduction. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Rule 4 deductions are applied manually in Sky OpenBet.

#### What already works, protect it

* None raised.

U16 · Routine and scheduled · UKI racing compilation trader

## Compile tomorrow's races

SmoothEvidence: High6 steps · 5 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing compilation trader**

#### Goal

Price up all of tomorrow's races.

#### Trigger

A compilation shift: one person covers 9 to 6, the other 11 to 8. Aim to have tomorrow's racing live before 5pm.

#### Time and frequency

Two people split the meetings. The aim is live before 5pm.

#### Products used in this task · 5

Race poststep 1Racing UIsteps 1, 2, 6Racing pricing databasesteps 2, 3, 4, 5In-house modelsstep 4Competitor sitesstep 5

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Split tomorrow's meetings | 2Open Compile | 3Price to 100% | 4Submit prices | 5Add margin | 6Populate the Racing UI |
| Products usedTools touched at this step | Race postRacing UI | Racing UIRacing pricing database | Racing pricing database | Racing pricing databaseIn-house models | Racing pricing databaseCompetitor sites | Racing UI |
| Expert actionsUKI racing compilation trader | Look at the race post in the morning to see tomorrow's meetings, and split them between the two compilers. | Open the race in the Racing UI and click Compile to open the pricing database. | Assign each horse a probability so the race adds to 100%. Shorten horses that are too big. | Submit the 100% prices. A National Hunt model's prices populate too. | Margined prices combine both sets and competitors' prices, with an over-round set by the quality of the race, for example 114% for an ITV race. | Populate the Racing UI. Tick live and general prices so they go on site. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Everything must total 100%.
* Unexposed horses, such as in maiden hurdles, are harder to price.
* Lower-grade meetings are priced by one person.

#### What already works, protect it

* The new pricing database.

U17 · Routine and scheduled · UKI racing compilation trader

## Create Sky Bet price boosts and multis

Some frictionEvidence: High4 steps · 3 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing compilation trader**

#### Goal

Offer boosted prices through the day: multis, in-race boosts and daily specials.

#### Trigger

First thing each morning, again in the afternoon and in the evening for tomorrow.

#### Time and frequency

5 to 10 minutes in the morning and afternoon. 8 to 12 multis a day. A single boost is quick, but every race needs one.

#### Products used in this task · 3

Betting opportunities toolstep 1Price Boost toolstep 2OpenBetsteps 3, 4

"if there's 50 races on today, you'll have to create 50 individual [boosts]"UKI racing walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Create a multi | 2Create an in-race boost | 3Undisplay the old boost | 4Untick each way |
| Products usedTools touched at this step | Betting opportunities tool | Price Boost tool | OpenBet | OpenBet |
| CustomerThe bettor | See boosted prices on the site. | Unknown | Unknown | Unknown |
| Line of interaction |  | | | |
| Expert actionsUKI racing compilation trader | For multis, use the betting opportunities tool: pick the meeting, the winner each way market and the favourite, add two ticks to the 100% price and click Create. | For in-race boosts, open the Price Boost tool, pick the racecourse, add the current favourite, edit the wording and save. | In Sky OpenBet, undisplay and deactivate the old boost for the race. | Untick each way on each boost, one by one. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | With 50 races on, you create 50 individual boosts and untick each way on every one in OpenBet.The tool is quick, but the per-race work adds up. |
| Opportunities | Unknown | Unknown | Unknown | Create boosts in bulk and untick each way automatically. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Only one price boost is offered per race at a time.
* The strategy is win only on price boosts.
* There is one bumper boost every day, and a super boost at weekends.

#### What already works, protect it

* The Sky Bet tool is quick and user-friendly, much more so than the Excel route for Paddy Power.

U18 · Routine and scheduled · UKI racing compilation trader

## Create Paddy Power racing specials in Excel

High frictionEvidence: Medium5 steps · 2 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing compilation trader**

#### Goal

Create tomorrow's racing specials for Paddy Power.

#### Trigger

Each day, for the next day's racing.

#### Time and frequency

Longer than the Sky Bet tool.

#### Products used in this task · 2

Spreadsheetsevery stepMPMstep 4

"the Excel sheets are… can be quite troublesome… they can crash a lot"UKI racing walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open the template | 2Add favourites and times | 3Add selection names | 4Add to sheet and upload | 5Vary the doubles |
| Products usedTools touched at this step | Spreadsheets | Spreadsheets | Spreadsheets | SpreadsheetsMPM | Spreadsheets |
| Expert actionsUKI racing compilation trader | Open the saved Excel template and name it, for example Friday's racing specials. | Pick the date and horse racing, find the racecourse and add each favourite and its time. | Add the selection names by copy and paste. | Click Add to Sheet, then upload to MPM and add one nudge for Paddy Power. | Keep the doubles slightly different from Sky Bet's where possible. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | The Excel sheets can crash a lot and give far more trouble than the Sky Bet tool. | Unknown | They are not as streamlined, so the work takes longer.The team hopes a project will pick this up next year. | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Replace the Paddy Power Excel templates with a tool like the Sky Bet one. | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Add one nudge for Paddy Power, where Sky Bet gets two.
* Try not to run the same doubles on Paddy Power and Sky Bet.

#### What already works, protect it

* Saved templates make a start easier.

U19 · Routine and scheduled · UKI racing compilation trader

## Create manual markets in MPM

SmoothEvidence: High3 steps · 1 products

User type · UKI racing · risk, live trading and compilation

### The UKI Racing Desk

Three roles on one desk: a risk specialist who runs the 7am shift, a live trader, and a compiler who prices tomorrow's races and builds boosts and specials for Sky Bet and Paddy Power.

"it could take 10 minutes for, like, per brand"

##### Context

Compilation shifts run 9 to 6 and 11 to 8. Most trading information arrives between about 9 and noon. Busiest at festivals and weekends. Starts testing the new platform from 9 November.

##### Cares about

Laying the right bets on the right races, with limits that follow race quality and margin that stays competitive.

##### Biggest frustration

Every brand is a separate job: a popular multi takes about 10 minutes per brand to remove, Rule 4 deductions are applied by hand, and Paddy Power specials sit in Excel templates that crash.

##### Lives in

OpenBetBet monitorSlackRacing UIRacing Auto Trader

In this task: **UKI racing compilation trader**

#### Goal

Offer extra markets that no feed provides.

#### Trigger

Every day for meeting spreads and the favourites index. Ad hoc for high-profile National Hunt specials.

#### Time and frequency

Daily.

#### Products used in this task · 1

MPMevery step

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Create meeting spreads | 2Create favourites index | 3Create ad hoc specials |
| Products usedTools touched at this step | MPM | MPM | MPM |
| Expert actionsUKI racing compilation trader | For every UK and Irish meeting, create a meeting spread: a total winning distance market with bands such as under 34, 34 to 51 and over 51. | Create a favourites index market: points for each favourite that wins or places. | Create ad hoc National Hunt specials for high-profile horses. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Offer a meeting spread for every UK and Irish meeting.

#### What already works, protect it

* MPM handles the manual creation.

K1 · Watch and detect · UKI Central risk team lead

## Work the alert monitor for external alerts

Some frictionEvidence: Medium4 steps · 3 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Review the alerts that still come through the alert monitor: anomaly detection, liability alerts and double settlements.

#### Trigger

An alert in the Global Alert Monitor. Almost all bet-level alerts moved to the bet monitors a little under a year ago.

#### Time and frequency

Not timed. The alert monitor was empty during the session, so the full workflow was not shown.

#### Products used in this task · 3

Alert inbox (GAM)steps 1, 2, 4Slackstep 2Liabilities Hubstep 3

"we get 5 alerts for every double settlement that comes through, which obviously isn't perfect either"UKI Central risk walkthrough

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Claim the alert | 2Review it | 3Follow the rule steps | 4Categorise it |
| Products usedTools touched at this step | Alert inbox (GAM) | Alert inbox (GAM)Slack | Liabilities Hub | Alert inbox (GAM) |
| Expert actionsUKI Central risk team lead | Claim the alert as soon as it appears. | Review it. For an unusual price, ask the relevant trading team in Slack whether the price is right. For customer behaviour, such as many max bets in quick succession, review the customer and change their stake factor or book factor. | For a liability alert, follow the steps written into the rule: a quick sense check at the lower levels, and flagging to a team lead or the risk director at the higher ones. | Mark it with a category, for example liability reviewed with no action, or refer to team lead. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Trading teams check and change a price when asked. | Unknown | Unknown |
| Pain points | The alert has no sport, so the alert monitor can't send a double settlement to the right desk. It fires into every desk instead, so one double settlement raises five alerts.Splitting the shifts by football and sports means no single desk can own them without the risk of being missed. | Unknown | Unknown | Many liability alerts need no action. |
| Opportunities | Send double settlement alerts only to the right sport desk. | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Bet-level alerting lives in the bet monitors. The alert monitor keeps the external alerts, plus one or two things the monitors can't filter.
* A decent chunk of liability alerts are false positives: the rule worked as set, but the threshold is probably too loose.
* The racing desk uses it less. Alerts back up and then get cleared in one go.

#### What already works, protect it

* The rules spell out for the trader what to do at each step.

K2 · Watch and detect · UKI Central risk team lead

## Review the day's football liabilities in the liabilities hub

High frictionEvidence: High6 steps · 3 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Spot liability worth acting on, and check that the prices behind it are sensible.

#### Trigger

Several times a day, most of all on busy football days. Outrights and long-running markets are filtered out with a seven-day window.

#### Time and frequency

Every day, several times a day.

#### Products used in this task · 3

Liabilities Hubsteps 1, 2, 3, 4, 6Brand sitesstep 5Global Fieldbookstep 6

"there's no indication of which numbers are bigger than others"UKI Central risk walkthrough

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Steps | 1Filter to 7 days | 2Check multis | 3Check singles | 4Check same-game multis | 5Build it on site | 6Note for the mail |
| Products usedTools touched at this step | Liabilities Hub | Liabilities Hub | Liabilities Hub | Liabilities Hub | Brand sites | Liabilities HubGlobal Fieldbook |
| Expert actionsUKI Central risk team lead | Filter to events in the next 7 days, to hide outrights that have sat there for weeks. | Check multis, sorted by bet count rather than payout. Look at the most popular ones against their price. | Check singles, sorted by payout. Requested bets and novelty specials show up here. | Check same-game multis, sorted by payout. | For a bet typed up by hand, build it as a bet builder on the site. If the builder price is far lower, ask football traders to review the price. | Note anything for the liability mail. |
| Line of visibility |  | | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Numbers are hard to read: only an M or a K tells you the size, so an M can hide in a column of figures. A colour-coding extension helps but was not working that day.You can't filter out combinations with only a few bets, which Fieldbook can do.The liability engine ignores payout caps, so a bet can show 7 trillion pounds when the customer would get at most 1 million. | Unknown | Unknown | Liability on the same bet as a single selection and as a builder has to be added up by hand. | There is no way to forecast how multis running on to the next fixtures would pay out. |
| Opportunities | Unknown | Apply payout caps, add colour coding and a minimum bet-count filter. | Unknown | Unknown | Unknown | Add what-if forecasting for multis running on to the next fixtures. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Sort multis by bet count. A payout sort is full of lottery-style bets at huge prices.
* A popular multi at a short price is not notable from a liability view.
* If a request bet has a far bigger price than the same bet built on the site, the price is probably wrong.

#### What already works, protect it

* The hub covers all the brands, and the team is moving more work into it.

K3 · Routine and scheduled · UKI Central risk team lead

## Create and tune liability rules

SmoothEvidence: High4 steps · 2 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Alert on liability that matters, with the right threshold for each kind of market.

#### Trigger

A new product or a pricing bug, and now and then a review of the whole framework.

#### Time and frequency

Most weeks none. About 100 rules were created in one go when the team moved to the new hub.

#### Products used in this task · 2

Liabilities Hubsteps 1, 2, 4Alert inbox (GAM)step 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Define the rule | 2Create it | 3Sense-check | 4Start low, stretch |
| Products usedTools touched at this step | Liabilities Hub | Liabilities Hub | Unknown | Liabilities HubAlert inbox (GAM) |
| Expert actionsUKI Central risk team lead | Define the rule: sport, tier, core or non-core market and the threshold. This is the hard part. | Create it in the hub with the standard fields and sport filters. | Sense-check it with the rest of the leadership team. | Start with a low threshold, watch how often it fires, then stretch it. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Many fields are the same on every rule, but there is no template to pre-fill them. | Unknown | Unknown |
| Opportunities | Unknown | A template for new rules. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Rules follow sport, grade of competition (tier 1 is about the top 50, tier 2 the rest) and market type (core or non-core).
* Always add subclass filters, because one bet at a million to one would otherwise trigger an alert.
* Start low and stretch, rather than set it high and never see it fire.
* Exclusions hide a selection without deleting the rule. Clear them out over time.

#### What already works, protect it

* Creating a rule is simple. Defining it is the effort.

K4 · Routine and scheduled · UKI Central risk trader and alert builder

## Create and tune anomaly detection alerts

Some frictionEvidence: High5 steps · 5 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk trader and alert builder**

#### Goal

Alert, or suspend, when bets or prices look unusual.

#### Trigger

Trader feedback about recurring poor business, such as a few bets in quick succession that turn out to be known results, late bets or a wrong price.

#### Time and frequency

Half a day or less for a brand new alert. About 30 to 40 alerts are live. Not a monthly job.

#### Products used in this task · 5

Anomaly Detectionsteps 1, 2, 3, 4Slacksteps 3, 5Alert inbox (GAM)step 3AI agentstep 4Databricksstep 5

"it's quite hard to see, as you can see here, like, all these alerts that are live"UKI Central risk walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Copy an alert | 2Set the options | 3Set where it goes | 4Write the filter | 5Test thresholds |
| Products usedTools touched at this step | Anomaly Detection | Anomaly Detection | Anomaly DetectionSlackAlert inbox (GAM) | Anomaly DetectionAI agent | DatabricksSlack |
| Expert actionsUKI Central risk trader and alert builder | Open the anomaly detection tool and copy an existing alert if there is a similar one, since there is no duplicate button. | Set the name, brand, data source, what to alert on (bets, events, multis, windowed liabilities or price jumps) and whether it should suspend automatically. | Set where it goes (Slack, the alert monitor or both), the time window, the silencing period and the time sensitivity. | Write the filter, like a where clause, and the logic, for example 5 bets from 5 customers. | Use Databricks to check the thresholds, then send it to a test Slack channel and watch how often it fires before going live. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Old alerts stay in the list. | The front end is on the poor side, and a multi-brand option is only a month or two old. | You can only filter the list by brand and name, so you can't see which alerts go to which desk or Slack channel. | An AI agent to help write alerts is new and little used. | Unknown |
| Opportunities | Unknown | Create one alert across several brands. | Filter alerts by desk or Slack channel. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Brand matters only for a local suspension. To suspend on three brands, you need three alerts.
* Suspending is a yes or no choice. No means it only warns the trader.
* Test new alerts in a Slack channel first, and tighten the thresholds.
* Exclude markets where recreational betting is expected, such as the 15 minutes before kick-off.

#### What already works, protect it

* The team splits the alert building across more people, which helps.

K5 · Fix and settle · UKI Central risk trader and alert builder

## Respond to an automatic suspension

Some frictionEvidence: High4 steps · 3 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk trader and alert builder**

#### Goal

Check a suspended market, fix the price if it is wrong, and put the market back.

#### Trigger

An alert in Slack, for example three restricted or max bets from new customers on a cards market.

#### Time and frequency

Not timed.

#### Products used in this task · 3

Slackstep 1MPMsteps 2, 3, 4GRACstep 4

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Steps | 1Read the Slack alert | 2Check the price | 3Change the price | 4Lift the suspension |
| Products usedTools touched at this step | Slack | MPM | MPM | MPMGRAC |
| Expert actionsUKI Central risk trader and alert builder | Read the alert in Slack and click the link to MPM. | Check whether the price is right against the industry. | Change the price in MPM if it is wrong. | Revert the suspension, in MPM or in the automation tool. |
| Line of visibility |  | | | |
| Backstage and supportOther teams, providers, automation | The alert comes from automation. | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown | How long a suspension lasts is hard to see. Downtime is patched together and hard to measure.The automation tool is underused on the UKI side, because traders can do it all in MPM. |
| Opportunities | Unknown | Unknown | Unknown | Show suspension downtime, and who lifted it. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Most automatic suspensions are lifted in MPM, because traders find it easier than opening another tool.
* The automation tool only reverts, and is brand specific. It can't change a price.

#### What already works, protect it

* The automation tool gives a better log of who changed what and when.

K6 · Review and approve · UKI Central risk team lead

## Review a customer from the bet monitor

SmoothEvidence: High5 steps · 4 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Decide whether a customer needs a stake factor change, and leave context for the next person.

#### Trigger

A bet on the monitor that needs a second look, for example a customer on the marks monitor.

#### Time and frequency

Not timed. The monitors move fast.

#### Products used in this task · 4

Bet monitorsteps 1, 5OpenBetsteps 1, 2, 3Yodastep 2Betfair Exchangestep 4

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open the customer | 2Decide on stake factor | 3Leave a comment | 4Check the exchange | 5Filter and export |
| Products usedTools touched at this step | Bet monitorOpenBet | OpenBetYoda | OpenBet | Betfair Exchange | Bet monitor |
| Expert actionsUKI Central risk team lead | Right-click the bet and jump to the customer view in OpenBet. | Scroll through their bet history and decide whether to change the stake factor or the liability group. | Leave a comment for the next person who looks at the account. | Use the link to the Betfair Exchange to check whether our price was far too big. | Filter or exclude noise, for example novelty specials, and export bets to a CSV when the monitors move too fast to review. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | The market link goes to MPM, but not to OpenBet, for a one-brand suspension.Several links, such as the DA ones and the error logging tool, are rarely used. | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* A price much bigger than the exchange means the customer was right and the price needs a review.
* Hide noise on the monitor without changing the monitor's own filters.

#### What already works, protect it

* Right-click links to OpenBet, MPM, the liabilities and the exchange, and a CSV export, save a lot of time.

K7 · Fix and settle · UKI Central risk team lead

## Review every bet on a pricing error

Some frictionEvidence: High5 steps · 4 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Find all the customers on a wrong price and limit the damage.

#### Trigger

A selection that has taken a lot of bets and turns out to be a pricing error.

#### Time and frequency

Daily use of the tool. Errors vary.

#### Products used in this task · 4

Global Fieldbooksteps 1, 2, 3Bet monitorstep 3Yodasteps 4, 5Chrome extensionstep 4

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Open singles net loss | 2Filter to our brands | 3Review customers | 4Open Yoda | 5Suspend or block withdrawals |
| Products usedTools touched at this step | Global Fieldbook | Global Fieldbook | Global FieldbookBet monitor | YodaChrome extension | Yoda |
| CustomerThe bettor | Unknown | Unknown | Unknown | Unknown | The account is suspended, or withdrawals are blocked. |
| Line of interaction |  | | | | |
| Expert actionsUKI Central risk team lead | Open the singles net loss page and click the bet count on the selection. | Filter to our own destinations. | Review each customer, and change stake factors if needed. | Open the customer's account in Yoda through the links added by a browser extension. | If the bet has not settled yet, suspend the account or block withdrawals so funds can't leave. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | An automation already blocks withdrawals in some cases. |
| Pain points | The page breaks when sorted by P&L and loads slowly.This bet view is missing in the new platform, and the team says it will need it. | Unknown | Unknown | Unknown | Unknown |
| Opportunities | Keep this bet view in the new platform. | Unknown | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Block withdrawals when there is a significant error and the bet hasn't settled yet.
* Operations use the same page to reprice, void and run resettlement calculations.

#### What already works, protect it

* Described as the most important tool: it gives a quick route to review every customer, and an automation already blocks withdrawals in some cases.

K8 · Decide and act · UKI Central risk team lead

## Slow liability growth on one multi

SmoothEvidence: High3 steps · 2 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Cap how much one specific combination can win, without suspending anything.

#### Trigger

A bet builder or multi that is growing liability on the team's brands while global pricing is fine.

#### Time and frequency

Not timed.

#### Products used in this task · 2

OpenBetstep 1Risky payouts toolsteps 2, 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Group the selections | 2Open the limits tool | 3Set the cap |
| Products usedTools touched at this step | OpenBet | Risky payouts tool | Risky payouts tool |
| CustomerThe bettor | Unknown | Unknown | Can't place a bet to win more than the cap. |
| Line of interaction |  | | |
| Expert actionsUKI Central risk team lead | Find the selections in OpenBet and put them all in one colour group. | Open the risky payouts limits tool. | Set the maximum a bet with all those legs can win, for example 1,000. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Cap rather than suspend, because customers back parts of the combination organically and the same selections appear in other bets.
* Event-level limits are too high for builders, so a cap on the group is the lever.

#### What already works, protect it

* It lowers limits for one group of selections without touching anything else.

K9 · Decide and act · UKI Central risk team lead

## Remove a popular bet builder from the module

High frictionEvidence: High5 steps · 3 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Take a popular builder off the page when it is at a liability the team no longer wants to lay.

#### Trigger

A popular builder at, for example, 5 million liability. Mostly weekends and busier days.

#### Time and frequency

Most weekends at least once, and sometimes five or six in a row. Quicker once you have the ID and are logged in.

#### Products used in this task · 3

Liabilities Hubsteps 1, 5Postmanstep 2GitHubsteps 2, 3, 4

"if this ever broke, I would be definitely stuck"UKI Central risk walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Copy the builder ID | 2Open Postman and GitHub | 3Paste the ID | 4Commit and merge | 5Check it dropped |
| Products usedTools touched at this step | Liabilities Hub | PostmanGitHub | GitHub | GitHub | Liabilities Hub |
| Expert actionsUKI Central risk team lead | Copy the builder's ID from the page. | Open the Postman collection and the GitHub repository. | Paste the ID into a file in the repository, with a date so it can be overwritten later. | Commit the change and open a pull request. No one approves it, so merge anyway. | Check the builder drops off the page. The next one moves up into the top five. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Unknown |
| Pain points | Unknown | Postman is the only use the trader has for it, and if it broke he would be stuck.You wait to log in to GitHub with two-factor sign-in, and Postman has to be opened. | Unknown | The approval rules have no approver, so the team bypasses them. | There is no admin page where you can remove a builder. |
| Opportunities | Unknown | Unknown | Unknown | Unknown | An admin page to remove a popular builder. |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Only the top five show, so pulling one promotes the sixth.
* The list used to work for the first ten, and now takes 50.

#### What already works, protect it

* Once set up, pulling several at once is easy.

K10 · Decide and act · UKI Central risk team lead

## Unfeature a requested bet

SmoothEvidence: Medium3 steps · 1 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Take a heavily backed request-a-bet off the top of the page so liability grows more slowly.

#### Trigger

A featured request-a-bet that has hit liability thresholds.

#### Time and frequency

Rare.

#### Products used in this task · 1

Price Boost toolevery step

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Open the tool | 2Find the selection | 3Unfeature it |
| Products usedTools touched at this step | Price Boost tool | Price Boost tool | Price Boost tool |
| CustomerThe bettor | Unknown | Unknown | The selection leaves the customer's line of sight. |
| Line of interaction |  | | |
| Expert actionsUKI Central risk team lead | Open the tool and find the game. | Find the request-a-bet selection. | Unfeature it, so it leaves the customer's line of sight. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | The trader opened the wrong tool in the demo and had to look for the right one. | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Removing it from view slows liability without stopping customers who back it from a tipster.

#### What already works, protect it

* It slows liability without suspending anything.

K11 · Document and report · UKI Central risk trader

## Send the liability mail

High frictionEvidence: High5 steps · 5 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk trader**

#### Goal

Tell senior stakeholders what a busy football night could cost, with running commentary.

#### Trigger

A busy football evening or a big sporting night, sent as close to kick-off as possible.

#### Time and frequency

One mail per kick-off time: 3 or 4 on a busy Saturday, one on a night when all the games are together. Prep starts hours earlier, then a last-minute rush.

#### Products used in this task · 5

Spreadsheetssteps 1, 3, 4, 5Global Fieldbooksteps 2, 4Liabilities Hubstep 2Lookerstep 3Emailstep 5

"there's always a mad scramble in the last 5 minutes to get it out on time"UKI Central risk walkthrough

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Steps | 1Start the template | 2Fill the liabilities | 3Add P&L and exposure | 4Add heat map and builders | 5Update and send |
| Products usedTools touched at this step | Spreadsheets | Global FieldbookLiabilities Hub | LookerSpreadsheets | Global FieldbookSpreadsheets | SpreadsheetsEmail |
| Expert actionsUKI Central risk trader | Start the Excel template early in the day, with the fixture, a short narrative and the commercial offers. | Fill in the biggest liabilities from Fieldbook (singles net loss) and the hub. | Add the current-day P&L from a special Looker table, and the accumulator exposure from a script. | Add the heat map for the game, the last-leg view, and the top same-game builders copied from the SGM view. | Update the figures just before kick-off and send. |
| Line of visibility |  | | | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown | Unknown | Senior stakeholders receive the mail. |
| Pain points | Unknown | Figures are pasted in by hand. | Figures come from several sources, and some from scripts outside the tools. | There is no good forecast for multis running on to the next fixtures, so the mail can only say losses will compound. | No matter how much is prepared, there is a rush in the last five minutes. |
| Opportunities | Unknown | Unknown | Build the mail from the tools instead of pasting into Excel. | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Send close to kick-off so the figures are accurate: a million at 7:30 can be two million at kick-off.
* One mail per game start time.
* The last leg matters most: late games carry the largest figures.

#### What already works, protect it

* The template generates the mail in the same format every time.

K12 · Decide and act · UKI Central risk team lead

## Change limits and bet delays on a market template

SmoothEvidence: High3 steps · 1 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Tighten a market that performs badly, for example one that attracts late bets.

#### Trigger

A market performing poorly, such as an in-play market that gets late bets from people at the game.

#### Time and frequency

Rare, and mostly by senior people.

#### Products used in this task · 1

GTHevery step

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Find the template | 2Edit the limits | 3Save |
| Products usedTools touched at this step | GTH | GTH | GTH |
| Expert actionsUKI Central risk team lead | Find the market template, by browsing the hierarchy or searching by name or market type ID. | Edit the late-to-lose, least and most stake and liability limit, or a competition's default bet delay. | Save, after clearing the change with other brands. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Limits scale by the event: a game in for 1,000 late to lose makes this market 100.
* A change here is global, so tell the other brands first. Most traders don't have access.

#### What already works, protect it

* A simple tool with a big impact.

K13 · Watch and detect · UKI Central risk team lead

## Find out who changed something

SmoothEvidence: High3 steps · 2 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Work out who did something, and when, to follow up.

#### Trigger

A selection with a nudge it shouldn't have, or a suspension nobody can explain.

#### Time and frequency

Very occasional. A handful of times.

#### Products used in this task · 2

Audit UIsteps 1, 2Slackstep 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Enter the ID | 2Read the updates | 3Follow up |
| Products usedTools touched at this step | Audit UI | Audit UI | Slack |
| Expert actionsUKI Central risk team lead | Put the event or match ID in the audit tool. | Read the updates and interactions from traders, with times. | Follow up with the person. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Unknown | Unknown |
| Pain points | Unknown | Unknown | Unknown |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Widen the date range if nothing shows.

#### What already works, protect it

* It identifies who did it and when.

K14 · Decide and act · UKI Central risk team lead

## Suspend a market in an emergency

SmoothEvidence: Medium3 steps · 3 products

User type · UKI Central risk · football and sports shifts

### The UKI Central Risk Team

A team lead and two risk traders covering football and sports for the UKI brands. They watch the bet monitors, review liability, build the alerts, and send the liability mail on busy football nights.

"there's always a mad scramble in the last 5 minutes to get it out on time"

##### Context

Shifts are split into football and sports. Busiest on football evenings, most of all the last game of a day. Batch 1 testing in the new platform began the week of 9 November.

##### Cares about

Spotting liability that matters without drowning in false alerts, and keeping senior stakeholders informed.

##### Biggest frustration

Numbers are hard to read at a glance, a double settlement alert fires five times, and popular builders are pulled through Postman and GitHub by one person.

##### Lives in

SlackLiabilities HubAlert inbox (GAM)Global FieldbookBet monitor

In this task: **UKI Central risk team lead**

#### Goal

Stop a flood of bets on a wrong price.

#### Trigger

A market flooding in that is clearly wrong, such as a 500 to 1 shot that should be evens.

#### Time and frequency

Rare.

#### Products used in this task · 3

Bet monitorstep 1Slackstep 2MPMstep 3

|  |  |  |  |
| --- | --- | --- | --- |
| Steps | 1Spot the flood | 2Flag in Slack | 3Suspend in MPM |
| Products usedTools touched at this step | Bet monitor | Slack | MPM |
| CustomerThe bettor | Unknown | Unknown | Can't bet on the suspended market. |
| Line of interaction |  | | |
| Expert actionsUKI Central risk team lead | Spot the flood on the bet monitor. | Flag it to football or the sports team in Slack. | If it is a complete emergency, suspend the market in MPM. |
| Line of visibility |  | | |
| Backstage and supportOther teams, providers, automation | Unknown | Football or sports trading checks the price. | Unknown |
| Pain points | Unknown | Unknown | No quick link to suspend on a single brand in OpenBet. |
| Opportunities | Unknown | Unknown | Unknown |

ProductWorkaround or team-builtAutomation

#### Rules of thumb the experts follow

* Risk shouldn't suspend globally, because it is a UKI risk team. Flag to football or sports first.
* Risk can suspend locally for UKI brands, but not for another brand's markets.
* A suspension in MPM is global.

#### What already works, protect it

* Global suspension in MPM is quick.
