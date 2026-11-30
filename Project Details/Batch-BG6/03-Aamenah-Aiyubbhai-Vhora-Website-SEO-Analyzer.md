# Website SEO Analyzer

## Student and project

- **Student:** Aamenah Aiyubbhai Vhora
- **SPU ID:** 2024008407
- **Project type:** Browser extension

## Project purpose

The analyzer checks the current webpage for a small set of basic search-engine and content-quality signals. It reports the page title, meta description, heading structure, images without useful alt text, and links that may be broken. It is an educational checker, not a guarantee of search ranking.

## Main features

1. Read the active page title, description, headings, images, and links.
2. Report missing title or description and identify empty heading levels or skipped structure for review.
3. Identify images with missing or blank `alt` text.
4. Optionally request each page link and show response results with a timeout.
5. Present findings as clear checks with a short explanation.

## Technology stack

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Display the extension panel and grouped findings. |
| JavaScript and browser extension APIs | Inspect the active tab and request permissions for link checks. |
| Python 3 | Optional local analysis service; Python is not executable inside the extension itself. |
| `beautifulsoup4` | Parse HTML sent to a Python service when analysis is performed server-side. |
| `requests` | Optional HTTP client for checking links, with timeouts and controlled redirects. |
| `urllib.parse` | Resolve relative links and compare URLs safely. |
| `Flask` | Optional local API between extension and Python. |

For a small first version, inspect the current DOM in the extension and use Python only if required by the course. Link checking must be optional or clearly indicated because it makes network requests to the linked sites. Limit the number of links, use timeouts, and do not claim a link is broken based on one ambiguous response.

## Report rules

Show separate outcomes such as **Pass**, **Review**, and **Could not check**. A page may block automated requests, require login, or load content dynamically; these cases should not be silently labelled broken. For each finding, include the element or URL that caused it and a simple recommendation.

## Project documentation to provide

Describe every check, what the result means, and what it does not mean. Document extension permissions, how to run an analysis, how link checking works, and how to interpret timeouts or restricted pages. Include an example report and explain that SEO depends on many factors beyond these checks.

## Flows

### Analyze current page

```mermaid
flowchart TD
    A[Open a webpage] --> B[Click Analyze]
    B --> C[Read title and meta description]
    C --> D[Inspect headings and image alt text]
    D --> E{Run link check?}
    E -->|Yes| F[Check a limited number of links]
    E -->|No| G[Skip network link checks]
    F --> H[Combine findings]
    G --> H
    H --> I[Show report and suggestions]
```

### Link result handling

```mermaid
flowchart TD
    A[Select a page link] --> B[Resolve relative URL]
    B --> C[Send request with a timeout]
    C --> D{Received a response?}
    D -->|Successful response| E[Mark link reachable]
    D -->|Not found response| F[Mark for review]
    D -->|Timeout or blocked| G[Mark could not check]
    E --> H[Add result to report]
    F --> H
    G --> H
```

## Use cases

- A site owner checks whether a page has a title and description.
- A content editor finds images that need descriptive alt text.
- A developer reviews heading order before publishing a page.
- A beginner checks a small set of links and investigates possible failures.

## Basic completion checks

- Missing title, description, and alt text are reported accurately.
- Empty pages and pages with no images still produce a valid report.
- Relative links are resolved against the page address.
- Timeouts, blocked pages, and unsuccessful responses are distinct outcomes.
- The report explains issues in plain language and avoids promising ranking results.
