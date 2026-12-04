# Project A: Bulk Image Watermark Tool

## Student and project

- **Student:** Arfil AbdulKaiyum Malek
- **Enrollment number:** 2410150103
- **Project type:** Image processing

## Purpose and expected result

The tool applies a chosen text or logo watermark to many images in one batch. Users can adjust position, opacity, size, and margins, preview the result, and save watermarked copies to a separate output folder. Original images should remain unchanged.

## Main features

- Select multiple supported image files or a source folder.
- Choose text or logo watermark and configure position and appearance.
- Preview a sample image before processing the full batch.
- Preserve image dimensions and supported formats where possible.
- Report successful files, skipped files, and processing errors.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Runs batch selection, watermark rendering, and reporting. |
| `Pillow` (`PIL`) | Opens, composites, resizes, and saves images and transparent overlays. |
| `pathlib` | Handles input, logo, and output paths. |
| `argparse` or `tkinter` | Optional command-line configuration or a simple desktop UI. |
| `logging` | Optional record of batch outcomes. |

For text watermarks, use a configurable font and size relative to image dimensions. For a logo, preserve transparency and scale it without stretching. Convert images to a compatible color mode before compositing. Do not overwrite the source files; create a distinct output directory.

## Documentation details

Explain supported formats, text and logo setup, position and opacity controls, preview, output naming, and how errors are reported. Include examples of watermark placement. Note that image metadata may not be preserved by every save operation and document whether metadata is retained or removed.

## Flows

### Configure and process a batch

```mermaid
flowchart TD
    A[Choose images] --> B[Choose text or logo]
    B --> C[Set position opacity and size]
    C --> D[Preview one image]
    D --> E{Approve preview?}
    E -->|No| C
    E -->|Yes| F[Process each selected image]
    F --> G[Save copies to output folder]
    G --> H[Show batch report]
```

### Skip an unsupported image

```mermaid
flowchart TD
    A[Open next image] --> B{Image can be opened?}
    B -->|No| C[Record unsupported or damaged file]
    B -->|Yes| D[Apply watermark overlay]
    D --> E{Output saved?}
    E -->|Yes| F[Record success]
    E -->|No| G[Record save error]
    C --> H[Continue with next image]
    F --> H
    G --> H
```

## Use cases

- A photographer adds a logo to a batch of preview images.
- A small business adds a text label to product photos.
- A student labels images for a presentation or portfolio.

## Completion checks

- Preview and final output use the same watermark settings.
- Transparent logos remain transparent and are not distorted.
- Source images remain unchanged.
- Existing output files are not silently overwritten.
- A failed file is reported while the rest of the batch continues.
