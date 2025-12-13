from pathlib import Path
from typing import List


def suggest_missing_tests(src_functions: List[str], test_functions: List[str]) -> List[str]:
    return [f for f in src_functions if f"test_{f}" not in test_functions]


def write_test_skeletons(missing: List[str], out_dir: str):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    test_file = out / "test_generated.py"
    with test_file.open("w", encoding="utf-8") as f:
        f.write('"""Auto-generated test skeletons."""\n\n')
        for fn in missing:
            f.write(f"def test_{fn}():\n")
            f.write(f"    # TODO: write test for {fn}\n")
            f.write("    assert False, 'Not implemented yet'\n\n")
