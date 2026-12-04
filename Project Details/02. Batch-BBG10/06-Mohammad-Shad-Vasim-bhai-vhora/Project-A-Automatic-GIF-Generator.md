# Project A: Automatic GIF Generator

## Student and project

- **Student:** Mohammad Shad Vasim bhai vhora
- **Enrollment id:** 2024015083
- **Project type:** Media utility

## Purpose and expected result

The tool creates an animated GIF from a sequence of images or a selected time range in a video. Users choose frame rate, output size, and repeat behavior, then preview and save the result. The application should warn when settings may create a very large file.

## Main features

- Select images in order or select a video and time range.
- Choose frame rate, dimensions, and looping behavior.
- Preview the animation before exporting.
- Convert frames to a consistent size and color palette.
- Save the GIF and show output size and any conversion errors.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates frame selection, conversion, preview, and export. |
| `Pillow` (`PIL`) | Loads, resizes, converts, and saves GIFs from image frames. |
| `MoviePy` | Reads video clips and extracts frames from the selected interval. |
| FFmpeg | External video processing dependency used by MoviePy for many formats. |
| `pathlib` | Handles media input and output paths. |

For image sequences, sort filenames predictably and let users reorder frames. For video, validate that the selected start and end times are within the clip. GIFs can become large and have limited color support; resize or reduce frame rate only with the user's chosen settings.

## Documentation details

Explain accepted image/video formats, frame ordering, video time-range selection, frame rate, output size, loop settings, and FFmpeg setup. Include a short example workflow and note that GIF color and file size differ from the source video. Keep the original media unchanged.

## Flows

### Create a GIF from images or video

```mermaid
flowchart TD
    A[Choose image sequence or video] --> B[Set frame order or video range]
    B --> C[Choose frame rate and output size]
    C --> D[Preview animation]
    D --> E{Approve preview?}
    E -->|No| C
    E -->|Yes| F[Convert frames to GIF]
    F --> G[Save GIF and report file size]
```

### Video conversion error

```mermaid
flowchart TD
    A[Load selected video] --> B{Video can be read?}
    B -->|No| C[Show format or FFmpeg guidance]
    B -->|Yes| D{Time range valid?}
    D -->|No| E[Ask user to correct range]
    D -->|Yes| F[Extract frames]
    F --> G[Build and preview GIF]
```

## Use cases

- A user creates a short GIF from a video clip.
- A student combines screenshots into a simple animation.
- A social media editor prepares a small looping preview.

## Completion checks

- Frames appear in the intended order and timing.
- Invalid video ranges are rejected before conversion.
- Missing FFmpeg or unreadable files produce useful guidance.
- Output size is shown and large exports are identified.
- Source media is not changed.
