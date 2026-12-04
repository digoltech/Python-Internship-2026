# Project A: Excel Report Automation

## Student and project

- **Student:** MohammadZaid AbdulAziz BombayWala
- **Enrollment number:** 2410040450
- **Project type:** Python automation

## Purpose and expected result

This program reads a raw Excel workbook, checks and summarizes its data, calculates useful statistics, and produces a clean report. The output should be easy to review and should not overwrite the original workbook.

## Main features

- Load a selected `.xlsx` workbook and let the user choose a worksheet.
- Check column names, data types, and missing values.
- Calculate useful summaries such as totals, averages, minimums, maximums, and counts.
- Create a formatted Excel report with a summary and source-data notes.
- Report invalid rows and export a separate cleaned or rejected-row list when needed.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Runs the data checks, calculations, and report creation. |
| `pandas` | Loads tabular data, filters rows, handles missing values, and calculates summaries. |
| `openpyxl` | Reads and writes Excel workbooks and applies workbook formatting. |
| `pathlib` | Handles selected input and output file paths. |
| `argparse` or `tkinter` | Optional command-line settings or simple file-picker interface. |

Use `pandas` for analysis and `openpyxl` for workbook-specific formatting. Define the expected columns and calculations for the chosen dataset instead of assuming every workbook has the same layout.

## Documentation details

Document accepted workbook formats, required columns, worksheet selection, supported statistics, and report layout. Include a small sample workbook and example output. Explain how missing or invalid values are handled, where reports are saved, and how to interpret warnings. Make it clear that the program creates a new report and leaves the source file untouched.

## Flows

### Create a report

```mermaid
flowchart TD
    A[Choose Excel workbook] --> B[Select worksheet]
    B --> C[Check required columns]
    C --> D{Data usable?}
    D -->|No| E[Show validation problems]
    D -->|Yes| F[Clean values for analysis]
    F --> G[Calculate requested statistics]
    G --> H[Create formatted report]
    H --> I[Save new workbook]
```

### Handle a data issue

```mermaid
flowchart TD
    A[Read a cell] --> B{Value is valid?}
    B -->|Yes| C[Include in calculation]
    B -->|No| D[Mark missing or invalid]
    D --> E{Configured rule exists?}
    E -->|Yes| F[Apply documented rule]
    E -->|No| G[Exclude and add warning]
    C --> H[Summarize results]
    F --> H
    G --> H
```

## Use cases

- A teacher summarizes student marks by subject.
- A small business totals monthly sales by product.
- An office worker creates a consistent report from repeated spreadsheets.

## Completion checks

- Required columns are checked before calculations start.
- Statistics match a manually checked small sample.
- The original workbook is not modified.
- Invalid rows and missing-value handling appear in the report.
- The output workbook opens and has readable headings and number formats.
