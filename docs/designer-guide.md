# Designer guide: add, review and keep research in the Hub

For designers who contribute, review or look after the content of the GST Risk & Trading Research Hub.

- Written on 2026-12-11 from the repo at commit `716b615`. Hub content date at that time: `hub_content_as_of: 2026-12-10` (`approved/index.md`).
- Every rule names the file it comes from, in brackets.
- **PROPOSED** means "my suggestion, not in any file". Nothing marked PROPOSED is a decision.
- Anything about the Hub Project itself (instructions, members, size, settings) or the product team repo cannot be seen from this repo. Those are open questions (section 5), not statements.
- Companion flowchart: [`designer-workflow.mmd`](./designer-workflow.mmd).

---

## 1. Summary and key points

**In one line:** designers add research through pull requests, a different designer reviews, the merge goes to `main`, and someone presses **Sync** on the Hub Project. The Hub reads only `approved/`.

- **The flow in the files is:** inbox or ingest, pull request, review, merge, Sync. (`README.md`, `inbox/README.md`, `.github/pull_request_template.md`)
- **The Hub only sees a change after Sync.** There is no automatic sync on our plan. (`README.md`, "After every merge")
- **Status decides if something is approved, not the folder.** Two items with `status: pending_review` sit inside `approved/`. (`approved/index.md`)
- **Today no item has a second reviewer.** All 11 approved items were approved by the research owner alone, and 10 of 11 list the research owner as collector too. (`approved/*/metadata.yaml`, `README.md` decision and exceptions logs)
- **Some answer checking already exists.** `tools/hubtest/` has an automatic repo check (runs on pull requests) and a manual batch of 58 questions with a grader. (`tools/hubtest/README.md`, `.github/workflows/check-hub.yml`)
- **Privacy is a hard rule:** people by role and brand, never by name. Transcripts are pseudonymised before they enter the repo. (`README.md`, `tools/pseudonymise_vtt.py`)
- **I found 15 contradictions or gaps between files, and checked 13 points against the draft guide** (section 6). The ones that will bite first: a pull request that approves an item can fail the automatic check (C4), the exceptions log misses the 9 Dec approvals (C5), and the README does not say how a second review is recorded (C2).

---

## 2. Overview tables

### 2.1 The parts

| Part | What it is | Source |
|---|---|---|
| `approved/` | What the Hub reads. One folder per item `YYYY-MM-DD_slug/`, plus `index.md`, `glossary.md` and `to-verify.md` | `README.md` (Folders), `approved/` |
| `inbox/` | Raw or not-ready material. The Hub does not read it. Nothing here counts as evidence | `inbox/README.md` |
| `sources/` | Original HTML reports. The Hub does not read it | `README.md` (Folders) |
| `tools/` | `pseudonymise_vtt.py` and `hubtest/` (tests) | `README.md`, `tools/hubtest/README.md` |
| `.github/` | Pull request template and two workflows | `.github/` |
| Hub Project in Claude | Where people ask questions. Linked to `approved/` only. Keeps its own copy of the files | `README.md` (How it works, After every merge) |
| Skill `research-hub-ingest` | Used by designers to contribute. Named in the README. **Its file is not in this repo** | `README.md` (How it works) |

### 2.2 Roles (by role, never by name)

| Role | What the files say it does | Source |
|---|---|---|
| Designer (contributor) | Adds research through pull requests. Presses Sync after a merge | `README.md` |
| Reviewer | "Another designer". Checks quotes against the source and that names are removed. Sets `status`, `reviewed_by`, `review_basis`. Merges | `README.md`, `.github/pull_request_template.md` |
| Research owner | Collected or ran 10 of the 11 approved items. Approved all 11. Decides exceptions, what to exclude from the workshop report, and validates the 16 Oct walkthroughs | `approved/*/metadata.yaml`, `README.md` (logs), `inbox/README.md`, `approved/to-verify.md` |
| Second reviewer | "A designer who did not collect the item". None exists yet | `approved/to-verify.md` (row 1), `approved/*/metadata.yaml` (`second_reviewer`) |
| Someone from trading, risk or operations | Defines glossary terms, glosses terms in the ops transcript. **Role to confirm** | `approved/to-verify.md` (rows 4 to 6) |
| Hub user | Asks the Hub questions. Anyone with access | `README.md` |
| Product repo owner | PROPOSED, role to confirm. Nothing about it is in the repo | (none) |

