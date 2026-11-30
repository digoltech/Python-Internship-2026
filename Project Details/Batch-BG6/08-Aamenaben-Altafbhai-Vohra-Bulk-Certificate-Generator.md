# Bulk Certificate Generator

## Student and project

- **Student:** Aamenaben Altafbhai Vohra
- **SPU ID:** 2024008415
- **Project type:** Python automation

## Project purpose

The program reads people and certificate details from an Excel workbook, places each person's information on a certificate template, and saves one personalized certificate per valid row. It should validate the workbook before generating files and report rows that could not be completed.

## Main features

1. Select an Excel workbook and a certificate image template.
2. Read configured columns such as name, course, and completion date.
3. Preview one certificate before generating the full batch.
4. Place text at configured positions and save one output per valid row.
5. Report missing data, invalid rows, and output-file errors.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Coordinates workbook reading, validation, rendering, and output. |
| `openpyxl` | Reads rows and column headings from `.xlsx` workbooks. |
| `Pillow` (`PIL`) | Opens the template, draws text, and saves certificate images. |
| `pathlib` | Handles template, workbook, font, and output paths. |
| `datetime` | Optional validation and formatting of date fields. |
| `argparse` or `tkinter` | Optional command-line settings or a simple file-selection interface. |

Use a known font file and configurable text positions. The template image should have sufficient resolution for printing. If the project supports only PNG/JPEG output, state that clearly. Pillow can save some image formats, but PDF output should only be included after verifying the output format and fonts are handled correctly.

## Input and output design

The workbook should have a header row with documented column names, for example `Name`, `Course`, and `Date`. The user chooses which columns map to the template fields. Trim whitespace, reject empty required names, and safely clean names used in filenames. Save certificates in a chosen output folder, with unique filenames to avoid overwriting previous outputs.

## Project documentation to provide

Provide a sample workbook layout, template image size guidance, required font setup, field-position configuration, and output-folder instructions. Explain how to preview and generate certificates, how invalid rows are reported, and how to rerun a batch without overwriting existing files. Include a sample output and note that generated personal information should be stored responsibly.

## Flows

### Generate a batch

```mermaid
flowchart TD
    A[Choose Excel workbook] --> B[Choose certificate template]
    B --> C[Check required columns]
    C --> D{Workbook valid?}
    D -->|No| E[Show workbook problems]
    D -->|Yes| F[Preview one certificate]
    F --> G{User approves preview?}
    G -->|No| H[Adjust field positions or font]
    H --> F
    G -->|Yes| I[Render certificates for valid rows]
    I --> J[Save files and batch report]
```

### Validate each row

```mermaid
flowchart TD
    A[Read spreadsheet row] --> B{Required values present?}
    B -->|No| C[Record row warning and skip]
    B -->|Yes| D[Clean output filename]
    D --> E{Filename already exists?}
    E -->|Yes| F[Create unique safe filename]
    E -->|No| G[Use requested filename]
    F --> H[Render and save certificate]
    G --> H
```

## Use cases

- A training provider creates completion certificates for a class.
- A school creates participation certificates from a roster.
- An event organizer personalizes certificates with attendee names.
- An administrator previews design placement before producing a batch.

## Basic completion checks

- Missing required columns are detected before processing starts.
- Empty or invalid rows are listed in the batch report.
- A preview and generated certificate show text in the expected positions.
- Duplicate names do not overwrite previous output files.
- The output count matches the number of valid input rows.
