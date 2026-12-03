# Task Analysis: Trading Team, OpenBet TI, OpenBet Admin and MSPM

> Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml) | Evidence: observed (live walkthrough with screen sharing; some tasks described, not shown) | n = 2 (P05, P06, both FanDuel US traders) | Date of study: 2025-12-04
> Converted from the AI-generated synthesis in the old Hub. Names replaced by participant ids. Evidence strength and any "high / medium" pain ratings are judgement of the AI synthesis, not validated by a reviewer. **The transcript is lost** (the recordings were held by a designer who has since left). Quotes were taken from the old AI-generated synthesis and cannot be checked. Do not treat them as verbatim.

## Business Context Summary

The trading team at FanDuel (Flutter US) uses a suite of backoffice tools — primarily **OpenBet TI** (Trading Interface), **OpenBet Admin**, and **MSPM** (Multi-State Platform Manager) — to manage sports markets across multiple US states. These tools sit downstream from upstream systems (NPM/model, DA, GTT Hub) and serve as the last verification layer before content goes to site. Traders are expert users who work under high time pressure during live events (this profile was deduced by the research owner, not stated by the participants), using these tools to verify settlement, troubleshoot missing markets, check pricing, manage BIR delays, and investigate customer betting patterns. The multi-state architecture (Colorado, New York, New Jersey, etc.) adds complexity — changes must flow correctly to each state's backend, and there is no holistic cross-state view, requiring one-by-one verification.

---

## A. Task Inventory

| Task | Participants | Steps | Tools | Pain Points | Evidence Strength |
|------|-------------|-------|-------|-------------|-------------------|
| Verify event availability & settlement | P05, P06 | 5 | 2 (OpenBet TI, NPM) | 2 (1 high) | Strong |
| Look up IDs (ramp, market, market type) | P05 | 4 | 2 (OpenBet TI, DA/NPM) | 2 (medium) | Strong |
| Troubleshoot SportX mapping | P05 | 4 | 2 (OpenBet TI, GTT Hub) | 2 (1 high) | Strong |
| View price history | P05, P06 | 3 | 1 (OpenBet TI) | 1 (medium) | Strong |
| View audit history | P05 | 4 | 1 (OpenBet TI) | 2 (medium) | Strong |
| Verify margin charts / over-rounds | P05, P06 | 3 | 2 (OpenBet TI, DA) | 1 (medium) | Strong |
| View combined margination | P06 | 2 | 1 (OpenBet TI) | 0 | Moderate |
| Manage & verify BIR delays | P05, P06 | 5 | 3 (OpenBet TI, OpenBet Admin, GitHub/scripts) | 3 (1 high) | Strong |
| Investigate customer betting patterns | P05 | 4 | 2 (OpenBet TI, Global Field Book) | 1 (medium) | Strong |
| Validate catalog (MSPM) | P06 | 3 | 2 (MSPM, OpenBet TI) | 1 (medium) | Strong |
| Manage OBP/risk overrides (MSPM) | P06 | 3 | 1 (MSPM) | 0 | Moderate |
| Set link type restrictions | P06 | 3 | 1 (OpenBet Admin) | 1 (high) | Strong |
| Check BIR delay overrides (Admin view) | P05, P06 | 3 | 1 (OpenBet Admin) | 2 (1 high) | Strong |

*Evidence strength and pain ratings in this table are judgement of the AI synthesis, based on how clearly each task was shown or described.*

---

## B. Task Models

---

### Task: Verify Event Availability & Settlement

**Participants who described this:** P05, P06
**Trigger:** After trading an event to completion; end of sports season (futures); ad-hoc checks
**Goal:** Confirm that events are on-site, that all markets settled correctly, and no unsettled markets remain
**Frequency:** Varies — some traders check every trade; more common for futures at season-end
**Time pressure:** Medium (post-event) to Low (futures cleanup)
**Risk if done wrong:** Medium — unsettled markets mean unresolved customer bets

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Search for events by time range and sport | OpenBet TI — Event search | Select time range (today, next 3 days, custom) | — | — |
| 2 | Filter by settlement status (not settled, all, settled) | OpenBet TI — Event search filters | Choose filter based on check type | — | — |
| 3 | Scan event list for settlement icons | OpenBet TI — Event list | Trophy = settled; Running man = not settled; Bets remaining = partial settlement | — | — |
| 4 | If unsettled markets found, go upstream to NPM to check if settled there | NPM | Is it a downstream issue or upstream? | **No master view** across states — must check one OpenBet instance at a time | Assume settlement worked across states ("99.99% of the time it will be") |
| 5 | If settled in NPM but not in OpenBet, escalate via Slack | Slack | — | — | — |

