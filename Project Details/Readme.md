# Python Internship Projects — Student Guide

This guide explains how to understand, plan, build, test, document, and submit an assigned project. It applies to every batch listed under **Project Details**. Follow any more specific instructions from your instructor or mentor when they differ from this guide.

## Project allocation pages

Start with your batch's allocation table. Your project name links to a detailed document with its goals, suggested technology, workflows, and use cases.

- [Batch BG6](./01.%20Batch-BG6/00-Project-Allocation.md)
- [Batch BBG10](./02.%20Batch-BBG10/00-Project-Allocation.md)
- [Batch BB7](./03.%20Batch-BB7/00-Project-Allocation.md)
- [Batch BB8](./04.%20Batch-BB8/00-Project-Allocation.md)

## 1. Understand your assignment

Before writing code:

1. Find your name, enrollment number, project name, and project document in the allocation table.
2. Read the full project document. Check the purpose, features, technology stack, flows, use cases, and completion checks.
3. Write down what the user will provide, what the program will do, and what result it will produce.
4. Separate the **minimum working version** from optional improvements. Finish the required features first.
5. Ask your mentor to resolve requirements that are unclear, conflicting, or dependent on access you do not have.

Turn the project into a few user stories. For example:

> As a user, I can select a CSV file so that I can view a summary of its data.

For each story, write a checkable result. Avoid requirements such as “works perfectly.” Prefer results such as “an invalid CSV shows an error and does not create an output file.”

### Agree on scope

Record:

- The supported input types and their limits.
- The main user actions and expected outputs.
- Required libraries, APIs, and external services.
- What happens for invalid input, missing data, network failures, and permission errors.
- What the first version will not do.

Do not silently expand the project into a much larger system. Get approval before adding paid services, accounts, databases, background services, or features that collect personal data.

## 2. Research before implementation

Use research to confirm how the technology works and what constraints apply.

### A reliable research process

1. Break a question into something specific, such as “How does `pdfplumber` return tables from one PDF page?”
2. Prefer official documentation for Python, libraries, browser APIs, and external services.
3. Check that the instructions match the installed library version.
4. Try a small example with non-sensitive sample data.
5. Record the source name, URL, and the fact you used in your project notes or README.
6. Re-check important details during implementation; web pages and APIs can change.

Use tutorials to understand a concept, but verify important commands and behavior against official documentation. Do not copy code that you cannot explain or test.

### Researching websites and external data

For scraping, monitoring, and API projects:

- Use public pages or APIs that you are allowed to access.
- Read the source's terms, usage policy, and robots guidance where applicable.
- Prefer an official API or RSS feed when one is available.
- Send a reasonable number of requests, use timeouts, and avoid repeated or concurrent requests unless explicitly allowed.
- Do not bypass sign-in, CAPTCHA, rate limits, paywalls, or other access controls.
- Save the source URL and the time data was checked. Explain when information may be stale.
- Collect only the data the project needs. Do not collect private or unrelated personal information.

## 3. Plan the project

Before building the full application, make a small plan:

1. Sketch the user flow from input to output.
2. List the main screens, functions, or processing steps.
3. Decide where files, settings, and results will be stored.
4. Identify likely errors and decide what the user should see.
5. Choose a small first milestone that can be demonstrated.

Example development flow:

```mermaid
flowchart TD
    A[Read project allocation] --> B[Define user stories and scope]
    B --> C[Research libraries and data sources]
    C --> D[Sketch screens and program flow]
    D --> E[Create Python environment and project files]
    E --> F[Build the smallest working version]
    F --> G[Test normal and error cases]
    G --> H[Fix issues and improve usability]
    H --> I[Write setup and user documentation]
    I --> J[Review GitHub repository and submit]
```

### Suggested milestones

| Milestone | What to finish |
|---|---|
| 1. Scope | Confirm features, inputs, outputs, and completion checks. |
| 2. Research and design | Verify libraries, plan the flow, and identify risks. |
| 3. Project setup | Create the repository structure and Python environment. |
| 4. Minimum working version | Complete the main end-to-end user flow. |
| 5. Testing | Check expected behavior, errors, and edge cases. |
| 6. Documentation | Explain installation, configuration, use, and limitations. |
| 7. Submission | Review commits, files, repository access, and submission link. |

