# Day 3 Assignment – Live Cricket Score Automation

## Project Overview
This project uses Python and Playwright to automate a web browser and capture a live cricket score from Cricbuzz.

## Technologies Used
- Python
- Playwright
- Microsoft Edge Browser
- Git and GitHub

## Features
- Opens Cricbuzz automatically using Microsoft Edge.
- Waits for the required score element.
- Extracts and displays the cricket score in the terminal.
- Captures a full-page screenshot.
- Captures a browser viewport screenshot.
- Handles timeout errors when the score element is unavailable.

## Project Files
- `cricbuzz_score.py` – Main Python automation script.
- `score.png` – Full-page screenshot.
- `score_viewport.png` – Browser viewport screenshot.
- `.gitignore` – Excludes unnecessary files from Git tracking.

## How to Run

Install Playwright:

```bash
pip install playwright
playwright install chromium
```

Run the program:

```bash
python cricbuzz_score.py
```

## Sample Output

```text
LIVE CRICKET SCORE
-------------------
345-4 (42.1)

Full-page screenshot saved as score.png
Viewport screenshot saved as score_viewport.png
```

*Note: The displayed score is an example from a test run, not a guaranteed current score.*

## Learning Outcomes
- Understanding browser automation using Playwright.
- Working with CSS selectors.
- Waiting for dynamically loaded web elements.
- Extracting text from a web page.
- Capturing screenshots using Python.
- Managing a project using Git and GitHub.

## Author
Yuvaraj S
