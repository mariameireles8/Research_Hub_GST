# Interview Synthesis: Price History (PCUI), Risk Team

> Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml) | Evidence: reported | n = 2 | Date of study: 2026-05-27
> Converted from the AI-generated synthesis in the old Hub (generated from the transcript). Names replaced by participant ids and roles. Strength ratings and "must-have / should-have" labels are judgement of the AI synthesis, not checked one by one by the reviewer. Quotes were lightly cleaned (filler removed, nearby lines joined, ellipses used). A spot check of four of them against `transcript.vtt` found them consistent, but the rest are not checked. Check before treating any of them as verbatim.

## Business context summary

Price History is a feature within PCUI (Price Change UI), a backoffice tool used by sports traders and risk analysts at Flutter. It displays the chronological history of price changes for a selection (for example a handicap market in basketball or rugby). Traders use it to investigate customer betting patterns, detect delay betting or suspicious activity, and reconstruct what happened at a specific moment. The tool is part of a migration from legacy OpenBet admin pages to the EVO platform. The risk of mistakes in reading price history is low (it is read-only), but the investigations it supports can have high financial and compliance impact. (The tool profile, including daily use, was deduced by the research owner. It is not something the participants said.)

## A. Executive summary

- **Study:** semi-structured interview + design feedback session
- **Date:** 2026-05-27
- **Participants:** 2 risk and trading staff (P03, P04). A technical contributor also took part, raising feasibility questions. That person is not coded as a research participant.
- **Method:** remote video call with screen sharing, about 20 minutes

### Research questions
1. How do risk and trading staff use price history today?
2. What information is missing from the current price history for risk investigations?
3. Does the proposed EVO design direction make sense for this user group?

### Headline insights (n = 2 unless stated)

1. **Handicap line is essential context.** Risk staff cannot fully assess handicap or index market investigations because the price history omits the handicap value. They cross-reference other audits, so every investigation on these markets needs extra steps.
2. **Price-only audit creates blind spots.** The audit only creates entries when the selection price changes, so handicap-only changes and suspension or unsuspension events are invisible. They cannot reconstruct what was available to a customer at a given moment.
3. **Selection availability is not selection status.** A selection can show as active in the audit while unavailable because of a higher-level suspension (event or market). Delay-betting and late-bet investigations are unreliable without checking several catalogue levels by hand.
4. **Export is needed for complex investigations** (raised by P03, n = 1 of 2). Large cleanup operations need price history in Excel or CSV to cross-reference cash-outs, voids and debits.
5. **The price change link is unused by risk.** Neither participant has used it and neither knows what it does. It agrees with the earlier trader session (2026-05-26).

### Recommended actions (labels are the AI synthesis' judgement)
1. **Must-have:** add a handicap or line column to price history, including entries for handicap-only changes where the price stays the same.
2. **Should-have:** add an availability dimension that reflects actual availability of the selection, including market-level and event-level suspensions, not just selection status.
3. **Should-have:** add CSV or Excel export for the price history table.
4. **Investigate:** feasibility of including suspension and unsuspension events as audit entries in the price history timeline.
5. **Investigate:** talk to the UKNI ops lead to find out whether anyone uses the price change link before removing it.

## B. Themes and insights

### Theme 1: Handicap data gap makes investigations incomplete
- **Breadth:** 2 of 2 participants | **Strength:** Strong (AI synthesis judgement)
- **Insight:** Risk and trading staff reviewing handicap or index markets cannot tell what the handicap line was at the time of a price change, because the price history only records selection price movements. They exit to separate audit pages to reconstruct the picture, which adds time, friction and the risk of misinterpretation.

**Supporting evidence**

*Missing handicap value*
- **P03:** "I think what a useful piece of information would be, like, having the line as a column here, so you can see that, okay, at this time, the price was $173 and the handicap was, I don't know, minus 5."
- **P03:** "Just so that you know that it's not just the same line that's changing price, rather you know that the line has changed."
- **P04:** "Having the line, the higher lower, or the handicap value present, I fully agree, this was always, and it always used to annoying me when you're trying to, like, match up the two together."

