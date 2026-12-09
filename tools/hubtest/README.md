# Hub tests: fast and (mostly) automatic

| Layer | What | How long | Needs |
|---|---|---|---|
| 1. Repo checks | `python3 tools/hubtest/check_repo.py .` (also runs on every PR via `.github/workflows/check-hub.yml`) | seconds | nothing |
| 2. Batch run | Paste `batch-prompt.md` ONCE in a new chat inside the Hub Project, save the reply as `answers.md` | ~2 min | Project synced first |
| 3. Grading | `python3 tools/hubtest/grade.py answers.md` (`--only star` for the 11 priority questions) | seconds | nothing |

Grader results: PASS (all machine checks hold), FAIL (a required fact is missing or a forbidden one appears), REVIEW (needs a human read: no source cited, or manual-only question), NOT RUN.

Limits, stated plainly:
- The grader checks facts and forbidden phrases with regex. A PASS is not proof the answer is good; H1-H3, B14 and any REVIEW still need a human read.
- If the Hub changes its wording legitimately, a check can fail wrongly. Edit `build_tests.py` and run it again to regenerate `tests.yaml`.
- Nothing here calls the Hub by itself. Each person only has their own Claude account, so the batch run is one paste.
