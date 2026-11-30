# Website Brandkit Extractor

## Student and project

- **Student:** Jiya Inayatbhai Vhora
- **SPU ID:** 2024008413
- **Project type:** Browser extension

## Project purpose

The extension looks at colors used by the current website and creates a palette that the user can review and download. A simple brand kit can include color values, sample swatches, the source page, and notes. The result is an estimate based on visible page styles; it cannot know which colors the organization officially considers its brand colors.

## Main features

1. Inspect visible text, backgrounds, borders, and common CSS color declarations.
2. Convert colors to a consistent format and combine repeated values.
3. Rank frequent colors and let the user remove irrelevant colors.
4. Preview the palette and export it as JSON or a simple HTML/CSS palette.

## Technology stack

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Build the extension interface and color swatches. |
| JavaScript and browser extension APIs | Read computed styles and visible elements on the active tab. |
| Python 3 | Optional local processor; browser extensions do not run Python directly. |
| `beautifulsoup4` | Optional parsing of HTML or style data sent to Python. |
| `tinycss2` | Optional Python library for parsing CSS values more carefully than text matching. |
| `webcolors` | Optional conversion and naming of common color values. |
| `json` | Python standard library for palette export. |

Computed styles are often the most reliable way to discover the colors actually displayed on the page. A Python service should receive structured style values from the extension rather than trying to access the user's browser DOM itself. Ignore transparent colors and avoid counting invisible elements as dominant colors.

## Palette rules and output

Normalize colors to a consistent representation such as six-digit hexadecimal where possible. Group identical values, count their occurrences, and sort by frequency. Include a swatch label and color code. Let users edit the palette because large pages may include advertisements, icons, and decorative colors that are not part of a site's identity.

## Project documentation to provide

Explain which page elements are sampled, how repeated colors are ranked, how to edit the results, and how to export the palette. Include examples of JSON output and explain that dynamic themes, gradients, images, and hidden elements may affect accuracy. Document installation, permissions, and any local Python service setup.

## Flows

### Extract and download palette

```mermaid
flowchart TD
    A[Open a website] --> B[Start the extractor]
    B --> C[Read visible element styles]
    C --> D[Normalize color values]
    D --> E[Count and rank colors]
    E --> F[Preview and edit palette]
    F --> G{Choose output}
    G -->|JSON| H[Save palette data]
    G -->|CSS| I[Save color variables]
```

### Filter a color candidate

```mermaid
flowchart TD
    A[Read a style value] --> B{Is it a supported color?}
    B -->|No| C[Skip value]
    B -->|Yes| D{Is it transparent or hidden?}
    D -->|Yes| C
    D -->|No| E[Normalize color]
    E --> F[Add to color count]
    F --> G[Show candidate in palette]
```

## Use cases

- A designer gathers starting colors from a reference website.
- A student compares palettes across several example websites.
- A developer copies selected colors into CSS variables.
- A team saves a palette with its source URL for later review.

## Basic completion checks

- Equivalent color values are normalized and grouped consistently.
- Transparent and unsupported values do not appear as misleading swatches.
- Users can remove colors before export.
- Exported JSON or CSS contains valid color codes.
- The interface describes results as extracted candidates, not verified official branding.