*Handicap-only changes are invisible*
- **P04:** "If the price doesn't change, but the handicap line does change... even though it's not an actual... it's not a natural selection price change. But trying to include those in the audit here... that would be kind of bringing everything together into one place."
- **P04:** "If there was a scenario in this market where the handicap changed from minus 4 to minus 5, but the price remained the same, there wouldn't be any audit generated here."
- **P03:** "rugby's a good example of that, where, like, the line is always... well, not always, but it's almost always, like, you know, 183 both sides, and it's just the points that change, you know, so in that scenario, you'd want to see that the handicap has changed, even though the price might not have."

*Current workaround is cumbersome*
- **P03:** "today, you would just see that the price has changed, but you'd have to drill further in to understand, has the line changed as well? So, it's just an extra step that would be required today."
- **P03:** "today it's a bit cumbersome trying to find that information and marry up the different audits together."

**Implications (AI synthesis)**
- A handicap column alone is not enough. The audit must also create entries when only the handicap changes.
- The finding is consistent across both interview sessions (P01/P02 and P03/P04). The AI synthesis calls it the strongest finding in the study.
- P04 framed the ideal state: "If you're trying to decide what good looks like, that's what it would be", bringing market characteristics (handicap, line) into the same audit as price.

### Theme 2: Availability blind spot in the audit trail
- **Breadth:** 2 of 2 participants | **Strength:** Strong (AI synthesis judgement)
- **Insight:** Risk staff investigating possible delay betting or late bets cannot tell whether a selection was actually available to customers at a given moment, because the price history shows only selection-level status (active or inactive), not whether higher-level suspensions (event, market, subclass) made it unavailable. Investigations need several catalogue levels checked by hand.

**Supporting evidence**

*Selection status is not actual availability*
- **P04:** "I know that the auditor will tell us when a selection is suspended. However, what it won't tell us is when a selection is unavailable due to a higher level suspension in the catalogue."
- **P04:** "the selection might be down as active in an audit, but it was actually unavailable because either the market or, more likely, the event was suspended."

*Missing suspension and unsuspension events*
- **P03:** "at some point in between the 19th and the 20th, between 11 and 9.30 in the morning, that selection could have been made active. If that makes sense, it's just saying that the price changed, and the selection was active, but equally... the unsuspension of that selection could have happened earlier than the next message where the price changed."
- **P03:** "the selection could have been unact... or, like, suspended, unsuspended, suspended, unsuspended a million times in between line 2 and 3 in that message there in the table."

*Impact on delay-betting investigations* (the transcript and the old synthesis write "delay beating"; spelling to confirm)
- **P04:** "If you're trying to understand if a bet was almost late, you're, again, having to look at various orders to try and understand but was the event suspended? Was the market suspended? Was even the subclass suspended, potentially?"
- **P03:** "Someone could have backed it on the... you know what I mean? It says inactive there, so if you're looking to look at a customer, you're like, how'd they get the 15 price when the selection was inactive here?"

*Ideal state*
- **P04:** "I wonder if it's possible that we could, like, have... an availability column, which essentially tells a trader if a selection was actually available or not available at a certain time, and if it's not available, the reason why."
- **P04:** "if you're trying to give the full picture of everything, then you kind of need to see price history and availability together."

**Implications (AI synthesis)**
- New finding not present in the P01/P02 session. It widens "complete" price history beyond price and handicap to availability state.
- P04 acknowledged it might be complex ("maybe I'm going too far here"), which suggests a phased approach.
- P03 flagged that showing every suspension and unsuspension could make the audit "quite busy", so design must balance completeness with scannability.
- This theme was explored together by P03 and P04 in the session. It may be co-constructed reasoning, although both agreed it is a real problem.

### Theme 3: Need for data export
- **Breadth:** 1 of 2 participants (P03 raised it, P04 did not contradict) | **Strength:** Moderate (AI synthesis judgement)
- **Insight:** Risk staff doing large cleanup operations (voids, debits, cash-outs) need to export price history to Excel or CSV, because cross-referencing price movements with customer actions over 1 to 2 hours or more is impractical in the UI alone. This is stated by the participant, not measured.

