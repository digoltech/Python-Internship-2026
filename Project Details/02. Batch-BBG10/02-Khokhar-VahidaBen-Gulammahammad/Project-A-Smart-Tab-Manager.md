# Project A: Smart Tab Manager

## Student and project

- **Student:** Khokhar VahidaBen Gulammahammad
- **Enrollment id:** 2404350138
- **Project type:** Chrome extension

## Purpose and expected result

The extension helps users manage many open browser tabs. It can group tabs by site or category, identify duplicate addresses, and save a named session so the user can restore it later. The user should control which tabs are closed or restored.

## Main features

- Read open tabs and group them by domain or a small category rule set.
- Find tabs with duplicate URLs and show them before any closing action.
- Save selected tabs as a named session.
- Restore a saved session by reopening its URLs.
- Let the user remove saved sessions and choose whether to close tabs manually.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| HTML and CSS | Build the popup and saved-session screen. |
| JavaScript | Groups tabs, detects duplicates, and handles user actions. |
| Chrome Extension APIs | Read tab metadata, create tab groups, and save extension data using permissions required by the current Manifest V3 APIs. |
| `chrome.storage` | Preferred storage for local saved sessions and settings. |
| Flask | Optional Python service for a separate local dashboard or backup API; it is not required for normal extension tab management. |

Keep the extension focused on tabs the user explicitly manages. Ask for the minimum browser permissions, do not collect browsing history remotely, and show the URLs in a session before restoring it.

## Documentation details

Explain installation, permissions, grouping rules, duplicate detection, session saving, and restore behavior. Document how duplicates are defined (normalized URL equality), how pinned tabs and private/incognito windows are handled, and whether sessions are stored only in the browser. Include recovery steps if a saved session cannot be restored.

## Flows

### Group and review open tabs

```mermaid
flowchart TD
    A[Open tab manager] --> B[Read permitted open tabs]
    B --> C[Group tabs by domain or category]
    C --> D[Find repeated normalized URLs]
    D --> E[Show groups and duplicate labels]
    E --> F{User chooses an action}
    F -->|Group| G[Create browser tab groups]
    F -->|Review duplicates| H[User selects tabs to close]
```

### Save and restore a session

```mermaid
flowchart TD
    A[Select tabs to save] --> B[Enter session name]
    B --> C[Store URLs and tab labels]
    C --> D[Choose saved session later]
    D --> E[Preview tabs to restore]
    E --> F[Open selected URLs]
```

## Use cases

- A researcher groups tabs by topic or website.
- A user saves tabs before closing a browser window.
- A student finds repeated copies of the same page.

## Completion checks

- Duplicate URLs are identified without closing them automatically.
- Saved sessions remain available after reopening the browser.
- Users can select which tabs are restored.
- Invalid or inaccessible URLs are reported individually.
- Permissions and local storage behavior are documented.
