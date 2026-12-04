# Project A: Excel to Web Form Automation

## Student and project

- **Student:** Aman Riyajuddin Ansari
- **Enrollment number:** 2410040306
- **Project type:** Authorized browser automation

## Purpose and expected result

This program reads rows from an Excel workbook and enters the selected values into a web form that the user is authorized to access. It should show the mapped fields, validate each record, and ask for confirmation before submitting information. It is not intended to bypass access controls or automate forms without permission.

## Main features

- Read rows and column headings from an `.xlsx` workbook.
- Map spreadsheet columns to fields in a known form.
- Open the approved site and fill one record at a time.
- Validate required values and show a preview before submission.
- Record success or failure for each row so the user can safely resume.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates workbook reading, validation, browser actions, and logging. |
| `openpyxl` | Reads the workbook and row values. |
| `Playwright` for Python | Automates the browser and interacts with approved form fields. |
| `pathlib` and `logging` | Manage file paths and keep an operation log. |
| `python-dotenv` | Optional local configuration; secrets must not be committed to source control. |

Use stable selectors and wait for page elements to become ready. Keep credentials out of the workbook and code; prefer a user-managed login session. Follow the form site's rules, request limits, and terms. Do not bypass CAPTCHA, multi-factor checks, access restrictions, or anti-bot controls.

## Documentation details

Explain the expected Excel columns, field mapping, supported form, login requirements, preview and confirmation steps, and the per-row result log. Document how to pause or stop a run and how to avoid duplicate submissions after a failure. Include a test mode that fills but does not submit where practical.

## Flows

### Read, fill, and submit an approved record

```mermaid
flowchart TD
    A[Choose workbook] --> B[Validate columns and rows]
    B --> C[Open approved website]
    C --> D[User signs in if required]
    D --> E[Fill form from one row]
    E --> F[Preview entered values]
    F --> G{User confirms submission?}
    G -->|No| H[Skip or edit record]
    G -->|Yes| I[Submit form]
    I --> J[Record result]
```

### Recover from an uncertain submission

```mermaid
flowchart TD
    A[Submission attempt] --> B{Confirmation received?}
    B -->|Yes| C[Mark row complete]
    B -->|No| D[Stop automatic retries]
    D --> E[Ask user to check the website]
    E --> F{Was the record submitted?}
    F -->|Yes| C
    F -->|No| G[Retry only after user approval]
```

## Use cases

- An employee enters an approved batch of records into an internal form.
- A team transfers a controlled spreadsheet list into a permitted portal.
- A user saves time on repeated form fields while reviewing each submission.

## Completion checks

- Incorrect column mappings are detected before browser entry.
- The program does not submit without the required confirmation.
- A timeout does not trigger an unsafe repeated submission.
- The log identifies completed, skipped, and uncertain rows.
- The automation operates only on the approved site and account.