The files do not say who may press Sync, who may merge, or who has access to the Hub Project. See section 5.

### 2.3 The steps

| # | Step | Who | Done when | Source |
|---|---|---|---|---|
| 1 | Decide where new material goes | Designer | In `inbox/` (names, or preliminary data) or ready to convert | `inbox/README.md` |
| 2 | Pseudonymise transcripts | Designer | Names replaced by ids, output checked by eye, original kept outside the repo | `tools/pseudonymise_vtt.py`, `README.md` |
| 3 | Ingest: write the item folder | Designer, with the skill | Folder in `approved/` with `metadata.yaml` (`status: pending_review`) and files, plus a row in `approved/index.md` | `README.md`, `tools/hubtest/check_repo.py` |
| 4 | Open a pull request | Designer | Template filled in | `.github/pull_request_template.md` |
| 5 | Automatic check | GitHub | `check_repo.py` passes (runs only if `approved/**` or `tools/hubtest/**` changed) | `.github/workflows/check-hub.yml` |
| 6 | Review | Another designer | Reviewer checklist ticked | `.github/pull_request_template.md` |
| 7 | Approve | Reviewer | `status: approved`, `reviewed_by`, `review_basis` set. The check also needs `reviewed_on`, `sample`, `limits` | `README.md`, `tools/hubtest/check_repo.py` |
| 8 | Merge | Reviewer | On `main` | `README.md` (How it works) |
| 9 | Update `hub_content_as_of` | Action, or by hand | Date and `studies_approved` match `main` | `.github/workflows/update-hub-date.yml`, `README.md` |
| 10 | Press **Sync** on the Hub Project | A designer | Hub has the change | `README.md` |
| 11 | Check the Hub's answers | Anyone with access to the Hub Project | Batch graded, REVIEW items read by a human | `tools/hubtest/README.md` |
| 12 | Log it | Decision owner | Decision, exception or correction row in `README.md` | `README.md` |
| 13 | Keep fresh | Designers | `approved/to-verify.md` updated, corrections logged | `approved/to-verify.md`, `README.md` |
| 14 | **PROPOSED**: checked digest for the product team | Author plus a different checker | Digest merged in the product team repo | section 4.8 (not in any file) |

### 2.4 What goes in `metadata.yaml`

| Field | Who fills it | Where it is required | Source |
|---|---|---|---|
| `title`, `date`, `method`, `evidence_type`, `collected_by` | Contributor | Convention in all 13 files, not checked | `approved/*/metadata.yaml` |
| `status` | Starts `pending_review`. Reviewer sets `approved` | README rule, index must match | `README.md`, `check_repo.py` |
| `reviewed_by` (a role), `review_basis` | Reviewer | README rule, check (approved items) | `README.md`, `check_repo.py` |
| `reviewed_on`, `sample`, `limits` | Reviewer or contributor | Check only. Not in README or template | `check_repo.py` |
| `second_reviewer` | Second reviewer | Optional. Missing gives an INFO line | `check_repo.py`, `approved/to-verify.md` |
| `tool_context` | Research owner | Optional. Deduced, not what participants said | `README.md` (Rules) |

### 2.5 Automatic checks

