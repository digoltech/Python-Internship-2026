# Website Blocker

## Student and project

- **Student:** Saniyabanu Imranmahammad Vaghela
- **SPU ID:** 2024008400
- **Project type:** Browser extension

## Project purpose

The extension lets a user maintain a list of websites they want blocked in their browser. When the browser visits a listed website, the extension prevents the page from opening or redirects to a simple blocked notice. The user can add or remove sites and temporarily turn blocking off.

## Main features

1. Add a domain or website address to a personal block list.
2. Validate and display saved entries in settings.
3. Enable or pause blocking without deleting the list.
4. Explain when a page was blocked and provide a safe way to return.

## Technology stack

| Technology or library | Purpose |
|---|---|
| HTML and CSS | Build the popup, settings screen, and blocked notice. |
| JavaScript | Validate settings, update the list, and respond to navigation events. |
| Browser extension APIs | Store settings and block or redirect matching requests. Use the supported blocking API for the target browser and its current extension manifest. |
| Python 3 | Not required for blocking inside the browser. A browser extension does not execute Python code. |
| Python standard library | If the assignment needs Python practice, a separate local utility could normalize or import/export a block list, but it should not be presented as the component enforcing browser blocking. |

Keep the first version local to the browser. Avoid collecting browsing history or sending the block list to a remote server. Request only the browser permissions needed to manage and apply the user's rules.

## Settings and rule behavior

Store one normalized domain per entry, for example `example.com`. Decide and document whether subdomains are included; a useful default is to block the domain and its subdomains. Reject blank entries and malformed addresses, remove duplicates, and show a useful message when a rule cannot be saved. Do not treat text such as `example` as a valid complete domain.

## Project documentation to provide

Explain how to install the extension, add a site, remove a site, pause blocking, and restore it. Include examples of accepted domain formats and clarify whether subdomains and HTTP/HTTPS are covered. Document browser permission prompts, limitations for browser-internal pages, and what happens if a rule is invalid. Add a privacy note: the block list stays in extension storage unless an optional sync feature is deliberately added.

## Flows

### Add a site and block a visit

```mermaid
flowchart TD
    A[Open extension settings] --> B[Enter a website domain]
    B --> C{Is the entry valid?}
    C -->|No| D[Show validation message]
    D --> B
    C -->|Yes| E[Save the domain]
    E --> F[Open a website]
    F --> G{Is blocking enabled and domain listed?}
    G -->|Yes| H[Block or redirect the page]
    G -->|No| I[Allow the page]
```

### Remove a site or pause blocking

```mermaid
flowchart TD
    A[Open settings] --> B{Choose an action}
    B -->|Remove site| C[Delete selected rule]
    B -->|Pause| D[Turn blocking off]
    C --> E[Save updated settings]
    D --> E
    E --> F[Show current blocking status]
```

## Use cases

- A student blocks distracting websites during a study session.
- A user blocks a selected site on a shared personal browser profile.
- A user temporarily pauses the rules without losing the saved list.
- A user removes an outdated domain from settings.

## Basic completion checks

- A valid domain is saved and appears in the list after reopening settings.
- A listed domain is blocked while blocking is enabled.
- An unlisted domain remains available.
- Pausing blocking allows pages without deleting saved rules.
- Invalid and duplicate entries receive clear feedback.
