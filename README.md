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

## Uploading many files

With branch protection on, uploading files in the browser does not write to `main`: GitHub opens a branch and a pull request. The Hub Project reads `main`, so nothing changes for the Hub until the pull request is merged. Merge it, then press **Sync** on the Hub Project. If several uploads are waiting, merge them oldest first, or close them and make one clean upload.

## After every merge

The Hub Project keeps its own copy of the files and there is no automatic sync on our plan. After a merge, a designer presses **Sync** on the Hub Project. Until then the Hub does not see the change. Tested: sync adds, changes and removes files. `hub_content_as_of` in `approved/index.md` says how fresh the Hub content is, and every answer repeats it. A GitHub Action (`.github/workflows/update-hub-date.yml`) updates it after each merge to `main`, but only if GitHub Actions are enabled on the repo and the branch is not protected against the bot's push. If the Action does not run, edit the date by hand after each merge (open `approved/index.md`, change `hub_content_as_of`, commit). Use the date of the merge.

## Exceptions log

| Date | What | Why | Who decided |
|---|---|---|---|
| 2026-12-03 | First batch pushed to `main` before branch protection and without a second reviewer | No other designer available to review yet. Content stays `pending_review` | Research owner |
| 2026-12-03 | Seven items approved without a second reviewer | No other designer has access yet | Research owner |
| 2026-12-03 | Content updates merged by the research owner with administrator bypass, or with protection switched off during uploads | Uploads through the browser create pull requests when the branch is protected, and no other designer has access yet to review them | Research owner |