| Check | When | What it does | Source |
|---|---|---|---|
| `check-hub` | Pull request touching `approved/**` or `tools/hubtest/**` | Runs `check_repo.py` | `.github/workflows/check-hub.yml` |
| `check_repo.py` fails on | | Index rows not equal to folders. Index status differs from `metadata.yaml`. Approved item missing a required field. Files column names a missing file. `studies_approved` wrong. `hub_content_as_of` older than the newest `reviewed_on`. E-mail addresses. Speaker labels not pseudonymised in `.vtt` | `tools/hubtest/check_repo.py` |
| `check_repo.py` warns on | | "risk trader" with "NFL" in one file. The word "liquidez" | `tools/hubtest/check_repo.py` |
| `update-hub-date` | Push to `main` touching `approved/**` except `approved/index.md` | Sets `hub_content_as_of` to today (UTC) and `studies_approved` to the count of `status: approved` | `.github/workflows/update-hub-date.yml` |

---

## 3. What I could not confirm from the repo

Short list. Full list with owners is in section 5.

- Whether branch protection is on now, and whether `check-hub` is a required check.
- Who can Sync, merge, or ask the Hub.
- What the Hub Project instructions say. `tools/hubtest/questions.md` mentions a file `hub-project-instructions.md` that is not in the repo.
- Anything about the product team repo.

---

## 4. The workflow in detail

### 4.1 Add research

1. **Choose the place.**
   - `inbox/` if the material has real names, or the data is preliminary. Today that means two Hub pages, the November survey (45 answers, still open) and the workshop findings report. (`inbox/README.md`)
   - Otherwise convert it for `approved/`.
2. **Transcripts.** Only pseudonymised transcripts go into the repo. Original transcripts with names stay in the old repo (archive) or with the research owner. (`README.md`, Folders)
   - Run `python3 tools/pseudonymise_vtt.py input.vtt output.vtt mapping.json`.
   - Check the output by eye. Nicknames and auto-transcription misspellings are not caught. (`tools/pseudonymise_vtt.py`, docstring)
3. **Write the item folder** `approved/YYYY-MM-DD_slug/` with `metadata.yaml` and one or more of `synthesis.md`, `full-text.md`, `transcript.vtt`. (`README.md`, Folders)
   - Use the skill `research-hub-ingest`. (`README.md`)
   - Start with `status: pending_review`. (`README.md`, Rules)
   - Add a row to `approved/index.md`. The check fails if rows and folders differ, or if the Files column names a file that is missing. (`tools/hubtest/check_repo.py`)
   - State the limits in `metadata.yaml`. Readers are told to check status, basis and limits there before relying on an item. (`approved/index.md`, intro)
4. **Open a pull request** with the template: what it adds, evidence type, n, who collected and when, what it adds or contradicts, known limits. (`.github/pull_request_template.md`)
5. **Uploading in the browser.** With branch protection on, GitHub opens a branch and a pull request by itself. Merge several waiting uploads oldest first, or close them and make one clean upload. (`README.md`, "Uploading many files")

### 4.2 Review

The reviewer is another designer. (`README.md`, Rules)

On the pull request template checklist:

- Check quotes against the source. Write the basis, for example "4 of 25 quotes checked against the transcript". (`.github/pull_request_template.md`; example in `approved/2026-05-27_price-history-interview-risk/metadata.yaml`)
- Check names are removed from all files. (`.github/pull_request_template.md`)

Rules in the README that are not on the template, but apply to what you review:

- Quotes are verbatim from a transcript, a message or the survey's own text. A summary is not a quote.
- Numbers from what people said are written "stated, not measured".
- `tool_context` is deduced by the research owner. It is not what participants said. (all from `README.md`, Rules)

Then record the result:

- Set `status: approved`, `reviewed_by` (a role), `review_basis`. Also fill `reviewed_on`, `sample` and `limits`, because the automatic check requires them. (`tools/hubtest/check_repo.py`)
- Say who reviewed and on what basis, including when it is the owner alone. All 11 approved items carry `second_reviewer: "none (only designer with access yet)"`. (`approved/*/metadata.yaml`)
- If you approve without a second reviewer, log an exception. (`README.md`, Exceptions log)

### 4.3 Merge and Sync

