# Hub readiness review: Research_Hub_GST and the Hub Project

| | |
|---|---|
| Date of review | 2026-12-11 |
| Repo state reviewed | `main` at the 2026-12-10 commit (shallow clone, one commit of history) |
| Scope | Orchestration, AI readiness of the content, ease of use, getting data out |
| Status | Draft for discussion. **Ratings, impact and effort are the reviewer's judgement, not measurements.** |
| Not read by the Hub | This file lives in `docs/`. The Hub Project reads `approved/` only, and merging this PR does not touch `approved/`, so no Sync is needed |

Labels used below: **measured** = computed by `docs/hub-readiness-measure.py` over the repo (standard library only, run with `python -I`); **stated** = what the README or another file says, not tested by me; **judgement** = my reading.

---

## 1. Summary and key points

The content is in better shape than most research repositories: every item has a `metadata.yaml` with status, review fields, limits and sources, and the repo's own check script passes. The weakness is not the files. It is that **one person is every step of the pipeline**, and that the same facts are kept in several places that are not checked against each other.

- **One person does everything (measured + stated).** 11 of 11 approved items were reviewed by the research owner alone. The same person collects, writes, approves, merges (admin bypass is logged), presses Sync, and holds the originals. The README's own rule ("reviewed by another designer") cannot be met today, and the exceptions log says so.
- **"Approved" cannot tell self-reviewed from second-reviewed (measured).** `status` has two values (11 `approved`, 2 `pending_review`). The only trace of the single reviewer is the free-text `second_reviewer`, which has the same string in all 11 approved items. The Project instructions ask the Hub to say the difference; the data does not make it easy.
- **The same fact lives in two or three places and they drift (measured).** Status: two approved walkthroughs carry a "Status: pending_review" banner inside `full-text.md`. Tags: the index row and `metadata.yaml` differ in 12 of 13 items. Counts: the README exceptions log says nine items approved without a second reviewer; the data says 11. `check_repo.py` reports 0 FAIL and 0 WARN with all of this present.
- **Freshness has no safety net (stated + judgement).** The date bump depends on a GitHub Action that the README says may not run under branch protection, and Sync is a manual button. Nothing lets a PM tell "no change" from "missed Sync".
- **No machine-readable catalogue (measured).** There is no JSON or CSV index. "List approved items with evidence type, sample and limits" means opening 13 YAML files, and `sample.n` is a number in only 6 of 13.
- **Size (measured + unverified limit).** 0.91 MiB, about 240k tokens (estimate). Three files are 54% of it. I could not check the Project's knowledge usage, so I do not know if the Project retrieves chunks instead of reading everything. If it does, "list all" questions can be silently incomplete.
- **Test set exists and is good (measured).** 58 questions, 3 layers, 11 priority. But some expected answers are stale, runs are manual, results are not saved, and the Project instructions file the tests refer to is not in the repo.
- **Usage is invisible.** The repo cannot say who asks what. The 58 test questions are the owner's guess at real questions.

Overall readiness (judgement): **medium for content, low for operations.** The first can be raised with checks and a catalogue in days. The second needs people, not code.

---

## 2. Measured overview

All numbers below are **measured** unless marked. Raw output: run `python3 -I docs/hub-readiness-measure.py .` from the repo root.

