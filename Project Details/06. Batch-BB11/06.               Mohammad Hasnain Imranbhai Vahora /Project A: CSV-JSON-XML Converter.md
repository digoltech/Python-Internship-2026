# Project A: CSV-JSON-XML Converter

## Student and project

- **Student:**: Mohammad Hasnain Imranbhai Vahora
- **Enrollment number:** 12401020801047
- **Project type:** Python data conversion

## Purpose and expected result

The converter reads a structured data file and writes the same records in another supported format: CSV, JSON, or XML. It should preserve the records as accurately as possible, explain format differences, and report when a structure cannot be represented directly in the chosen output.

## Main features

- Choose an input file and detect or select CSV, JSON, or XML.
- Preview a sample of the parsed records.
- Select the desired output format and relevant options.
- Convert and save a new output file.
- Report invalid syntax, missing headers, and unsupported structures.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates parsing, normalized records, and conversion. |
| `csv` | Standard-library reader and writer for delimited text. |
| `json` | Standard-library parser and serializer for JSON. |
| `xml.etree.ElementTree` | Standard-library XML parser and builder. |
| `pathlib` | Handles selected input and output paths. |
| `pandas` | Optional for tabular CSV processing, but not required for simple conversions. |

Use a shared internal representation for simple tabular records, such as a list of dictionaries. CSV values are text, so converting between CSV and JSON can change or require explicit handling of numbers, booleans, and empty values. XML needs a defined mapping for repeated elements and attributes; document the chosen rules rather than assuming every XML structure is a table.

## Documentation details

Provide supported examples for each input/output pair, explain delimiter and encoding options for CSV, and document how JSON arrays/objects map to rows and how XML tags map to fields. Include sample files and note that complex nested structures may not round-trip perfectly through CSV.

## Flows

### Convert between supported formats

```mermaid
flowchart TD
    A[Choose input file] --> B[Select or detect input format]
    B --> C[Parse into internal records]
    C --> D{Input valid and supported?}
    D -->|No| E[Show parsing error]
    D -->|Yes| F[Preview parsed data]
    F --> G[Choose output format]
    G --> H[Convert and save new file]
```

### Validate conversion limits

```mermaid
flowchart TD
    A[Choose output format] --> B{Can structure map cleanly?}
    B -->|Yes| C[Apply documented field mapping]
    B -->|No| D[Show structure warning]
    D --> E{User wants to continue?}
    E -->|No| F[Cancel conversion]
    E -->|Yes| G[Use selected flattening rules]
    C --> H[Write output]
    G --> H
```

## Use cases

- A developer converts API JSON records to CSV for spreadsheet review.
- A user converts a simple CSV list to JSON for another program.
- A student converts XML records to a tabular format for analysis.

## Completion checks

- Valid sample files convert to the expected records.
- Invalid files show parse errors without creating a misleading output.
- CSV data types and XML flattening behavior are explained.
- Output files use a new path and do not overwrite input by default.
- Supported conversions are tested in both directions where practical.