1. Merge. Reviewers merge. (`README.md`, How it works)
2. `hub_content_as_of` and `studies_approved` in `approved/index.md` are updated by the Action. It only works if GitHub Actions are enabled and the branch is not protected against the bot's push. If it did not run, edit the date by hand with the date of the merge and commit. (`README.md`, After every merge; `.github/workflows/update-hub-date.yml`)
3. Press **Sync** on the Hub Project. Until then the Hub does not see the change. Sync adds, changes and removes files (tested, per the README). (`README.md`)
4. Every Hub answer repeats `hub_content_as_of`, so users can see how fresh the content is. (`README.md`)

### 4.4 Check the Hub's answers

The Hub's answers are written live. These tools already exist. (`tools/hubtest/README.md`)

| Layer | What | Needs |
|---|---|---|
| 1 | `python3 tools/hubtest/check_repo.py .` Also runs on every pull request | Nothing |
| 2 | Paste `batch-prompt.md` once in a new chat inside the Hub Project. Save the reply as `answers.md` | Project synced first |
| 3 | `python3 tools/hubtest/grade.py answers.md` (`--only star` for the 11 priority questions) | Nothing |

- Results: PASS, FAIL, REVIEW (a human must read it), NOT RUN.
- A PASS does not prove the answer is good. The grader uses patterns. H1 to H3, B14 and every REVIEW need a human read. (`tools/hubtest/README.md`)
- If the Hub's wording changes legitimately, a check can fail wrongly. Edit `build_tests.py` and regenerate `tests.yaml`. (`tools/hubtest/README.md`)
- Found a mistake in a Hub answer? Fix the cause in the item (`metadata.yaml`, synthesis), log it under "Corrections after approval" in `README.md`. Example: the 2026-12-10 glossary correction found by Hub test G1. (`README.md`)
- **PROPOSED:** run layers 2 and 3 after every Sync. The files do not say when to run them.

### 4.5 Keep content fresh

What the files show:

- `hub_content_as_of` in `approved/index.md`, kept up to date by the Action or by hand.
- `approved/to-verify.md` lists nine open checks with who can do each. It has its own `as_of` date.
- "Corrections after approval" table in `README.md`: date, file, what changed, why.
- `date_note` and `limits` in each `metadata.yaml`.

What the files do **not** show: any review-by date, any rule for retiring an item, any rule for when a source is withdrawn.

- **PROPOSED:** add a `review_by` date to each item and review overdue items at a regular check.
- **PROPOSED:** when a source is corrected or withdrawn, change the item and add a row to "Corrections after approval". Say so in the pull request.

### 4.6 Privacy rules

| Rule | Source |
|---|---|
| People appear by role and brand, never by name | `README.md` (Rules) |
| Quotes only if verbatim from a transcript, a message or the survey's own text | `README.md` (Rules) |
| Numbers from what people said are "stated, not measured" | `README.md` (Rules) |
| Original transcripts with names are not copied into the repo | `README.md` (Folders) |
| The original `.vtt` must stay outside `approved/` | `tools/pseudonymise_vtt.py` |
| Material with real names stays in `inbox/` until names are replaced and a reviewer checks | `inbox/README.md` |
| Text on shared canvases that was promised as private stays out until the research owner decides | `inbox/README.md` |
| No e-mail addresses in files the Hub reads | `tools/hubtest/check_repo.py` |
| Role plus brand that points to one person: say it more generally ("a risk trader") | `approved/to-verify.md` (Detail) |
| Speaker labels in `.vtt` must be ids or roles (`P03`, `Researcher`, ...) | `tools/hubtest/check_repo.py` |

### 4.7 Decision, exceptions and corrections logs

All three live in `README.md`. They are tables. (`README.md`)

| Log | Columns | When to add a row |
|---|---|---|
| Decision log | Date, decision, alternatives (including rejected), why, open | A rule, exception or trade-off is chosen. Include the alternatives that lost |
| Exceptions log | Date, what, why, who decided | Something skipped a rule, for example approval without a second reviewer, or a merge with branch protection bypassed |
| Corrections after approval | Date, file, what changed, why | An approved item or the glossary changes |

