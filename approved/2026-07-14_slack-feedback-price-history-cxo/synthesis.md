# Slack Feedback Log: Price History (EVO), CXO Perspective

> Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml) | Evidence: reported | n = 1 (S01, CXO staff) | Date: 2026-07-14
> Converted from the AI-generated log in the old Hub. Names replaced by roles. "Signal strength" is the AI log's judgement: "Confirmed" means the item agrees with earlier studies, it does not mean validated by a reviewer. The quotes below match the original message in `messages.md`.

## Business context summary

Price History is a feature of the EVO trading platform used by sports traders, risk analysts and CXO (Customer Experience Operations) staff to investigate price movements, suspicious bets and settlement issues. It is being redesigned as part of the move from legacy OpenBet admin pages to EVO. The feature is read-only, but it supports investigations with high impact, including delay-betting detection, compliance checks and incident reporting. (The tool profile was deduced by the research owner. It is not something S01 said.)

## A. Executive summary

- **Source:** one direct message to a designer, 2026-07-14, from one CXO colleague (S01). No session, no follow-up conversation.
- **What triggered it:** a trader shared a screenshot of the updated event price history view (New York instance) with the Risk team, and S01 reacted to it.

| # | Item | Type | Signal (AI log judgement) | Related research |
|---|---|---|---|---|
| 1 | Colour indicators for price and handicap changes (positive) | Positive feedback | Confirmed | Price History interviews, 26 and 27 May |
| 2 | Colour indicators for Active and Suspended status | Feature request | Confirmed | Risk interview, availability blind spot |
| 3 | Timezone toggle (local time and US Eastern Time) | Feature request | New signal | No prior research |
| 4 | CXO access to a test or production environment | Workflow observation | Confirmed | Trader interview flagged CXO as a group not yet validated |

## B. Feedback items

### 1. Positive: colour indicators for price and handicap changes
**Type:** positive feedback | **Signal:** confirmed (agrees with earlier studies) | **Tags:** price-history, handicap, color-coding, EVO-migration

> "I really like the initial look of it, especially how the price dropdown changes colour whenever there's been a price update, as well as the handicap line changes."

**Research connection:** agrees with the design direction in the risk interview (Theme 5) and with P01's request in the trader interview (Theme 3) for "coloring this to be, like, this changed, but this didn't". P03 had pushed back on heavy colour coding ("a rainbow... busy") and preferred subtle highlighting. S01's reaction suggests the implementation may have found a balance. One person, so this is signal, not proof.

### 2. Feature request: colour indicators for Active to Suspended changes
**Type:** feature request | **Signal:** confirmed | **Tags:** price-history, suspension, availability, color-coding, EVO-migration

> "Will there also be colour indicators to show when something changes from Active to Suspended on site?"

**Context:** S01 notes that a trader mentioned that suspension timestamps at event, market and selection levels will be available elsewhere. S01 asks whether the price history view itself will flag status changes visually.

**Research connection:** agrees with the availability blind spot in the risk interview (Theme 2). P04 asked for "an availability column, which essentially tells a trader if a selection was actually available or not available at a certain time, and if it's not available, the reason why." S01 asks for a visual indicator rather than a data column, which is a design input.

### 3. Feature request: timezone toggle (local time and US Eastern Time)
**Type:** feature request | **Signal:** new signal | **Tags:** price-history, timezone, audit, EVO-migration, incident-reporting

> "For the audit logs, will the timestamps always display in the local timezone of the user's PC? I was wondering if there are plans to mirror OpenBet, where you can switch between local time and US Eastern Time. My team reports known-result incidents in ET, so being able to toggle between time zones would be really useful."

**Context:** the CXO team reports known-result incidents in US Eastern Time. If the view shows the user's local time, that does not match their reporting. OpenBet currently offers a toggle between local time and ET.

**Research connection:** no prior research on this topic. None of the existing price history studies mentioned timezone display. This is the first signal that it is a workflow concern, and it comes from the CXO incident-reporting process.

### 4. Workflow observation: access to a test or production environment
**Type:** workflow observation | **Signal:** confirmed | **Tags:** price-history, EVO-migration, cxo, access

> "Is there somewhere I can access either the test environment or production version of this? I'd love to have a look at it from the CXO perspective."

**Context:** S01 wants to evaluate the new view from the CXO perspective, which suggests this group has not been included in testing or previews yet.

**Research connection:** agrees with the gap flagged in the trader interview, where a CXO colleague was reported as needing screenshots and expanded views and was marked "validate separately". This request is a concrete chance to do that validation.

## C. Suggested next steps (from the AI log, not decisions)

- **Timezone toggle:** validate with other CXO team members whether ET reporting is standard practice, and whether risk and trading also need it. Consider including it in a follow-up with S01.
- **CXO validation:** use the access request to schedule the CXO validation recommended after the 26 May study, with a light usability walkthrough. This needs the designer to give S01 access.
- **Suspension indicators:** share S01's request with the design team as extra evidence for the availability column asked for by P03 and P04. S01's preference for colour (rather than a data column) is a design input.
- **Colour approach:** the positive reaction is encouraging, given P03's earlier pushback. It may be worth documenting as a design decision, but it rests on one message.

## D. Open questions, doubts and gaps

- Is reporting in ET standard across the CXO team, or only S01's team? Who could answer: other CXO colleagues, through the designer who received the message.
- Do risk and trading also need a timezone toggle? Nothing in the Hub says. Who could answer: risk and trading users (to confirm).
- Which brand or region does S01 work in? Not recorded in the Hub files (to confirm).
- Is the "known-result incident" reporting in ET a rule, or a habit? Who could answer: CXO and compliance (to confirm).

## E. Methodology and limits

- **Method:** one written message. No interview, no observation.
- **Limits:**
  - n = 1, one message, one point in time (2026-07-14).
  - Written reaction to a screenshot, so it is about what S01 saw, not about daily work.
  - "Confirmed" and "New signal" are labels of the AI log. Nobody reviewed them yet.
  - Quotes are exact (see `messages.md`). Context and research connections are the AI log's reading.
