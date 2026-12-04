# Project A: News Aggregator

## Student and project

- **Student:** Sefil Sohilbhai Vahora
- **Enrollment number:** 2410040517
- **Project type:** Web data collection

## Purpose and expected result

The aggregator collects recent headlines from a selected set of news websites or RSS feeds, organizes them into categories, and presents them in one place. Each item should show its source and link so readers can visit the original article. The project should summarize metadata, not republish full articles.

## Main features

- Maintain a documented list of RSS feeds or permitted news sources.
- Collect headline, link, publication time, and source name.
- Categorize items using feed categories or simple configurable keywords.
- Remove repeated items and show when each source was last updated.
- Let users filter by category and open the original article.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Collects, normalizes, categorizes, and serves feed items. |
| `feedparser` | Reads RSS and Atom feeds. |
| `requests` | Retrieves permitted web pages or feeds with timeouts. |
| `beautifulsoup4` | Parses selected pages when a feed is unavailable and site rules allow it. |
| `Flask` | Optional simple web interface for browsing headlines. |
| `sqlite3` | Optional storage for items, sources, and last-fetch times. |

Prefer RSS feeds because they are designed for distribution. If collecting from webpages, check each site's terms and robots guidance, use a reasonable request interval, and identify the source. Do not copy article text beyond what is needed to show a headline and short permitted description.

## Documentation details

List supported sources, refresh behavior, category rules, and what metadata is stored. Explain how to add or remove a source and what happens if one source is unavailable. Provide a clear source link for every item and note that categories are estimates.

## Flows

### Collect and display current headlines

```mermaid
flowchart TD
    A[Load configured sources] --> B[Fetch each RSS feed]
    B --> C[Parse headline and metadata]
    C --> D[Normalize links and dates]
    D --> E[Remove duplicate items]
    E --> F[Assign categories]
    F --> G[Show sorted headline list]
```

### Source failure

```mermaid
flowchart TD
    A[Request a source] --> B{Response received?}
    B -->|Yes| C[Parse feed items]
    B -->|No| D[Record source error]
    C --> E{Feed format valid?}
    E -->|Yes| F[Update items and fetch time]
    E -->|No| D
    D --> G[Keep other source results available]
    F --> H[Show source status]
    G --> H
```

## Use cases

- A reader scans headlines from several selected news sources.
- A student filters headlines by topic for research.
- A user finds the original article through its source link.

## Completion checks

- Feed entries keep their title, source, link, and available publication time.
- Duplicate articles are not repeatedly shown.
- A failed feed does not prevent other sources from loading.
- The application displays source and fetch status.
- It links to original articles instead of presenting copied full stories.
