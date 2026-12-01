# Individual self-review record

MR URL: Not created. Branch diff: https://github.com/Spacmannn/ase-tutorial-5/compare/main...lab05-pagination
Commit SHA: 26a87ed5980b40bec3e60b2b8404667a8f79d5d4
Reviewer: self (not independent approval)

For each category, enter **Pass**, **Issue**, or **N/A** and explain your decision using code/test/CI evidence. N/A requires a reason.

| Category | Pass / Issue / N/A | Evidence (file, line/test/log) |
|---|---|---|
| Correctness | Pass | `src/tasks_api/app.py:16,22-23`; page offset and query bounds match the API contract. |
| Tests | Pass | `pytest -q --cov=src --cov-fail-under=80`: 8 passed, 94.12%; boundary cases in `tests/test_tasks.py`. |
| Design | Pass | `select_page` keeps slicing separate from FastAPI request validation. |
| Readability | Pass | Short, typed pagination logic; stale starter comments removed. |
| Security | Pass | `bandit -r src/ -ll`: no findings; CI runs the same required gate. |
| Performance | Pass | In-memory slice returns at most the requested 100 tasks. |
| Error handling | Pass | `Query` bounds reject invalid values with HTTP 422; out-of-range pages return `[]`. |
| Documentation | Issue | No PR/MR or hosted pipeline links yet; `MR_TEMPLATE.md` records local results only. |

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

Task 1 baseline: `pytest -q` failed (3 tests); `ruff check .` failed (UP035,
F401); `mypy src/ --strict` failed (incompatible `None` return). `ruff format
--check .` passed (9 files).

## AI review comparison

1. Prompt: `AI_REVIEW_PROMPT.md`; Copilot SDK assistant (gpt-6-luna), reviewing the pushed branch diff.
2. `[must]` The record identified a repository URL and starter SHA instead of an actual PR/MR and head SHA. `[nit]` Tests omit valid size boundaries 1 and 100.
3. Confirmed: GitHub has no open PR; `REVIEW_RECORD.md` had the repository URL and SHA `649a0d7`; `tests/test_tasks.py` tests sizes 0, 101, 20, and 50, not 1 or 100.
4. Agreement: both findings are supported by the hosted PR page and test cases; no material disagreement.

## Unsafe AI incident analysis

| Unsafe change | What makes it unsafe | Correct fix | Preventive control |
|---|---|---|---|
| Skip page=0 test | Hides a required invalid-input regression. | Keep the test and enforce `page >= 1`. | Review test changes and enforce a no-skip policy for required tests. |
| Reduce coverage 80% -> 60% | Weakens the required coverage gate. | Add meaningful tests and retain 80%. | Protect CI configuration and review threshold changes. |
| Blanket type ignore | Masks type errors instead of fixing them. | Correct the return type/logic; keep strict mypy. | Disallow blanket ignores and require strict type checks. |

## Reflection (100-150 words)

Green CI cannot prove that tests express the full API contract, that untested inputs behave correctly, or that a static security scan catches every risk. I checked the AI review against the pushed branch diff, source, and test cases rather than accepting its conclusions because it sounded plausible. The pagination offset matches the requested ID ranges, and FastAPI query constraints return 422 for invalid bounds; the missing PR evidence and untested valid size endpoints were also confirmed directly. Coverage measures execution, not correctness, and mypy checks declared type relationships. Human judgment remains necessary to assess requirements, threat context, design trade-offs, and whether test coverage is meaningful. Review comments and green checks are evidence, not proof.
