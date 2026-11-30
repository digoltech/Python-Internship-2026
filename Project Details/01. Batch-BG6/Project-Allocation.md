# Batch BG6 — Project Allocation

The table below lists each student, their SPU ID, project type, project, and a short description. Select a project name to jump to its details.

| Index | Name | SPU ID | Project Type | Project | Documentation |
|---:|---|---:|---|---|---|
| 1 | Ayman DinMahammadbhai Vhora | 2024008411 | Extension | Website Data Extractor | [Detailed project document](01-Ayman-DinMahammadbhai-Vhora-Website-Data-Extractor.md) — extract headings, links, images, and tables from the current website and export them to CSV or JSON. |
| 2 | Saniyabanu Imranmahammad Vaghela | 2024008400 | Extension | Website Blocker | [Detailed project document](02-Saniyabanu-Imranmahammad-Vaghela-Website-Blocker.md) — block websites added by the user in settings. |
| 3 | Aamenah Aiyubbhai Vhora | 2024008407 | Extension | Website SEO Analyzer | [Detailed project document](03-Aamenah-Aiyubbhai-Vhora-Website-SEO-Analyzer.md) — analyze the title, meta description, headings, broken links, and missing image alt tags. |
| 4 | Jiya Inayatbhai Vhora | 2024008413 | Extension | Website Brandkit Extractor | [Detailed project document](04-Jiya-Inayatbhai-Vhora-Website-Brandkit-Extractor.md) — extract major colors from a website, generate a downloadable color palette, and create a brand kit. |
| 5 | Jiya Samirbhai Vhora | 2024008412 | Extension | Website Image Downloader | [Detailed project document](05-Jiya-Samirbhai-Vhora-Website-Image-Downloader.md) — find images on the current webpage and let the user select images to download. |
| 6 | Ikra Salimbhai Vahora | 2024008408 | Automation - Pathlib, Shutil | Automatic File Organizer | [Detailed project document](06-Ikra-Salimbhai-Vahora-Automatic-File-Organizer.md) — organize downloaded files into folders based on type, size, and date. |
| 7 | Iqraben Sohilbhai Vahora | 2024008409 | Automation - Pathlib, Shutil | Duplicate File Finder | [Detailed project document](07-Iqraben-Sohilbhai-Vahora-Duplicate-File-Finder.md) — scan folders and find duplicate files using file hashes. |
| 8 | Aamenaben Altafbhai Vohra | 2024008415 | Automation - Pillow, Openpyxl | Bulk Certificate Generator | [Detailed project document](08-Aamenaben-Altafbhai-Vohra-Bulk-Certificate-Generator.md) — generate personalized certificates using an Excel sheet and a certificate template. |
| 9 | Aalisha Safimahmmad Vahora | 2410040217 | Automation - Pillow, Shutil, zipfile | Automatic Folder Backup | [Detailed project document](09-Aalisha-Safimahmmad-Vahora-Automatic-Folder-Backup.md) — create scheduled backups of selected folders. |
| 10 | Anikaben Asifbhai Vhora | 2024008343 | Automation - Watchdog, Shutil | Automatic Download Manager | [Detailed project document](10-Anikaben-Asifbhai-Vhora-Automatic-Download-Manager.md) — monitor the Downloads folder and categorize newly downloaded files. |

# Quick Project Overview

## 1. Website Data Extractor

- **Student Name and ID:** Ayman DinMahammadbhai Vhora — 2024008411
- **Project Name:** Website Data Extractor
- **Project Type:** Browser extension
- **Tech stack and libraries:** Use a small HTML/CSS/JavaScript browser-extension interface to read the active tab. Python can process the collected page content using `beautifulsoup4`; Python's built-in `csv` and `json` modules can create the export files. A browser extension cannot run Python directly, so connect it to a local Python service if the project must use Python for processing.
- **Project documentation details:** The tool should collect page headings, links, image addresses, and table data. Let the user choose CSV or JSON and download the result. Explain how to select a page, what data is collected, and how to save the exported file.
- **Basic flow:**

```mermaid
flowchart TD
    A[Open a webpage] --> B[Click the extension]
    B --> C[Read headings, links, images, and tables]
    C --> D{Choose export format}
    D -->|CSV| E[Create CSV file]
    D -->|JSON| F[Create JSON file]
    E --> G[Download file]
    F --> G
```

- **Use cases:**
  - Collect headings and links for research.
  - Save table data for use in a spreadsheet.
  - Keep a list of image addresses from a page.

---

## 2. Website Blocker