#### Variations
- **P05:** Uses this primarily for post-game settlement checks; notes the icon system is "pretty clean"
- **P06:** Uses this heavily for **futures markets at end of season** — "OpenBet can find every single market that wasn't settled" vs. NPM which lacks this holistic view

#### Outcome
- **Success:** All markets show trophy icon; no unsettled bets remain
- **Failure modes:** Markets settled in NPM but not in some states; partial settlement across states is invisible without one-by-one checking

---

### Task: Look Up IDs (Ramp, Market, Market Type)

**Participants who described this:** P05
**Trigger:** Need to reference an event/market/selection in another system, troubleshoot, or communicate with other teams
**Goal:** Obtain event ID, market ID, or market type ID from OpenBet
**Frequency:** Frequently — "used quite a lot from traders globally"
**Time pressure:** Medium
**Risk if done wrong:** Low — read-only lookup

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Navigate to event via hierarchy (event type → event → market → selection) | OpenBet TI — Navigation | — | — | — |
| 2 | To get **event ID**: go to Event View page, find "Powers Feed" field | OpenBet TI — Event View | — | **Not intuitive** — field labeled "Powers Feed" is actually the ramp ID; "a lot of it is kind of redundant" | Must know to look for "Powers Feed" not "Event ID" |
| 3 | To get **market ID**: go to market level, find "Powers Feed" field | OpenBet TI — Market View | — | Same labeling confusion | — |
| 4 | To get **market type ID**: click into market type link from market view | OpenBet TI — Market Type View | — | **Non-intuitive navigation** — "it's a little bit not intuitive, but a lot of people do use it" | Can also get IDs from DA, Late Estate, or NPM |

#### Variations
- **P05:** "I'm kind of old school, I kind of like using OpenBet a lot" — notes other tools can provide same IDs but finds OpenBet convenient despite poor labeling

#### Outcome
- **Success:** Correct ID obtained and used in another system
- **Failure modes:** Confusion between "Powers Feed" (ramp ID) and actual field names; new users need to be shown multiple times

---

### Task: Troubleshoot SportX Mapping

**Participants who described this:** P05
**Trigger:** A tennis event (especially doubles) is missing on-site
**Goal:** Determine if the event is unmapped to the Betfair Exchange backend and resolve
**Frequency:** "quite common" for tennis; less for other sports
**Time pressure:** High — missing events mean lost trading opportunities
**Risk if done wrong:** Medium — events stay offline until resolved

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Check if event has Betfair event matching IDs in OpenBet | OpenBet TI — Event view | Does it show "Select" (empty) or an ID? | — | — |
| 2 | If empty, go to GTT Hub → Manual Match to check mapping status | GTT Hub — Manual Match | Filter by sport, event type, date; check unmapped tab | **No alert system** — "there's no alert to say, oh, hey, there's no SportX mapping ID" | Manual periodic checking |
| 3 | If unmapped, escalate to Exchange team for manual mapping | Slack / Exchange team | — | **Manual task** — string matching algorithm fails for non-exact name matches (especially tennis doubles) | — |
| 4 | Verify on OpenBet TI that mapping IDs have populated | OpenBet TI — Event view | — | — | — |

#### Variations
- **P05:** Notes this is managed by a different team (Exchange) but traders troubleshoot first because "it's quite common, to be honest"
- An IT break earlier in the year caused all new events to come down without mapping strings

