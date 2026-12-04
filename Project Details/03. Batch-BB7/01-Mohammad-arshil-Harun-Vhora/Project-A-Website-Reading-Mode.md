# Project A: Website Reading Mode

## Student and project

- **Student:** Mohammad arshil Harun Vhora
- **Enrollment number:** 2410040449
- **Project type:** Chrome extension

## Project purpose

The extension creates a cleaner reading view for the webpage the user is currently viewing. It keeps the main article content and hides common distractions such as navigation menus, sidebars, and advertisements. It should leave the original page unchanged and provide an easy way to return to it.

## Main features

- Start reading mode when the user clicks the extension.
- Extract the article title, headings, paragraphs, lists, and useful images.
- Display the article in a clean layout with adjustable text size and theme.
- Provide a clear exit action to return to the original page.
- Show a helpful fallback when the page cannot be parsed.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Build the popup, reader layout, controls, and responsive styles. |
| JavaScript | Read and transform page content, and handle reading-mode controls. |
| Chrome Extension APIs | Access the active page after the user invokes the extension. |
| Mozilla Readability | Optional JavaScript library to identify the main article content more reliably. |
| Python | Not needed for the browser extension itself; Chrome extensions execute JavaScript, not Python. |

Use the browser DOM and a content-extraction helper rather than relying only on hard-coded site selectors. Pages differ, so article extraction can be incomplete. Do not send page contents to a remote service; process the active page locally in the extension.

## Project documentation details

Explain installation, required permissions, how to activate and exit reading mode, and which appearance settings are available. Document browser pages and protected content where extensions cannot run. Include examples of pages with incomplete extraction and explain how the original page can still be viewed.

## Flows

### Open a clean reading view

```mermaid
flowchart TD
    A[Open an article page] --> B[Click Reading Mode]
    B --> C[Read active page content]
    C --> D{Main article found?}
    D -->|Yes| E[Build clean article view]
    D -->|No| F[Show extraction message and original page option]
    E --> G[Adjust text size or theme]
    G --> H[Read article]
    H --> I[Exit reader view]
```

### Handle incomplete content

```mermaid
flowchart TD
    A[Extract title and article body] --> B[Check for readable content]
    B -->|Enough content| C[Display reader view]
    B -->|Too little content| D[Explain extraction problem]
    D --> E[Offer original page]
    C --> F{User notices missing content?}
    F -->|Yes| E
    F -->|No| G[Continue reading]
```

## Use cases

- A reader focuses on an article without menus and side panels.
- A user increases text size and changes the reading theme.
- A student reads a long article in a simplified layout.

## Completion checks

- The reader view preserves the article's meaningful headings and text order.
- Appearance controls work and the source page remains unchanged.
- Unsupported pages show a useful message rather than a blank reader.
- The extension can be exited to return to the original page.
- No webpage content is transmitted to an external service.
