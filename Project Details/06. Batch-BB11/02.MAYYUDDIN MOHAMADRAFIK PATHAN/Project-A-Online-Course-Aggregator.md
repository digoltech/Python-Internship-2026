# Project A: Online Course Aggregator

## Student and project

- **Student:** MAYYUDDIN MOHAMADRAFIK PATHAN
- **SPU ID:** 5083244
- **Project type:** Python web scraping and data aggregation

## Project purpose

The application collects available online course details from a small set of supported public sources and presents them in one searchable list. A course entry can include its name, provider, duration, category, price, course URL, and the time it was last checked. Users can compare course information, then visit the original provider to confirm current details.

## Main features

- Collect listings from configured public course pages.
- Extract course title, provider, duration, category, price text, and source URL.
- Normalize and deduplicate listings across refreshes.
- Search by course name and filter by category, provider, duration, or price.
- Show the source and last-checked timestamp for each result.
- Report sources that are unavailable or whose page structure has changed.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Main language for retrieving pages, parsing listings, storing results, and serving searches. |
| `requests` | Makes HTTP requests with timeouts and a clearly configured user-agent. |
| `beautifulsoup4` (`bs4`) | Parses supported HTML pages and extracts course fields from page elements. |
| `sqlite3` | Python standard-library database for saved listings, source configuration, and check times. |
| `Flask` | Optional small web interface for search and filters. |
| `datetime` | Records when a course listing was collected and formats durations or dates when present. |
| `csv` | Optional standard-library export of course results. |

Use source-specific parsing rules because course websites structure their pages differently. Keep the original price text if currency or discounts cannot be confidently interpreted. Prefer an official feed or API if a supported provider offers one. Use a moderate refresh frequency, follow site usage rules, and do not bypass access restrictions.

## Suggested data fields

- Course title and provider.
- Category or subject.
- Duration as shown by the provider.
- Price text and currency when available.
- Course page URL.
- Source URL and last-checked time.
- Collection status or parsing warning.

## Project documentation details

The project README should explain supported sources, required Python packages, how to start the application, and how to add or remove a source. Document each extracted field, update frequency, deduplication rules, and filters. Explain that course details and pricing can change and users must confirm them on the provider's page. Include example search results and note any sources that require manual review.

## Flows

### Collect and browse courses

```mermaid
flowchart TD
    A[Load supported source list] --> B[Fetch public course pages]
    B --> C[Parse course details with BeautifulSoup]
    C --> D{Expected fields found?}
    D -->|No| E[Record source parsing warning]
    D -->|Yes| F[Normalize course record]
    F --> G[Deduplicate and save with source and checked time]
    G --> H[Show searchable course list]
    H --> I[Filter and open provider page]
```

### Refresh and handle changed listings

```mermaid
flowchart TD
    A[Start refresh] --> B[Request each configured source]
    B --> C{Request succeeded?}
    C -->|No| D[Keep previous results and log the error]
    C -->|Yes| E[Parse supported course cards]
    E --> F{Course structure recognized?}
    F -->|No| G[Flag parser for review]
    F -->|Yes| H[Update course records]
    H --> I[Update checked timestamp]
    D --> J[Show source status]
    G --> J
    I --> J
```

## Use cases

- A learner searches supported websites for a course in a chosen category.
- A user compares course durations and listed prices.
- A student exports a source-linked course list for planning.
- A mentor reviews when each listing was last checked.

## Basic completion checks

- A sample supported page produces the expected title, provider, and URL.
- Repeated refreshes do not create duplicate course records.
- Missing prices and durations are shown as unavailable, not guessed.
- A failed source does not erase its previous data.
- Every result links to the provider and shows its last-checked time.
- Search and filters return the expected matching records.
