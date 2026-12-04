# Project A: Bulk Certificate Generator

## Student and project

- **Student:** Arkan Harun bhai Vahora
- **Enrollment number:** Not provided in the allocation list
- **Project type:** Python automation

## Purpose and expected result

The program reads each person's details from an Excel workbook, places those details on a certificate template, and creates a separate certificate for every valid row. It should let the user preview a sample certificate, validate the input, and save output files without changing the original template or spreadsheet.

## Main features

- Load an `.xlsx` workbook and identify required columns such as name and course.
- Select a certificate image and configure text positions and fonts.
- Preview one personalized certificate before creating the full batch.
- Generate one output image per valid row with safe, unique filenames.
- Report rows skipped due to missing or invalid information.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates input validation, text placement, and batch output. |
| `openpyxl` | Reads names and other certificate details from an Excel workbook. |
| `Pillow` (`PIL`) | Opens the template, draws text, and saves certificates as images. |
| `pathlib` | Handles workbook, template, font, and output locations. |
| `datetime` | Optional validation and formatting for date fields. |

Use a suitable font file and configure positions based on the template dimensions. Clean names before using them in filenames, and avoid overwriting existing certificates. If PDF output is required, define and test it separately; the initial version can produce PNG or JPEG files.

## Documentation details

Include a sample Excel layout, required column names, template size guidance, font setup, and instructions to preview and generate certificates. Explain output naming and collision handling. Document how invalid rows are reported and note that certificates may contain personal information that should be stored appropriately.

## Flows

### Generate a certificate batch

```mermaid
flowchart TD
    A[Choose Excel workbook] --> B[Choose certificate template]
    B --> C[Validate required columns]
    C --> D{Input valid?}
    D -->|No| E[Show missing fields]
    D -->|Yes| F[Preview one certificate]
    F --> G{Approve layout?}
    G -->|No| H[Adjust font or text positions]
    H --> F
    G -->|Yes| I[Generate certificates for valid rows]
    I --> J[Save files and batch report]
```

### Validate and name each output

```mermaid
flowchart TD
    A[Read a spreadsheet row] --> B{Required values present?}
    B -->|No| C[Record row warning]
    B -->|Yes| D[Render certificate]
    D --> E[Create safe filename]
    E --> F{File already exists?}
    F -->|Yes| G[Choose a unique filename]
    F -->|No| H[Save certificate]
    G --> H
    H --> I[Record result]
```

## Use cases

- A teacher prepares certificates for a class.
- A training organizer creates completion awards from a roster.
- An event team personalizes participation certificates.

## Completion checks

- Missing required columns are reported before generation.
- Preview and batch output use the same layout settings.
- Invalid rows are reported and do not stop valid rows from processing.
- Existing output files are not silently overwritten.
- The number of saved certificates matches the number of valid rows.