#### Outcome
- **Success:** Event gets mapped and appears on-site
- **Failure modes:** Events remain invisible to all brands (Paddy Power, Betfair, Skybet, FanDuel) using this mapping; "it doesn't go to site, essentially. So it's quite delicate"

---

### Task: View Price History

**Participants who described this:** P05, P06
**Trigger:** Error reported; suspicious in-play price movement; bad bets detected
**Goal:** Verify what happened with pricing — timeline, starting price, ending price
**Frequency:** "I'd use this a good bit" (P05)
**Time pressure:** High — often during or immediately after live events
**Risk if done wrong:** Low — read-only

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Navigate to event → market → selection | OpenBet TI — Hierarchy navigation | — | — | — |
| 2 | Click "View Price History" | OpenBet TI — Price History | — | — | — |
| 3 | Scan timeline of price changes (start to finish) | OpenBet TI — Price History table | Match timestamps against model logs or customer bets | **No export** — "It'd be nice if you could export it a little bit cleaner into an Excel" | — |

#### Variations
- **P05:** Uses it to verify price jumps in-play; describes it as "the cleanest way to check price history"
- **P06:** Uses it to match timestamps with model logs for troubleshooting; wants export at **market level** (all outcomes), not just selection level — "if we could export these, that'd be really helpful, and export it on a market level"

#### Outcome
- **Success:** Timeline of price changes explains the incident; timestamps matched with model logs
- **Failure modes:** Cannot export data for deeper analysis; selection-level only (not market-wide view)

---

### Task: View Audit History

**Participants who described this:** P05
**Trigger:** Need to check when something was suspended, settled, changed, or who made a change
**Goal:** Reconstruct timeline of events at market level — suspensions, settlements, name changes, BIR delay changes
**Frequency:** Regular — "a really, really important feature"
**Time pressure:** Medium to High
**Risk if done wrong:** Low — read-only

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Navigate to event → market | OpenBet TI | — | — | — |
| 2 | Find and click small "book" icon at bottom right for Market Audit History | OpenBet TI — Market view | — | **Discoverable only if you know it's there** — "there's a lot of buttons and clicks here, but there's a little book down here on the bottom right hand" | — |
| 3 | Scan audit rows for relevant events (suspended, settled, name changed, etc.) | OpenBet TI — Audit History | What type of change? Who made it? When? | **Redundant columns** — "sometimes it's a little bit clunky… you have to scroll over, there's maybe columns we don't really use anymore" | — |
| 4 | Cross-reference timestamps with other data (bets, model logs, etc.) | External | — | — | — |

#### Variations
- **P05:** Notes that attribution has changed — "back in the day, you could just check… it would have someone's tag… now it just shows power, speed, energy because it's coming down from NPM"

#### Outcome
- **Success:** Full timeline of what happened and when — suspensions, settlements, changes identified
- **Failure modes:** Clutter from unused columns; attribution no longer shows individual traders

---

### Task: Verify Margin Charts / Over-Rounds

**Participants who described this:** P05, P06
**Trigger:** Changed margin chart upstream in DA; start of season; transition to playoffs; time-based margination changes
**Goal:** Verify that margin chart changes have flowed correctly from DA through to OpenBet and are live on site
**Frequency:** Start of season (more frequent), then periodic — "depends" on sport cycle
**Time pressure:** Medium — incorrect margins cost money
**Risk if done wrong:** High — wrong margin = financial loss ("save us a load of money, basically, if we were, like, 103 or something")

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Change margin chart upstream in DA | DA (upstream) | — | — | — |
| 2 | Navigate to market in OpenBet TI, check over-round percentage | OpenBet TI — Market view | Does the over-round match the intended chart? (e.g., 107.62 ≈ 107 chart) | — | — |
| 3 | If incorrect, troubleshoot upstream in DA for wrong chart assignment | DA | — | **Manual calculation required on-site** — "I'd have to do a manual calculation, and I'm not a match genius" | OpenBet shows the actual over-round directly, unlike site |

#### Variations
- **P05:** Uses this as "an intermediary before site" — prefers OpenBet's direct display over manual site calculation
- **P06:** Uses this for **competitor margin comparison** — "we'll do a margin comparison, competitor to competitor… we kind of have to go manually through our site and do the over-round ourselves"; wants export capability