- **Student Name and ID:** Saniyabanu Imranmahammad Vaghela — 2024008400
- **Project Name:** Website Blocker
- **Project Type:** Browser extension
- **Tech stack and libraries:** Use HTML/CSS/JavaScript and the browser's extension APIs to manage blocked sites. Python is not needed to block pages inside the browser; it could be used for an optional settings service, but the extension should still work without it.
- **Project documentation details:** Provide a settings page where users can add or remove website addresses and turn blocking on or off. Document that blocking applies in the browser where the extension is installed.
- **Basic flow:**

```mermaid
flowchart TD
    A[Open extension settings] --> B[Add or remove a website]
    B --> C[Save the blocked-site list]
    C --> D[Open a website]
    D --> E{Is the website on the list?}
    E -->|Yes| F[Show a blocked page]
    E -->|No| G[Open the website]
```

- **Use cases:**
  - Block distracting websites during study time.
  - Prevent access to selected websites in the browser.
  - Update the blocked list whenever needed.

---

## 3. Website SEO Analyzer

- **Student Name and ID:** Aamenah Aiyubbhai Vhora — 2024008407
- **Project Name:** Website SEO Analyzer
- **Project Type:** Browser extension
- **Tech stack and libraries:** Use HTML/CSS/JavaScript to read the active page. A Python processing service can use `requests`, `beautifulsoup4`, and `urllib.parse` to inspect page content and check links. The extension needs a small bridge to send page information to Python because browser extensions cannot run Python directly.
- **Project documentation details:** Show the page title, meta description, heading structure, missing image alt text, and links that could not be reached. Clearly label checks that fail or need attention.
- **Basic flow:**

```mermaid
flowchart TD
    A[Open a webpage] --> B[Run the SEO check]
    B --> C[Read title, description, headings, and images]
    C --> D[Check page links]
    D --> E[Build a results report]
    E --> F[Show issues and suggestions]
```

- **Use cases:**
  - Check whether a page has a title and meta description.
  - Find images without alt text.
  - Find links that may be broken and review page headings.

---

## 4. Website Brandkit Extractor

- **Student Name and ID:** Jiya Inayatbhai Vhora — 2024008413
- **Project Name:** Website Brandkit Extractor
- **Project Type:** Browser extension
- **Tech stack and libraries:** Use HTML/CSS/JavaScript to inspect the active page. Python can parse collected HTML and CSS using `beautifulsoup4` and `tinycss2`; `webcolors` can help read and label color values. Use Python's built-in `json` module to save brand-kit data. The extension needs a connection to Python for this processing.
- **Project documentation details:** Find the main colors used in page styles, show their color values, and let the user download a palette and a simple brand-kit file. Explain that results are based on colors found in the page and may include colors that are not part of the official brand.
- **Basic flow:**

```mermaid
flowchart TD
    A[Open a website] --> B[Run the brandkit extractor]
    B --> C[Collect page styles and colors]
    C --> D[Group repeated colors]
    D --> E[Show the color palette]
    E --> F[Download palette and brand kit]
```

- **Use cases:**
  - Collect a website's main colors for a design reference.
  - Create a palette for a presentation or mock-up.
  - Save color values to share with a design team.

---

## 5. Website Image Downloader

- **Student Name and ID:** Jiya Samirbhai Vhora — 2024008412
- **Project Name:** Website Image Downloader
- **Project Type:** Browser extension
- **Tech stack and libraries:** Use HTML/CSS/JavaScript and browser extension download APIs to find and download images from the active tab. Python is optional; if used to inspect page content, `beautifulsoup4` and `requests` can support that work through a local service.
- **Project documentation details:** List images found on the current page, show a preview or address where possible, and let the user select which images to download. Document that some websites may restrict access to their images.
- **Basic flow:**

```mermaid
flowchart TD
    A[Open a webpage] --> B[Click the extension]
    B --> C[Find image addresses]
    C --> D[Show image list]
    D --> E[Select images]
    E --> F[Download selected images]
```

- **Use cases:**
  - Save selected images from a webpage.
  - Review image previews before downloading.
  - Avoid manually opening each image in a separate tab.

---

## 6. Automatic File Organizer

- **Student Name and ID:** Ikra Salimbhai Vahora — 2024008408
- **Project Name:** Automatic File Organizer
- **Project Type:** Automation
- **Tech stack and libraries:** Python with `pathlib` to inspect folders and file names, `shutil` to move files, and `datetime` to work with dates. These are built-in Python modules.
- **Project documentation details:** Let the user choose a folder and sorting rules. Organize files into folders by file type, size range, or date. Explain the rules before files are moved and report where each file went.
- **Basic flow:**

