# Project A: College Information Scraper

## Student and project

- **Student:** Rizwan Rafiqbhai Solanki
- **Enrollment number:** 2410049502
- **Project type:** Public web data collection

## Purpose and expected result

The scraper collects selected public college information, such as courses, published fee details, and admission information. It organizes the records so a user can compare colleges and follow a link to the original source. Because fees and admissions can change, the tool must show where and when each item was found.

## Main features

- Collect information from a documented list of public college pages.
- Extract college name, course, fee text, admission notes, and source URL.
- Normalize records for search and comparison while preserving original text.
- Record a collection timestamp and mark potentially stale information.
- Allow users to report a changed page or incorrect extraction.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Runs collection, parsing, and record normalization. |
| `requests` | Fetches public pages using timeouts and a reasonable request rate. |
| `beautifulsoup4` | Parses HTML pages and extracts configured fields. |
| `pandas` | Optional filtering and export of comparison tables. |
| `sqlite3` | Optional local storage for college records and source checks. |
| `Flask` | Optional search and comparison page. |
| `datetime` | Tracks when data was checked. |

Page structures vary. Start with a small number of permitted sources and write source-specific parsing rules. If a page requires JavaScript, prefer a public API or published data source rather than attempting to bypass controls. Keep the source wording for fee details when a numeric value cannot be reliably extracted.

## Documentation details

List source pages and the fields collected from each. Explain how to add a supported source, how often data is refreshed, and how to verify fee and admission details. Include a notice that the data is for discovery only and the college's official site is the final authority.

## Flows

### Collect college information

```mermaid
flowchart TD
    A[Choose configured college source] --> B[Fetch public page]
    B --> C[Parse course and admission sections]
    C --> D[Extract fee and source text]
    D --> E[Normalize and timestamp record]
    E --> F[Save information]
    F --> G[Show searchable college details]
```

### Check uncertain or changed data

```mermaid
flowchart TD
    A[Read stored record] --> B{Source checked recently?}
    B -->|Yes| C[Show data with checked date]
    B -->|No| D[Refresh configured source]
    D --> E{Expected page structure found?}
    E -->|Yes| F[Update record and timestamp]
    E -->|No| G[Keep old record and flag for review]
    F --> H[Link to official college page]
    G --> H
```

## Use cases

- A student compares course offerings at selected colleges.
- A family checks published admission dates and fee details.
- An advisor shares source-linked information for further verification.

## Completion checks

- Every record has an official source URL and checked date.
- Unclear fee text is preserved rather than guessed into a number.
- A changed page is flagged instead of silently producing empty data.
- Requests are limited to public, permitted sources.
- The interface directs users to confirm current details with the college.