#### Outcome
- **Success:** Over-round matches intended margin chart; time-based margination transitions verified
- **Failure modes:** Wrong chart applied; margins stuck at wrong level (e.g., 110 instead of 107); time-based margination not transitioning

---

### Task: Manage & Verify BIR Delays

**Participants who described this:** P05, P06
**Trigger:** Late bets detected by risk team; season changes; need to verify dynamic BIR delay is working; cleanup of manual overrides
**Goal:** Check, set, and verify BIR delay settings at event, competition, and market type levels
**Frequency:** Regular — especially for tennis; "it's for all sports"
**Time pressure:** High — incorrect BIR delays cause either late bets (financial risk) or poor customer experience
**Risk if done wrong:** High — "that's actually dangerous" (wrong BIR delay)

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Check event-level BIR delay | OpenBet TI — Event view | What's the current value? Is it fed from NPM? | — | — |
| 2 | Check competition-level BIR delay | OpenBet TI — Competition/Event Type view | Will this be overridden by NPM dynamic changes? | — | — |
| 3 | Check market-type-level BIR delay for hard-coded overrides | OpenBet TI — Market Type view (under competition) | Is there a manual override here? If so, NPM dynamic changes won't apply | **Must check one by one** — "we need to go into one by one to check that we don't have some weird BIR delays left in here" | — |
| 4 | Alternative view: check via OpenBet Admin → Betting Setup → Event Classes | OpenBet Admin — Event Classes | — | **Override visibility is poor** — override shown only via italics, barely visible; "italics in general don't help us that much" | — |
| 5 | If override found that shouldn't be there, remove via GitHub script or direct edit | GitHub / scripts | — | **No search/filter for overrides** — "there's no search feature to be, like, BIR delay overrides, and be able to export and check what has an override" | Visual scan of entire list |

#### Variations
- **P05:** Focuses on competition-level view; notes the risk of hard-coded overrides blocking dynamic BIR delay from NPM
- **P06:** Prefers the Admin event type view for seeing overrides; frustrated that override indicator (italics) is nearly invisible, and there's no way to search/export overrides

#### Outcome
- **Success:** BIR delays are correct at all levels; dynamic changes from NPM flow through unblocked
- **Failure modes:** Hard-coded override at market type level blocks dynamic adjustment → customers wait too long (bad experience) or BIR delay too low (late bets / financial risk); overrides left behind from previous season go unnoticed

---

### Task: Investigate Customer Betting Patterns

**Participants who described this:** P05
**Trigger:** Suspicious bet patterns detected; multiple restricted customers on same selection; flagged by risk
**Goal:** Identify whether customer betting activity is suspicious — coordinated betting, restricted customer activity, timing patterns
**Frequency:** Regular — often starts from Global Field Book, drills into OpenBet
**Time pressure:** High — during live events
**Risk if done wrong:** Medium — missing a coordinated betting pattern

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Start in Global Field Book for holistic cross-state view | Global Field Book | Any patterns across states? | — | — |
| 2 | Drill into specific bet/customer in OpenBet TI | OpenBet TI — Bet History (from market/selection) | — | — | — |
| 3 | Check bet timestamps — are multiple restricted customers betting same selection within seconds? | OpenBet TI — Bet list | Timing proximity + restriction status | **Single-state view** — "you'd have to check one by one" across OpenBet instances | Start from Global Field Book for cross-state view |
| 4 | If suspicious, drill into individual customer account | OpenBet TI — Customer view | — | — | — |

#### Variations
- **P05:** Always starts from Global Field Book ("we can just see the holistic view") then drills into OpenBet for deeper investigation

#### Outcome
- **Success:** Pattern identified (or confirmed as coincidence); appropriate action taken
- **Failure modes:** Coordinated betting across states missed because no single view shows all states

---

### Task: Validate Catalog (MSPM)

