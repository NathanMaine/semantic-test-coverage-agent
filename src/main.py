import argparse
import json
from pathlib import Path
from .analyzer import analyze_project
from .generator import suggest_missing_tests, write_test_skeletons


def main():
    parser = argparse.ArgumentParser(description="Semantic Test Coverage Agent")
    parser.add_argument("--project-path", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    analysis = analyze_project(args.project_path)
    missing = suggest_missing_tests(
        analysis["src_functions"], analysis["test_functions"]
    )

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(
        json.dumps(
            {
                "src_functions": analysis["src_functions"],
                "test_functions": analysis["test_functions"],
                "missing_tests": missing,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    write_test_skeletons(missing, str(out_dir))

    print(f"Wrote report and test skeletons to {out_dir}")


if __name__ == "__main__":
    main()
