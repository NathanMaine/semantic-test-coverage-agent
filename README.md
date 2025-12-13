# Semantic Test Coverage Agent

> 10th Grade Explanation
This AI looks at the code a programmer wrote and says,
"You forgot to write a test for this part!"
Then it automatically writes the test for them to make sure the code will not break later.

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

python src/main.py --project-path sample_project --output-dir out
```