**Participants who described this:** P06
**Trigger:** Market not appearing on site; troubleshooting event/market delivery issues
**Goal:** Determine why a market isn't live — is it blocked by compliance, not active, not displayed, missing from scan?
**Frequency:** Regular — "I use this all the time to troubleshoot"
**Time pressure:** High — market downtime = lost trading
**Risk if done wrong:** Low — diagnostic tool

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Get event or market ID (often from OpenBet TI) | OpenBet TI | — | **Context switch** — must go to OpenBet to get ID, then back to MSPM | — |
| 2 | Enter ID into Catalog Validation Tool, select states, submit | MSPM — Catalog Validation | Event or market level? Which states? | — | — |
| 3 | Read validation results — check for active/display/compliance/scan errors | MSPM — Validation Results | What's the blocking issue? | **Error descriptions sometimes inaccurate** — "sometimes the description here isn't the best… the tip will be that the market doesn't exist in OpenBet when we know that it is there" | Use as starting point, then troubleshoot further |

#### Variations
- **P06:** Uses this "more for QA and test environments in general, just because those seem to be a lot more unstable" but also in production

#### Outcome
- **Success:** Root cause identified (not active, not displayed, compliance-filtered, not in scan)
- **Failure modes:** Misleading error messages send troubleshooting in wrong direction

---

### Task: Set Link Type Restrictions

**Participants who described this:** P06
**Trigger:** New event type created (e.g., "NHL Futures" in off-season)
**Goal:** Prevent customers from parlaying correlated selections across event types (e.g., Rangers outright + Rangers individual game)
**Frequency:** Occasional — only at event type creation
**Time pressure:** Low (pre-season setup)
**Risk if done wrong:** High — unlinked event types allow correlated parlays → financial exposure

#### Steps

| # | Action | Tool/Screen | Decision Point | Pain Point | Workaround |
|---|--------|-------------|----------------|------------|------------|
| 1 | Navigate to new event type (via hierarchy or hack: find event → go backwards to event type) | OpenBet Admin — Event Classes | — | **Navigation is hacky** — "I just find an event… then I'll go backwards to get to this event type list" | — |
| 2 | Open link type restrictions for the event type | OpenBet Admin — Link Type Restrictions | Which event types need cross-linking? | — | — |
| 3 | Set restrictions per state | OpenBet Admin — per state | — | **Must be done per state** — "this has to be done on an individual state level, which obviously takes a lot of people's time" | — |

#### Variations
- **P06:** Notes this is a one-time setup per new event type but still painful due to per-state requirement

#### Outcome
- **Success:** Correlated parlays blocked across linked event types
- **Failure modes:** Missing a link → customers can parlay correlated selections; must be set per state or it's missed

---

## C. Cross-Task Analysis

### Shared Pain Points

1. **No cross-state holistic view** — Appears in settlement verification, customer investigation, limit checking, link type restrictions. Traders must check each state's OpenBet instance individually or just "assume it works." (P05: "We just assume that once we settle something in the model, it goes down correctly." P06: "this has to be done on an individual state level.")

2. **No export capability** — Raised for price history (P05, P06), margin/over-round data (P06), and BIR delay overrides (P06). Traders cannot get data into Excel for deeper analysis, comparison, or reporting. (P05: "It'd be nice if you could export it a little bit cleaner into an Excel." P06: "if we could export these, that'd be really helpful, and export it on a market level.")

3. **Poor override visibility** — BIR delay overrides are shown in italics that are "barely visible" (P06); no search or filter to find which market types have overrides. (P06: "there's no search feature to be, like, BIR delay overrides, and be able to export and check what has an override." P05: "The view here, I personally think it could be improved.")

4. **Non-intuitive labeling and navigation** — Event IDs labeled "Powers Feed"; audit history button hidden at bottom-right; market type ID requires clicking through a non-obvious link. (P05: "the journey isn't fantastic, you know, if you really need to show someone, and they have to do it a few times to find those.")

5. **No alerting for missing mappings** — SportX mapping failures are discovered only through manual checking or when someone notices events are missing on-site. (P05: "there's no alert to say, oh, hey, there's no SportX mapping ID for this.")

### Tool Fragmentation Map