## 4. Set up Python safely

Use a virtual environment so project packages do not interfere with other Python projects. Run commands from the project folder.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell activation is restricted by your computer's policy, do not change the policy just for this project. You can run the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install the libraries your project actually uses. Keep a `requirements.txt` file so another person can set up the project:

```text
requests
beautifulsoup4
pandas
```

Replace the example entries with your project's dependencies. Install them with:

```text
python -m pip install -r requirements.txt
```

After confirming the project works, update `requirements.txt` with the dependencies it needs. Avoid listing unrelated packages from another project or machine. If a library requires a separate application or executable (for example, Tesseract or FFmpeg), document that installation separately.

### Suggested project structure

Adapt this structure to the project rather than creating empty folders you do not need:

```text
my-project/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- .env.example
|-- src/
|   |-- app.py
|   |-- ...
|-- tests/
|   |-- ...
|-- data/
|   |-- sample/
|-- docs/
```

Keep sample data small and non-sensitive. Do not put private datasets, downloaded user files, generated personal documents, or large media files in GitHub unless the instructor has approved them.

## 5. Use `.env` and `.gitignore` correctly

### Protect configuration and secrets

Use environment variables for tokens, passwords, private API keys, and machine-specific settings. Never write a real secret into Python source code, a notebook, a screenshot, a commit, or a public issue.

- Create a local `.env` file for your own values if the project needs one.
- Add `.env` to `.gitignore` so it is not committed.
- Commit `.env.example` with placeholder names and instructions, but no real values.
- If a secret is accidentally committed, removing it in a later commit is not enough. Tell your mentor, revoke or rotate the secret, and follow the repository's cleanup instructions.

Example `.env.example`:

```text
TELEGRAM_BOT_TOKEN=replace_with_your_own_token
NOTIFICATION_EMAIL=your_email@example.com
```

Only include settings that your project actually needs. A local `.env` file is useful only if the program is configured to read it, for example with `python-dotenv`; otherwise set environment variables using the instructions for your operating system.

### Example `.gitignore`

Create a `.gitignore` file in the repository root. Adjust it for your project:

```gitignore
# Python environments and cache
.venv/
venv/
__pycache__/
*.py[cod]

# Local secrets and configuration
.env
.env.*
!.env.example

# Test, type-check, and tool output
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# Build output and logs
build/
dist/
*.log

# Operating-system files
.DS_Store
Thumbs.db
```

Do not ignore files that are required to run or review the project, such as `requirements.txt`, source code, tests, or `.env.example`. Review `git status` before every commit to make sure private inputs, secrets, and unwanted generated files are not included.

## 6. Build in small steps

- Start with one complete path through the application: input, processing, and output.
- Use small functions with clear names and give each function one main task.
- Keep user-interface code separate from data processing when practical.
- Validate inputs before using them. Show useful errors instead of crashing or silently returning success.
- Save outputs to a new location by default; do not overwrite source files without the user's confirmation.
- Add optional features only after the minimum version works.
- Commit small, understandable changes so you can find and undo mistakes.

For browser extensions, the extension itself normally runs JavaScript and browser APIs. Python cannot run directly in a Chrome extension. If the assigned design includes Python libraries, define a clear local-service connection and document how to start it; do not imply that Python is executing inside the browser.

## 7. Use AI as an assistant, not a substitute

AI tools can help explain concepts, suggest a plan, review an error, or create test ideas. You are responsible for the code and the submitted result.

### Good ways to use AI

- Ask it to explain a project requirement or library concept in simple language.
- Ask for a small example that uses sample data.
- Ask it to review a function for edge cases or suggest tests.
- Share the exact error message and the relevant non-sensitive code when debugging.
- Ask it to explain code line by line so you can confirm you understand it.
- Ask for help improving documentation after you have verified the behavior.

### Check every AI suggestion

1. Check important claims against official documentation or a small experiment.
2. Read and understand generated code before adding it.
3. Run the code with safe sample data and test expected and failure cases.
4. Check dependency names, versions, permissions, and security implications.
5. Change suggestions that do not match your project requirements.
6. Follow your instructor's rules for disclosing AI assistance.