The decision log shows the pattern for disagreement: the objection is recorded once as an alternative, and re-raised only with new evidence. (`README.md`, decision log, first two rows)

### 4.8 PROPOSED: a checked digest for the product team

> **PROPOSED. Not in any file. Nothing here has been agreed.**

**What:** a short, dated summary of one topic for one audience (PMs, delivery POs or leadership). A different designer checks it. It is published by pull request to the product team's repo.

**Why it might be worth it:** the Hub writes each answer live and nobody checks it. A digest is written once, checked, dated and sits where the product team already works. Alternative to record: skip digests and point product at the Hub. Less work, but no curation, and it needs every PM and PO to have Hub access (not known).

**Steps**

1. Pick a topic and an audience.
2. Check each source's `metadata.yaml` for `status: approved`. Check the status, not the folder (see C1).
3. Write the digest with the template below.
4. A different designer checks it with the checker's list.
5. Open a pull request in the product team repo. The product repo owner merges. Record the link in the digest's metadata.
6. Questions that come back from product go to step 4.4.

**Template**

```
# [Topic], for [audience]

What we know
- [Finding]. Source: [Hub item folder]. Evidence: [observed / reported / survey]. n = [n].

How sure we are
- Sample and skew. Numbers from what people said: stated, not measured.
- Status: HYPOTHESIS, or CONFIRMED by [role] on [basis]. Mark items approved by one person alone.

What we don't know
- [Gap]. Who could answer: [role or team].

For this audience
- [PM: impact and trade-offs | PO: requirement-ready, decided vs open | Leadership: outcome and ask]

Sources and dates
- [Hub item folder], approved [date]. As of [date]. Review again by: [date].
```

**Checker's list**

- [ ] Every claim traces to a Hub item with `status: approved`
- [ ] Evidence type and n are stated for each claim
- [ ] Quotes are verbatim from a transcript, a message or the survey
- [ ] Stated numbers are flagged "stated, not measured"
- [ ] Items approved by one person alone are marked
- [ ] No names, and no role and brand pair that identifies one person
- [ ] "What we don't know" is filled in, with a role to ask
- [ ] Written for one audience
- [ ] As-of and review-by dates set. Author and checker are different designers

**Digest fields (PROPOSED):** `title`, `audience`, `topic`, `as_of`, `sources`, `status` (draft, checked, published), `author` (role), `checked_by` (role), `check_basis`, `published_to` (link to the product repo PR), `review_by`, `limits`. Folder name and field names are suggestions.

---

## 5. Open questions, doubts and gaps

Several of these are chances to make the Hub stronger. "Who could answer" is a role, not a name.

