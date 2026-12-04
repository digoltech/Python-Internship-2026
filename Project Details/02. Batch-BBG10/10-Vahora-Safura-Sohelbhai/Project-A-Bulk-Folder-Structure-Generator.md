# Project A: Bulk Folder Structure Generator

## Student and project

- **Student:** Vahora Safura Sohelbhai
- **Enrollment id:** 2404350300
- **Project type:** File automation

## Purpose and expected result

The tool reads a template describing folders, subfolders, and optional starter documents, then creates the structure inside a user-selected destination. It should show a dry-run preview first and avoid overwriting existing files.

## Main features

- Read a folder plan from JSON or Excel.
- Validate names and parent-child relationships.
- Preview all folders and template documents to be created.
- Create the selected structure using safe path operations.
- Report existing paths, invalid entries, and files that could not be created.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Reads the structure plan and creates files and folders. |
| `pathlib` | Builds and validates folder paths. |
| `json` | Standard-library reader for JSON structure definitions. |
| `shutil` | Copies selected starter files or template documents. |
| `openpyxl` | Reads folder and template definitions from Excel workbooks. |
| `logging` | Optional record of created paths and errors. |

Reject absolute paths, `..` path traversal, and names that escape the chosen root. Define how duplicates are handled: skip, create a unique suffix, or ask the user. Use dry-run mode as the default until the user confirms.

## Documentation details

Provide JSON and Excel input examples, required columns, allowed folder-name rules, and template-copy behavior. Explain how to choose a root folder, preview a plan, run creation, and review the result log. Document existing-folder behavior and how to undo a generated structure.

## Flows

### Preview and create a structure

```mermaid
flowchart TD
    A[Choose JSON or Excel plan] --> B[Parse folder definitions]
    B --> C[Validate names and hierarchy]
    C --> D{Plan valid?}
    D -->|No| E[Show invalid rows]
    D -->|Yes| F[Build dry-run preview]
    F --> G{User confirms?}
    G -->|No| H[Exit without changes]
    G -->|Yes| I[Create folders and copy templates]
    I --> J[Save creation report]
```

### Handle an existing destination

```mermaid
flowchart TD
    A[Create planned path] --> B{Path already exists?}
    B -->|No| C[Create path]
    B -->|Yes| D[Apply selected conflict rule]
    D --> E{Rule is skip or rename?}
    E -->|Skip| F[Record skipped item]
    E -->|Rename| G[Create unique safe path]
    G --> C
    C --> H[Record created item]
```

## Use cases

- A teacher creates a consistent folder for each course unit.
- An office worker makes project folders with standard subfolders.
- A student generates a repeated assignment structure from a list.

## Completion checks

- JSON and Excel examples create the expected hierarchy.
- Invalid names and parent references are caught before creation.
- Dry-run mode creates no files.
- Existing files are not overwritten silently.
- All created, skipped, and failed paths appear in the report.
