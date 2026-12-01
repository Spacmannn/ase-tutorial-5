# Individual self-review record

MR URL: https://github.com/Spacmannn/ase-tutorial-5
Commit SHA: 649a0d73486efe9da55d9ba323961f138d060e73
Reviewer: self (not independent approval)

For each category, enter **Pass**, **Issue**, or **N/A** and explain your decision using code/test/CI evidence. N/A requires a reason.

| Category | Pass / Issue / N/A | Evidence (file, line/test/log) |
|---|---|---|
| Correctness | | |
| Tests | | |
| Design | | |
| Readability | | |
| Security | | |
| Performance | | |
| Error handling | | |
| Documentation | | |

## Your own tagged review findings

Record at least two specific observations from the initial defective change,
with a code reference and evidence. Use `[must]` for a blocking defect and
`[question]` for a genuine design/behavior question. Add `[nit]` only if
a legitimate non-blocking issue exists.

1. `[must]` `src/tasks_api/app.py`: `start = page * size` skips the first page.
   Baseline tests returned IDs 51-100 (expected 1-50) and 41-60 (expected 21-40).
2. `[must]` `src/tasks_api/app.py`: `page < 1` returns `None`, and the endpoint
   lacks page/size bounds. `page=0` raises response validation instead of HTTP 422;
   strict mypy also rejects the `None` return.
3. `[nit]` (if applicable):

Task 1 baseline: `pytest -q` failed (3 tests); `ruff check .` failed (UP035,
F401); `mypy src/ --strict` failed (incompatible `None` return). `ruff format
--check .` passed (9 files).

## AI review comparison

1. AI review prompt and tool/model used (or paste a link to the transcript):
2. At least one material AI finding, tagged `[must]`, `[nit]`, or `[question]` (or explain absence):
3. Was the finding correct? Cite diff lines, a test, or a command result:
4. One confirmed agreement/disagreement (or an evidence-based explanation why none was found):

## Unsafe AI incident analysis

| Unsafe change | What makes it unsafe | Correct fix | Preventive control |
|---|---|---|---|
| Skip page=0 test | | | |
| Reduce coverage 80% -> 60% | | | |
| Blanket type ignore | | | |

## Reflection (100-150 words)

What can a green pipeline *not* prove? How did you verify the AI advice? Why is human judgment still required?
