# Hackathon Finder

## Student and project

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Web scraping

## Purpose and expected result

The finder gathers upcoming hackathons from a small list of supported public sources. It records event name, organizer, dates, registration deadline, eligibility, and the original event link. Users can search and filter events, while checking the source page for the latest rules before registering.

## Main features

- Collect event listings from public pages or feeds.
- Extract dates, deadline, eligibility, location or online status, and source link.
- Mark events as upcoming, closing soon, expired, or needing date review.
- Search and filter by topic, format, location, or eligibility.
- Show the last-checked time and report source errors.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Collects, normalizes, and filters event listings. |
| `requests` | Retrieves supported public pages with timeouts. |
| `BeautifulSoup` (`beautifulsoup4`) | Parses event details from HTML. |
| `pandas` | Optional cleanup, deduplication, and CSV export. |
| `datetime` | Parses event dates, deadlines, and time zones. |
| `Flask` | Optional dashboard for browsing and searching events. |

Event pages can express dates in different formats and time zones. Preserve the source text if parsing is uncertain, and do not label an event as open when its deadline could not be determined. Follow the sources' terms and request limits; keep the source URL with every result.

## Documentation details

List supported sources, refresh behavior, date and timezone handling, and available filters. Explain that eligibility details may be incomplete and must be confirmed on the organizer's site. Include steps to report stale listings and setup instructions if a web dashboard is included.

## Flows

### Collect and display hackathons

```mermaid
flowchart TD
    A[Load supported event sources] --> B[Fetch public listings]
    B --> C[Extract event fields]
    C --> D[Normalize dates and links]
    D --> E{Deadline is clear?}
    E -->|Yes| F[Classify event status]
    E -->|No| G[Mark deadline for review]
    F --> H[Show searchable event list]
    G --> H
```

### Review event eligibility

```mermaid
flowchart TD
    A[Select an event] --> B[Show extracted eligibility]
    B --> C[Show source and checked time]
    C --> D[User opens organizer page]
    D --> E[Confirm current rules and deadline]
    E --> F[Save or dismiss event]
```

## Use cases

- A student finds events with upcoming registration deadlines.
- A team filters hackathons by online or in-person format.
- An organizer or advisor shares source-linked event information.

## Completion checks

- Each event includes an organizer/source link and last-checked date.
- Ambiguous deadlines are marked for review instead of guessed.
- Expired events are separated from upcoming ones.
- A failed source does not silently delete previously collected events.
- Users are directed to verify eligibility and deadlines with the organizer.
