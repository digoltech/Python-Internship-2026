# Project A: Website Change Detector

## Student and project

- **Student:** MahammadTavvab Firojbhai Vahora
- **Enrollment number:** 2410040425
- **Project type:** Python monitoring tool

## Purpose and expected result

The tool checks a user-selected webpage at a reasonable interval and notifies the user when a chosen part of the page changes. Users can monitor a whole page or, preferably, select a specific section such as a notice, price, or announcement. The first successful check becomes the baseline; it should not be reported as a change.

## Main features

- Add a webpage address and optionally a CSS selector for the content to watch.
- Fetch and normalize the selected text.
- Save a baseline snapshot and compare future snapshots.
- Notify the user when the monitored content changes.
- Show the last check time, current status, and a short before/after summary.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates checks, comparisons, storage, and notifications. |
| `requests` | Fetches pages with a timeout and a clear user-agent. |
| `beautifulsoup4` | Parses HTML and extracts the selected content. |
| `hashlib` | Creates a digest of normalized content to detect changes efficiently. |
| `schedule` or `APScheduler` | Optional scheduling for periodic checks. |
| `sqlite3` | Optional storage for monitored URLs, snapshots, and check history. |
| `smtplib` or a messaging API | Optional notifications, configured by the user. |

Normalize whitespace and ignore volatile content such as timestamps only when the user explicitly configures that behavior. If a selector no longer matches, report an extraction problem instead of treating an empty result as a genuine page change. Use conservative check intervals and monitor only public pages the user is allowed to access.

## Documentation details

Explain how to add a page, choose a section, set a check interval, and configure notifications. Document the baseline behavior, what counts as a change, how to pause or remove a monitor, and how failed requests or selector errors are shown. Include privacy and source-use notes. Never ask users to paste secrets into the project source.

## Flows

### Set a baseline and watch for updates

```mermaid
flowchart TD
    A[Add page and optional selector] --> B[Fetch page]
    B --> C[Extract and normalize selected content]
    C --> D[Save initial baseline]
    D --> E[Wait for next scheduled check]
    E --> F[Fetch and extract again]
    F --> G{Content changed?}
    G -->|No| H[Record unchanged check]
    G -->|Yes| I[Save new snapshot and notify user]
    H --> E
    I --> E
```

### Handle a failed check

```mermaid
flowchart TD
    A[Scheduled check] --> B{Page request succeeded?}
    B -->|No| C[Record network or access error]
    B -->|Yes| D{Selected content found?}
    D -->|No| E[Report selector or page-layout problem]
    D -->|Yes| F[Compare with prior snapshot]
    C --> G[Keep prior baseline]
    E --> G
    F --> H[Update baseline only after comparison]
```

## Use cases

- A user watches a public notice page for updates.
- A shopper checks when a listed product price changes.
- A student monitors an announcement page for new information.

## Completion checks

- The first check saves a baseline without sending a false alert.
- Unchanged content does not generate repeated notifications.
- A failed request or missing selector does not overwrite the baseline.
- Content comparison ignores only documented formatting changes.
- The app uses a reasonable interval and provides pause/delete controls.
