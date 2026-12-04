# Project A: Website Screenshot to PDF

## Student and project

- **Student:** Suhan Imranbhai Vahora
- **Enrollment id:** 2410040978
- **Project type:** Chrome extension with optional local Python service

## Purpose and expected result

The extension captures the visible part of a webpage and creates a downloadable PDF. Users can choose a page size and orientation, preview the capture, and save it. A first version should clearly state whether it captures only the visible viewport or supports scrolling captures for longer pages.

## Main features

- Capture the active tab after the user starts the action.
- Preview the screenshot and let the user cancel or retry.
- Choose page size, orientation, and fit behavior.
- Convert the captured image to PDF and download it.
- Show a clear message if browser permissions or page restrictions prevent capture.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| HTML, CSS, and JavaScript | Provide extension controls and request capture. |
| Chrome Extension APIs | Capture the visible tab and start the download, using required permissions. |
| Flask | Optional local service to receive the image from the extension. |
| Pillow | Optional Python processing for resizing, cropping, and preparing the image. |
| ReportLab | Optional Python library for creating a PDF with the selected page dimensions. |

Chrome extension code runs JavaScript, not Python. If Pillow and ReportLab are part of the implementation, the extension can send the captured image to a local Python service such as Flask. Otherwise, a JavaScript PDF library is an alternative. A visible-tab capture is not automatically a full-page screenshot; implement scrolling and stitching only as a separate feature.

## Documentation details

Explain capture scope, required extension permissions, page-size options, output quality, and how to save the PDF. Describe the optional local service setup and how the extension connects to it. State that protected browser pages may not be capturable and that captured pages may contain private information.

## Flows

### Capture and save a PDF

```mermaid
flowchart TD
    A[Open webpage] --> B[Click capture extension]
    B --> C[Capture visible tab]
    C --> D[Preview screenshot]
    D --> E{Keep capture?}
    E -->|No| F[Cancel or capture again]
    E -->|Yes| G[Choose page size and orientation]
    G --> H[Create PDF]
    H --> I[Download PDF]
```

### Python service flow

```mermaid
sequenceDiagram
    actor User
    participant Extension
    participant Browser as Active tab
    participant Service as Local Python service
    User->>Extension: Request screenshot
    Extension->>Browser: Capture visible content
    Browser-->>Extension: Return image data
    Extension->>Service: Send image and PDF settings
    Service->>Service: Prepare image and build PDF
    Service-->>Extension: Return PDF or an error
    Extension-->>User: Download PDF or show status
```

## Use cases

- A student saves a visible article section for offline reading.
- A user captures a confirmation page as a PDF record.
- A team saves a webpage view for a report.

## Completion checks

- The PDF opens and contains the captured image at the chosen size.
- The extension explains when only the visible viewport is captured.
- A failed service request does not report a successful download.
- The user can preview or cancel before saving.
- The extension does not attempt to capture restricted browser pages.
