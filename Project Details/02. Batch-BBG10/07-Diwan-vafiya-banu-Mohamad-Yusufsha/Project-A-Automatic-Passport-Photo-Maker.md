# Project A: Automatic Passport Photo Maker

## Student and project

- **Student:** Diwan vafiya banu Mohamad Yusufsha
- **Enrollment id:** 2024008352
- **Project type:** Image utility

## Purpose and expected result

The application crops and resizes a user-selected photograph to dimensions chosen by the user. It should show a crop preview, preserve the original image, and export a ready-to-use copy. It does not decide whether a photo meets any country's official passport rules unless those rules are added and verified separately.

## Main features

- Load a photo from a local file.
- Choose output width, height, units, and resolution.
- Adjust crop position and preview the final framing.
- Optionally place multiple copies on a print sheet.
- Save the result to a new file without changing the source.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Coordinates image selection, cropping, resizing, and export. |
| `OpenCV` (`cv2`) | Optional image loading, crop calculations, and image processing. |
| `Pillow` (`PIL`) | Resizes, converts, previews, and saves images. |
| `pathlib` | Manages input and output paths. |
| `tkinter` or `Streamlit` | Optional interface for selecting dimensions and previewing the crop. |

The user supplies the required dimensions. Keep aspect ratio or crop to the requested aspect ratio based on the user's selection. Do not automatically stretch the image. Automatic face positioning or background removal can be considered optional later and must be reviewed by the user.

## Documentation details

Explain how to choose a photo, enter dimensions, adjust crop, set output resolution, and save the result. Include example sizes only when they are clearly labelled as examples, not official requirements. Explain supported image types, color handling, privacy of uploaded/local photos, and how to print the result.

## Flows

### Crop and save a photo

```mermaid
flowchart TD
    A[Choose photograph] --> B[Enter output dimensions]
    B --> C[Calculate crop area]
    C --> D[Show crop preview]
    D --> E{User approves framing?}
    E -->|No| F[Adjust crop position or size]
    F --> D
    E -->|Yes| G[Resize and export a copy]
```

### Validate requested dimensions

```mermaid
flowchart TD
    A[Enter width height and resolution] --> B{Values positive and supported?}
    B -->|No| C[Show dimension guidance]
    B -->|Yes| D[Check image aspect ratio]
    D --> E[Crop or fit based on selected mode]
    E --> F[Preview final image]
```

## Use cases

- A user prepares a photo using dimensions supplied by an application.
- A student creates several consistently sized ID photos.
- A user lays out multiple copies on a print sheet.

## Completion checks

- Output dimensions match the user's requested size.
- Crop preview matches the saved image.
- The program does not stretch the image unless explicitly requested.
- Invalid dimensions and unsupported images are reported clearly.
- The original photo remains unchanged.
