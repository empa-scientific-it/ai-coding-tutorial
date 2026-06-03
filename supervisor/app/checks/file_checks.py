from pathlib import Path


def check_file_exists(path: Path) -> bool:
    return path.is_file()


def check_dir_exists(path: Path) -> bool:
    return path.is_dir()
