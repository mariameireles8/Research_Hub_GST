# GST Risk & Trading Research Hub

Research on internal users of risk and trading tools (traders, risk, operations). It says nothing about bettors except where a task touches them. It is not usage analytics and it is not a mandate to build.

## How it works

| Layer | Where | Who |
|---|---|---|
| Source of truth | This repo, folder `approved/` | Designers add through pull requests. Reviewers merge |
| Questions | The Hub Project in Claude, linked to `approved/` only | Anyone with access |
| Contribution | Skill `research-hub-ingest` (designers) | Designers |

## Folders

- `approved/` is what the Hub reads. One folder per study, `YYYY-MM-DD_slug/`, with `metadata.yaml` and `synthesis.md`, plus `index.md`.
- `inbox/` is raw or not-yet-ready material. The Hub does not read it.

## Rules

- Nothing reaches `main` without a pull request reviewed by another designer (exception: see the log below).
- `status` starts as `pending_review`. A reviewer sets `approved` and records `reviewed_by` (role) and `review_basis`.
- Quotes only if verbatim from a transcript, a message or the survey's own text.
- People appear by role and brand, never by name.
- Numbers from what people said are "stated, not measured".

## After every merge

The Hub Project keeps its own copy of the files. After a merge, press **Sync** on the Hub Project. Until that happens, the Hub does not see the change. Tested: sync adds, changes and removes files.

## Exceptions log

| Date | What | Why | Who decided |
|---|---|---|---|
| | Batch 1 pushed without a second reviewer | No other designer available to review yet | Research owner |
