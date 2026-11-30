# Website Image Downloader

## Student and project

- **Student:** Jiya Samirbhai Vhora
- **SPU ID:** 2024008412
- **Project type:** Browser extension

## Project purpose

The extension finds images on the active webpage, shows the user a selectable list, and downloads chosen images. It should make clear which image address is being downloaded and report images that cannot be accessed.

## Main features

1. Find regular image elements and, if included in scope, CSS background images.
2. Show a thumbnail, image address, and useful alt text when available.
3. Allow selection of one image, several images, or all supported images.
4. Download selected items using the browser's download API.
5. Show progress or a clear result for each failed download.

## Technology stack

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Create image previews, selection controls, and status messages. |
| JavaScript and browser extension APIs | Read the active page and download user-selected images. |
| Python 3 | Not needed for normal extension downloads. Browser code cannot directly execute Python. |
| `requests` and `beautifulsoup4` | Optional Python tools only if a separate local service is specifically required to inspect or fetch image metadata. |

Prefer the browser's download mechanism so the user's browser controls the destination and permissions. Do not download every image automatically; require an explicit selection. Use the page's full URL to resolve relative image addresses. Some pages use lazy loading, temporary URLs, authentication, or cross-origin restrictions, so not every image can be previewed or downloaded.

## Project documentation to provide

Document the supported image types, how images are selected, how the browser handles the download location, and how failures appear. Explain whether CSS background images are included. Include notes on website permissions and respect for image ownership and site terms; downloading an image does not grant permission to reuse it.

## Flows

### Find and download selected images

```mermaid
flowchart TD
    A[Open a webpage] --> B[Open the extension]
    B --> C[Find supported image elements]
    C --> D[Resolve image addresses]
    D --> E[Show previews and details]
    E --> F[Select images]
    F --> G[Start browser downloads]
    G --> H[Show completed and failed items]
```

### Handle a preview or download failure

```mermaid
flowchart TD
    A[Load an image preview] --> B{Can the image be read?}
    B -->|Yes| C[Show preview]
    B -->|No| D[Show address and preview unavailable]
    C --> E[User selects image]
    D --> E
    E --> F{Can browser download it?}
    F -->|Yes| G[Report download complete]
    F -->|No| H[Show error and keep other downloads running]
```

## Use cases

- A user saves selected reference images from a webpage.
- A designer reviews thumbnails and alt text before choosing files.
- A researcher collects image files for personal analysis where permitted.
- A user downloads a few images without opening each one separately.

## Basic completion checks

- Image addresses are resolved correctly when they are relative.
- The user can select only some of the listed images.
- Failed or inaccessible images are reported individually.
- The extension does not claim downloads succeeded until the browser confirms them.
- An empty page produces a helpful no-images-found message.
