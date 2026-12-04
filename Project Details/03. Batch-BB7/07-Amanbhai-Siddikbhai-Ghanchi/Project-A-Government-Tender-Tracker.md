# Project A: Government Tender Tracker

## Student and project

- **Student:** Amanbhai Siddikbhai Ghanchi
- **Enrollment number:** 2024010568
- **Project type:** Public web data collection

## Purpose and expected result

The tracker collects publicly available tender notices from selected official portals. It organizes tender title, department, location, publication date, deadline, and source link so a user can search and review opportunities. It is a tracking aid and does not replace the official tender notice.

## Main features

- Read listings from approved government portals or official feeds.
- Extract title, department, tender reference, dates, and source link.
- Filter by department, keyword, location, or closing date.
- Mark notices as open, closing soon, closed, or needing date review.
- Keep the original source link and collection timestamp.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Collects, normalizes, stores, and filters tender listings. |
| `requests` | Retrieves public pages or APIs with timeouts and controlled retries. |
| `beautifulsoup4` | Parses public HTML listings when permitted by the portal. |
| `feedparser` | Optional reader for official RSS/Atom feeds. |
| `sqlite3` | Optional local storage and filtering. |
| `Flask` | Optional dashboard to search listings. |
| `datetime` | Parses and compares tender dates. |

Use official APIs or feeds if available. Follow portal usage rules, rate limits, and access restrictions. Do not attempt to bypass logins, CAPTCHA, or technical controls. Date formats may differ, so preserve the source text when parsing is uncertain.

## Documentation details

List the portals included, data fields collected, refresh schedule, and known limitations. Explain that users must verify every deadline, amendment, and eligibility rule on the official portal. Include source links and last-checked timestamps in the interface and exported reports.

## Flows

### Collect and classify notices

```mermaid
flowchart TD
    A[Load official source list] --> B[Fetch public tender listings]
    B --> C[Extract tender fields]
    C --> D[Parse dates and normalize records]
    D --> E[Save source link and checked time]
    E --> F[Classify deadline status]
    F --> G[Show searchable tender list]
```

### Review a deadline

```mermaid
flowchart TD
    A[Select tender] --> B[Read source deadline]
    B --> C{Date parsed with confidence?}
    C -->|Yes| D[Calculate open or closing status]
    C -->|No| E[Mark date for manual review]
    D --> F[Open official notice]
    E --> F
    F --> G[User verifies current details]
```

## Use cases

- A supplier searches public tenders by department.
- A user reviews notices with approaching deadlines.
- A team exports source-linked tender information for internal review.

## Completion checks

- Tender records retain their official source URL and reference number.
- Date parsing errors are visible and do not invent deadlines.
- Closed and upcoming notices are clearly distinguished.
- Source failures do not remove previously collected records silently.
- The interface reminds users to confirm changes on the official portal.
