# Python Projects

This workspace contains three small Python projects:

1. `calculator` — a simple interactive calculator
2. `file_organizer` — sorts files into folders by extension
3. `web_scraper` — scrapes quotes from a demo website and saves them to CSV

---

## 1. calculator

A command-line calculator that:
- asks for two numbers
- asks for an operator (`+`, `-`, `*`, `/`)
- performs the requested calculation
- prints the result

### Run
```powershell
cd \python_projects\calculator
python calculator.py
```

### Example
```
Enter first number: 5
Enter operator (+, -, *, /): *
Enter second number: 3
Result: 15.0
```

---

## 2. file_organizer

This script organizes files inside a folder by their extension. For each file in the target folder, it:
- detects the file extension
- creates a folder with that extension name (e.g. `PDF`, `JPG`, `TXT`)
- moves the file into the matching folder

### Run
```powershell
cd \python_projects\file_organizer
python file_organizer.py
```

The script will prompt you to enter the folder path to organize.

### Notes
- It only processes files; existing folders are skipped.
- It creates one folder per file extension.
- It can handle any extension, not just common ones like `pdf`, `jpg`, or `mp4`.

---

## 3. web_scraper

This script downloads content from a demo website and extracts quotes.
It:
- fetches `http://quotes.toscrape.com/`
- parses the page HTML
- extracts quote text and author names
- saves the results to `quotes.csv`

### Run
```powershell
cd \python_projects\web_scraper
python web_scraper.py
```

### Output
- `quotes.csv` will be created in the `web_scraper` folder
- The CSV contains two columns: `quote` and `author`

### Requirements
- Python 3
- `requests` library
- `beautifulsoup4` library

Install dependencies with:
```powershell
pip install requests beautifulsoup4
```

---

## Notes
- You can push this workspace to GitHub by initializing a Git repo in `c:\python_projects`.
- A top-level `README.md` like this is a good starting point to explain each project.
