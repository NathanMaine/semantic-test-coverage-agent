# Semantic Test Coverage Agent

This AI looks at the code a programmer wrote and says,
"You forgot to write a test for this part!"
Then it automatically writes the test for them to make sure the code will not break later.

<!-- current-status:start -->
## Current status

Last update applied: 2026-12-27.

**Changed in this update**

- The run command in this README now starts the program as a module.
- Updated `.gitignore`.

**Checked**

- Python 3.12 on macOS: pointed at this repository, it finds 6 functions and writes a report and 6 test skeletons.

**Not checked**

- This repository has no automated tests.
- `--project-path` must be a folder that contains `src/`.
<!-- current-status:end -->

## What This Is

A CLI that:

- Scans a Python project with `src/` and `tests/`.
- Builds a simple map of which functions appear covered.
- Produces:
  - A JSON report of likely gaps.
  - Test file skeletons to fill those gaps.

## IP-Safety Boundaries

- No mutation-testing or clever test strategies.
- No proprietary scoring formulas.
- Uses basic AST inspection and naming conventions.

## Files

- `src/main.py` -- CLI entry.
- `src/analyzer.py` -- AST + file scanning.
- `src/generator.py` -- test skeleton generator.

## Example

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python -m src.main --project-path sample_project --output-dir out
```
