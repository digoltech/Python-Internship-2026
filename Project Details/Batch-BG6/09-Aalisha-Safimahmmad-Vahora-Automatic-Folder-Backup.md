# Automatic Folder Backup

## Student and project

- **Student:** Aalisha Safimahmmad Vahora
- **SPU ID:** 2410040217
- **Project type:** Python automation

## Project purpose

The program creates a backup copy of one or more folders in a location chosen by the user. A backup can be a regular folder copy or a ZIP archive. The user can run it manually and, as an extension, schedule repeated backups.

## Main features

1. Choose one or more source folders and a separate destination.
2. Copy files or create a dated ZIP archive.
3. Show progress and report files that could not be included.
4. Keep earlier backups rather than silently replacing them.
5. Optionally run backups on a schedule and record the last result.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Coordinates backup settings and copy/archive operations. |
| `pathlib` | Validates and traverses source and destination paths. |
| `shutil` | Copies folder trees and files. |
| `zipfile` | Creates compressed ZIP backups. |
| `datetime` | Adds date and time to backup names and logs. |
| `logging` | Optional standard-library event and error log. |
| `schedule` or operating-system scheduler | Optional recurring run support. `schedule` is a third-party library; Windows Task Scheduler is an external alternative. |

Do not place the destination inside a source folder unless the program specifically excludes it; otherwise a backup may include its own previous output. Validate that source and destination are different and writable. For safer ZIP creation, write to a temporary file first and rename it after the archive closes successfully.

## Backup options and safeguards

Let users choose between a full copy and ZIP. Use unique timestamped names by default. Display which sources are included, estimated file count where practical, and the destination before starting. Report missing or locked files. A successful backup should mean the operation completed and the output exists; do not report success when only some files were copied without explaining the partial result.

## Project documentation to provide

Document how to select folders, choose copy or ZIP, set a schedule, and find prior backups. Explain naming, overwrite prevention, partial failures, and how to verify that a backup can be opened. Provide scheduler setup and stop instructions if recurring runs are supported. Clarify that a backup on the same physical drive does not protect against drive failure.

## Flows

### Create a backup

```mermaid
flowchart TD
    A[Choose source folders] --> B[Choose destination]
    B --> C[Choose copy or ZIP]
    C --> D[Validate paths and permissions]
    D --> E{Configuration valid?}
    E -->|No| F[Show problem and request correction]
    E -->|Yes| G[Create dated backup]
    G --> H[Verify output and write report]
```

### Scheduled run and recovery from an error

```mermaid
flowchart TD
    A[Wait for scheduled time] --> B[Start backup job]
    B --> C{Backup completed?}
    C -->|Yes| D[Record success and output path]
    C -->|No| E[Record failed or partial files]
    D --> F[Wait for next scheduled run]
    E --> G[Notify user to review the error]
    G --> F
```

## Use cases

- A student backs up coursework before making major changes.
- A home user creates dated copies of important documents.
- A small team archives a shared folder at the end of each week.
- A user checks a backup report after a scheduled run.

## Basic completion checks

- Invalid or nested destination paths are rejected or handled safely.
- A ZIP file can be opened and contains the expected files.
- Existing backups are not overwritten by default.
- Missing files and permission errors appear in the report.
- Scheduled runs do not overlap and record their outcome.