| Tool | Tasks Used In | Role |
|------|--------------|------|
| **OpenBet TI** | All tasks | Primary verification and investigation layer; "last stand before site" |
| **OpenBet Admin** | BIR delays, Link type restrictions | Configuration and setup; rarely used ("once a year") |
| **MSPM** | Catalog validation, OBP/risk overrides, Event refresh | Troubleshooting and state-level management |
| **NPM** | Settlement, BIR delays, Margin charts | Upstream source; traders check here first or to compare |
| **DA (Data Admin)** | Margin charts, BIR delays | Upstream configuration |
| **GTT Hub** | SportX mapping, BIR delays | Upstream monitoring and match management |
| **Global Field Book** | Customer investigation | Holistic cross-state view of bets; entry point before OpenBet drill-down |
| **GitHub/scripts** | BIR delay overrides | Manual scripts to modify market-type-level settings |
| **Slack** | Escalation | Communication channel for issues found |

**Context switches flagged:**
- MSPM Catalog Validation → OpenBet TI (to get event/market ID) → back to MSPM
- Global Field Book → OpenBet TI (for deeper customer investigation)
- OpenBet TI → NPM (to check upstream settlement status)
- DA → OpenBet TI (to verify margin chart changes flowed through)
- OpenBet TI → GTT Hub (for SportX mapping checks)

### Common Decision Points Without Adequate Tool Support

1. **"Has this change propagated to all states?"** — No single view shows cross-state status for settlement, margins, limits, or BIR delays. Users either check one by one or assume.
2. **"Is there an override blocking dynamic behavior?"** — BIR delay overrides at market type level are nearly invisible (italics indicator). No search or export.
3. **"Why is this event/market not on site?"** — Requires moving between OpenBet TI (mapping), GTT Hub (upstream), and MSPM (catalog validation), each giving partial answers.

---

## D. Open questions, doubts and gaps

- How often does each task happen, and how long does it take? The synthesis only holds what participants said ("regular", "varies", "quite common"). Usage logs or ticket data would measure it. Who could hold them: engineering for the OpenBet tools, or Trading Operations (to confirm).
- Do traders on other brands (Paddy Power, Betfair, Skybet, International) work the same way? No evidence in the Hub. Who could answer: traders from those brands (to confirm).
- SportX mapping and link type restrictions were described, not demonstrated. Do the steps hold in practice? Who could answer: the same traders in a follow-up, or the Exchange team for SportX mapping (named in the study).
- What happens in the four tasks mentioned but not walked through (block settlement, kill switch, activity log, backup bet monitors)? Who could answer: CX and Risk for block settlement and kill switch (as the study notes).
- Do the "not intuitive" labels and hidden buttons slow new starters, or only the experts who described them? Experts only were seen. Who could answer: new starters and their trainers (to confirm).
- Is each pain point something the participants said, or a reading made in the synthesis? Check the original recording for the ones that matter for a decision.

---

## E. Methodology Notes

- **Interview method:** Semi-structured task walkthrough with live screen sharing; participants navigated actual production tools while describing their workflows
- **Participants:** 2 traders from the FanDuel (Flutter US) trading team
  - **P05:** broadly experienced across tasks, self-described "old school" OpenBet user
  - **P06:** more MSPM-oriented, with a testing and QA perspective
- **Date:** 2025-12-04
- **Duration:** ~51 minutes
- **Tasks covered:** 13 distinct tasks across OpenBet TI, OpenBet Admin, and MSPM
- **Tasks mentioned but not walked through:** Block settlement (deferred to CX/Risk), Kill switch (risk-only), Activity log (neither participant has used it), Backup bet monitors (edge-case fallback)
- **Limitations:**
  - Self-reported + demonstrated workflow — participants may have omitted "obvious" steps
  - FanDuel US context only — other brands (Paddy Power, Betfair, Skybet) may have different flows
  - Both participants are experts — novice/onboarding friction not captured
  - Some tasks (SportX mapping, link type restrictions) were described rather than fully demonstrated due to live production constraints
  - A technical contributor was not present in this session
  - Frequencies and times ("regular", "varies", about 51 minutes) are stated by participants, not measured
