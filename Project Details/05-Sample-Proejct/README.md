# Sample Projects — Intern Learning Guide

This folder contains two complete examples to help interns learn how to take a project from an idea to a working, tested, documented GitHub submission. Python is the main implementation language in both projects. The browser extension uses only a small JavaScript interface because Chrome extensions run in the browser, while Python handles the main application logic and data in its local backend.

## Sample projects

1. [Project A — PagePocket Extension](./Proejct-A-Extension-Related/README.md)
   A Chrome extension sends the current page to a local Python/Flask service. Python validates the URL and stores bookmarks in SQLite. The user can search, remove, and export saved pages.
2. [Project B — Preview-First Downloads Organizer](./Project-B-Automation-Relates/README.md)
   A Python command-line tool sorts files in a selected folder. It previews planned moves by default and changes files only when the user explicitly passes `--apply`.

The folder names follow the requested sample-project naming. The projects are teaching examples: understand and adapt the code rather than submitting it unchanged as your own work.

## How to create your own project

### Step 1: Understand the assignment

- Read your assigned project document and write down the user, the problem, and the expected result.
- List the inputs, outputs, required tools, and important error cases.
- Separate required features from optional ideas.
- Write a few user stories and measurable completion checks.

### Step 2: Research

- Start with the official documentation for Python and each library.
- Confirm install commands and behavior for the library version you plan to use.
- Test one small example before building the full application.
- For websites and APIs, check usage rules, prefer official APIs or feeds, use timeouts and modest request rates, and do not bypass access controls.
- Record useful source URLs in your project README.

### Step 3: Design the flow

Sketch the main journey before coding: input, validation, processing, output, and error handling. Decide what should happen for missing data, invalid files, duplicate items, network failures, and output-name conflicts.

### Step 4: Set up a clean Python environment

From your project folder, create and activate a virtual environment.

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell activation is restricted by your computer's policy, do not change that policy just for this project. Use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS or Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Put required third-party packages in `requirements.txt`. Keep only project dependencies there. If a library needs a separate executable such as Tesseract or FFmpeg, document it as an additional installation step.

### Step 5: Build the minimum working version

Implement one complete path first:

1. Read or receive one valid input.
2. Validate it and explain invalid input clearly.
3. Perform the main task.
4. Produce a useful result.
5. Test the normal path and at least one failure path.

Add enhancements only after that path works. Keep processing logic separate from interface code where it helps readability.

### Step 6: Test and document

- Run automated tests and try the documented manual steps.
- Test empty, malformed, missing, duplicate, and unusually large inputs where relevant.
- Confirm that outputs open and contain the expected data.
- Write a README with setup, configuration, run, test, example, and limitation instructions.
- Do not claim a feature works unless you have tested it.

### Step 7: Review and submit with GitHub

Use the repository and submission process required by your instructor. Before committing, inspect `git status` and the staged diff. Never commit `.env`, passwords, API keys, personal data, virtual environments, caches, or unapproved generated files. Commit `.env.example` with placeholder values if configuration is needed.

Typical branch workflow:

```text
git switch -c feature/short-project-name
git status
git add <project-files>
git diff --cached --check
git diff --cached
git commit -m "Build short project name"
git push -u origin feature/short-project-name
```

Open a pull request if your course requires one. Otherwise, submit the repository URL, branch, or commit using the instructor's requested channel.

## Using AI responsibly

AI can explain a concept, suggest test cases, help understand an error, or review code for edge cases. You remain responsible for the project.

- Ask for explanations and small examples rather than blindly requesting a complete project.
- Verify library behavior against official documentation.
- Read and run any suggested code with safe sample data.
- Check errors, security, permissions, and dependency names yourself.
- Never share passwords, API keys, private datasets, or confidential code with an AI tool.
- Follow your instructor's disclosure rules and be prepared to explain every important part.

## Git, `.env`, and `.gitignore`

- `.venv/` is a local Python environment and should not be committed.
- `.env` contains local configuration and must not be committed.
- `.env.example` documents required configuration using placeholders only.
- `.gitignore` prevents local secrets, environments, caches, and generated files from being staged accidentally.
- `requirements.txt` lets another person install project dependencies.

If a real secret is committed, removing it in a later commit is not enough. Tell your mentor and revoke or rotate the secret.

## Suggested review checklist

- [ ] I can explain the project flow and the purpose of its main libraries.
- [ ] The normal flow and important error cases work.
- [ ] I ran the tests and manual checks described in the README.
- [ ] Setup instructions work in a fresh virtual environment.
- [ ] No secrets, private data, or unnecessary generated files are committed.
- [ ] The GitHub repository is accessible to the intended reviewer.
- [ ] I can demonstrate the project and explain its limitations.