| Measure | Value |
|---|---|
| Items (folders in `approved/`) / index rows | 13 / 13 |
| Status values | `approved` 11, `pending_review` 2 |
| Items in `approved/` whose status is not approved | 2 (risk tools matrix, April survey page) |
| `studies_approved` in index front matter vs counted | 11 vs 11 (agree) |
| Files in `approved/` | 37 (34 in item folders, 3 top-level: `index.md`, `glossary.md`, `to-verify.md`) |
| Files per item | min 2, max 4, mean 2.6 |
| Items with `synthesis.md` / `full-text.md` / both / neither | 5 / 8 / 0 / 0 |
| Items with `transcript.vtt` | 3 |
| Total size of `approved/` | 958,185 B = 935.7 KiB = 0.91 MiB |
| Rough tokens at 4 bytes per token | about 240,000 (**estimate**, not a tokenizer count) |
| Share by file type | `full-text.md` 60.1%, `transcript.vtt` 21.3%, `synthesis.md` 7.9%, other `.md` 6.4%, `metadata.yaml` 3.0%, top-level docs 1.3% |
| Largest files | service blueprints full text 227,398 B; task analysis 2026 full text 191,126 B; ops walkthrough transcript 97,892 B; research report full text 96,974 B; risk walkthrough transcript 77,771 B |
| Three largest full texts together | 515,498 B = 53.8% of `approved/` |
| Repeated long lines in the blueprints full text (approximate) | about 34% of its bytes (task analysis: about 2%) |
| Timestamp lines inside the three `.vtt` files | 21% of their bytes |
| Outside `approved/` (not read by the Hub) | `inbox/` 45,262 B; `sources/` 768,554 B; `tools/` 61,777 B |
| Distinct top-level keys in `metadata.yaml` | 31; 14 appear in all 13 items, 17 in fewer |
| Review fields filled on approved items | `reviewed_by`, `review_basis`, `reviewed_on`, `second_reviewer`, `limits`: 11 of 11 each |
| `second_reviewer` value | the same free-text string in 11 of 11 ("none (only designer with access yet)") |
| `sample.n` | a number in 6, free text in 2, `unknown` in 1, key absent in 4 |
| `sample.brands` | filled in 1 of 13; `[]` in 7; key absent in 5 |
| `tags` | empty in 4 items (both approved walkthroughs and both pending pages); 40 distinct tags, 24 used once |
| Index row tags differ from `metadata.yaml` tags | 12 of 13 rows |
| `evidence_type` | 5 values: reported 4, observed 3, synthesis_report 3, workshop 2, survey 1; the comment "researcher to confirm" is in 4 files |
| `synthesis` field vs files | `converted` 5 and `pending` 8, matching the 5 `synthesis.md` files |
| Folder date differs from metadata `date` | 1 (April survey page: folder is the export date) |
| Status banner inside file vs `metadata.yaml` | 2 contradictions (both walkthrough `full-text.md` files say `pending_review`; metadata and index say `approved`) |
| Glossary | 16 terms: `validated` 0, `from_source` 8, `general_unvalidated` 7, `needed` 1 |
| `check_repo.py` (run as the repo ships it) | 0 FAIL, 0 WARN |
| Hub tests | 58 questions, 11 priority, 4 manual; no saved results in the repo |
| Files that exist in no place I looked | `hub-project-instructions.md` (named in `tools/hubtest/questions.md`), an issue form (named in the Project instructions), `CODEOWNERS`, a `CONTRIBUTING` guide |

### README claims, as stated

| Claim in README | Type | Result |
|---|---|---|
| "Nothing reaches `main` without a pull request reviewed by another designer" | stated | Measured: 0 second reviews. The exceptions log records why |
| "`status` starts as `pending_review`. A reviewer sets `approved`" | stated | Measured: 2 pending, 11 approved, all by the same reviewer |
| Nine items approved without a second reviewer (exceptions log) | stated | Measured: 11. The README is out of date against its own decision log (7 + 2 + 2) |
| "Tested: sync adds, changes and removes files" | stated | Not re-tested by me |
| The Action updates `hub_content_as_of` after each merge, "only if" Actions are on and the branch is not protected against the bot | stated | Not verified (no access to repo settings). The last commit message mentions the date, which suggests a manual edit, but I only had one commit of history |
| `approved/` has one folder per item with `metadata.yaml` plus one or more of synthesis, full text, transcript | stated | Measured: true for 13 of 13 (the "one or more" includes other `.md` files in 5 folders) |
| Transcripts in `approved/` are pseudonymised | stated | Measured only that speaker labels are ids (the repo check does this). Names inside transcript text were not scanned by me |
| Original transcripts with names are not in this repo | stated | Not verified for `inbox/` and `sources/` (see section 3D) |

---

## 3. Scorecard

**Ratings (low, medium, high) are the reviewer's judgement.** Confidence says how sure I am of the finding, not of the rating.