| # | Question or gap | Why it matters | Who could answer |
|---|---|---|---|
| Q1 | What do the Hub Project instructions say, and where is the current text kept? `tools/hubtest/questions.md` points to `hub-project-instructions.md`, which is not in this repo | The Hub's answers follow those instructions. A rule in this guide may not be in them | Research owner |
| Q2 | Who can ask, edit and Sync on the Hub Project? Is there a backup if the person who syncs is away? | If Sync stops, the Hub goes stale. The files do not say who may press it | Research owner |
| Q3 | Hub Project size and limit. What happens as `approved/` grows? | Several items hold full text only and are large. Not visible from the repo | Research owner |
| Q4 | Is branch protection on today? Is `check-hub` a required check? Can the bot push to `main`? | The README says protection was off or bypassed on 3 Dec. If protection is on and blocks the bot, the date never updates by itself | Research owner, or whoever administers the repo (role to confirm) |
| Q5 | Can the Hub answer from the 2 `pending_review` items that sit in `approved/`? | A user could get an answer nobody has approved. The index tells readers to check status, but the Hub Project settings are not visible | Research owner |
| Q6 | Who are the first second reviewers, and when do they start? | Until then no item has a second reviewer | Research owner, design manager (role to confirm) |
| Q7 | `approved/to-verify.md` says other designers get access "when the Hub moves to the shared team repository". Is that the same as the product team repo in the digest step? When does it move? | Paths, branch rules and the reviewer rule may all change | Research owner, design manager (role to confirm) |
| Q8 | How is a second review recorded? `reviewed_by` and `review_basis` hold the first reviewer's data. `second_reviewer` exists but no file says what to write beside it, or where the second basis goes | Without a rule two reviewers will record it two ways | Research owner |
| Q9 | Where does the skill `research-hub-ingest` live, and who keeps it in step with `check_repo.py`? | The skill is the contribution path in the README. Its file is not in the repo, so I could not check what it produces | Research owner |
| Q10 | Who holds the original transcripts and recordings now? The 26/05 and December transcripts are lost (`README.md`, decision log; `approved/to-verify.md` row 8) | A named owner and a hand-over step when someone leaves would prevent a repeat | Research owner, design manager (role to confirm) |
| Q11 | Who owns the fixed question set (`tools/hubtest/`), and how often is it run? | The files give no cadence for layers 2 and 3 | Research owner |
| Q12 | Two routes for new evidence? The draft guide mentions a "[REVIEW]" chat in the workbench project. The repo only describes pull requests. I found no "[REVIEW]" in the repo | Contributors may use a route the Hub never sees | Research owner |
| Q13 | Product team repo: owner, conventions, do PMs and POs read it there, do they have Hub access? | The whole digest step depends on it | Product team repo owner (role to confirm), delivery PO |
| Q14 | SGx has no definition. `definition_status: needed` | Hub answers that use SGx have no Hub definition | Someone from trading or risk (role to confirm) |
| Q15 | Approved items with full text only have no standard `synthesis.md` (report, task analysis, blueprints, deck, walkthrough notes, Hub pages) | The Hub answers from long conversions | Any designer |
| Q16 | Workshop card outcomes were read by an AI from photos and not checked card by card | Every keep, fix, kill answer rests on it | A designer who attended the sessions |
| Q17 | Names in `inbox/`: the two Hub pages hold real names and are committed in this repo | The README says originals with names are not copied here. Git history keeps the names even after they are replaced | Research owner |
| Q18 | Effort and rhythm: how much time the steps take, how often a regular check should run | Unknown until tried | Research owner |

**One doubt of my own:** this guide is a map of what the files say, and the files say the process is mostly a single person. The risk is not that the rules are unclear. It is that the second-review rule is written as if it were running, and it is not. If the first two reviewers are not named soon, the guide will describe a process nobody follows.

---

## 6. Contradictions and gaps found

### 6.1 Between files

