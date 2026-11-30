# Website Reading Mode

## Student and project

- **Student:** Mohammad arshil Harun Vhora
- **Enrollment number:** 2410040449
- **Project type:** Browser extension

## Purpose and expected result

This extension turns a busy webpage into a simpler article view. It identifies the main readable content, hides distractions such as navigation bars and side panels, and presents the text with comfortable spacing and contrast. The original page remains unchanged; the reader view is a temporary way to read it more easily.

## Main features

- Open a reading view for the current tab when the user asks.
- Keep the article title, paragraphs, headings, lists, and useful images.
- Hide common distractions such as menus, adverts, and pop-ups where possible.
- Offer basic text-size, line-width, and theme controls.
- Provide a clear way to return to the original page.

## Technology stack and libraries

| Technology | Role |
|---|---|
| HTML and CSS | Create the reader layout, controls, typography, and themes. |
| JavaScript | Find and transform page content, handle user controls, and restore the page view. |
| Browser extension APIs | Read the active tab and inject or open the reader interface with only the required permissions. |
| Python | Not needed in the browser-extension runtime. A browser extension does not execute Python directly. |

The main extraction can use browser DOM APIs and simple heuristics, such as selecting the largest article-like content region. Do not promise perfect extraction: pages have different layouts, and some content may be loaded dynamically.

## Documentation details

Explain installation, how to turn reading mode on and off, available appearance settings, and supported page types. Document extension permissions and note that browser-internal pages or some protected sites may not allow the extension to run. Include examples where extraction may be incomplete and explain that the extension does not edit or publish the source page.

## Flows

### Open and use reading mode

```mermaid
flowchart TD
    A[Open an article page] --> B[Click Reading Mode]
    B --> C[Find the main content]
    C --> D[Create a clean reader view]
    D --> E[Adjust text size or theme]
    E --> F[Read the article]
    F --> G[Return to original page]
```

### Extraction fallback

```mermaid
flowchart TD
    A[Inspect page structure] --> B{Main article found?}
    B -->|Yes| C[Show extracted article]
    B -->|No| D[Show a simple readable page view]
    C --> E{Content looks incomplete?}
    D --> E
    E -->|Yes| F[Offer original page and report limitation]
    E -->|No| G[Continue reading]
```

## Use cases

- A reader focuses on an article without menus or advertisements.
- A user increases text size and line spacing for easier reading.
- A student reads a long article in a simplified layout.

## Completion checks

- The reader view preserves headings, paragraphs, and links in a sensible order.
- Appearance controls update the view without changing the source page.
- If extraction fails, the extension explains the problem and offers a way back.
- The extension does not run on pages where the browser disallows access.