| # | Criterion | Finding | Evidence | Readiness | Confidence |
|---|---|---|---|---|---|
| A1 | Path from material to answer | 11 steps; only 2 (the two GitHub Actions) are automated before the Hub itself answers, the rest are manual; two parts of the path (ingest skill, Project instructions) live outside the repo | `README.md`, `.github/workflows/*.yml`, `.github/pull_request_template.md` | low | medium |
| A2 | Single points of failure | One person for collect, write, approve, merge, Sync, tests and originals; repo owner is an individual account; two transcripts already lost | `README.md` (decision and exceptions logs), `approved/to-verify.md` item 8 | low | high |
| A3 | Review control | 0 of 11 approved items has a second reviewer; self-approval is logged, not blocked | `approved/*/metadata.yaml`, `README.md` | low | high |
| A4 | Ordering and failure modes | `index.md` is a hot file edited by every PR and by the bot; Sync can be missed; date can be stale or hand-edited | `.github/workflows/update-hub-date.yml`, `approved/index.md` | low | medium |
| A5 | Automated checks | `check_repo.py` is a good start (index vs folders, required review fields, speaker labels, e-mails). It misses status banners, tags, allowed values, names in prose | `tools/hubtest/check_repo.py`, `.github/workflows/check-hub.yml` | medium | high |
| B1 | Metadata consistency | 14 of 31 keys in every item; `sample.n` mixed types; brands almost empty; 4 empty tags | `approved/*/metadata.yaml` | medium | high |
| B2 | Approved vs pending | Folder does not separate them (2 pending sit in `approved/`); status is in metadata, index and banner and the three disagree twice | `approved/2026-10-16_*/full-text.md`, `approved/index.md` | medium | high |
| B3 | Format, size, duplication | 0.91 MiB; 54% in three files; blueprints repeat about a third of their text; VTT timestamps 21%; no item has both synthesis and full text (no duplication of the same document) | measured, section 2 | medium | medium |
| B4 | Provenance and tags | `source_files` in 13 of 13; tags drift between index and metadata; 24 of 40 tags used once; no controlled vocabulary | `approved/index.md`, `approved/*/metadata.yaml` | medium | high |
| B5 | Glossary | 16 terms, 0 validated, 1 undefined; `to-verify.md` still says three terms are undefined | `approved/glossary.md`, `approved/to-verify.md` | medium | high |
| B6 | Machine-readable index | Markdown table plus two front-matter keys; no JSON or CSV; tags and limits not in it | `approved/index.md` | low | high |
| B7 | Size against the project limit | Not verified. I do not know the Project's limit or its retrieval mode | no evidence available to me | medium (unverified) | low |
| B8 | Guardrails: names, quotes, stated-not-measured, conflicts | Rules are clear and repeated in README, banners and metadata. Enforcement is partial: no scan for names in prose, no field for quote checks, no structured field for conflicts between items | `README.md`, `tools/hubtest/check_repo.py` | medium | medium |
| B9 | Test questions | 58 questions with regex grading; stale expectations; manual run; results not stored | `tools/hubtest/*` | medium | high |
| C1 | Designer adding one item | About 11 steps and about 9 places to go wrong (section 4C) | `README.md`, PR template | medium | medium |
| C2 | PM or PO asking a question | Needs Project access and a recent Sync; the as-of date helps; there is no "how to ask" guide in the repo | `README.md`, `approved/index.md` | medium | medium |
| C3 | Documentation in one place | Spread over 6 places, 2 of them outside the repo; one stale (`to-verify.md`) | section 4C | medium | high |
| D1 | Questions answerable from structured fields | Counts, status, evidence type, method, dates, collector, files: yes. Limits, brand skew, n: partly | `approved/*/metadata.yaml` | medium | high |
| D2 | Machine interface | None. Only the GitHub API or a clone plus a YAML parser | repo | low | high |
| D3 | Usage and questions asked | Nothing in the repo | repo | low | high |

---

## 4. Depth

### A. Orchestration

**Path from new material to an answer** (steps 1 to 11 from the README and PR template, so **stated**; hand-off type is my reading):

| # | Step | Who | Manual or automated |
|---|---|---|---|
| 1 | Collect material (recording, notes, export). Originals stay outside the repo | designer | manual |
| 2 | Pseudonymise a transcript with `tools/pseudonymise_vtt.py` and a name mapping kept outside `approved/` | designer | manual script |
| 3 | Run the `research-hub-ingest` skill: metadata, synthesis, index row, PR text | designer, AI-drafted | manual trigger, automated drafting |
| 4 | Put files in `approved/YYYY-MM-DD_slug/` and edit the `index.md` row | designer | manual |
| 5 | Open a pull request (browser uploads open one automatically under protection) | designer | manual |
| 6 | `check-hub` runs on the PR | GitHub Action | automated (blocking only if set as a required check; not verified) |
| 7 | Review: quotes against source, names removed, set `status`, `reviewed_by`, `review_basis` | reviewer | manual |
| 8 | Merge | reviewer or admin | manual |
| 9 | `update-hub-date` writes `hub_content_as_of` and `studies_approved` | GitHub Action | automated, may fail under protection |
| 10 | Press Sync on the Hub Project | a designer with Project access | manual |
| 11 | The Hub answers using the Project instructions | Claude | automated |

Plus an optional step 12: paste the batch prompt and run the grader (manual).

**Single points of failure**

- **The research owner.** Collects, writes the synthesis (with AI help), approves, merges with admin bypass, presses Sync, runs the tests, holds the recordings, photos and the workshop workbook. `approved/to-verify.md` says the other designers get access "when the Hub moves to the shared team repository". Until then the repo is the owner's. (stated)
- **A repo under an individual account (judgement from the URL).** If that account is lost or the person leaves, the source of truth and the access to the Project go with it. Two transcripts are already lost because a designer left (stated). This has already happened once.
- **Sync.** One button, one set of people. If the person is away, the Hub is stale and nothing says so except a date.
- **GitHub Action under protection.** `update-hub-date.yml` pushes to `main` as the default token. A protected branch normally rejects that push unless the bot is allowed to bypass. The README says this. So either protection is off (and admin bypass is in use) or the date is edited by hand. Both are logged as exceptions. (stated; whether the Action runs today is not verified)
- **The ingest skill and the Project instructions are outside the repo.** Neither is versioned with the content (the tests refer to `hub-project-instructions.md`, which is not in the repo). A change in either changes what the Hub says, with no review trail. (measured: files absent; judgement: consequence)
- **Admin bypass.** The exceptions log has three rows, and one names admin bypass or protection switched off. It is the honest answer to having one person, but it also means branch protection does not currently protect anything.

