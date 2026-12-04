# Project A: Website Performance Analyzer

## Student and project

- **Student:** Aasim salim bhai vahora
- **Enrollment number:** 2024001538
- **Project type:** Python website measurement tool

## Purpose and expected result

The analyzer measures basic loading information for a user-provided webpage. It can report HTTP response time and downloaded page size, and use a real browser to collect page and resource timing information. The goal is to help a site owner understand a single page load, not to stress-test a website.

## Main features

- Accept one webpage URL and validate that it uses HTTP or HTTPS.
- Measure request duration, response status, and response size.
- Optionally load the page in a browser and record resource timing details.
- Show a summary of slower resources and total page load information.
- Save a timestamped report and explain how measurements can vary.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates requests, measurements, and report generation. |
| `requests` | Retrieves a page and reports status, headers, and response body. |
| `time.perf_counter` | Standard-library high-resolution timer for elapsed duration. |
| `Playwright` for Python | Optional real-browser measurement of page and resource loading. |
| `beautifulsoup4` | Optional parsing of HTML to list referenced images, scripts, and stylesheets. |
| `json` and `csv` | Optional report export formats from the standard library. |

`requests` measures the server response and page body, but it does not execute JavaScript or load all browser resources. Use Playwright when resource timing and browser rendering are required. Run checks only for user-provided sites the user owns or is authorized to test. Use one request at a time, apply timeouts, and do not perform load or stress testing.

## Documentation details

Explain each metric, the difference between HTTP response time and full browser page load, and why results vary by network, cache, location, and device. Document URL requirements, timeouts, browser setup for Playwright, and report export. Include a note that a single run is not a definitive performance score.

## Flows

### Measure a page

```mermaid
flowchart TD
    A[Enter authorized webpage URL] --> B[Validate URL]
    B --> C[Start timer]
    C --> D[Request page or load browser]
    D --> E[Collect status size and timings]
    E --> F[Stop timer and calculate metrics]
    F --> G[Show summary and resource details]
    G --> H[Save report if requested]
```

### Handle an unavailable page

```mermaid
flowchart TD
    A[Start measurement] --> B{Request or browser load succeeded?}
    B -->|Yes| C[Calculate available metrics]
    B -->|No| D[Show timeout or connection error]
    C --> E{All resource timings available?}
    E -->|Yes| F[Show page and resource results]
    E -->|No| G[Show partial results and limitation]
    D --> H[Do not label unavailable metrics as zero]
```

## Use cases

- A developer checks response time for a page they maintain.
- A site owner compares a few measured page resources.
- A student learns the difference between server response and browser load time.

## Completion checks

- Invalid URLs and network timeouts produce clear errors.
- Response size and elapsed time are reported with correct units.
- The report distinguishes request-only metrics from browser timing.
- Partial browser timing is labelled as partial rather than treated as zero.
- The tool makes no repeated or high-volume requests by default.