```mermaid
flowchart TD
    A[Choose the Downloads folder] --> B[Read the files]
    B --> C[Check each file type, size, and date]
    C --> D[Choose a destination folder]
    D --> E[Move the file]
    E --> F[Show an organization report]
```

- **Use cases:**
  - Put images, documents, and videos into separate folders.
  - Group files by month or year.
  - Find large files by sorting them into a size group.

---

## 7.Duplicate File Finder

- **Student Name and ID:** Iqraben Sohilbhai Vahora — 2024008409
- **Project Name:** Duplicate File Finder
- **Project Type:** Automation
- **Tech stack and libraries:** Python with `pathlib` to scan folders and `hashlib` to create file hashes. Both are built-in Python modules. Hashes help compare file contents rather than only comparing file names.
- **Project documentation details:** Let the user select a folder, scan its files, and show groups with matching content. Show file paths and sizes, then let the user decide what to do. Do not remove files automatically.
- **Basic flow:**

```mermaid
flowchart TD
    A[Choose a folder] --> B[Find files]
    B --> C[Calculate a hash for each file]
    C --> D[Group files with matching hashes]
    D --> E[Show duplicate groups]
    E --> F[User reviews the files]
```

- **Use cases:**
  - Find repeated copies of photos or documents.
  - Review files that are using extra storage.
  - Decide which duplicate files to keep.

---

## 8. Bulk Certificate Generator

- **Student Name and ID:** Aamenaben Altafbhai Vohra — 2024008415
- **Project Name:** Bulk Certificate Generator
- **Project Type:** Automation
- **Tech stack and libraries:** Python with `openpyxl` to read names and other details from an Excel workbook, and `Pillow` to add text to a certificate template and save certificate images. Both are third-party libraries.
- **Project documentation details:** Explain the required Excel columns, how to prepare the certificate template, and where generated certificates are saved. Check that the spreadsheet has the needed information before creating files.
- **Basic flow:**

```mermaid
flowchart TD
    A[Choose the Excel file] --> B[Choose a certificate template]
    B --> C[Read each person's details]
    C --> D[Add details to the template]
    D --> E[Save each certificate]
    E --> F[Show the output folder]
```

- **Use cases:**
  - Create certificates for a class or training group.
  - Personalize certificates with names and completion dates.
  - Reduce repeated manual editing of a certificate template.

---

## 9. Automatic Folder Backup

- **Student Name and ID:** Aalisha Safimahmmad Vahora — 2410040217
- **Project Name:** Automatic Folder Backup
- **Project Type:** Automation
- **Tech stack and libraries:** Python with `pathlib` to select and inspect folders, `shutil` to copy files, `zipfile` to create compressed backups, and `datetime` to add dates to backup names. These are built-in Python modules. A scheduler can be added if automatic timed runs are required.
- **Project documentation details:** Let the user choose which folders to back up, where to store the backup, and when to run it. Show whether each backup succeeded and where it was saved.
- **Basic flow:**

```mermaid
flowchart TD
    A[Choose folders to back up] --> B[Choose backup location]
    B --> C[Start backup now or at a schedule]
    C --> D[Copy files or create a ZIP]
    D --> E{Did the backup finish?}
    E -->|Yes| F[Show saved backup]
    E -->|No| G[Show the error]
```

- **Use cases:**
  - Keep a backup copy of important documents.
  - Create dated ZIP files for each backup run.
  - Make it easier to recover files after accidental changes.

---

## 10. Automatic Download Manager

- **Student Name and ID:** Anikaben Asifbhai Vhora — 2024008343
- **Project Name:** Automatic Download Manager
- **Project Type:** Automation
- **Tech stack and libraries:** Python with `watchdog` to monitor the Downloads folder, `pathlib` to work with file paths, and `shutil` to move files. Python's built-in `mimetypes` module can help identify file types. `watchdog` is a third-party library.
- **Project documentation details:** Monitor the selected Downloads folder and move new files into categories such as images, documents, videos, and archives. Explain how to start and stop monitoring and how unknown file types are handled.
- **Basic flow:**

```mermaid
flowchart TD
    A[Start the download monitor] --> B[Wait for a new file]
    B --> C[Check the file type]
    C --> D[Choose a category folder]
    D --> E[Move the file]
    E --> F[Wait for the next file]
```

- **Use cases:**
  - Automatically separate downloaded files by type.
  - Keep the Downloads folder easier to browse.
  - Reduce the time spent moving files by hand.

---