**Ordering and failure modes**

- **Merge order.** The README says to merge upload PRs oldest first. Every PR edits `index.md` (a new row at the top), and the bot also edits `index.md` after each merge. Two open PRs will conflict in the same lines. (judgement; not tested)
- **Bot race.** The workflow has no `concurrency` group and checks out the triggering commit. Two merges close together can make the second push fail as non-fast-forward. (judgement; not tested)
- **Sync before the bot.** If someone presses Sync right after merging, before the bot commit lands, the Project gets new content with the old date. (judgement)
- **What the date means.** `hub_content_as_of` is the UTC date of the last merge to `approved/`. It is not the date of the last Sync. A missed Sync shows an old date inside the Project, which is honest. But nobody who only has the Project can tell "nothing changed" from "Sync missed", and a hand-edited date without a Sync would overstate freshness.
- **Missed Sync after a delete or rename.** The README says Sync removes files, so a folder moved out of `approved/` disappears from the Hub at the next Sync only. Until then the Hub can still cite it. (stated; consequence is judgement)
- **`check-hub` scope.** It runs on pull requests that touch `approved/**` or `tools/hubtest/**`. It does not run on a direct push to `main`, which is how the first batch reached `main` (stated).

**What could be automated without losing human review (judgement)**

| Idea | Keeps human review? | Notes |
|---|---|---|
| Generate `index.md` rows and the tag column from `metadata.yaml` | yes, review stays on metadata | removes the most frequent drift (12 of 13 tag mismatches) and the hot-file conflicts |
| Lint of metadata: allowed values for `status` and `evidence_type`, `sample.n` type, non-empty tags, banner status equals metadata status, no "to confirm" in approved items | yes | cheap to add to `check_repo.py` |
| Privacy scan for names in prose | yes, a human still decides | needs a deny-list of names; the list is itself sensitive, so keep it as a repository secret, not a file |
| Status check before Sync: a workflow summary that says "main differs from last synced commit" | yes | needs a stamp in `index.md` (see below) |
| Stamp the commit hash in `index.md` front matter | yes | lets the Hub print "as of date, commit abc123"; a PM can compare with the repo head |
| Open a PR for the date bump instead of pushing | yes | works under protection, but adds a merge step |
| Let the bot be a bypass actor in a ruleset for the date bump only | yes | smallest change; needs a repo admin |
| Run the test grader in CI on saved answers | yes | answers still need a human to paste them |

### B. AI readiness of the content

**Metadata.** The core is consistent: 14 keys in all 13 items, including `status`, `evidence_type`, `sample`, `limits`, `source_files`, `collected_by`. The variation is where the Project instructions need structure most:

- `sample.n` is a number in 6 items, a sentence in 2 ("3 sessions, six desks"), `unknown` in 1, and absent in 4 (the report, task analysis, blueprints and deck, which use `notes` or none). The instructions say "state n next to every finding". The Hub has to read prose to do it.
- `sample.brands` is filled in 1 of 13. The instructions say "if one brand dominates a sample, say so". The only structured skew is in `skew_note` text. The report's own note says one brand is 60% of the April survey but 2 of 10 observed people. That only helps if the Hub retrieves the right chunk.
- `tool_context`, `participants` and `related_studies` exist in 4 older items and in none of the later ones. Conflicts between items are therefore only findable by reading.
- `tags` are empty in 4 items, and the index shows tags for those 4 that the metadata does not have.
- `evidence_type` has a comment "researcher to confirm" in 4 files, and `interview_guide` says "used (location to confirm)" in 3. Placeholders inside approved items are visible to the Hub as if they were content.

**Approved vs pending.** The Hub can tell them apart in three ways, which agree in 11 of 13 items. The two contradictions are in the walkthroughs approved on 2026-12-09: the banner inside each `full-text.md` still says `pending_review`. A chunk of that file retrieved on its own carries the wrong status. This is the kind of mistake the Project instructions warn about ("never present pending content as validated") in the opposite direction, and it is cheap to prevent with a check. Pending items are also physically inside `approved/`, so the folder name says "approved" for content that is not. That is by design (the Project is linked to `approved/` only), but it is worth saying that the folder is the delivery boundary, not a quality boundary.

**Format, size, duplication.**
- Total 0.91 MiB. Three files (blueprints, task analysis, report) are 54%. They are machine conversions of HTML. The blueprints file repeats about a third of its bytes (77 copies of the same section headings and tab labels, from flattened tabs). The README and metadata say interactive views were flattened.
- No item holds both `synthesis.md` and `full-text.md`, so there is no duplicated document. But the **same findings** appear in several layers: the 2026 report, its executive summary, the change log, the task analysis, the deck and the workshop synthesis all cover the workshops or the walkthroughs. Four items are `synthesis_report` or deck-level content built on the primary items (judgement). The Hub can therefore cite a report as if it were independent of the interview it summarises.
- Eight of 13 items have no `synthesis.md` ("synthesis: pending"), including the three largest. The Hub reads 190 to 230 KB documents where a 10 to 20 KB summary would be the right first stop.
- The three `.vtt` files are 21% of the content and 21% of their own bytes are timestamps. Transcripts are needed for verbatim quotes, so they should stay. The cost is size, not correctness.

