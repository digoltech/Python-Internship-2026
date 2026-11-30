# Automatic Download Manager

## Student and project

- **Student:** Anikaben Asifbhai Vhora
- **SPU ID:** 2024008343
- **Project type:** Python automation

## Project purpose

The program watches the user's Downloads folder and moves new files into category folders such as Documents, Images, Videos, and Archives. It should wait until a download is complete before moving a file and provide a clear way to start and stop monitoring.

## Main features

1. Choose a folder to monitor and define category rules.
2. Detect new files and wait until they are no longer being written.
3. Categorize by file extension, with an `Other` folder for unknown types.
4. Move files without overwriting existing items.
5. Show each move and report permission or file-access errors.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Runs the file-monitoring and categorization workflow. |
| `watchdog` | Third-party library that reports file-system changes. |
| `pathlib` | Represents and validates monitored and destination paths. |
| `shutil` | Moves files to category folders. |
| `mimetypes` | Standard-library helper for common file types; extension rules can be more predictable. |
| `time` | Standard-library support for a short readiness check or retry delay. |
| `logging` | Optional log of file events and errors. |

File-system notifications may fire while a browser or another application is still writing a file. Check that the file size remains unchanged for a short period before moving it, and retry a limited number of times. Use a collision-safe destination name. Keep the monitored folder separate from destination subfolders or explicitly ignore those subfolders to prevent the program from repeatedly processing its own moves.

## Category rules and operation

Start with a small, editable extension map, such as `.pdf` and `.docx` for Documents, `.png` and `.jpg` for Images, and `.zip` for Archives. Make categories case-insensitive. Unknown extensions should go into `Other`, not be deleted or ignored. Provide a dry-run option so users can see the planned folder destinations before monitoring.

## Project documentation to provide

Explain how to install dependencies, choose the folder, start and stop the watcher, and customize categories. Document how incomplete downloads are detected, how filename conflicts are handled, and where errors are logged. Include a note that the program needs permission to read and move files in the selected folder and should be stopped before changing its configuration.

## Flows

### Monitor and organize new files

```mermaid
flowchart TD
    A[Choose Downloads folder] --> B[Load category rules]
    B --> C[Start folder watcher]
    C --> D[Detect new file]
    D --> E[Wait until file is stable]
    E --> F[Choose category]
    F --> G[Move file safely]
    G --> H[Record result]
    H --> C
```

### File readiness and error handling

```mermaid
flowchart TD
    A[New file event] --> B{Is file still changing?}
    B -->|Yes| C[Wait and retry]
    C --> D{Retry limit reached?}
    D -->|No| B
    D -->|Yes| E[Leave file and report not ready]
    B -->|No| F[Find category and destination]
    F --> G{Destination name already exists?}
    G -->|Yes| H[Choose a unique name]
    G -->|No| I[Move file]
    H --> I
    I --> J[Report success or error]
```

## Use cases

- A user automatically sorts downloaded documents and images.
- A student keeps course downloads separate from archives and installers.
- A user sends unknown file types to an `Other` folder for later review.
- A user previews sorting rules before leaving the monitor running.

## Basic completion checks

- A completed file is moved to its expected category.
- A file that is still downloading is not moved prematurely.
- Duplicate destination names do not overwrite files.
- The watcher ignores its own destination folders.
- Stopping the program ends monitoring and reports outstanding errors.
