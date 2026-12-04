# Project A: PDF Table to Excel

## Student and project

- **Student:** Mo.Arsh Imransha Diwan
- **Enrollment number:** 2024008379
- **Project type:** Python document conversion

## Purpose and expected result

The program finds tables in a text-based PDF, lets the user review the extracted rows, and exports selected tables to an Excel workbook. PDF layouts vary, so a preview and page-by-page selection help the user catch extraction mistakes before using the data.

## Main features

- Select a PDF and choose the pages to inspect.
- Detect tables and show a preview of the extracted cells.
- Let the user select tables and optionally adjust row/column boundaries.
- Export each selected table to a worksheet in an `.xlsx` file.
- Report pages with no detected table and explain extraction limitations.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates PDF reading, table extraction, preview, and export. |
| `pdfplumber` | Finds and extracts tables and text from text-based PDF pages. |
| `pandas` | Converts extracted rows into data frames for inspection and cleanup. |
| `openpyxl` | Writes Excel worksheets and applies basic formatting. |
| `pathlib` | Manages PDF input and workbook output paths. |
| `tkinter` or `Streamlit` | Optional simple user interface for file selection and preview. |

Scanned PDFs are images and may not contain extractable text. Mark such pages clearly; OCR/table recognition can be considered a separate future feature. Do not silently drop repeated header rows or blank cells unless the cleanup rule is visible and reversible.

## Documentation details

Document supported PDF types, page selection, table preview, worksheet naming, and output location. Include a sample PDF and expected workbook. Explain how to review merged cells, repeated headings, and multi-page tables. State that users must verify financial or official data against the PDF.

## Flows

### Extract and export tables

```mermaid
flowchart TD
    A[Choose PDF] --> B[Select pages]
    B --> C[Detect tables on each page]
    C --> D[Preview extracted rows]
    D --> E{Select tables to export}
    E --> F[Create worksheet for each table]
    F --> G[Save Excel workbook]
```

### Handle pages without a table

```mermaid
flowchart TD
    A[Inspect PDF page] --> B{Text and table structure detected?}
    B -->|Yes| C[Show extracted table preview]
    B -->|No| D[Mark page as no table or scanned]
    C --> E[User reviews cell boundaries]
    D --> F[Explain limitation and continue]
    E --> G[Export selected data]
    F --> G
```

## Use cases

- An accountant converts a text-based statement table to Excel.
- A student reuses a table from a research report.
- An office worker collects tabular information from several PDF pages.

## Completion checks

- Extracted columns and rows match a known sample PDF.
- Each output worksheet has a clear name and source page reference.
- Pages with no detectable table are reported.
- The source PDF is never modified.
- The user can preview data before exporting.
