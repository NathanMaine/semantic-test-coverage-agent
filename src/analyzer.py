import ast
import os
from typing import Dict, List


def list_python_files(root: str) -> List[str]:
    files: List[str] = []
    for base, _, filenames in os.walk(root):
        for fn in filenames:
            if fn.endswith(".py"):
                files.append(os.path.join(base, fn))
    return files


def extract_functions(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    return [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]


def analyze_project(project_path: str) -> Dict[str, List[str]]:
    src_funcs: List[str] = []
    test_funcs: List[str] = []

    for path in list_python_files(os.path.join(project_path, "src")):
        src_funcs.extend(extract_functions(path))

    for path in list_python_files(os.path.join(project_path, "tests")):
        test_funcs.extend(extract_functions(path))

    return {
        "src_functions": sorted(set(src_funcs)),
        "test_functions": sorted(set(test_funcs)),
    }