**Supporting evidence**
- **P03:** "exporting that would be very beneficial, just for, like, times where we're doing big cleanups, and you're trying to get, like, the audit history, or the price history of a selection over a... could be over an hour, over two hours, and you're, like, trying to work out cash-outs and voids and debits."
- **P03:** "it's useful just to be able to, like, get it into an Excel sheet or a CSV or whatever."
- **P03:** "just everything in that screen, and then we can filter in Excel to whatever we want to look at."

**Implications (AI synthesis)**
- The request is for the full price history table, not a filtered subset. P03 wants to filter in Excel.
- The UI may not need complex filtering for bulk cases. A raw export plus external tools may be acceptable.
- Validate with a broader user base to confirm demand.

### Theme 4: Price change link is unused
- **Breadth:** 2 of 2 participants | **Strength:** Strong (AI synthesis judgement)
- **Insight:** Neither risk participant has used the "price change" link, and one did not know what it does. It surfaces retro-pricing functionality that is not part of risk or trading workflows, so the element takes space without serving this group.

**Supporting evidence**
- **P03:** "I've never used this, I don't even know what it does, to be honest. Not something I've ever used myself, to be honest with you."
- **P03:** "Yeah, not something... not something we use anyway."
- **P04:** "No."
- **P03 (possible audience):** "The only one I could think of is, like, the operational teams who deal with, like, error reporting, retrospective, repricing, voiding, debiting, that type of side of it, and [the UKNI ops lead] from a UKNI perspective, would be the best POC there." (name replaced by role)

**Implications (AI synthesis)**
- Together with the P01/P02 session, 4 of 4 participants across both sessions do not use this link.
- Before removing it, validate with the UKNI ops lead's team, as P03 suggested.
- The link may be a candidate for removal or relocation.

### Theme 5: Design direction validated
- **Breadth:** 2 of 2 participants | **Strength:** Moderate (AI synthesis judgement)
- **Insight:** Both found the proposed EVO design direction (click to expand price history per instance, with an option to view the full page) sensible and useful, because it matches how they already drill from summary to detail.

**Supporting evidence**
- **P03:** "That makes sense for me, anyway."
- **P04:** "Yeah, that's good."
- **P03** (on colour coding for price direction): "I feel like in this example, like, you'd just be looking at a rainbow then, like, it's going flip-flop." (read as "busy"). The researcher described a light grey alternative: "a very light gray for you to be able to know. It wouldn't be, like, very... a lot of colors going around."

**Implications (AI synthesis)**
- The direction is validated but needs handicap data, availability status and export.
- Colour coding for price direction (up or down) was gently pushed back as too noisy for volatile markets. Subtle highlighting (light grey) was better received.

## C. Tasks

Not a task analysis. Tasks named in the session: review customer betting patterns against price movements; detect delay betting or getting ahead of a feed; check whether a bet was placed while a selection was actually available; cross-reference price history with cash-outs, voids and debits during cleanup operations; determine whether the handicap line changed alongside or instead of the price. See `metadata.yaml`.

## D. Open questions, doubts and gaps

- Who uses the price change link, if anyone? Who could answer: the UKNI ops lead's team (named by P03).
- How often do investigations need availability or handicap-only changes? No frequency data exists. Who could hold it: risk, Trading Operations, engineering for the audit (to confirm).
- What would an availability column show for each suspension level? The session only describes it.
- Can the audit create entries for handicap-only changes and for suspensions? Who could answer: engineering for the audit.
- Which brand or desk do P03 and P04 belong to? Not recorded in the Hub files (to confirm).

## E. Methodology and limits

- **Method:** semi-structured interview with live screen sharing (participants navigated the current OpenBet price history), then design concept feedback on EVO mockups. About 20 minutes (stated, not measured).
- **Recruitment:** internal staff from risk and trading teams, recruited via Slack by the research owner. P03 described themself as risk-focused. P04 contributed a trading and risk view.
- **Analysis method (as stated in the old synthesis):** thematic analysis (Braun and Clarke, 2006).
- **Participant archetypes:** not applicable. Both share the same role and show consistent behaviour. Combined with P01/P02, archetypes may emerge across sessions.
- **Limits:**
  - Small sample (2 participants from the same team). Triangulate with the P01/P02 session and wider user groups.
  - Self-reported behaviour: participants described use rather than being observed.
  - Short session (about 20 minutes), which limits depth.
  - The availability theme was built together in the session (see Theme 2).
