from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


CATEGORY_BY_EXTENSION = {
    ".csv": "Spreadsheets",
    ".xls": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".doc": "Documents",
    ".docx": "Documents",
    ".md": "Documents",
    ".pdf": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".rtf": "Documents",
    ".txt": "Documents",
    ".gif": "Images",
    ".jpeg": "Images",
    ".jpg": "Images",
    ".png": "Images",
    ".svg": "Images",
    ".webp": "Images",
    ".bmp": "Images",
    ".mp3": "Audio",
    ".m4a": "Audio",
    ".ogg": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",
    ".mp4": "Video",
    ".mkv": "Video",
    ".mov": "Video",
    ".webm": "Video",
    ".avi": "Video",
    ".7z": "Archives",
    ".gz": "Archives",
    ".rar": "Archives",
    ".tar": "Archives",
    ".zip": "Archives",
}


def category_for(path: Path) -> str:
    """Return a destination category from a file's extension."""
    return CATEGORY_BY_EXTENSION.get(path.suffix.lower(), "Other")


def unique_destination(
    directory: Path, filename: str, reserved: set[Path]
) -> Path:
    """Choose a destination that does not overwrite an existing or planned file."""
    candidate = directory / filename
    if not candidate.exists() and candidate not in reserved:
        return candidate

    source_name = Path(filename)
    counter = 1
    while True:
        candidate = directory / f"{source_name.stem}_{counter}{source_name.suffix}"
        if not candidate.exists() and candidate not in reserved:
            return candidate
        counter += 1


def plan_moves(folder: Path) -> list[tuple[Path, Path]]:
    """Create a move plan without changing any files."""
    source_folder = folder.expanduser()
    if not source_folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {source_folder}")
    if not source_folder.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {source_folder}")

    source_folder = source_folder.resolve()
    reserved: set[Path] = set()
    moves: list[tuple[Path, Path]] = []

    for source in sorted(source_folder.iterdir(), key=lambda item: item.name.lower()):
        if not source.is_file():
            continue

        category_folder = source_folder / "Organized" / category_for(source)
        destination = unique_destination(category_folder, source.name, reserved)
        reserved.add(destination)
        moves.append((source, destination))

    return moves


def apply_moves(moves: list[tuple[Path, Path]]) -> list[str]:
    """Apply a plan and return errors while continuing with remaining files."""
    errors: list[str] = []
    for source, planned_destination in moves:
        destination = planned_destination
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                destination = unique_destination(
                    destination.parent,
                    destination.name,
                    set(),
                )
            shutil.move(str(source), str(destination))
        except OSError as error:
            errors.append(f"{source} -> {destination}: {error}")
    return errors


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Sort top-level files into category folders. Preview is the default; "
            "pass --apply to move files."
        )
    )
    parser.add_argument("folder", type=Path, help="Folder containing files to sort")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Perform the planned moves (without this flag, nothing is moved)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        moves = plan_moves(args.folder)
    except OSError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not moves:
        print("No files found directly inside the selected folder.")
        return 0

    mode = "APPLYING" if args.apply else "DRY RUN — no files will be moved"
    print(mode)
    for source, destination in moves:
        print(f"{source.name} -> {destination.relative_to(args.folder.expanduser().resolve())}")

    if not args.apply:
        print("\nReview the plan, then add --apply to move these files.")
        return 0

    errors = apply_moves(moves)
    moved_count = len(moves) - len(errors)
    print(f"\nMoved {moved_count} of {len(moves)} file(s).")
    for error in errors:
        print(f"Could not move file: {error}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