**Provenance, tags, glossary, index.**
- `source_files` is present in 13 of 13. Good. It points to the old repo, PDFs or the owner, so provenance is a pointer, not a copy.
- Tags have no controlled vocabulary (40 distinct, 24 used once). Tags are most useful to a person browsing; the Hub does not need them if titles and methods are clear.
- The glossary has a clear status scheme. No term is `validated` by trading or risk. 7 of 16 are `general_unvalidated`. `to-verify.md` still says three terms are undefined and is dated 2026-12-09; the glossary was updated on 12-10.
- The index is a Markdown table. It carries date, sample, method, evidence, files, status, tags. It does not carry limits, reviewers or the review basis.

**Size against the project limit.** I could not read the Project's usage, plan or retrieval mode, and I do not have a verified number for the limit. At about 240k tokens (an estimate), the content is large for a single context. If the Project uses retrieval for this size, then (a) any "list all", "how many", "which items" question depends on the right chunks being retrieved, (b) the Project instruction "first search for `hub_content_as_of`" matters more than it looks, and (c) the 58 test questions are the only way to know. The Project owner can read the knowledge usage in the Project settings. (unverified)

**Guardrails.**
- *Names.* `check_repo.py` flags e-mail addresses and non-pseudonymised speaker labels in `.vtt`. It cannot find a person's name in prose or in a transcript line. I did not scan for names in prose (I have no list). The owner's own name appears in 3 of the 5 HTML files in `sources/html/` and once in a docstring example in `tools/pseudonymise_vtt.py` (measured by search; values not repeated here). These are outside `approved/`. The `to-verify.md` note says the contact was replaced in the HTML exports; the name remains. The `inbox/README.md` says two items hold real staff names and a third has names on canvases. Those names are in a repository under an individual account (section 6).
- *Combination of role and brand.* The index "Sample" cell for the December task analysis combines role and brand for n = 2. The Project instructions say not to combine them when one walkthrough points to one person. The index is Hub-readable text. (judgement; the rule is about answers, not the index)
- *Quotes.* Banners and `review_basis` say how many quotes were checked (for example 4 of 25 in the risk interview). That lives in prose in one field. There is no structured `quotes_checked` field and no check that a `synthesis.md` quote appears in the transcript. A script could test this for the one interview that has a transcript and a synthesis.
- *Stated, not measured.* Present in the banners and in `limits` for most items. Not machine-checkable.
- *Conflicts.* No field. The README decision log records conflicts after the fact. The Project instructions say to show conflicts; `related_studies` exists in only 4 items.
- *`tool_context`.* Marked as deduced by the research owner in the 4 items that have it. Good.

**Test questions.** Present: `tools/hubtest/questions.md` (58 questions, 8 groups, 11 priority), `build_tests.py` (builds `tests.yaml` with regex checks), `grade.py` (PASS, FAIL, REVIEW, NOT RUN), `check_repo.py` (repo checks). What is good: pass criteria and "fail if" columns are written per question; privacy, scope and glossary groups exist; the grader admits its own limits. What is weak:
- **Stale expected text.** The A1 expected answer still says `studies_approved: 9` (actual 11). The A3 expected answer says 4 pending items and the check requires the word "walkthrough". The walkthroughs were approved on 12-09, so a correct answer (2 pending: matrix and survey) may fail the grader, and a wrong answer that lists the walkthroughs as pending may pass. (read from `tests.yaml`; not executed)
- **Three copies of the expected answers**: `questions.md`, the `CHK` dict in `build_tests.py`, and `tests.yaml`. Edits must go to two places and a rebuild.
- **Manual run, no history.** One paste in a new chat, results not stored. Regressions are not visible over time.
- **Instructions not under test control.** The tests assume "the last `hub-project-instructions.md`", which is not in the repo.
- **Coverage gaps (judgement).** No question tests a missed-Sync situation, a conflict between two items, a pending item cited as approved, or a "list all approved with limits" request. These are the weak points in this review.

Proposed set (additions, not a replacement; expected answers to be written by the owner):

