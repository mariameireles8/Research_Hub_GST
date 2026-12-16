# GST Risk & Trading Research Hub

Research on internal users of risk and trading tools (traders, risk, operations). It says nothing about bettors except where a task touches them. It is not usage analytics and it is not a mandate to build.

## How it works

| Layer | Where | Who |
|---|---|---|
| Source of truth | This repo, folder `approved/` | Designers add through pull requests. Reviewers merge |
| Questions | The Hub Project in Claude, linked to `approved/` only | Anyone with access |
| Contribution | Skill `research-hub-ingest` (designers) | Designers |

## Folders

- `approved/` is what the Hub reads: one folder per item, `YYYY-MM-DD_slug/`, plus `index.md` and `glossary.md`. Each folder has `metadata.yaml` and one or more of `synthesis.md` (standard summary), `full-text.md` (faithful conversion of the original), `transcript.vtt` (pseudonymised).
- `inbox/`: raw or not-yet-ready material. The Hub does not read it.
- `sources/`: original HTML reports. The Hub does not read it. Original transcripts with names are NOT copied into this repo: they stay in the old repo (archive) or with the research owner. Only pseudonymised transcripts go into `approved/`.
- `tools/`: helper scripts (for example `pseudonymise_vtt.py`).

## Rules

- Nothing reaches `main` without a pull request reviewed by another designer (exceptions are logged below).
- `status` starts as `pending_review`. A reviewer sets `approved` and records `reviewed_by` (role) and `review_basis`.
- Quotes only if verbatim from a transcript, a message or the survey's own text.
- People appear by role and brand, never by name.
- Numbers from what people said are "stated, not measured".
- The `tool_context` block in `metadata.yaml` was deduced by the research owner. It is not what participants said.

## Decision log

| Date | Decision | Alternatives (including rejected) | Why | Open |
|---|---|---|---|---|
| 2026-12-03 | Seven items approved by the research owner alone: CXO Slack feedback, risk interview 27/05, 2026 report, task analysis 2026, blueprints, the deck, and the workshops | (a) Approve six and check five workshop cards first (R3, T10, O4, O5, K8): rejected by the research owner. (b) Keep everything pending until other designers have access: rejected | The Hub needs approved content to be useful to PMs and leadership, and no other designer has access yet | The workshop synthesis rests on an AI reading of handwriting that was not checked card by card. Objection recorded once. Re-raise if new evidence appears. Bases and limits are in each `metadata.yaml` |
| 2026-12-03 | Two more items approved by the research owner alone, without a transcript: the traders' price history interview (26/05) and the trading team task analysis (December) | (a) Keep both pending: recommended by me for December, rejected by the research owner. (b) Approve and rewrite the quotes as paraphrase: rejected | Both transcripts are lost (the recordings were held by a designer who has left). Much of the 26/05 content is confirmed by the 27/05 interview, which has a transcript | The December task analysis (BIR delay, SportX mapping, link types) rests on a single source that cannot be checked. Objection recorded once. Re-raise if new evidence appears |
| 2026-12-09 | Two walkthroughs (risk and ops, 16 Oct) approved by the research owner alone, provisionally | (a) Keep pending until validated; (b) approve now with limits written (chosen) | Transcripts are in the Hub, the owner collected the sessions, and she will validate later. One person per desk is written as a limit | Owner's validation; nobody else has reviewed |
| 2026-12-11 | POC fixes from the 14-question test: name removed from ops notes, status banners and 60% FanDuel skew notes corrected, `to-verify.md` updated | (a) Leave as is until designers join: rejected (privacy and wrong numbers are low-risk to fix). (b) Move the two pending Hub pages out of `approved/` now: not decided | The test showed the Hub repeating conflicting numbers and a file with a personal name | Whether to move the two `pending_review` pages to `inbox/` or keep them with a warning in the Hub instructions |

## Corrections after approval

