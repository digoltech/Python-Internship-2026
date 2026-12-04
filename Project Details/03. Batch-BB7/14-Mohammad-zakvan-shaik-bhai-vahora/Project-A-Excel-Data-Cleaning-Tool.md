# Project A: Excel Data Cleaning Tool

## Student and project

- **Student:** Mohammad zakvan shaik bhai vahora
- **Enrollment number:** 2404350296
- **Project type:** Python data processing

## Purpose and expected result

The tool helps users clean spreadsheet data by finding duplicate rows, identifying missing values, and standardizing selected fields. It should preview proposed changes before saving a cleaned copy. The input workbook remains unchanged.

## Main features

- Load a selected Excel workbook and worksheet.
- Report empty cells, duplicate rows, and inconsistent text values.
- Let the user choose rules, such as trimming spaces or standardizing case.
- Preview how the rules affect a sample of rows.
- Save a cleaned workbook and a separate summary of changes.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates workbook loading, cleaning rules, validation, and output. |
| `pandas` | Finds missing values and duplicates and applies tabular transformations. |
| `openpyxl` | Reads and writes Excel workbook sheets and preserves supported workbook structures. |
| `pathlib` | Manages source and output paths. |
| `tkinter` or `argparse` | Optional file picker or command-line options. |
| `logging` | Optional processing log. |

Keep a clear difference between detecting a problem and changing a value. Do not guess missing values by default. Allow the user to select rules and record what was changed, removed, or left unresolved. Complex formulas, macros, and formatting may not be preserved by every read/write workflow; document what the tool supports.

## Documentation details

Provide a sample workbook, supported rules, preview instructions, and output examples. Explain duplicate-row behavior, how missing values are reported, and which formatting or workbook features are preserved. State that the tool saves a new output file and creates a cleaning summary for review.

## Flows

### Clean a workbook

```mermaid
flowchart TD
    A[Choose workbook and sheet] --> B[Inspect columns and values]
    B --> C[Show missing and duplicate summary]
    C --> D[Choose cleaning rules]
    D --> E[Preview proposed changes]
    E --> F{Approve changes?}
    F -->|No| D
    F -->|Yes| G[Create cleaned copy]
    G --> H[Save change summary]
```

### Apply a rule safely

```mermaid
flowchart TD
    A[Check cell or row] --> B{Rule selected for this issue?}
    B -->|No| C[Keep original and flag issue]
    B -->|Yes| D{Can rule be applied without guessing?}
    D -->|No| C
    D -->|Yes| E[Apply transformation]
    E --> F[Record before and after values]
```

## Use cases

- An analyst removes exact duplicate records before reporting.
- An office worker trims extra spaces from names and labels.
- A student reviews missing-value counts before analysis.

## Completion checks

- A preview is shown before the cleaned copy is written.
- Duplicate and missing-value counts are correct on a sample workbook.
- Unselected or uncertain values are not silently changed.
- The source workbook remains unchanged.
- The change summary records applied and skipped rules.
