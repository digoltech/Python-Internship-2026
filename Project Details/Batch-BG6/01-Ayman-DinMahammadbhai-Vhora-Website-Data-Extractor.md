# Website Data Extractor

## Student and project

- **Student:** Ayman DinMahammadbhai Vhora
- **SPU ID:** 2024008411
- **Project type:** Browser extension

## Project purpose

This tool collects useful information from the webpage currently open in the browser. It can gather page headings, links, image addresses, and HTML table contents, then save the selected information as CSV or JSON. The user chooses what to collect and can check the result before downloading it.

## Main features

1. Read the active tab after the user clicks the extension.
2. Show counts and previews for headings, links, images, and tables.
3. Let the user select data categories and an export format.
4. Create a file with a clear name and report whether it was saved.

## Technology stack

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Build the extension popup and preview screens. |
| JavaScript and browser extension APIs | Read the active tab, collect page content, and start a browser download. |
| Python 3 | Optional local processing service if Python must handle parsing and file creation. Python does not run inside a normal browser extension. |
| `beautifulsoup4` | Optional Python service library for parsing HTML received from the extension. |
| `csv` and `json` | Python standard-library modules for writing CSV and JSON output. |
| `Flask` | Optional local HTTP service between the extension and Python. It is not required if the extension performs extraction and export itself. |

For a Python-backed version, the extension content script should collect only the page data needed and send it to a local service. Do not send the whole page unless necessary. The service should validate the request and return the generated file or structured data.

## Suggested components and data

- **Popup:** collection options, export-format choice, and status messages.
- **Content script:** reads headings, links, image `src`/`alt` values, and table rows from the active page.
- **Optional Python service:** validates and formats the submitted data.
- **Export record:** page URL, page title, collection time, and selected categories.
- **Output:** CSV files for spreadsheet-friendly rows or JSON for nested table and page data.

Resolve relative links against the page URL. Skip empty values where appropriate, and identify links that do not have a usable address. A page may contain no tables or images; show an empty result rather than treating that as a failure.

## Project documentation to provide

Document browser installation and permissions, the extraction steps, each collected field, CSV/JSON output examples, and how to select a save location. Explain that only the active page is read after the user starts extraction. Include troubleshooting for restricted pages, pages that have not finished loading, missing data, and download failures. If a Python service is included, document how to start and stop it and how the extension connects to it.

## Flows

### Main extraction and export flow

```mermaid
flowchart TD
    A[Open a webpage] --> B[Click the extension]
    B --> C[Choose data categories]
    C --> D[Read page headings links images and tables]
    D --> E[Preview collected information]
    E --> F{Choose export format}
    F -->|CSV| G[Create CSV]
    F -->|JSON| H[Create JSON]
    G --> I[Download the file]
    H --> I
```

### Python-backed request flow

```mermaid
sequenceDiagram
    actor User
    participant Extension
    participant Page as Active page
    participant Service as Local Python service
    User->>Extension: Start extraction
    Extension->>Page: Read selected page data
    Page-->>Extension: Return structured data
    Extension->>Service: Send data and requested format
    Service->>Service: Validate and create export
    Service-->>Extension: Return file or error
    Extension-->>User: Download file or show problem
```

## Use cases

- A student collects page headings and links for a research outline.
- A user saves a webpage table as CSV to review in a spreadsheet.
- A content editor collects image addresses and alt text while auditing a page.
- A researcher exports selected page data as JSON for another tool.

## Basic completion checks

- A page with headings, links, images, and tables produces the expected records.
- Relative URLs become full URLs.
- CSV and JSON output can be opened and contain the selected categories.
- Empty categories and restricted pages produce clear messages.
- A failed download is reported without saying the export succeeded.
