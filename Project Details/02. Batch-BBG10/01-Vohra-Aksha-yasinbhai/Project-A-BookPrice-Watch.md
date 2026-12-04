# Project A: BookPrice Watch

## Student and project

- **Student:** Vohra Aksha yasinbhai
- **Enrollment id:** 2404350333
- **Project type:** Python data automation

## Purpose and expected result

BookPrice Watch checks book prices on the educational site `books.toscrape.com`, saves a dated record to CSV, and alerts the user when a selected book's price falls below a target. The first run establishes the current price; later runs compare new prices with that saved history.

## Main features

- Select a book by its page link or title.
- Fetch and parse the current price at a user-configured interval, such as once daily.
- Save date, book title, price, currency, and source URL to CSV.
- Compare the current price with a target and send an alert when it is below the target.
- Report missing books, page errors, and price parsing problems.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Runs the page check, comparison, CSV history, and alert logic. |
| `requests` | Retrieves the book page with a timeout. |
| `BeautifulSoup` (`beautifulsoup4`) | Parses the page to find the book title and price. |
| `pandas` | Optional convenient reading and analysis of price history; the standard `csv` module is sufficient for basic logging. |
| `schedule` or `APScheduler` | Optional recurring daily checks. A scheduled job runs only while its process or scheduler service is active. |
| `csv`, `datetime`, `logging` | Python standard-library tools for price records, timestamps, and logs. |
| `smtplib` or a messaging API | Optional alert delivery, configured by the user. |

Use the site's published educational pages and a modest check frequency. Store the target price and alert preferences in a configuration file that does not contain passwords. Parse the price as a number and keep the currency alongside it.

## Documentation details

Document how to select a book, set a target, run a manual check, and start or stop daily monitoring. Explain CSV columns, alert setup, schedule behavior, and what happens if the site is unavailable. The project is inspired by the common price-tracker behavior of sending an email when a price reaches a configured `alert_price`; explain that the source page remains authoritative.

## Flows

### Daily price check

```mermaid
flowchart TD
    A[Load saved book and target] --> B[Fetch book page]
    B --> C[Extract title and price]
    C --> D{Price parsed?}
    D -->|No| E[Log parsing or network problem]
    D -->|Yes| F[Append dated price to CSV]
    F --> G{Price below target?}
    G -->|Yes| H[Send price alert]
    G -->|No| I[Record check complete]
```

### First run and later runs

```mermaid
flowchart TD
    A[Start price monitor] --> B{Price history exists?}
    B -->|No| C[Save current price as baseline]
    B -->|Yes| D[Compare current price with previous record]
    C --> E[Wait for next scheduled check]
    D --> F[Update history and evaluate target]
    F --> E
```

## Use cases

- A reader tracks a book and gets a notification below a chosen price.
- A student compares a book's recorded prices over several days.
- A user exports price history to CSV for a simple chart.

## Completion checks

- The saved price and currency match the displayed source page.
- The first run does not send an incorrect price-drop alert.
- A failed page fetch does not add a fake zero price.
- Daily checks append records without replacing earlier history.
- Alerts are sent only when the configured target condition is met.
