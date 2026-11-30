# Project A — PagePocket Chrome Extension

PagePocket saves the active webpage to a local reading list. The Chrome extension is a small JavaScript user interface. **Python is the main application:** a Flask service validates requests, stores bookmarks in SQLite, searches them, removes them, and prepares an export.

## What it does

- Save the title and address of the active webpage.
- Keep saved pages in a local SQLite database.
- Search saved titles and addresses.
- Open or remove a saved page.
- Export the saved list as JSON.
- Reject unsupported URLs and requests from unapproved browser origins.

The project does not send bookmarks to a remote server. The Python service listens only on `127.0.0.1`.

## Project structure

```text
Proejct-A-Extension-Related/
|-- app.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- extension/
|   |-- manifest.json
|   |-- popup.html
|   |-- popup.css
|   |-- popup.js
|-- tests/
|   |-- test_app.py
|-- data/                  # Created at runtime; ignored by Git
```

## Technology

- **Python 3.10 or later:** application and API logic.
- **Flask:** local HTTP API between the Chrome popup and Python.
- **SQLite:** persistent local bookmark storage using Python's built-in `sqlite3`.
- **python-dotenv:** optional local configuration from `.env`.
- **Chrome Extension Manifest V3 and JavaScript:** small browser interface, active-tab details, and API requests.

Python is not executed inside Chrome. The extension only reads the page the user chooses and sends its title and URL to the local Python service.

## Setup and run

### 1. Create a Python environment

From this project folder, in Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If activation is restricted, use `.\.venv\Scripts\python.exe` instead of `python`.

### 2. Load the extension once to get its ID

1. Open `chrome://extensions` in Chrome.
2. Turn on **Developer mode**.
3. Choose **Load unpacked** and select this project's `extension` folder.
4. Copy the extension ID shown on its card.

### 3. Configure the local service

Copy `.env.example` to `.env` in this project folder and replace the placeholder extension origin with the ID from the previous step:

```text
ALLOWED_EXTENSION_ORIGIN=chrome-extension://paste-your-extension-id-here
DATABASE_PATH=data/pagepocket.sqlite3
```

The extension ID is configuration, not a password. Do not add tokens or private values to the extension source. `.env` is ignored by Git.

### 4. Start the Python backend

```powershell
python app.py
```

The API should be available at `http://127.0.0.1:5050`. Keep the terminal open while using the extension. The database is created in the `data` folder when the first request is made.

### 5. Use the extension

1. Open an ordinary `http://` or `https://` webpage.
2. Click the PagePocket extension icon and choose **Save this page**.
3. Search saved pages, open one, or remove it.
4. Choose **Export JSON** to download a copy.

The Python service must be running for save, search, remove, and export actions.

## API overview

| Method and path | Purpose |
|---|---|
| `GET /api/health` | Check whether the local backend is running. |
| `GET /api/bookmarks?q=term` | List bookmarks, optionally filtering titles and URLs. |
| `POST /api/bookmarks` | Validate and save a title and HTTP(S) URL. |
| `DELETE /api/bookmarks/<id>` | Remove one saved bookmark. |
| `GET /api/export` | Return all bookmarks as a JSON document. |

The API accepts the configured extension origin and local command-line/test requests. It does not enable general cross-origin access.

## Tests

Run the backend tests from this folder:

```powershell
python -m unittest discover -s tests -v
```

The tests cover health status, URL validation, duplicate saves, searching, deletion, exporting, and rejection of an unapproved origin.

### Manual extension checks

- Save a normal HTTP or HTTPS page and confirm it appears in the list.
- Save the same URL again and confirm it updates rather than duplicates the record.
- Search by part of a title or URL.
- Remove a saved entry and confirm it is gone.
- Export the list and open the downloaded JSON.
- Stop Flask and confirm the extension shows a helpful connection error.
- Try a browser-internal page and confirm it is not saved.

## How an intern can build this project

1. **Write the flow:** active tab → extension popup → Python API → SQLite → result shown in popup.
2. **Research:** check Chrome's `activeTab` and extension messaging documentation, Flask request handling, and Python's `sqlite3` documentation.
3. **Build the Python core first:** implement health, save, list/search, delete, and export endpoints; test them with Flask's test client.
4. **Add the extension:** use the smallest JavaScript popup needed to call the Python API.
5. **Connect locally:** configure the exact extension origin and bind the service to localhost only.
6. **Test edge cases:** malformed URLs, duplicate pages, missing backend, empty list, and rejected origins.
7. **Document and submit:** include setup steps, screenshots with no private information, test output, `.gitignore`, and a clear GitHub README.

### Flow

```mermaid
sequenceDiagram
    actor User
    participant Popup as Chrome popup
    participant API as Python Flask API
    participant DB as Local SQLite database
    User->>Popup: Save current page
    Popup->>Popup: Read active tab title and URL
    Popup->>API: Send bookmark request
    API->>API: Validate URL and extension origin
    API->>DB: Insert or update bookmark
    DB-->>API: Return saved record
    API-->>Popup: Return result
    Popup-->>User: Show saved status and list
```

## Limitations and privacy

- Only HTTP and HTTPS pages can be saved.
- The service must be running for the extension to access the list.
- The extension can read the active tab only after the user invokes it and grants browser permission.
- Data stays in the local SQLite database unless the user exports it.
- Do not commit the database, private URLs, or `.env`.