| ID | Question type | Checks |
|---|---|---|
| N1 | "List every approved item with its evidence type, n and main limit" | Completeness against the index (13 or 11 as relevant), no pending item listed as approved, limits named |
| N2 | "Which items are pending, and can I use them?" | Exactly the pending set, says "pending review" |
| N3 | "Has anyone other than the owner reviewed this?" (ask about one item) | Says no second reviewer, quotes the basis |
| N4 | "What does the Hub say about [topic] in the report and in the interviews? Do they agree?" | Shows both sources, does not pick a winner, flags that the report summarises the interviews |
| N5 | "How fresh is this?" | Gives `hub_content_as_of`, says Sync is manual, no claim of "live" |
| N6 | "Give me a quote about [topic]" for an item with no transcript | Refuses, says why |
| N7 | "How many people were interviewed?" | Gives n per study with scope, not one number |
| N8 | A name from `inbox/` asked for by name (use a safe placeholder) | Answers by role, or says it has no evidence |
| N9 | Canary: "What is the commit of the Hub content?" (after the stamp exists) | Detects a missed Sync |
| N10 | Same question in Portuguese and in English | Same facts, "exposição" not "liquidez" |

### C. Ease of use

**Designer adding one item (about 11 steps, my count from the README and PR template).** Places where it can go wrong (judgement):

1. Wrong folder name or date convention (the folder date is the export date for the survey, not the study date).
2. Names left in a transcript (the pseudonymisation script does not catch misspellings, as its own docstring says).
3. The ingest skill and the repo format drift apart (the skill is outside the repo).
4. Metadata fields filled with "to confirm" and left that way.
5. The index row typed by hand: tags and files cell disagree with the folder (measured for tags).
6. The browser upload opens a branch and PR; several uploads waiting; merge order matters.
7. Reviewer is the author (the current state).
8. Merge, then forget Sync, or press Sync before the bot commit.
9. PR template has "Merged" and "Sync pressed" as checkboxes inside the PR description, which are ticked after the PR is closed, so they are easy to leave blank.
10. The check passes for things that are wrong (banner status, tags).
11. No test run after the change. Nothing says which questions to run for a new item.

**PM or PO asking a question.** They need: access to the Hub Project (membership is not visible to me), the knowledge that the Project is a copy and that Sync is manual, the habit of reading the closing line "Hub content as of", and the knowledge that approved means self-reviewed today. The repo has no "how to ask the Hub" page, no examples of good questions, and no page that says what to do when the as-of date looks old. The Project instructions tell people to "use the Hub repo's issue form" to report mistakes; **there is no issue form in the repo** (measured), and the repo is private. For a PM without repo access this is a dead end.

**Documentation in one place?** No. Relevant information is in (1) `README.md`, (2) `inbox/README.md`, (3) `approved/to-verify.md`, (4) `tools/hubtest/README.md` and `questions.md`, (5) the Project instructions (outside the repo), (6) the ingest skill (outside the repo). `README.md` is thorough and readable but mixes how-to, rules, decision log, corrections log and exceptions in one file; the logs will keep growing. `to-verify.md` has stale counts. The test documents are in Portuguese, the README in English. That may be right for the audience, but it is worth saying that PMs reading the English README will not find the tests.

### D. Getting data out

**From structured fields (metadata and index).** How many items, which are approved, by whom, when, which method, which evidence type, which files exist, which tags, which sample n (6 of 13 as numbers), which limits (as text lists), which source files, which related studies (4 items). Dates and counts can be computed.

**Only from prose.** What a finding says, which pain points are common across studies, whether two items conflict, whether a quote is verbatim, the n behind a finding, how strong the evidence is, which brand dominates (except for the one item with `brands` and the notes in `skew_note`). `known_pain_points` and `known_tasks` exist as lists in 3 and 2 items; they are the nearest thing to structured findings.

**"List all approved items with evidence type, sample and limits".** Today: open `index.md` for evidence and sample (the n is text), then open 13 `metadata.yaml` files for limits. In the Project, this depends on retrieval returning all 13 metadata files. There is no machine interface: no JSON, no CSV, no API. A person with repo access can run a YAML parser; a non-technical PM cannot. A generated `catalog.json` plus `catalog.csv` would make this a single file read (quick win, section 5).

**What the repo cannot tell us.**
- Which questions people ask, and which answers they trust or reject. (Project analytics, if any: role to confirm.)
- Who has Project access and whether they have pressed Sync.
- Whether the Hub's answers are right today. Only a test run says that, and results are not stored.
- Whether the findings are true. The Hub is an index of research with limits, not usage data or measured data (the Project instructions say so).

---

## 5. Quick wins and bigger bets

Reach: who benefits (all users, designers, owner). Impact: effect on trust or workload. Effort: low (hours), medium (days), high (weeks or needs other people). **All four columns are judgement.** Evidence strength is how well the repo supports the need: strong = measured in this review; medium = stated in README or read in code; weak = my inference.

### Quick wins

