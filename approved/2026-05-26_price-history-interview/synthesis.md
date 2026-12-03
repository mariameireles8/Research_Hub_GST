# Interview Synthesis: Price History (PCUI), Traders

> Status: approved (research owner, 2026-12-03; basis and limits in metadata.yaml) | Evidence: reported | n = 2 | Date of study: 2026-05-26
> Converted from the AI-generated synthesis in the old Hub (generated from the transcript). Names replaced by participant ids and roles. Strength ratings and "must-have / nice-to-have" labels are judgement of the AI synthesis, not validated by a reviewer. **The transcript is lost** (the recordings were held by a designer who has since left). The quotes below come from the AI-generated synthesis, were lightly cleaned, and cannot be checked. Do not treat them as verbatim.

## Business context summary

Price History is a feature of PCUI (Price Change UI), a backoffice tool used by sports traders. It shows the history of price changes for a selection. It is part of a migration from legacy OpenBet admin pages to the EVO platform. The feature is read-only, but the investigations it supports (suspicious bets, customer patterns) can matter financially. (The tool profile, including daily use, was deduced by the research owner. It is not something the participants said.)

## A. Executive summary

- **Study:** semi-structured interview + design feedback session
- **Date:** 2026-05-26
- **Participants:** 2 traders (P01, P02)
- **Method:** remote video call with screen sharing, about 15 minutes
- **Research questions:** How do traders use price history today? What information is missing? What UI patterns work best for the EVO redesign?

### Headline insights (n = 2 for each)

1. **Handicap data gap.** Traders cannot fully investigate suspicious bets on index or handicap markets because the price history shows price changes but not handicap changes. They have to open a separate admin page in the middle of the task.
2. **Tool fragmentation.** Every price investigation needs several disconnected tools (EVO, OpenBet, market audit), and context is lost at each switch.
3. **Compact scannability.** Traders scan long histories for links between price moves and customer bets. They prefer column-header tables with visual change highlighting over verbose row-by-row layouts.
4. **Unused UI.** Neither participant has ever clicked the "price change link". It shows retro-price data that does not fit their workflow.

### Recommended actions (labels are the AI synthesis' judgement)

1. **Must-have:** add a handicap column next to the price column, with visual highlighting of which value changed.
2. **Must-have:** compact table layout with headers at the top, not repeated per row.
3. **Nice-to-have:** "triggered by" attribution (trader id, manual or automatic).
4. **Nice-to-have:** market overround as a data point.
5. **Investigate:** check with the ops team whether the retro-price link serves any audience before removing it.
6. **Investigate:** a CXO colleague reportedly needs screenshots and expanded views. Validate separately.

## B. Themes and insights

### Theme 1: Incomplete data forces tool-switching
- **Breadth:** 2 of 2 participants | **Strength:** Strong (AI synthesis judgement)
- **Insight:** Traders investigating suspicious bet activity on handicap or index markets cannot finish in price history. It shows price changes without handicap changes or change attribution, so they leave for OpenBet's admin pages, described as "miles across the page" and "not very user-friendly". That adds time and friction to every investigation.

**Supporting evidence**

*Missing handicap data*
- **P01:** "on index markets, or, like, handicap or total markets, there's handicap changes... but it only references the price still here."
- **P01:** "we have to go to, like, the market audit history or something like that, which is a bit frustrating"

*Change attribution*
- **P02:** "it would be very helpful to pull through the audit of, say, which trader made the price change, or was it triggered by an auto trader"
- **P02:** "a trader ID for what triggered the price change, was it manual, was it automatic... very much a nice-to-have, as opposed to a requirement"

*Market overround*
- **P02:** "Market overround would be a helpful one. Again, probably edge cases where we would use it, but it would be a nice data point to have there, and hopefully easy to pull in."

**Implications (AI synthesis)**
- A handicap column is the main gap that blocks full investigations.
- Attribution is a nice-to-have. It exists in the soccer model already and may be feasible in EVO.
- Market overround is an edge-case nice-to-have.
- **Open question:** is attribution data technically available in EVO's architecture?

### Theme 2: Fragmented tooling breaks the investigation flow
- **Breadth:** 2 of 2 participants | **Strength:** Strong (AI synthesis judgement)
- **Insight:** Traders investigating bet patterns move across disconnected tools because each holds part of the information. Context is lost between transitions, and the team is "really anxious" to consolidate into EVO.

**Supporting evidence**

