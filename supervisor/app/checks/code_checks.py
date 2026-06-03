import ast
from pathlib import Path


def _parse(path: Path):
    try:
        return ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return None


def check_python_import(path: Path, module: str) -> bool:
    """Return True if the file imports the given top-level module."""
    tree = _parse(path)
    if tree is None:
        return False

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == module or alias.name.startswith(module + "."):
                    return True
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod == module or mod.startswith(module + "."):
                return True
    return False


def check_function_exists(path: Path, function_name: str) -> bool:
    """Return True if the file defines a function with the given name."""
    tree = _parse(path)
    if tree is None:
        return False

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name == function_name:
                return True
    return False


def check_code_contains(path: Path, pattern: str) -> bool:
    """Return True if the file source contains the given string pattern."""
    try:
        return pattern in path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
