# Project A: Website Contact Information Extractor

## Student and project

- **Student:** Vahora Rumana Juber Bhai
- **Enrollment id:** 2024015040
- **Project type:** Authorized public-data extraction

## Purpose and expected result

The tool collects business contact details that are publicly listed on websites the user is authorized to inspect. It can find email addresses, phone numbers, and contact-page links and export the results for review. It should collect only relevant public business information and respect site rules.

## Main features

- Accept a user-provided website or a small approved list of pages.
- Find visible email addresses, phone numbers, and contact-page links.
- Normalize whitespace and remove duplicate results.
- Keep the page URL where each item was found.
- Preview results and export selected records to CSV.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates page retrieval, extraction, cleanup, and export. |
| `requests` | Retrieves permitted public pages with timeouts and a clear user-agent. |
| `BeautifulSoup` (`beautifulsoup4`) | Parses HTML and extracts visible text and links. |
| `re` | Finds likely email and phone patterns in text. |
| `pandas` | Optional cleanup, deduplication, and CSV export. |
| `urllib.parse` | Resolves relative contact links against the source URL. |

Use a small domain allow-list and a low request rate. Do not bypass login pages, CAPTCHA, or access restrictions. Do not collect personal details unrelated to the business contact purpose. Pattern matches are guesses and must be reviewed; phone formats vary by country.

## Documentation details

Document supported page inputs, which fields are extracted, how relative links are handled, and how to review/export results. Explain site permission and request-rate expectations, limitations of JavaScript-rendered pages, and how to handle false matches. Include source URLs in every exported record.

## Flows

### Extract contacts from an approved page

```mermaid
flowchart TD
    A[Enter authorized website URL] --> B[Check URL and allowed domain]
    B --> C[Fetch page with timeout]
    C --> D[Parse visible page text and links]
    D --> E[Find likely emails and phone numbers]
    E --> F[Normalize and remove duplicates]
    F --> G[Show values with source URLs]
    G --> H[User reviews and exports CSV]
```

### Page or result review

```mermaid
flowchart TD
    A[Fetch selected page] --> B{Page available?}
    B -->|No| C[Report access or network issue]
    B -->|Yes| D{Contact patterns found?}
    D -->|No| E[Show no results and explain limitations]
    D -->|Yes| F[Mark matches as unverified]
    F --> G[User removes false matches]
    G --> H[Export approved records]
```

## Use cases

- A user gathers public contact channels for a small business directory.
- A researcher collects contact-page links from approved organizations.
- An office worker exports reviewed business contacts to CSV.

## Completion checks

- Each extracted value includes its source page.
- Repeated values are deduplicated without hiding different sources.
- Unavailable pages and empty results are clearly reported.
- The tool does not crawl outside its approved scope.
- Users review matches before export.