| # | What conflicts | Files | Why it matters | PROPOSED fix |
|---|---|---|---|---|
| C1 | **Status versus folder.** `approved/` is described as the Hub's source, but holds 2 items with `status: pending_review` (Risk Tools Matrix, UX Survey April). `check_repo.py` only checks index status against `metadata.yaml`, not folder against status | `README.md` (How it works, Folders); `approved/index.md`; `approved/2026-11-02_hub-page-risk-tools-matrix/metadata.yaml`; `approved/2026-11-02_hub-page-ux-survey-april-2026/metadata.yaml`; `tools/hubtest/check_repo.py` | The Hub may answer from unapproved content. Anyone reading the folder name will assume approved | Say it plainly in `README.md`. Or move pending items to `inbox/` |
| C2 | **Who is the reviewer.** README says another designer reviews. In all 11 approved items `reviewed_by` is the research owner, who also collected 10 of them. A `second_reviewer` field exists and is used by `check_repo.py` and `to-verify.md`, but the README does not mention it | `README.md` (Rules); `approved/*/metadata.yaml`; `tools/hubtest/check_repo.py` line 34; `approved/to-verify.md` row 1 | Two readings of what `reviewed_by` means | Document `second_reviewer` in `README.md` and the template |
| C3 | **Required fields.** README and template name `status`, `reviewed_by`, `review_basis`. The check also requires `reviewed_on`, `sample`, `limits` | `README.md` (Rules); `.github/pull_request_template.md`; `tools/hubtest/check_repo.py` (`REQ`) | A reviewer who follows the README gets a red check | Add the three fields to the README rule and the template |
| C4 | **Check versus date update.** `check_repo.py` fails if `hub_content_as_of` is older than the newest `reviewed_on`. The Action only updates the date after the merge, and the README says to edit it after the merge. So a pull request that approves an item with today's date fails the check. I confirmed it on a copy: changing one `reviewed_on` to 2026-12-11 gave 1 FAIL | `tools/hubtest/check_repo.py`; `.github/workflows/update-hub-date.yml`; `README.md` (After every merge) | An approval pull request is red until someone edits `approved/index.md` in the same pull request | Decide one: bump the date in the pull request, or relax the check |
| C5 | **Exceptions log is incomplete.** The decision log has a 2026-12-09 row (two walkthroughs approved by the research owner alone). The exceptions log has no 2026-12-09 row. Its 3 Dec row says "Nine items" | `README.md` (Decision log, Exceptions log) | 11 items are approved without a second reviewer, 9 are logged | Add the 9 Dec row |
| C6 | **Glossary count.** `to-verify.md` says three terms have no definition (SGx, OBP, UMR). The glossary has only SGx as `needed`. The README correction of 2026-12-10 changed OBP and UMR. `to-verify.md` is dated 2026-12-09 | `approved/to-verify.md` (Summary, row 4); `approved/glossary.md`; `README.md` (Corrections) | Stale to-do list | Update `to-verify.md` |
| C7 | **Stale test text.** `questions.md` A1 says `studies_approved: 9` and A3 says 4 pending. The index says 11 and 2. `tests.yaml` A2 and A3 already expect 11 and 2. The header says "9 itens aprovados" | `tools/hubtest/questions.md`; `approved/index.md`; `tools/hubtest/tests.yaml` | The human-readable questions disagree with the graded ones | Update `questions.md` and regenerate |
| C8 | **Direct push versus pull request rule.** README says nothing reaches `main` without a reviewed pull request. The Action pushes straight to `main` as `hub-bot` | `README.md` (Rules); `.github/workflows/update-hub-date.yml` | The rule has an undocumented automatic exception | Add it to the README rules or the exceptions log |
| C9 | **Where names may live.** README says originals with names are not copied into this repo. `inbox/` holds two pages with real names. `pseudonymise_vtt.py` says the original must stay outside `approved/`, not outside the repo | `README.md` (Folders); `inbox/README.md`; `tools/pseudonymise_vtt.py` | Three different statements of one rule | Pick one rule. Say if `inbox/` may hold names |
| C10 | **Stale e-mail branch.** `check_repo.py` still has an allowed e-mail address and an INFO about the owner's address in report footers. `to-verify.md` says it was replaced by "[contact: research owner]". I found no e-mail address in `approved/` | `tools/hubtest/check_repo.py`; `approved/to-verify.md` (Open questions) | Dead code | Remove the allowance |
| C11 | **Files in `approved/`.** README lists `index.md` and `glossary.md`. `to-verify.md` is a third file there and is not mentioned | `README.md` (Folders); `approved/to-verify.md` | Readers do not know the file exists | Add it to the README |
| C12 | **Workflow vs README wording.** The Action also rewrites `studies_approved`, and uses the UTC date of the run. README says only `hub_content_as_of`, with "the date of the merge" | `.github/workflows/update-hub-date.yml`; `README.md` (After every merge) | Small, but a hand edit may be wrong near midnight | Mention `studies_approved` in the README |
| C13 | **Checks not in the README.** `README.md` does not mention `tools/hubtest/` or `check-hub.yml`. The PR template does not say the check runs | `README.md`; `.github/pull_request_template.md`; `.github/workflows/check-hub.yml` | Contributors learn about it from a red check | Link both from the README |
| C14 | **PR template mixes before and after merge.** The reviewer checklist includes "Merged" and "Sync pressed", which cannot be ticked before merging. It has no line for the index row, `reviewed_on`, `second_reviewer` or the logs | `.github/pull_request_template.md` | A pull request is never fully ticked at merge time | Split into "before merge" and "after merge" |
| C15 | **Check scope.** `check-hub` only runs when `approved/**` or `tools/hubtest/**` change. A pull request that only edits `README.md`, `inbox/` or `docs/` is not checked | `.github/workflows/check-hub.yml` | Privacy scans do not cover `inbox/` | Decide if `inbox/` should be scanned |

