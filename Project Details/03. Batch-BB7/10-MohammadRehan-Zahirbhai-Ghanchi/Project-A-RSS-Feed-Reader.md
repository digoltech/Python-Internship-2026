# Project A: RSS Feed Reader

## Student and project

- **Student:** MohammadRehan Zahirbhai Ghanchi
- **Enrollment number:** 2410040424
- **Project type:** Feed reader

## Purpose and expected result

The reader combines articles from several RSS or Atom feeds into one searchable dashboard. Users can add feed addresses, refresh them, search titles, and open the original article. It focuses on reading and organizing feed entries, while the News Aggregator project focuses more on collecting and categorizing news sources.

## Main features

- Add, validate, rename, and remove feed addresses.
- Refresh selected feeds and show source health.
- Display title, source, published date, and article link.
- Search titles and filter by feed or date.
- Optionally save read/unread state and bookmark entries.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Fetches feeds, stores entries, and powers search. |
| `feedparser` | Parses RSS and Atom feed formats. |
| `requests` | Retrieves feed content with timeouts and conditional requests where supported. |
| `Flask` | Optional web dashboard for feed management and article search. |
| `sqlite3` | Stores feeds, entries, and read/bookmark state locally. |
| `datetime` | Sorts entries and displays publication times. |

Feeds may contain missing dates, duplicate items, or invalid XML. Use a stable item identifier such as a feed GUID or link, and fall back carefully when one is absent. Show publication time in a consistent timezone and retain the original feed URL.

## Documentation details

Explain how to add a feed, refresh it, search entries, mark read/unread, and remove a source. Document supported feed formats, storage location, refresh behavior, and errors such as invalid feeds or network timeouts. Explain that article content opens at its original source.

## Flows

### Add and read feeds

```mermaid
flowchart TD
    A[Enter feed URL] --> B[Validate address]
    B --> C[Fetch and parse feed]
    C --> D{Feed has valid entries?}
    D -->|No| E[Show feed error]
    D -->|Yes| F[Save feed and entries]
    F --> G[Search or filter entries]
    G --> H[Open selected article at source]
```

### Refresh saved feeds

```mermaid
flowchart TD
    A[Start refresh] --> B[Fetch each saved feed]
    B --> C{Feed request succeeded?}
    C -->|Yes| D[Update entries without duplicates]
    C -->|No| E[Keep existing entries and record error]
    D --> F[Update feed status]
    E --> F
    F --> G[Show combined reading list]
```

## Use cases

- A reader follows several publications in one place.
- A student searches feed headlines for a topic.
- A user bookmarks or marks articles as read.

## Completion checks

- Valid RSS and Atom feeds produce readable entries.
- Repeated refreshes do not create duplicate articles.
- Failed feeds do not erase previously saved entries.
- Search and source filters return the expected items.
- Article links open the original publisher.
