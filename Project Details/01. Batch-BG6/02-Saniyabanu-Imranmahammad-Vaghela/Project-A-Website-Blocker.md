# Project A: Website Blocker

## Student and project

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Browser extension

## Project purpose

This extension lets a user maintain a list of websites they want blocked in their browser. When the browser visits a listed website, the extension blocks or redirects the page to a simple notice. The user can add or remove sites and pause blocking without losing the saved list.

## Main features

- Add, validate, and remove website domains in an options page.
- Enable or pause the block list.
- Check navigation against saved rules and block matching sites.
- Show a clear blocked notice with a way back.
- Store the block list in the browser using extension storage.

## Technology stack and libraries

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Build settings, popup controls, and the blocked notice. |
| JavaScript | Validate settings and connect browser navigation events to block rules. |
| Chrome Extension APIs | Store rules and block or redirect navigation using the supported Manifest V3 APIs. |
| `chrome.storage` | Save the user's list and enabled/paused setting locally. |
| Python | Not required for blocking inside the browser; Chrome extensions do not execute Python code. |

This is a browser-extension project rather than a Python automation project. Keep the block list local and request only the browser permissions required for the chosen blocking API. Do not collect browsing history or send the list to a remote server.

## Rule behavior

Store normalized domains, such as `example.com`, rather than arbitrary text. Decide whether subdomains are included and explain the rule to the user. Reject blank or malformed entries and prevent duplicate rules. Browser-internal pages may not be blockable; show a clear limitation instead of failing silently.

## Project documentation details

Explain installation, browser permissions, adding and removing sites, pausing blocking, and restoring it. Include examples of accepted domain input and explain how subdomains and HTTP/HTTPS are handled. Document known browser restrictions and confirm that the block list stays in extension storage.

## Flows

### Add a website and apply a block rule

```mermaid
flowchart TD
    A[Open extension settings] --> B[Enter website domain]
    B --> C{Domain valid?}
    C -->|No| D[Show validation message]
    D --> B
    C -->|Yes| E[Save normalized rule]
    E --> F[Visit a website]
    F --> G{Blocking enabled and domain listed?}
    G -->|Yes| H[Block or redirect to notice]
    G -->|No| I[Allow navigation]
```

### Pause or remove a rule

```mermaid
flowchart TD
    A[Open extension popup] --> B{Choose action}
    B -->|Pause| C[Disable matching rules]
    B -->|Remove domain| D[Delete selected rule]
    C --> E[Save updated setting]
    D --> E
    E --> F[Show current block status]
```

## Use cases

- A student blocks distracting websites during a study period.
- A user blocks a selected domain in their own browser.
- A user pauses blocking temporarily without deleting saved rules.

## Completion checks

- Valid domains can be added, listed, and removed.
- Listed sites are blocked only while blocking is enabled.
- Unlisted sites remain available.
- Invalid and duplicate entries receive clear feedback.
- The extension explains restrictions for browser-internal pages.