| Date | File | What changed | Why |
|---|---|---|---|
| 2026-12-03 | `approved/2026-11-24_workshops-cockpit-lab/card-outcomes.md` and `synthesis.md` | Card notes for R1, R2, T13, T10 and T5 now say which sheet each note comes from. Column meanings added (keep manual, fix = a task to correct, kill = automate). T13 mixed notes from a sketch with notes from the sheets | The research owner clarified what "fix" means, and the re-reading of the notes for the unanimous cards showed the note for T13 mixed sources |
| 2026-12-03 | `approved/2026-11-24_workshops-cockpit-lab/card-outcomes.md` and `synthesis.md` | Card R3: only one of three sheets asks for a location or device alert. Smooth tasks went to fix 9 times across seven cards, not three tasks | The Hub's own test answer flagged that the alert request might not appear on all three sheets. I had written it too broadly |
| 2026-12-03 | `approved/2026-11-24_workshops-cockpit-lab/card-outcomes.md` | Added the 9 kill items written freehand (not on a card), plus the freehand keep and fix items, and a line saying that kill has 25 items in total, 16 of them on cards | The Hub's answer to "what went to kill" showed that a card-only list left out more than a third of the kill items |
| 2026-12-10 | `approved/glossary.md` | OBP and Unsettled market report (UMR) now have definitions from the 2026 report (status `from_source`). They were `needed` although the report defines them. SGx is still `needed` | Found by Hub test G1: the Hub showed the conflict between glossary and report |
| 2026-12-11 | `approved/2026-10-16_ops-tasks-walkthrough-notes/full-text.md` | A personal name in the notes replaced by "[a colleague]". Status banner of this file and of the risk notes now says approved provisionally, as in `metadata.yaml` | Found by the 14-question test: the banner said `pending_review` and a name remained |
| 2026-12-11 | `approved/2026-11-30_research-report-2026/metadata.yaml`, `task-analysis-2026/metadata.yaml`, `service-blueprints-2026/metadata.yaml` | `skew_note`: 60% FanDuel replaced by about 54% to 67% (11% of November) | The report's change log says the 60% could not be traced to the survey file |
| 2026-12-16 | `approved/2026-11-30_research-report-2026/` (full text, executive summary, metadata), `approved/2026-11-30_design-is-how-we-listen-deck/` (full text, metadata) | Addendum added: the November survey ended with 50 responses, not 45 (still open). Original wording left unchanged | The survey closed on 16 December. No headline figure moved by more than 4 points. Final data is in `approved/2026-11-10_ux-survey-november-2026/` (pending_review) |

## Uploading many files

With branch protection on, uploading files in the browser does not write to `main`: GitHub opens a branch and a pull request. The Hub Project reads `main`, so nothing changes for the Hub until the pull request is merged. Merge it, then press **Sync** on the Hub Project. If several uploads are waiting, merge them oldest first, or close them and make one clean upload.

## After every merge

The Hub Project keeps its own copy of the files and there is no automatic sync on our plan. After a merge, a designer presses **Sync** on the Hub Project. Until then the Hub does not see the change. Tested: sync adds, changes and removes files. `hub_content_as_of` in `approved/index.md` says how fresh the Hub content is, and every answer repeats it. A GitHub Action (`.github/workflows/update-hub-date.yml`) updates it after each merge to `main`, but only if GitHub Actions are enabled on the repo and the branch is not protected against the bot's push. If the Action does not run, edit the date by hand after each merge (open `approved/index.md`, change `hub_content_as_of`, commit). Use the date of the merge.

## Exceptions log

| Date | What | Why | Who decided |
|---|---|---|---|
| 2026-12-03 | First batch pushed to `main` before branch protection and without a second reviewer | No other designer available to review yet. Content stays `pending_review` | Research owner |
| 2026-12-03 | Nine items approved without a second reviewer | No other designer has access yet | Research owner |
| 2026-12-03 | Content updates merged by the research owner with administrator bypass, or with protection switched off during uploads | Uploads through the browser create pull requests when the branch is protected, and no other designer has access yet to review them | Research owner |
| 2026-12-11 | Fixes in this branch reviewed only by the research owner at merge | No other designer has access yet | Research owner (to confirm at merge) |
