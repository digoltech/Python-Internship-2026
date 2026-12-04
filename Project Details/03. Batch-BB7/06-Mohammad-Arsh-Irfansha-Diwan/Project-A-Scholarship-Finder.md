# Project A: Scholarship Finder

## Student and project

- **Student:** Mohammad Arsh Irfansha Diwan
- **Enrollment number:** 24100040447
- **Project type:** Web data collection

## Purpose and expected result

The finder gathers scholarship notices from selected public sources and stores key information such as scholarship name, provider, eligibility, deadline, and application link. Users can search and filter the collected opportunities. Since eligibility and deadlines can change, every result should show its source and last-checked date.

## Main features

- Collect listings from approved public pages, RSS feeds, or official data sources.
- Extract name, provider, eligibility text, deadline, and application URL.
- Search by keyword and filter by deadline or broad eligibility category.
- Flag missing or unclear fields for manual review.
- Show source URL and collection time for each listing.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Runs collection, normalization, filtering, and updates. |
| `requests` | Fetches public source pages with timeouts. |
| `beautifulsoup4` | Parses HTML pages where collection is permitted. |
| `feedparser` | Reads scholarship announcements published through RSS or Atom. |
| `sqlite3` | Optional local database for listings and check history. |
| `Flask` | Optional web interface for searching and filtering opportunities. |
| `datetime` | Normalizes deadlines and marks expired listings. |

Start with a small, approved source list. Site layouts can change, so parsing rules need tests and a manual review path. The app should not claim a scholarship is suitable for a user unless its requirements have been checked.

## Documentation details

Document each data source and its update frequency. Explain how deadlines are interpreted, what eligibility information is available, how to report a stale listing, and how to visit the official application page. Clearly state that the tool is a discovery aid and users must confirm details with the provider.

## Flows

### Collect a scholarship listing

```mermaid
flowchart TD
    A[Choose approved sources] --> B[Fetch page or feed]
    B --> C[Extract listing fields]
    C --> D[Normalize dates and links]
    D --> E{Required details available?}
    E -->|Yes| F[Save listing with source and checked date]
    E -->|No| G[Mark listing for review]
    F --> H[Show in search results]
    G --> H
```

### Search and confirm an opportunity

```mermaid
flowchart TD
    A[Enter keyword or filter] --> B[Find matching listings]
    B --> C[Check deadline status]
    C --> D[Show eligibility and source]
    D --> E[User opens official listing]
    E --> F[User confirms latest requirements]
```

## Use cases

- A student searches for opportunities by subject or keyword.
- A user filters opportunities with upcoming deadlines.
- An advisor reviews source-linked listings with students.

## Completion checks

- Every listing includes its source and last-checked date.
- Expired or missing deadlines are clearly marked.
- Duplicate listings from multiple pages can be identified.
- Unclear eligibility is presented as unverified, not guessed.
- Users can open the official application information.
