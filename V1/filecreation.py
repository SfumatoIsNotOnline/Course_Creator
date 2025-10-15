from pathlib import Path
from typing import Iterable

def create_sub_folders(folder_names: Iterable[str], base_dir: Path | str) -> list[Path]:
    """
    Create a set of subfolders under base_dir and put a 'course.md' in each.
    Returns the list of created folder Paths.
    """
    base_path = Path(base_dir)
    base_path.mkdir(parents=True, exist_ok=True)

    created = []
    for name in folder_names:
        subdir = (base_path / name).resolve()
        subdir.mkdir(parents=True, exist_ok=True)
        create_Base_md("course", subdir)
        created.append(subdir)
    return created

def create_md(name: str, directory: Path | str) -> Path:
    """
    Create a Markdown file named `<name>.md` inside `directory`.
    Returns the created file Path.
    """
    directory_path = Path(directory)
    directory_path.mkdir(parents=True, exist_ok=True)

    file_path = directory_path / f"{name}.md"
    content = (
        "# My Markdown File\n\n"
        "This is some text written in **Markdown**.\n\n"
        "- Item 1\n"
        "- Item 2\n"
        "- Item 3\n"
    )
    file_path.write_text(content, encoding="utf-8")
    print(f"Markdown file created: {file_path}")
    return file_path

def create_Base_md(name: str, directory: Path | str) -> Path:
    """
    Create a Markdown file named `<name>.md` inside `directory`.
    Returns the created file Path.
    """
    directory_path = Path(directory)
    directory_path.mkdir(parents=True, exist_ok=True)

    file_path = directory_path / f"{name}.md"
    content = (
        "# My Markdown File\n\n"
        "This is some text written in **Markdown**.\n\n"
        "- Item 1\n"
        "- Item 2\n"
        "- Item 3\n"
    )
    file_path.write_text(content, encoding="utf-8")
    print(f"Markdown file created: {file_path}")
    return file_path
