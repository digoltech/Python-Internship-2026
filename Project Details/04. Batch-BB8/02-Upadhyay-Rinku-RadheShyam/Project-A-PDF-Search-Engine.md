# Project A: PDF Search Engine

## Student and project

- **Student:** Upadhyay Rinku RadheShyam
- **Enrollment number:** 2310041270
- **Project type:** Python web application

## Purpose and expected result

The application indexes a selected collection of PDFs and lets the user search for a word or phrase across them. Each result shows the document, matching page number, and a short text preview. A user can open the matching PDF page to read the full context.

## Main features

- Select a folder or upload PDFs to index.
- Extract text one page at a time and record document details.
- Search all indexed pages and show relevant matches.
- Display document name, page number, and a short snippet.
- Re-index changed files and report PDFs that contain no selectable text.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates PDF processing, indexing, search, and web routes. |
| `PyMuPDF` (`fitz`) | Extracts text from PDF pages and retains page numbers. |
| `Flask` | Provides the search form, result page, and document routes. |
| `sqlite3` | Optional local storage for document/page text; SQLite FTS5 can support full-text search when available. |
| `pathlib` | Finds selected PDF files and tracks their paths. |
| HTML and CSS | Render the search interface and results. |

Scanned image-only PDFs usually have no selectable text, so this version should identify them as unsearchable rather than implying the file contains no matches. OCR can be added later with a separate OCR engine. Keep the web server local unless access controls are deliberately added.

## Documentation details

Describe how to add a folder, build or refresh the index, search, interpret snippets, and open a result. Document supported PDFs, password-protected-file handling, and scanned-document limitations. Explain where the index is stored and how to remove a document. Include local setup and start/stop instructions for Flask.

## Flows

### Index and search documents

```mermaid
flowchart TD
    A[Choose PDF files] --> B[Extract text page by page]
    B --> C{Selectable text found?}
    C -->|Yes| D[Save page text in index]
    C -->|No| E[Mark PDF as scanned or unreadable]
    D --> F[Enter search phrase]
    F --> G[Search indexed pages]
    G --> H[Show document page and snippet]
```

### Open a search result

```mermaid
flowchart TD
    A[Select a matching result] --> B[Resolve document path]
    B --> C{Document still available?}
    C -->|No| D[Show missing-file message]
    C -->|Yes| E[Open PDF at matching page]
    E --> F[User reviews full context]
```

## Use cases

- A student searches lecture PDFs for a topic.
- An office worker finds a phrase in stored reference documents.
- A researcher opens a result directly at the matching page.

## Completion checks

- Results show the correct document and page.
- Refreshing the index does not duplicate entries.
- Scanned or password-protected PDFs have clear status messages.
- Search terms and snippets are safely displayed by the web app.
- Files outside the selected collection are not indexed.
