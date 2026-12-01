## What
Fixed task pagination and added boundary tests. Enforced mypy, coverage, and Bandit gates.

## Why
The old offset skipped results and invalid page/size values were not rejected.

## How to test
Run `pytest -q --cov=src --cov-fail-under=80`, Ruff checks, `mypy src/ --strict`,
and `bandit -r src/ -ll`. Page 3/size 50 returns IDs 101-120; invalid bounds return 422.

## Evidence
Local: initial pytest 3 failed; final 8 passed, 94.12% coverage. No GitLab pipeline links.
