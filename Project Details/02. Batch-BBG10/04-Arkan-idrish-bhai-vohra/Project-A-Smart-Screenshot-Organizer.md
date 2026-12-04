# Project A: Smart Screenshot Organizer

## Student and project

- **Student:** Arkan idrish bhai vohra
- **Enrollment id:** 2024015046
- **Project type:** Desktop automation

## Purpose and expected result

The program watches a selected screenshots folder, reads text visible in each new screenshot, and uses that text to suggest a meaningful filename and category. It should show the proposed change or use a preview mode so a user can correct OCR mistakes before files are moved or renamed.

## Main features

- Monitor a selected folder for new image files.
- Wait until a screenshot file is fully written before reading it.
- Use OCR text and simple rules to suggest a category and filename.
- Move or rename files only according to the user's selected mode.
- Keep a log and use a safe fallback name when no useful text is found.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates file monitoring, OCR, naming, and reporting. |
| `watchdog` | Detects new files in the selected folder. |
| `pytesseract` | Calls the Tesseract OCR engine to read text from screenshots. |
| Tesseract OCR | External OCR engine that must be installed separately. |
| `Pillow` | Opens images and optionally improves contrast or resizes them for OCR. |
| `pathlib`, `shutil`, `datetime` | Standard-library tools for paths, moving files, and date-based fallback names. |

OCR may read text incorrectly or find no text. Begin with a preview or confirmation mode. Sanitize OCR text before using it as a filename, remove invalid path characters, limit filename length, and never allow recognized text to create folders outside the selected destination.

## Documentation details

Document folder selection, supported image formats, Tesseract installation, category rules, preview and auto-apply modes, and conflict handling. Explain where files are moved and how to undo an action using the log. Include examples where OCR may fail, such as blurry images or screenshots with very small text.

## Flows

### Watch and organize a screenshot

```mermaid
flowchart TD
    A[Start folder watcher] --> B[Detect new image]
    B --> C[Wait until file is stable]
    C --> D[Run OCR]
    D --> E[Clean and classify recognized text]
    E --> F[Show proposed name and category]
    F --> G{User approves?}
    G -->|Yes| H[Rename or move file]
    G -->|No| I[Keep original and record review]
    H --> A
    I --> A
```

### OCR fallback and filename collision

```mermaid
flowchart TD
    A[Read screenshot text] --> B{Useful text found?}
    B -->|No| C[Use date and sequence fallback name]
    B -->|Yes| D[Remove unsafe filename characters]
    C --> E[Check destination name]
    D --> E
    E --> F{Name already exists?}
    F -->|Yes| G[Add unique suffix]
    F -->|No| H[Use proposed name]
    G --> I[Apply selected action]
    H --> I
```

## Use cases

- A user sorts screenshots of receipts, error messages, or notes.
- A student groups screenshots by recognized topic.
- An office worker renames evidence images with readable labels.

## Completion checks

- The watcher does not process a file before it is fully written.
- OCR errors use a safe fallback and are reported.
- Filenames cannot escape the selected folder.
- Existing screenshots are not overwritten.
- Preview mode makes no changes until the user confirms.