*Multi-tool navigation*
- **P01:** "they'd have, like, evil bets, but then they'd have to find the similar, like, open bet, selection, and still go in this way to get the prices"
- **P01:** "Spit all over the shop"
- **P01:** "it's still kind of split across a bunch of tools"

*Legacy tool pain*
- **P02:** "not particularly user-friendly admin pages in OpenBet... miles across the page and trying to... it's not very user-friendly"

*Urgency*
- **P01:** "the team are really anxious to kind of get it into EVO... it's a bit of a pain point at the moment"

**Implications (AI synthesis)**
- Price history in PCUI is one way to reduce tool fragmentation. The more data it holds (handicap, attribution), the fewer switches are needed.
- Workflow impact is described as high: at least 2 tool transitions per investigation. This is stated by participants, not measured.

### Theme 3: Compact, scannable layout for fast pattern detection
- **Breadth:** 2 of 2 participants | **Strength:** Moderate (AI synthesis judgement)
- **Insight:** Traders scan potentially long histories for correlations between price moves and customer bets. The UI therefore needs high data density, with column headers at the top and visual change indicators, rather than verbose per-row labels or full-page navigation.

**Supporting evidence**

*Scanning behaviour*
- **P01:** "there can be a lot more changes than this, so we'd just be kind of scrolling just to see... was there a significant price move, or did a customer bet within, like, a couple seconds of a price move"

*Layout preference*
- **P01:** "the setup on OpenBet is fairly clean, where it's just, like, small rows... that works pretty well"
- **P01:** "every row has a heading and a value where it's, you know, we can..." (prefers headers at the top instead)

*Visual cues*
- **P01:** "coloring this to be, like, this changed, but this didn't, or something like that"

*Modal over new page*
- **P01:** "if the price history can be, like, a bigger window and more compact... instead of, like, opening a new page, if you had just the initial window bigger"

**Implications (AI synthesis)**
- Column-header table layout (timestamp, source, price, handicap), not label-value pairs per row.
- Visual highlighting (colour or icon) for which column changed between rows.
- A modal or slide-in panel rather than a separate page, so traders stay in context.
- **Open question:** a CXO colleague may want a full page with screenshots. Validate separately.

### Theme 4: Unused price change link
- **Breadth:** 2 of 2 participants | **Strength:** Moderate (AI synthesis judgement)
- **Insight:** The "price change link" is invisible to traders because it only surfaces retro-price changes (an ops function, not a trading one). It takes up space without serving the main user group.

**Supporting evidence**
- **P02:** "I don't think I've ever clicked."
- **P01:** "I've never done it either. I don't think it does anything here, anyway."
- **P02:** "if anyone uses this, it would be the ops team, rather than traders."

**Implications (AI synthesis)**
- It looks safe to omit from the trader-facing EVO redesign.
- **Open question:** validate with the ops team before deprecating. P02 suspects they may not use it either.

## C. Tasks

Not a task analysis. Tasks named in the session: investigate suspicious bet activity by checking price movements; determine whether a customer bet within seconds of a price change; check handicap changes alongside price changes; identify who triggered a price change (manual or automatic). See `metadata.yaml`.

## D. Open questions, doubts and gaps

- Is attribution data (trader id, manual or automatic) available in EVO? Who could answer: engineering for the EVO price history.
- Does anyone use the price change link? Who could answer: the ops team (the risk interview named a UKNI ops lead as a possible contact).
- What do CXO colleagues need (screenshots, expanded views)? Partly followed up in the 2026-07-14 Slack feedback (n = 1).
- Was the session anchored by the prototypes shown? The AI synthesis flags it. Who could answer: the researcher who ran it.
- Which brand or desk do P01 and P02 belong to? Not recorded in the Hub files (to confirm).

## E. Methodology and limits

- **Method:** semi-structured interview with design concept review (early prototypes shown). P01 demonstrated the current workflow by screen share.
- **Analysis method (as stated in the old synthesis):** thematic analysis (Braun and Clarke).
- **Participant archetypes:** not enough participants (n = 2) to establish archetypes. Both traders show the same workflow pattern and priorities. A possible second archetype, a CXO or ops user, was only mentioned, not interviewed.
- **Limits:**
  - Small sample (n = 2) from one role. Findings reflect the trader view only.
  - The session mixed design feedback with discovery, so some answers may be anchored by the prototypes.
  - CXO and ops perspectives were not captured.
  - No time-on-task or quantitative measures. The session length (about 15 minutes) is stated, not measured.
  - The designer was absent, so her rationale is not available.
