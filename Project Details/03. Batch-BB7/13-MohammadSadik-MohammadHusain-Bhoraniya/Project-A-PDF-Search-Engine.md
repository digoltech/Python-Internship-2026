# Project A: PDF Search Engine

## Student and project

- **Student:** MohammadSadik MohammadHusain Bhoraniya
- **Enrollment number:** 2410150132
- **Project type:** Python web application

## Purpose and expected result

The application indexes a selected collection of PDF documents and lets users search for words or phrases. Results show the document name, matching page number, and a short text preview. Selecting a result opens the PDF at the matching page where possible.

## Main features

- Add PDFs from a chosen folder and extract text page by page.
- Store extracted page text and document metadata in a local index.
- Search for a word or phrase across indexed documents.
- Display matching page numbers and a short context snippet.
- Re-index changed documents and report scanned PDFs with no selectable text.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Extracts text, indexes documents, and serves search requests. |
| `PyMuPDF` (`fitz`) | Reads PDF pages and extracts text with page numbers. |
| `Flask` | Provides a small web interface and search routes. |
| `sqlite3` | Stores document records and extracted page text; SQLite FTS5 can provide full-text search when available. |
| `pathlib` | Scans the chosen PDF folder and tracks document paths. |
| HTML and CSS | Render the search form and results page. |

Scanned image-only PDFs may have no extractable text; show this limitation instead of returning misleading empty results. OCR can be a future feature, but it requires a separate OCR engine. Limit indexed folders to locations the user selected and do not expose the app publicly without appropriate authentication and access controls.

## Documentation details

Explain folder selection, indexing and re-indexing, search syntax, snippets, page numbering, and limitations of image-only or password-protected PDFs. Include instructions to run and stop the Flask app locally and describe where the index database is stored. Explain how to remove a document from the index.

## Flows

### Index PDFs and search

```mermaid
flowchart TD
    A[Choose PDF folder] --> B[Find PDF documents]
    B --> C[Extract text page by page]
    C --> D[Save page text in search index]
    D --> E[Enter search phrase]
    E --> F[Search indexed pages]
    F --> G[Show document page and text preview]
```

### Handle an unreadable document

```mermaid
flowchart TD
    A[Open PDF] --> B{Can text be extracted?}
    B -->|Yes| C[Index each page]
    B -->|No| D[Mark as scanned or unreadable]
    C --> E[Report indexed page count]
    D --> F[Explain OCR is not available]
    E --> G[Finish indexing report]
    F --> G
```

## Use cases

- A student searches lecture PDFs for a concept.
- An office worker finds a clause across stored reference documents.
- A user opens a matching result at its page for review.

## Completion checks

- Search results point to the correct document and page.
- Re-indexing an unchanged file does not create duplicate records.
- Image-only PDFs are identified clearly.
- Files outside the selected folder are not indexed.
- Search input and result text are safely displayed by the web interface.
