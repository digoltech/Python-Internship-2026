# Project B — Preview-First Downloads Organizer

This Python command-line project sorts files directly inside a folder into category subfolders. It is intentionally safe: by default it prints a dry-run plan and moves nothing. Files move only when the user explicitly adds `--apply`.

## What it does

- Sorts top-level files into Documents, Images, Video, Audio, Archives, Spreadsheets, or Other.
- Preserves the original filename and extension.
- Avoids overwriting existing files by adding a numbered suffix.
- Does not scan files inside subfolders.
- Prints errors for files it could not move.

## Project structure

```text
Project-B-Automation-Relates/
|-- organizer.py
|-- requirements.txt
|-- .gitignore
|-- tests/
|   |-- test_organizer.py
```

## Technology

- Python 3.10 or later.
- `pathlib` for file paths.
- `shutil` for moving files.
- `argparse` for command-line options.
- `unittest` and `tempfile` for tests.

All dependencies come with Python; `requirements.txt` is included to make that explicit.

## Run the project

From this folder, create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Preview the planned moves first:

```powershell
python organizer.py "C:\Users\YourName\Downloads"
```

If the plan looks correct, perform the moves:

```powershell
python organizer.py "C:\Users\YourName\Downloads" --apply
```

The program creates an `Organized` folder under the selected folder, with category subfolders. It moves only files directly in the selected folder. It does not recurse into child directories.

Run tests:

```powershell
python -m unittest discover -s tests -v
```

## Example

Before:

```text
Downloads/
|-- notes.pdf
|-- holiday.png
|-- archive.zip
```

After confirming with `--apply`:

```text
Downloads/
|-- Organized/
|   |-- Documents/
|   |   |-- notes.pdf
|   |-- Images/
|   |   |-- holiday.png
|   |-- Archives/
|       |-- archive.zip
```

## How an intern can build a similar automation project

1. **Clarify the job:** define the source folder, file types, destination rules, and whether subfolders are included.
2. **Research:** read the Python `pathlib` and `shutil` documentation. Use temporary folders for experiments, not personal folders.
3. **Plan before changing files:** create a function that returns a list of source/destination paths without moving anything.
4. **Add safe execution:** require an explicit flag or confirmation before moving files. Decide how name conflicts are handled.
5. **Test with temporary sample files:** verify categories, dry-run behavior, collisions, and invalid folders.
6. **Document the command:** show exact examples, scope, limitations, and how to undo or recover from mistakes.
7. **Review and submit:** run tests, inspect `git status`, check `.gitignore`, and submit through the required GitHub process.

### Flow

```mermaid
flowchart TD
    A[Choose folder] --> B[Check folder exists]
    B --> C[Read top-level files]
    C --> D[Classify extensions]
    D --> E[Build collision-safe move plan]
    E --> F[Print dry-run preview]
    F --> G{User passes apply flag?}
    G -->|No| H[Finish without changing files]
    G -->|Yes| I[Create category folders and move files]
    I --> J[Report successes and failures]
```

## Safety notes

- Start with a test folder containing copies of files.
- Review the dry-run output before using `--apply`.
- Do not run it on a shared or important folder unless you have permission and a backup.
- The tool never deletes files, but moving files still changes their location.
- Files with unknown extensions go into `Other`.
