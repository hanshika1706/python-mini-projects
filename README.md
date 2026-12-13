# Python Mini Projects

A growing collection of small Python programs built while practising programming fundamentals, problem-solving, automation, and data handling.

> **Learning repository:** these projects range from beginner exercises to small command-line utilities. They are practice projects, not production-ready software.

## Repository structure

| Folder | What's inside |
|---|---|
| `basics/` | Core Python exercises: strings, loops, functions, files, matrices, and simple logic |
| `utilities/` | Calculator, password-strength checker, URL cleaner, and file organiser |
| `text_tools/` | Word-frequency counter and email slicer |
| `data_tools/` | JSON-to-CSV converter |
| `games/` | Number-guessing game |

## Project index

### Python fundamentals
- **Addition** — basic arithmetic.
- **Anagram checker** — compares two strings.
- **Base converter** — converts integers to binary, octal, or hexadecimal.
- **Caesar cipher** — a simple letter-shift exercise.
- **Dice simulator** — generates random dice rolls.
- **Duplicate file finder** — compares file hashes to flag possible duplicates.
- **IP validator** — validates IPv4 addresses.
- **Log analyzer** — counts error lines in a log file.
- **Markdown to HTML** — converts Markdown text to HTML.
- **Matrix multiplication** — multiplies two matrices.
- **Password generator** — generates a random password.
- **Simple chatbot** — responds to a few basic phrases.
- **Text file search** — finds matching lines in a text file.
- **To-do CLI** — adds and lists tasks during a session.
- **URL status checker** — requests a URL and displays its HTTP status.

### Utilities and data handling
- **Calculator** — performs arithmetic on a list of numbers.
- **Password strength checker** — checks a password against a few simple character rules.
- **URL cleaner** — removes query parameters and fragments from a URL.
- **File organiser** — sorts files into extension-based folders.
- **Word frequency counter** — counts words in input text.
- **JSON to CSV** — converts a list of JSON objects into a CSV file.
- **Email slicer** — separates the username and domain.
- **Number guessing game** — a terminal guessing game.

## Getting started

1. Clone the repository:
   ```bash
   git clone https://github.com/hanshika1706/python-mini-projects.git
   cd python-mini-projects
   ```

2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```

   Windows:
   ```bash
   .venv\Scripts\activate
   ```

   macOS / Linux:
   ```bash
   source .venv/bin/activate
   ```

3. Install the optional dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run any script from the repository root, for example:
   ```bash
   python basics/anagram_checker.py
   python utilities/calculator.py
   python games/number_guessing_game.py
   ```

## Notes

- Most scripts use the Python standard library.
- `markdown_to_html.py` needs the `markdown` package.
- `url_status_checker.py` needs `requests` and a working internet connection.
- `log_analyzer.py` expects a local `log.txt` file.
- `text_file_search.py` expects a local `file.txt` file.
- `json_to_csv.py` expects a `data.json` file containing a non-empty list of objects.
- Try file-organising and duplicate-finding exercises on a test folder with sample files first. Review what a script will do before running it on important data.
- The password checker is a basic educational heuristic; it is not a security audit or password-storage system.

## About

Maintained by [Hanshika](https://github.com/hanshika1706) as part of an ongoing Python learning journey.