Do not paste passwords, API keys, private user data, private organization code, or confidential documents into an AI tool. Do not claim you researched, tested, or wrote something yourself if that is not true. AI output can be outdated, incorrect, insecure, or incomplete; you remain responsible for checking it.

## 8. Test before submission

Test the actual requirement, not just whether the program starts.

### Useful test cases

- A normal valid input produces the expected result.
- Empty, malformed, or unsupported input shows a clear message.
- Missing fields and unexpected values are handled.
- Duplicate records, files, or URLs do not cause accidental data loss.
- Network timeouts, unavailable pages, and API errors are visible.
- Output files open and contain the expected information.
- Existing files are not silently overwritten.
- The program can be installed and run using the documented steps.

Use small sample files and mock or saved pages when possible. This makes tests repeatable and avoids repeatedly contacting public websites. Never test automation on a website, folder, account, or dataset unless you are authorized to do so.

If the project has automated tests, include the command to run them in its README. If it does not, write down the manual test steps and results. Fix errors caused by your changes before submitting; explain any known limitations clearly.

## 9. Document the finished project

Every project repository should have a useful `README.md` that answers:

1. **What does it do?** Give a short description and list the main features.
2. **What is required?** State the supported Python version, external tools, and dependencies.
3. **How do I install it?** Give exact environment and installation commands.
4. **How do I configure it?** Explain `.env.example` or other settings without including secrets.
5. **How do I run it?** Show commands and expected local address or output.
6. **How do I use it?** Give a short, ordered example.
7. **How do I test it?** Include test or manual verification steps.
8. **What are the limitations?** Mention unsupported inputs, sources, or features.
9. **Who created it?** Include the intern's name and project title where appropriate.

Add screenshots or a short demo when useful. Use sample data and remove personal information before sharing screenshots.

## 10. Submit the work through GitHub

Follow the instructor's chosen process: a class repository, a personal repository, or a fork and pull request. Confirm the repository name, destination branch, and submission method before pushing. Do not upload student work to a public repository if the course requires a private one.

### Recommended Git workflow

Use the repository URL and branch names provided for your course:

```text
git clone <repository-url>
cd <repository-folder>
git switch -c feature/<short-project-name>
```

After making changes, review and submit them:

```text
git status
git diff
git add <project-folder>
git diff --cached --check
git diff --cached
git commit -m "Add <project name>"
git push -u origin feature/<short-project-name>
```

Replace placeholders with real values. If the repository is already cloned, do not clone it again; create a new branch in the existing working copy. Review staged files carefully before committing. Do not use `git add .` without checking what it will include.

If your instructor requires a pull request, open one from your feature branch to the requested base branch. Give it a clear title and explain the features, setup, tests, and known limitations. If the course requires direct submission instead, provide the repository URL and branch or commit as instructed.

### Final GitHub checklist

- The repository is accessible to the instructor and has the correct visibility.
- The project has a clear name and a complete README.
- Source code, tests, sample data, and dependency files are included as appropriate.
- `.venv`, `.env`, private data, large generated files, and secrets are not committed.
- `.env.example` contains placeholders only.
- The project installs and runs using the documented instructions.
- Tests or manual checks have been completed.
- The submission link, branch, or pull request has been sent through the required course channel.

### Submission flow

```mermaid
flowchart TD
    A[Finish features and tests] --> B[Review README and requirements]
    B --> C[Check Git status and staged files]
    C --> D{Secrets or private files present?}
    D -->|Yes| E[Remove them and update ignore rules]
    E --> C
    D -->|No| F[Commit to feature branch]
    F --> G[Push to assigned GitHub repository]
    G --> H{Pull request required?}
    H -->|Yes| I[Open PR to requested branch]
    H -->|No| J[Submit repository link as instructed]
    I --> K[Share PR link]
    J --> K
```

## 11. Definition of complete

A project is ready to submit when:

- Its required user flow works from input to output.
- Normal cases and important error cases have been tested.
- It does not silently lose, overwrite, or expose data.
- Its dependencies and setup steps are documented.
- The README explains how to configure, run, use, and test it.
- GitHub contains the correct files and no secrets or unapproved data.
- You can explain how the important parts work and demonstrate the result.