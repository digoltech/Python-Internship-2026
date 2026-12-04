# Project A: GitHub Repository Analyzer

## Student and project

- **Student:** Samad Shabirbhai Kureshi
- **Enrollment number:** 2410040515
- **Project type:** GitHub API client

## Purpose and expected result

The analyzer accepts a public GitHub repository address and displays repository statistics such as description, primary languages, stars, forks, issues, and contributors. It should use GitHub's documented API rather than scraping repository pages and should display when the data was collected.

## Main features

- Accept and validate an `owner/repository` name or GitHub URL.
- Retrieve repository details and language totals from the GitHub API.
- Show open issues and contributor information when available.
- Display API errors, unavailable data, and rate-limit status clearly.
- Optionally compare several repositories using the same statistics.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Validates input, calls API endpoints, and summarizes responses. |
| `requests` | Sends HTTP requests to the GitHub REST API. |
| `json` | Python standard library for working with API response data. |
| `Flask` | Optional web page for entering repositories and viewing charts. |
| `sqlite3` | Optional cache to reduce repeated API calls. |
| Environment variables | Optional storage for a personal access token; never place tokens in source code. |

Public repository details can often be fetched without authentication, but rate limits apply. If a token is used, request only the required access, store it outside the repository, and do not expose it in browser responses or logs. Contributor lists may be paginated or incomplete for large repositories.

## Documentation details

Document accepted repository input, the meaning of each metric, API limits, and data freshness. Explain that stars and issue counts change over time and that contributor data may be partial. Include setup instructions and a safe token configuration option if authenticated requests are supported.

## Flows

### Analyze repository

```mermaid
flowchart TD
    A[Enter repository URL or owner and name] --> B[Validate repository identifier]
    B --> C[Request repository details]
    C --> D[Request languages and contributors]
    D --> E[Combine API responses]
    E --> F[Calculate summary]
    F --> G[Display metrics and checked time]
```

### API error handling

```mermaid
flowchart TD
    A[Send API request] --> B{HTTP response}
    B -->|Success| C[Parse response data]
    B -->|Not found| D[Ask user to check repository]
    B -->|Rate limited| E[Show reset guidance]
    B -->|Network or server error| F[Show temporary failure]
    C --> G[Render available metrics]
```

## Use cases

- A student reviews public statistics for a repository.
- A maintainer compares activity across several projects.
- A user checks language distribution before exploring a codebase.

## Completion checks

- Invalid and nonexistent repositories receive useful messages.
- Language data is displayed as returned by the API.
- Rate limits and incomplete contributor results are explained.
- API tokens, if any, are not committed or exposed.
- The displayed data includes a collection time.