### 6.2 Against the draft guide (`GST_Research_Hub_operating_guide.html`)

| # | Draft says | Files show | Files |
|---|---|---|---|
| D1 | Job 5 "Check answers" is new and "nobody checks them unless we decide to" | A three-layer test set exists. Layer 1 runs on every pull request. Layers 2 and 3 are manual, with no cadence written | `tools/hubtest/README.md`; `.github/workflows/check-hub.yml` |
| D2 | Reviewer sets `status`, `reviewed_by`, `review_basis` | Also `reviewed_on`, `sample`, `limits` (required), and `second_reviewer` (used) | `tools/hubtest/check_repo.py`; `approved/*/metadata.yaml` |
| D3 | "Reviewer and author are never the same person" | The README says "another designer (exceptions are logged)". 10 of 11 approved items have the same person as collector and reviewer | `README.md`; `approved/*/metadata.yaml` |
| D4 | Approvals "are logged as exceptions" | Logged for 9 of 11 (see C5) | `README.md` |
| D5 | README says no other designer has access | The decision log says "no other designer has access yet". `to-verify.md` adds that access comes when the Hub moves to a shared team repository | `README.md`; `approved/to-verify.md` |
| D6 | Action updates `hub_content_as_of` | Also `studies_approved` (see C12) | `.github/workflows/update-hub-date.yml` |
| D7 | Digests carry review-by dates, items "retired" | No review-by field or retire rule exists anywhere in the repo. Kept as PROPOSED | `approved/*/metadata.yaml` |
| D8 | No standard `synthesis.md` for "most reports, the task analysis, blueprints, the deck and Hub pages" | Matches `index.md`, which also names the walkthrough notes. The draft left those out | `approved/index.md` |
| D9 | Two routes for new evidence, a "[REVIEW]" chat and pull requests | No "[REVIEW]" anywhere in the repo | whole repo (searched) |
| D10 | Workbench project at 1.4 MB of 2.0 MB. "Last updated" block 25 Nov against 3 Dec. Separate app repo `ux-research-hub` | Not in this repo. I could not check these | (not in repo) |
| D11 | Pending items sit inside `approved/` | Confirmed, 2 items (see C1) | `approved/index.md` |
| D12 | Two pages in `inbox/` with names, survey with 45 answers, workshop report with private text, interviews 13 of 31 | Confirmed. The survey and workshop report appear only as rows in `inbox/README.md`, not as folders | `inbox/README.md`; `inbox/*/metadata.yaml` |
| D13 | Branch protection was switched off or bypassed | Confirmed for 3 Dec in the exceptions log. Current state is not stated | `README.md` (Exceptions log) |

---

## 7. How I checked

- Read: `README.md`, `inbox/README.md`, `approved/index.md`, `approved/glossary.md`, `approved/to-verify.md`, everything in `.github/`, everything in `tools/`, the `metadata.yaml` of all 13 items in `approved/` and the 2 in `inbox/`.
- Ran `python3 tools/hubtest/check_repo.py .`: 0 FAIL, 0 WARN. Then ran it on a temporary copy with one `reviewed_on` moved to 2026-12-11: 1 FAIL (C4).
- Searched the repo for skill files, `CLAUDE.md`, `AGENTS.md`, "[REVIEW]", `review_by` and e-mail addresses. No skill or instruction files exist in the repo.
- Not seen: the Hub Project, the product team repo, the workbench project, branch protection settings, GitHub Actions settings.
- The repo has one commit, so I could not check its history.
