# Project A: PDF Search Engine / File Search Engine

## Student and project

- **Student:** Mohammad Shaan Salimbhai Vahora
- **SPU ID:** 12401020801045
- **Project type:** Python document search web application

## Project purpose

The application searches for words or phrases across multiple PDF documents in a folder and shows matching pages with a short text preview. It also lets users find a document by its file name. Users choose the folder to index, search the saved index, and open the original PDF to verify the result.

The first version focuses on PDFs and their file names. It does not claim to search inside every type of file. Support for Word documents or other formats can be added later with separate parsers.

## Main features

- Let the user select or configure a folder containing PDFs.
- Extract searchable text from each PDF page and record its page number.
- Index document names and paths so files can also be found by name.
- Search full text and show matching document, page, and text snippet.
- Re-index new or changed PDFs without duplicating old index records.
- Identify scanned, encrypted, missing, or unreadable PDFs.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Main language for indexing, searching, and serving results. |
| `PyMuPDF` (`fitz`) | Extracts text page by page from PDFs and provides page references. |
| `Flask` | Provides a local web interface for indexing and searching documents. |
| `sqlite3` | Python standard-library database for document metadata and extracted page text. |
| SQLite FTS5 | Optional full-text index for efficient keyword search when available in the SQLite build. |
| `pathlib` | Scans the user-selected directory and checks file paths and modification times. |
| HTML and CSS | Render the search form, results, and indexing status. |

A scanned PDF may contain only images and no selectable text. Report that clearly; OCR is an optional future feature and requires a separate OCR engine. Limit indexing to the folder the user chose. Keep the Flask service local for a single-user student project unless authentication and safe deployment are explicitly added.

## Suggested index fields

- PDF file name and path.
- File size and last modified time.
- Extracted text per page and page number.
- Index time and document status.
- Search term and matching snippet at query time.

When a file's modification time or size changes, re-index it. When a file has been removed, mark or remove its index entry according to the documented behavior.

## Project documentation details

Document how to choose the PDF folder, start Flask, build or refresh the index, search by content or file name, and open a match. Explain page numbering, snippet behavior, and limitations for scanned, encrypted, or protected files. State where the local index is stored and how to remove indexed documents. Include setup steps for PyMuPDF and note that search results should be checked in the source PDF.

## Flows

### Index a document folder

```mermaid
flowchart TD
    A[Choose PDF folder] --> B[Find PDF files]
    B --> C[Read file name and metadata]
    C --> D[Extract text from each page with PyMuPDF]
    D --> E{Searchable text found?}
    E -->|Yes| F[Store page text and page numbers]
    E -->|No| G[Mark scanned or unreadable]
    F --> H[Update local search index]
    G --> H
```

### Search content or file names

```mermaid
flowchart TD
    A[Enter keyword or phrase] --> B[Search file names and indexed page text]
    B --> C{Matches found?}
    C -->|No| D[Show no-results message]
    C -->|Yes| E[Group matches by PDF]
    E --> F[Show page number and text snippet]
    F --> G[Open original PDF for verification]
```

### Re-index changed documents

```mermaid
flowchart TD
    A[Start index refresh] --> B[Compare file path size and modified time]
    B --> C{File is new or changed?}
    C -->|No| D[Keep existing index entry]
    C -->|Yes| E[Extract pages and replace old entry]
    E --> F{Extraction succeeded?}
    F -->|Yes| G[Save updated searchable text]
    F -->|No| H[Record error and keep useful prior status]
    D --> I[Show indexing summary]
    G --> I
    H --> I
```

## Use cases

- A student searches lecture PDFs for a topic and opens the matching page.
- An office worker finds a document by its name or text inside it.
- A user searches a folder of manuals and reference documents.
- A researcher checks the source PDF to read the full context of a match.

## Basic completion checks

- Search results point to the correct PDF and page number.
- File-name search works even when a PDF has no extractable text.
- Scanned or encrypted files have clear status instead of false empty results.
- Changed PDFs are re-indexed without creating duplicate records.
- The application indexes only the folder selected by the user.
- Search input and extracted snippets are safely displayed by Flask.
