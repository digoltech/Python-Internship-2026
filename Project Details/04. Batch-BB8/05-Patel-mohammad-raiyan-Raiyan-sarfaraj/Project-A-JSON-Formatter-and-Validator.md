# Project A: JSON Formatter and Validator

## Student and project

- **Student:** Patel mohammad raiyan Raiyan sarfaraj
- **Enrollment number:** 2024011332
- **Project type:** Python data utility

## Purpose and expected result

The tool helps users format JSON so it is easier to read, check whether it is valid, compare two JSON documents, and produce a compact version. It should preserve the JSON values and explain errors with a useful line and column when possible.

## Main features

- Accept pasted JSON or load a local `.json` file.
- Validate syntax and show a clear parse error.
- Pretty-print with configurable indentation or minify whitespace.
- Optionally validate data against a supplied JSON Schema.
- Compare two JSON values and show additions, removals, or changed values.
- Copy or save results without modifying the original input file.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Parses, validates, formats, and compares JSON data. |
| `json` | Standard-library parser and serializer for syntax validation and formatting. |
| `jsonschema` | Optional third-party library for checking values against a JSON Schema. |
| `difflib` | Standard-library helper for a readable text comparison. |
| `tkinter`, `Flask`, or `Streamlit` | Optional interface; choose one based on the project scope. |
| `pathlib` | Reads and writes selected JSON files. |

Syntax validation and schema validation are different: valid JSON can still fail a schema. Keep those results separate. Treat duplicate object keys carefully because common parsers may retain only the last value; document whether duplicate-key detection is supported.

## Documentation details

Explain how to paste or open JSON, choose indentation, minify, compare files, and provide a schema. Include examples of valid and invalid input and explain line/column errors. Document file handling and clarify that sensitive JSON should be processed locally and not sent to an unapproved server.

## Flows

### Format and validate JSON

```mermaid
flowchart TD
    A[Paste or open JSON] --> B[Parse JSON text]
    B --> C{Syntax valid?}
    C -->|No| D[Show line and column error]
    C -->|Yes| E{Schema provided?}
    E -->|Yes| F[Validate against schema]
    E -->|No| G[Skip schema check]
    F --> H[Show validation result]
    G --> H
    H --> I[Pretty-print or minify]
```

### Compare two documents

```mermaid
flowchart TD
    A[Load first JSON] --> C[Parse both documents]
    B[Load second JSON] --> C
    C --> D{Both valid?}
    D -->|No| E[Show error for invalid document]
    D -->|Yes| F[Compare parsed values]
    F --> G[Show added removed and changed values]
    G --> H[Copy or save comparison]
```

## Use cases

- A developer formats a configuration file for review.
- A user checks whether a JSON response follows a schema.
- A tester compares two JSON outputs.
- A student minifies JSON before transferring it to another tool.

## Completion checks

- Valid JSON round-trips without changing its values.
- Invalid JSON reports a useful location and reason.
- Schema errors are distinct from syntax errors.
- Compare results identify changed paths accurately.
- The original input file remains unchanged.
