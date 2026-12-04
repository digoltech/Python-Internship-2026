# Project A: Business Card Scanner

## Student and project

- **Student:** MitKumar Jitendrabhai Makwana
- **Enrollment number:** 2410040445
- **Project type:** Image processing and OCR

## Purpose and expected result

The scanner reads a business-card image and tries to extract contact details such as name, company, phone number, email, and website. Since OCR can make mistakes, users should review and correct the extracted fields before saving or exporting them to CSV.

## Main features

- Load an image from a file and preview it.
- Improve readability with image resizing, grayscale conversion, and thresholding.
- Run OCR and show the recognized text.
- Identify likely email addresses, phone numbers, and web addresses.
- Let the user correct the result and export approved contacts as CSV.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates image preparation, OCR, validation, and export. |
| `OpenCV` (`cv2`) | Reads and preprocesses images, such as resizing and thresholding. |
| `pytesseract` | Calls the installed Tesseract OCR engine to recognize text. |
| Tesseract OCR | External OCR engine that must be installed separately. |
| `Pillow` | Optional image preview and format conversion. |
| `csv` and `re` | Standard-library tools for CSV output and basic contact-pattern matching. |

OCR results depend on image quality, orientation, font, and language. Preprocessing can improve results but does not guarantee accuracy. Avoid automatically treating a detected string as a confirmed phone number or email; keep a user review step.

## Documentation details

Document supported image formats, image quality recommendations, Tesseract installation and language setup, and the review/edit workflow. Explain where exported contacts are stored and how to delete temporary images or records. Include a privacy notice because business cards contain personal contact information.

## Flows

### Scan and export a card

```mermaid
flowchart TD
    A[Choose card image] --> B[Preview image]
    B --> C[Correct orientation and contrast]
    C --> D[Run OCR]
    D --> E[Extract likely contact fields]
    E --> F[User reviews and edits fields]
    F --> G{Save contact?}
    G -->|Yes| H[Append approved fields to CSV]
    G -->|No| I[Discard result]
```

### OCR engine problem

```mermaid
flowchart TD
    A[Start OCR] --> B{Tesseract available?}
    B -->|No| C[Show installation guidance]
    B -->|Yes| D[Recognize text]
    D --> E{Useful text found?}
    E -->|Yes| F[Show text and proposed fields]
    E -->|No| G[Ask for clearer or rotated image]
    F --> H[User confirms data]
```

## Use cases

- A user digitizes a small set of business cards.
- A sales team creates a reviewed contact CSV.
- An organizer saves event contacts after checking OCR output.

## Completion checks

- The program reports when Tesseract is missing or misconfigured.
- OCR text remains editable before export.
- Invalid or missing fields are not silently invented.
- CSV values are escaped correctly and existing data is preserved.
- Temporary contact images are handled according to the documented privacy choice.
