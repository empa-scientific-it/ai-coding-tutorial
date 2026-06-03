from pathlib import Path
from typing import List, Tuple


def check_markdown_contains(path: Path, terms: List[str], should_contain: bool = True) -> Tuple[bool, List[str]]:
    """Check that a markdown file contains all of the given terms (case-insensitive)."""
    content = path.read_text(encoding="utf-8").lower()
    missing = [term for term in terms if term.lower() not in content]
    present = [term for term in terms if term.lower() in content]
    if should_contain:
        return len(missing) == 0, missing
    else:
        return len(missing) == len(terms), present