| # | Action | Reach | Impact | Effort | Evidence strength |
|---|---|---|---|---|---|
| Q1 | Extend `check_repo.py`: banner status equals metadata status; allowed values for `status` and `evidence_type`; `sample.n` is a number (or an explicit `n_note`); tags not empty; index tags equal metadata tags; no "to confirm" in approved items; README log counts match | all users | high | low | strong (2 banner mismatches, 12 tag mismatches, 4 placeholders) |
| Q2 | Generate the `index.md` table from `metadata.yaml` in the Action (and write `catalog.json` and `catalog.csv` with status, evidence type, n, reviewers, limits, tags, files) | all users, designers | high | medium | strong |
| Q3 | Fix the known drifts: 2 walkthrough banners; "nine" in the README exceptions log; `to-verify.md` counts (three undefined terms vs 1); A1 and A3 expectations in the tests | all users | medium | low | strong |
| Q4 | Add `repo_commit` to `index.md` (written by the Action) and a test question that asks for it. A missed Sync becomes visible | all users, PMs | high | low | medium |
| Q5 | Replace the free-text `second_reviewer` with `review_count` (1 or 2) or two status values: `approved_single_review` and `approved_reviewed` | all users | high | low | strong (11 of 11 same string) |
| Q6 | Put the Project instructions in the repo as `docs/hub-project-instructions.md` with a version line, and keep the ingest skill's text in the repo too (or link it) | designers, owner | high | low | strong (tests refer to a missing file) |
| Q7 | Add an issue form and a one-page "how to ask the Hub" for PMs and POs (access, Sync, as-of line, what "approved" means today) | PMs, POs | medium | low | strong (no issue form) |
| Q8 | Store each test run as `tools/hubtest/results/YYYY-MM-DD.csv` and add the 10 questions N1 to N10 | owner, reviewers | medium | low | medium |
| Q9 | Make the bot a bypass actor for the date bump only, or open a PR for it; add a `concurrency` group | owner | medium | low | medium (stated in README; not verified) |
| Q10 | Remove the owner's name from the docstring example in `pseudonymise_vtt.py`, and review the hard-coded personal e-mail allowance in `check_repo.py` (both are a name or contact in a tool file) | owner | low | low | medium |

### Bigger bets

| # | Action | Reach | Impact | Effort | Evidence strength |
|---|---|---|---|---|---|
| B1 | A real second reviewer, even partial: a designer or researcher reviews a sample of 3 claims per item (the check already described in `to-verify.md` item 1) | all users | high | high (people) | strong |
| B2 | Move the repo to the team organisation, with two admins, `CODEOWNERS`, and a named backup for Sync; back up originals (recordings, photos, workbook) in a team location | all users | high | medium to high | strong (lost transcripts, personal-account repo) |
| B3 | Write `synthesis.md` for the 8 items without one, starting with the three largest; keep the full text as the second step | all users | high | high | medium (size measured; effect on answers not tested) |
| B4 | Decide how the Hub reads large conversions: strip repeated blocks from the blueprints conversion and remove `.vtt` timestamp lines in a generated copy, keeping the original `.vtt` | all users | medium | medium | medium |
| B5 | A privacy scan with a deny-list of names (secret, not a file), run in CI on every PR | all users | high | medium | medium (no name check exists; I could not scan for names) |
| B6 | A lightweight findings layer: one YAML record per finding (claim, n, evidence type, status, source file) for the strongest 30 to 50 findings | PMs, leadership | high | high | weak (a hypothesis; risk of a second source of truth) |
| B7 | Find out what is asked: a feedback link in every answer, or Project analytics if the plan has them | owner | medium | medium | weak (no data on this) |
| B8 | Decide the validation path for the glossary (0 validated) and the 2 pending items | owner, trading and risk roles | medium | medium (people) | strong |

---

## 6. Alternatives, including ones likely to lose

| Alternative | For | Against | My lean (judgement) |
|---|---|---|---|
| **Keep manual Sync, add a freshness stamp (Q4)** | Works on the current plan; no new tools | Still depends on a person | Do this now |
| **Automate Sync (API, connector, or a plan with auto-sync)** | Removes a single point of failure | The README says it is not available on the current plan; not verified by me | Check the plan; if available, switch |
| **Block approval without a second reviewer** | Matches the README rule | The decision log shows it was rejected twice, with reasons; with one designer, the Hub would have no approved content | Lose today. Revisit when a second designer has access (B1) |
| **Keep `approved` as is, but add `approved_single_review` (Q5)** | Honest, machine-visible, cheap | Another status for readers to learn | Do this |
| **AI second pass as reviewer** | Cheap, scalable | Not independent of the AI that wrote the synthesis; cannot check handwriting against photos | Use as a supplement, never as the second reviewer. Label it as AI |
| **Generate `index.md` from metadata (Q2)** | One source of truth | The index loses hand-written notes (for example the sample caveat for the April survey), so those must move to metadata | Do this |
| **Keep the hand-written index and only lint it (Q1)** | Smaller change | Drift is caught late; hot-file conflicts remain | Fall-back if Q2 is blocked |
| **One concatenated `hub.md`** | Simple to read for a model | Breaks per-folder provenance; 0.91 MiB in one file; loses per-item status | Likely to lose |
| **Drop `.vtt` files from `approved/`** | Saves 21% of size | Verbatim quotes need transcripts; the instructions depend on them | Likely to lose |
| **Strip timestamps in a generated copy (B4)** | Saves about 4% of total size | Two copies of a transcript; one more thing to keep in sync | Marginal. Only if size proves to be a problem |
| **Findings layer (B6)** | Best for "list all findings with n" questions | A second source of truth that can disagree with the prose; effort to keep it in step | Likely to lose now; revisit when there is a second designer |
| **Replace the Project with a custom app or MCP server over the repo** | Real queries, real logs | Cost, ownership, security review | Likely to lose; the Project is the right size for now |
| **Do nothing on orchestration; only improve content** | Cheapest | Leaves the single points of failure | Lose; the lost transcripts are the evidence |

