# Automatic File Organizer

## Student and project

- **Student:** Ikra Salimbhai Vahora
- **SPU ID:** 2024008408
- **Project type:** Python automation

## Project purpose

This program organizes files in a folder, such as Downloads, into subfolders using rules chosen by the user. It can sort by file category, file size, or date. Before moving anything, the program should show the planned changes so the user can check them.

## Main features

1. Select a source folder and choose one or more organization rules.
2. Classify files by extension, size range, or modified date.
3. Preview source and destination paths before changes are made.
4. Move files safely and produce a report of successful and failed actions.
5. Avoid overwriting an existing file with the same destination name.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Implements the organizer and rule handling. |
| `pathlib` | Builds, inspects, and validates file and folder paths. |
| `shutil` | Moves files between folders. |
| `mimetypes` | Optional standard-library lookup for common file types. |
| `datetime` | Reads file dates and builds date-based destination names. |
| `argparse` or `tkinter` | Optional choices for a command-line or simple desktop interface. |

Use file extensions for predictable categories and allow a clear `Other` category. File size rules should use named ranges, such as small, medium, and large, with documented boundaries. Date sorting should specify whether it uses modified time or creation time because those values differ across operating systems.

## Suggested rules and safeguards

- Do not scan or move subfolders unless the user enables that behavior.
- Never move the selected destination folder into itself.
- Provide a dry-run preview as the default first step.
- Handle name collisions by choosing a safe new name or asking the user.
- Record each move and report errors rather than stopping the whole run at the first problem.

## Project documentation to provide

Explain setup, how to choose a folder, available categories and size/date rules, and how to preview and run the operation. Include examples of the resulting folder structure. Document collision handling, permissions, dry-run behavior, and how to restore a moved file using the report. State which date field is used.

## Flows

### Organize files

```mermaid
flowchart TD
    A[Choose source folder] --> B[Choose organization rules]
    B --> C[Read eligible files]
    C --> D[Classify each file]
    D --> E[Build destination plan]
    E --> F[Preview planned moves]
    F --> G{User confirms?}
    G -->|No| H[Exit without moving files]
    G -->|Yes| I[Move files and write report]
```

### File collision and error handling

```mermaid
flowchart TD
    A[Attempt planned move] --> B{Does destination name exist?}
    B -->|No| C[Move file]
    B -->|Yes| D[Choose safe alternate name]
    D --> C
    C --> E{Did move succeed?}
    E -->|Yes| F[Record success]
    E -->|No| G[Record error and continue]
```

## Use cases

- A student separates documents, images, and archives in Downloads.
- A user groups files into year and month folders.
- A user sorts large files into a review folder to reclaim space.
- An office worker previews a cleanup plan before applying it.

## Basic completion checks

- Each eligible file is assigned one expected category.
- Preview mode makes no changes.
- Name collisions do not overwrite existing files.
- The selected destination is not scanned as a source by mistake.
- The final report lists every moved file and any failures.
