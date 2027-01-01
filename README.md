# SWYNEX-Build-CI-tests

![CI Pipeline](https://github.com/abdullah-nawaz-ops/SWYNEX-Build-CI-tests/actions/workflows/ci.yml/badge.svg)

Automated Continuous Integration (CI) **lint and test gates** for a simulated delivery pipeline — built as **Task 02** of the SWYNEX Technologies DevOps Internship.

## Overview
This repository enforces **fail-closed validation** on pipeline run data before changes reach `main`. Every push and Pull Request triggers a GitHub Actions workflow that verifies code quality with `ruff` and runs automated unit tests with Python `unittest`.

### Validation Rules
- **Required schema:** `run_id`, `stage`, `status`, `duration_seconds`, `version`
- **Fail-closed behavior:** Missing or empty fields are immediately rejected (no silent replacement with `0` or defaults)
- **Constraint check:** `duration_seconds` must be numeric and non-negative (`>= 0`)
- **Exit code contract:** `0` on valid input, `1` on validation failure

---

## Repository Structure

| Path | Purpose |
|---|---|
| `.github/workflows/ci.yml` | GitHub Actions CI workflow (lint gate + test gate) |
| `scripts/validate_pipeline.py` | Zero-dependency CSV validator returning exit `0` / `1` |
| `tests/test_pipeline.py` | Automated `unittest` suite covering T01, T02, and T03 |
| `data/raw/` | Untouched supplied inputs (`practice-data.csv`, `data-dictionary.csv`) |
| `data/synthetic/` | Labeled negative test cases (`missing_field.csv`, `bad_constraint.csv`) |
| `docs/validation-template.csv` | Validation evidence table (expected vs. observed results) |

---

## Validation Evidence

| Test ID | Scenario | Input File | Expected | Observed | Result |
|---|---|---|---|---|---|
| **T01** | Normal input | `data/raw/practice-data.csv` | Pass, exit `0` (24 rows) | `PASS: ... (24 rows)` (exit `0`) | PASS |
| **T02** | Missing/empty input | `data/synthetic/missing_field.csv` | Fail, exit `1` | `ERROR: Row 2 has missing/empty value in 'status'.` (exit `1`) | PASS |
| **T03** | Constraint violation | `data/synthetic/bad_constraint.csv` | Fail, exit `1` | `ERROR: Row 2 has negative duration_seconds=-15.0.` (exit `1`) | PASS |

---

## Local Reproduction

Run the validator against the raw dataset:
`python3 scripts/validate_pipeline.py data/raw/practice-data.csv`

Run the automated test suite:
`python3 -m unittest discover -s tests -v`

Run the lint gate locally (optional, already enforced in CI):
`pip install ruff && ruff check scripts tests`

---

## Assumptions & Limitations
- Uses synthetic/practice data only; no credentials, secrets, or PII are stored.
- `ruff` runs in CI on `ubuntu-latest`; local lint parity requires installing `ruff`.
- Enum allowlists for `stage` and `status` are not yet restricted beyond non-empty checks.