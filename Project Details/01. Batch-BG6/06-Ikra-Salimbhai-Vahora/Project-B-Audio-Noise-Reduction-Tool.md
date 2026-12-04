# Project B: Audio Noise Reduction Tool

## Student and project

- **Student:** Ikra Salimbhai Vahora
- **SPU ID:** 2024008408
- **Project type:** Python audio processing

## Project purpose

The tool reduces steady background noise in a voice recording and saves a cleaned copy. The user selects an audio file, previews or listens to the original, chooses suitable noise-reduction settings, and compares the output before keeping it. Noise reduction should not be described as perfect: aggressive settings can make speech sound muffled or distorted.

## Main features

- Load a supported voice recording and show its duration and sample rate.
- Optionally select a short noise-only segment as a noise profile.
- Reduce background noise and save a separate processed audio file.
- Preview the original and processed sound for comparison.
- Allow the user to adjust reduction strength and report processing errors.
- Keep the original file unchanged.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| Python 3 | Main language for audio loading, processing, and output. |
| `noisereduce` | Applies spectral noise reduction using a noise estimate or a non-stationary method. |
| `librosa` | Supports audio analysis, duration/sample-rate handling, and optional resampling when explicitly needed. |
| `soundfile` | Reads and writes audio sample data and WAV output. |
| `numpy` | Audio sample arrays used by the processing libraries. |
| `tkinter` or `Streamlit` | Optional interface for selecting files and settings. |

Preserve the source sample rate and channel count where the chosen processing path supports them. Do not resample or convert to mono silently. Start with moderate reduction settings and provide a preview so users can choose a balance between noise removal and speech quality. State which input formats are supported by the installed audio backend.

## Suggested processing steps

1. Validate the selected file and read its audio samples.
2. Display duration, sample rate, and channel information.
3. Use a user-selected noise-only segment when available; otherwise use a documented automatic estimate.
4. Apply noise reduction with the chosen settings.
5. Normalize only if the user enables it; otherwise preserve the processed level.
6. Save to a separate output name and let the user compare playback.

## Project documentation details

Document supported formats, dependency installation, optional system audio requirements, and recommended input quality. Explain how to select a noise sample, adjust settings, preview output, and choose an output folder. Include a warning about speech distortion at strong settings and advise keeping the original. Document failures for empty files, unsupported formats, and invalid noise segments.

## Flows

### Reduce noise in a recording

```mermaid
flowchart TD
    A[Choose voice recording] --> B[Validate and load audio]
    B --> C[Show duration and audio properties]
    C --> D[Choose noise segment or automatic estimate]
    D --> E[Set reduction strength]
    E --> F[Process audio with noisereduce]
    F --> G[Preview original and cleaned audio]
    G --> H{Accept the result?}
    H -->|No| E
    H -->|Yes| I[Save cleaned copy with soundfile]
```

### Validate a noise profile

```mermaid
flowchart TD
    A[Select noise-only time range] --> B{Range is inside recording?}
    B -->|No| C[Show valid duration and ask again]
    B -->|Yes| D{Segment contains audio samples?}
    D -->|No| C
    D -->|Yes| E[Use segment as noise estimate]
    E --> F[Run reduction and preview]
```

## Use cases

- A student reduces steady fan or room noise in a voice recording.
- A creator cleans a spoken narration before editing.
- An interviewer processes an authorized recording for easier listening.

## Basic completion checks

- A supported sample recording loads and retains its expected duration.
- A selected noise segment outside the recording is rejected.
- Processing creates a new file and leaves the original unchanged.
- Users can compare original and processed playback.
- Unsupported formats and processing failures are reported clearly.
