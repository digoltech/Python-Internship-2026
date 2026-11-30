# Duplicate File Finder

## Student and project

- **Student:** Iqraben Sohilbhai Vahora
- **SPU ID:** 2024008409
- **Project type:** Python automation

## Project purpose

The program scans a folder and finds files with identical content, even when their names are different. It groups possible duplicates and shows their paths and sizes so the user can decide what to keep. The first version should report duplicates only and must not delete files automatically.

## Main features

1. Let the user select one folder and optionally include its subfolders.
2. Group files by size first to avoid hashing files that cannot match.
3. Calculate a content hash for candidate files and group matching hashes.
4. Display duplicate groups, file paths, sizes, and total space used.
5. Export a report and let the user open a file location for manual review.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Implements scanning, hashing, grouping, and reporting. |
| `pathlib` | Traverses folders and represents file paths. |
| `hashlib` | Calculates SHA-256 hashes of file contents. |
| `os` | Optional support for file metadata and efficient directory traversal. |
| `csv` and `json` | Optional standard-library formats for saving scan results. |
| `tkinter` or `argparse` | Optional graphical folder selection or command-line options. |

Read files in chunks rather than loading large files into memory. For a beginner-sized project, equal size plus equal SHA-256 hash is a practical duplicate test. If stronger verification is desired, compare file contents byte by byte after hashes match. A hash match is evidence of equal content, not a reason to delete without user review.

## Scan rules and safeguards

- Skip inaccessible files and add them to a scan warning list.
- Do not follow symbolic links unless explicitly supported.
- Keep the scan read-only.
- Report the number of files checked and the scan time.
- Explain that files with identical names are not necessarily duplicates, and differently named files can contain identical data.

## Project documentation to provide

Describe folder selection, subfolder behavior, hashing in simple terms, how duplicate groups are formed, and how to read the report. Explain limitations for changing files during a scan and permissions errors. Include a sample report. State prominently that this version does not delete or alter files.

## Flows

### Scan and group duplicates

```mermaid
flowchart TD
    A[Choose a folder] --> B[Find files]
    B --> C[Group files by size]
    C --> D[Keep sizes with multiple files]
    D --> E[Calculate SHA-256 for candidates]
    E --> F[Group matching hashes]
    F --> G[Show duplicate report]
```

### Review a file safely

```mermaid
flowchart TD
    A[Open a duplicate group] --> B[Compare paths and sizes]
    B --> C[Open or inspect selected files]
    C --> D{Are contents confirmed duplicates?}
    D -->|No| E[Keep all files]
    D -->|Yes| F[User decides separately what to retain]
    E --> G[Save scan report]
    F --> G
```

## Use cases

- A user finds repeated copies of photos in a collection.
- A student checks a project folder for duplicate downloads.
- An administrator estimates how much storage repeated files occupy.
- A user exports a list to review with another person before cleanup.

## Basic completion checks

- Files with the same content but different names are grouped.
- Same-sized files with different content are not grouped as duplicates.
- Large files are processed in chunks.
- Permission errors are reported and do not hide other results.
- The program does not delete or modify any scanned file.
