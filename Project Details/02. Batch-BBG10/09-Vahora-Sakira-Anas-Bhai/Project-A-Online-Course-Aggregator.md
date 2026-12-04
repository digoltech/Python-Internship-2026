# Project A: Online Course Aggregator

## Student and project

- **Student:** Vahora Sakira Anas Bhai
- **Enrollment id:** 2024015067
- **Project type:** Web scraping and web application

## Purpose and expected result

The application collects course listings from a small set of supported sources and presents course titles, categories, durations, prices, and source links in one searchable place. Each item should show when it was checked because course availability and prices can change.

## Main features

- Collect listings from configured public pages or feeds.
- Extract title, provider, category, duration, price text, and course URL.
- Normalize records and remove duplicates from repeated checks.
- Search and filter by category, duration, price, or provider.
- Show the source and last-checked time for each course.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Collects, normalizes, stores, and serves course data. |
| `requests` | Retrieves supported public pages with timeouts. |
| `BeautifulSoup` (`beautifulsoup4`) | Parses supported HTML layouts. |
| `Flask` | Provides the course search and filter interface. |
| `sqlite3` | Optional local storage for listings and check history. |
| `datetime` | Records when data was checked and displays freshness. |

Use source-specific parsers because course sites have different layouts. Follow each source's terms and request limits. Treat price as source text when currency or discounts cannot be confidently normalized. The aggregator helps users discover courses; users should confirm details on the provider's page.

## Documentation details

List supported course sources and fields, explain refresh frequency and filters, and show how to open the original course listing. Document stale or unavailable pages, currency handling, and deduplication rules. Include local setup and Flask run instructions.

## Flows

### Collect and browse courses

```mermaid
flowchart TD
    A[Load supported source list] --> B[Fetch each public course page]
    B --> C[Parse course details]
    C --> D[Normalize categories and duration]
    D --> E[Save source link and checked time]
    E --> F[Show searchable course catalog]
    F --> G[Filter or open a course]
```

### Handle changes in a source

```mermaid
flowchart TD
    A[Refresh a source] --> B{Page fetched successfully?}
    B -->|No| C[Keep prior records and show source error]
    B -->|Yes| D{Expected course fields found?}
    D -->|No| E[Flag parser for review]
    D -->|Yes| F[Update course records]
    F --> G[Update checked time]
    C --> H[Show freshness status]
    E --> H
    G --> H
```

## Use cases

- A learner searches supported providers by topic.
- A user compares course duration and listed price.
- An advisor shares a source-linked list of course options.

## Completion checks

- Course results show provider, source link, and checked time.
- Failed or changed pages do not silently erase previous data.
- Price and duration are not guessed when source values are unclear.
- Search and filters return matching listings.
- Collection uses only documented supported sources.
