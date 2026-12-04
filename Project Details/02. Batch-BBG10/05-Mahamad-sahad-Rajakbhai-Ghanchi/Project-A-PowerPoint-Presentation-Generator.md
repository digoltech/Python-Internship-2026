# Project A: PowerPoint Presentation Generator

## Student and project

- **Student:** Mahamad sahad Rajakbhai Ghanchi.
- **Enrollment id:** 2410040916
- **Project type:** Document automation

## Purpose and expected result

The program turns structured text or spreadsheet data into a PowerPoint presentation. It can create title, section, bullet, and simple summary slides using a selected template. The user should preview the result and be able to make changes before sharing it.

## Main features

- Read content from a documented JSON or Excel structure.
- Create slides from reusable layouts such as title, section, bullets, and summary.
- Apply a theme, font, and color choices consistently.
- Add simple charts or tables for suitable spreadsheet data.
- Save a `.pptx` file and report input rows that could not be used.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Reads input and creates presentation content. |
| `python-pptx` | Creates slides, text boxes, tables, images, and basic shapes. |
| `pandas` | Reads and summarizes tabular input data. |
| `openpyxl` | Optional support for reading Excel workbooks through pandas. |
| `pathlib` | Handles input, template, image, and output paths. |

Define content limits such as maximum bullet count and text length per slide. Long content should be split across slides or flagged instead of being clipped. `python-pptx` supports many common presentation tasks but not every advanced animation or PowerPoint feature.

## Documentation details

Include example input formats, required columns or keys, available slide layouts, template instructions, and output location. Document how charts are created and what happens when content is too long. Provide a sample presentation and a list of supported features.

## Flows

### Generate a presentation

```mermaid
flowchart TD
    A[Choose structured input] --> B[Validate fields and rows]
    B --> C{Input valid?}
    C -->|No| D[Show missing or invalid values]
    C -->|Yes| E[Choose theme and slide layouts]
    E --> F[Build slides]
    F --> G[Save PowerPoint file]
    G --> H[Open and review presentation]
```

### Handle long slide content

```mermaid
flowchart TD
    A[Prepare slide text] --> B{Fits configured limits?}
    B -->|Yes| C[Place text in layout]
    B -->|No| D{Can content be split?}
    D -->|Yes| E[Create continuation slides]
    D -->|No| F[Show content warning]
    C --> G[Render output slide]
    E --> G
```

## Use cases

- A teacher creates a lesson deck from an outline.
- A team creates monthly summary slides from spreadsheet data.
- A student generates a first presentation draft from structured notes.

## Completion checks

- The generated `.pptx` opens in a presentation application.
- Input headings and content appear on the intended slides.
- Overlong content is not silently clipped.
- Invalid rows are reported without stopping valid slide generation.
- The source workbook or JSON file remains unchanged.