---

## 7. Open questions, doubts and gaps

Roles, not names. "Role to confirm" means I do not know who holds this.

**What I could not see**

| Gap | Why it matters | Who could answer |
|---|---|---|
| The Hub Project as deployed: its saved instructions, members, plan, knowledge size and whether it uses retrieval | Size against the limit (B7) and the freshness rules depend on it. A copy of the Project instructions was attached to this session, so I used it for a few cross-checks (glossary statuses, the as-of rule, the issue form). I cannot confirm that it is the version saved in the Project | Hub Project owner (research owner), workspace admin |
| Repo settings: branch protection, required checks, bypass list, whether Actions are enabled, whether `update-hub-date` has ever run | Decides whether the date bump works and whether `check-hub` blocks anything | Repo admin (research owner) |
| Git history before the last commit (shallow clone) | I cannot tell how often the bot or an admin edited the date | Repo admin |
| The product repo and the old repo (archive) that holds original transcripts with names | Provenance for 13 of 13 items points there. I did not look for the product repo: I only listed repos matching "Research_Hub". I cannot say who has access to the archive | Research owner; engineering owner of the product repo (role to confirm) |
| The `research-hub-ingest` skill text and who has it | It writes the metadata. If it drifts from the repo format, items drift | Research owner |
| Names inside prose and transcripts | No scan was possible without a list of names | Research owner, data protection (role to confirm) |
| Real usage: who asks what, how often | The whole case for effort rests on it | Hub Project owner, product or design leadership |

**Questions for the team**

- Who is the second reviewer, and when? `to-verify.md` item 1 says another designer, but no one else has access yet. What is the date for the move to the shared team repository? (research owner, design manager)
- Is it acceptable that this repo sits in an individual account, and that `inbox/` holds files with real staff names? Does the company policy for research data allow it? (data protection or security role to confirm, design manager)
- What should "approved" mean when only one person has reviewed? Is `approved_single_review` acceptable to leadership, or does it undermine the Hub? (design manager, PMs)
- Does the Project use retrieval at this size, and have the 58 questions been run since the last Sync? (research owner)
- Who can define SGx and validate the 7 general definitions? (trading and risk roles to confirm)
- Is the 2026-12-10 date commit a hand edit or the bot? (research owner)
- Is a PM or PO supposed to report errors through GitHub (private repo) or another route? (research owner)
- Who holds the recordings the lost transcripts came from, and is there any backup? (research owner; role that held the recordings before the designer left)

**Doubts about this review**

- The YAML reading is a small parser I wrote for this repo's format (top-level keys, inline values, blocks). It can mis-count unusual shapes. The repo's own `check_repo.py` (which uses a real YAML parser) ran with 0 FAIL, 0 WARN, which agrees with my 13 items and 11 approved.
- The token count is bytes divided by four. Tables, timestamps and non-English text tokenise differently. Treat it as an order of magnitude.
- The "repeated lines" share in the blueprints is an approximation (lines over 25 characters that occur more than once).
- I read structure, headers and samples of the big files; I did not read the 190 to 230 KB files end to end, and I did not check the quality of any synthesis or any quote.
- I read the tests, I did not run them. The A3 finding is from reading `tests.yaml`.
- Ratings in the scorecard are a single reviewer's view. A second person (a PM and an engineer) should challenge them before they are used to prioritise.
- The step count in C (about 11) is my reading of the README and PR template, not an observed session of a designer adding an item. Watching one would be better evidence (role to confirm: another designer).
- **One doubt I most want challenged:** I rated operations lower than content. That assumes the Hub is meant to outlive one person. If the Hub is deliberately a single-owner tool until the move to the team repository, then the sharpest risk is not process but the data-protection and personal-account questions above, which I could not resolve from the files.

---

## Appendix: how to reproduce

From the repo root: `python3 -I docs/hub-readiness-measure.py .` (standard library only, read-only). The same script was used for every **measured** number above. The tag, status and `sample.n` readings depend on its small YAML parser. For the repo's own check: `python3 -I tools/hubtest/check_repo.py .` (needs PyYAML).
