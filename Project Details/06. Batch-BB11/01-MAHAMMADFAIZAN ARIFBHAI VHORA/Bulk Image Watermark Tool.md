# Project A: Bulk Image Watermark Tool

## Student and project

- **Student:** MAHAMMADFAIZAN ARIFBHAI VHORA
- **SPU ID:** 5083194
- **Project type:** Python image automation

## Project purpose

The program adds a customizable text or logo watermark to many images in one batch. Users choose the watermark, position, size, and opacity, preview the result, and save watermarked copies to an output folder. The source images remain unchanged.

## Main features

- Select several supported images or all images in a chosen folder.
- Choose a text watermark or a logo image with transparency.
- Set position, margin, scale, opacity, and optional text font.
- Preview a sample image before processing the entire batch.
- Save to a separate output folder with collision-safe filenames.
- Report completed, skipped, and failed images.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Main language for batch processing and configuration. |
| `Pillow` (`PIL`) | Opens, resizes, composites, and saves images and transparent watermark layers. |
| `pathlib` | Handles source images, logo/font paths, and output directories. |
| `argparse` or `tkinter` | Optional command-line settings or desktop file picker and preview. |
| `logging` | Optional record of files processed and errors. |

Keep the original image size by default. Scale a logo proportionally so it is not stretched. For text, use a configurable font and size related to the image dimensions. Convert images to a compatible color mode before compositing and choose output formats explicitly.

## Suggested workflow rules

- Preview one image using the exact settings planned for the batch.
- Never save over a source image.
- Handle existing output names with a suffix or a user-selected overwrite policy.
- Skip unsupported or damaged files with an explanation, then continue with other images.
- Document whether image metadata is retained or removed when saving.

## Project documentation details

The README should explain supported image formats, selecting files, choosing text/logo mode, adjusting watermark appearance, previewing, and selecting output. Include example results and collision behavior. Explain that a watermark does not guarantee protection from copying and that users should only process images they have permission to edit.

## Flows

### Configure and process a batch

```mermaid
flowchart TD
    A[Choose image files] --> B[Choose text or logo watermark]
    B --> C[Set position size and opacity]
    C --> D[Preview one output image]
    D --> E{Approve preview?}
    E -->|No| C
    E -->|Yes| F[Process each selected image]
    F --> G[Save copies in output folder]
    G --> H[Show batch summary]
```

### Handle a file conflict

```mermaid
flowchart TD
    A[Prepare output filename] --> B{Output already exists?}
    B -->|No| C[Save watermarked image]
    B -->|Yes| D[Create unique safe filename]
    D --> C
    C --> E{Image saved successfully?}
    E -->|Yes| F[Record success]
    E -->|No| G[Record error and continue]
```

## Use cases

- A photographer places a logo on a batch of preview images.
- A small business labels product photos with its name.
- A student prepares consistently watermarked portfolio images.

## Basic completion checks

- Preview and batch output use the same watermark settings.
- A transparent logo remains transparent and proportional.
- The source images are never overwritten.
- Existing output files are handled without silent data loss.
- The report lists each successful and failed image.
