# Project A: CSV to Interactive Dashboard

## Student and project

- **Student:** Neelkumar Bakulbhai Suthar
- **Enrollment number:** 2410040459
- **Project type:** Python data dashboard

## Purpose and expected result

The application lets a user upload a CSV file and quickly explore its contents through summaries, charts, and filters. It should make the data easier to understand without requiring the user to write code. The original CSV is read only and is not changed.

## Main features

- Upload a CSV and show a small preview before analysis.
- Display the number of rows and columns, column names, and missing-value counts.
- Let the user select columns and choose a suitable chart.
- Add filters for categories, dates, or numeric ranges.
- Show basic summaries such as counts, totals, averages, minimums, and maximums.
- Report file or data problems in plain language.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Loads and analyzes the uploaded data. |
| `pandas` | Reads CSV files, inspects columns, filters rows, and calculates summaries. |
| `Streamlit` | Builds the upload form, interactive controls, dashboard, and charts. |
| `Plotly` or Streamlit charts | Optional interactive charts such as bar, line, and scatter plots. |
| `pathlib` | Optional support for local file paths when the app is run outside upload mode. |

Use the detected column types to offer relevant chart choices. For example, category plus number can be a bar chart, while date plus number can be a line chart. CSVs can use different encodings and separators; provide a clear error or a user-selectable option when the default read fails. Limit upload size for a local demo and avoid retaining uploaded files after the session unless the user chooses to save them.

## Documentation details

Explain how to start the Streamlit app, upload a CSV, select columns, apply filters, and interpret each summary. Include a small sample CSV and screenshots or examples of a dashboard. Document limitations such as dates or numbers stored as text, missing values, large files, and unsupported encodings. State whether uploads are kept only for the current session.

## Flows

### Upload and explore a CSV

```mermaid
flowchart TD
    A[Open dashboard] --> B[Upload CSV]
    B --> C[Read data and detect columns]
    C --> D{File readable?}
    D -->|No| E[Show format or encoding guidance]
    D -->|Yes| F[Preview rows and data summary]
    F --> G[Choose chart and filters]
    G --> H[Display interactive dashboard]
```

### Build a chart

```mermaid
flowchart TD
    A[Select chart type] --> B[Choose columns]
    B --> C{Columns suitable?}
    C -->|No| D[Explain valid column choices]
    D --> B
    C -->|Yes| E[Apply selected filters]
    E --> F[Create chart and summary]
    F --> G[Update dashboard]
```

## Use cases

- A student explores survey results without writing analysis code.
- A small business reviews sales by product or date.
- A team filters a CSV and shares a quick visual summary.

## Completion checks

- A valid CSV produces a preview and useful column summary.
- Filters change both the chart and its displayed summary.
- Empty, malformed, or unsupported files show a clear message.
- The uploaded source file is not modified.
- A sample dataset produces expected totals and chart values.
