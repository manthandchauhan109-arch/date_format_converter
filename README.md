# Date Format Converter

A simple Python script that reads a text file (`dates.txt`) and converts dates from **`DD-MM-YYYY`** format to ISO **`YYYY-MM-DD`** format using regular expressions (`re.sub`).

## Features

- Detects `DD-MM-YYYY` dates using word boundaries (`\b(\d{2})-(\d{2})-(\d{4})\b`).
- Replaces them with `YYYY-MM-DD` while leaving the rest of the text unchanged.
- Includes a sample `dates.txt` file so the script runs out of the box.
- Handles missing input files gracefully and configures UTF-8 stdout for Windows terminals.
- No external dependencies required (uses Python's built-in `re` and `sys` modules).

## Project Structure

```text
date_format_converter/
├── date_converter.py   # File reader, regex converter, and CLI entrypoint
├── dates.txt           # Sample input text containing DD-MM-YYYY dates
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/date_format_converter.git
   cd date_format_converter
   ```

2. Run the script:
   ```bash
   python date_converter.py
   ```

### Example Input (`dates.txt`)

```text
Project kickoff date: 15-08-2026
Release deadline: 31-12-2026
Next review meeting: 05-01-2027
```

### Example Output

```text
🗓  Converted text:
Project kickoff date: 2026-08-15
Release deadline: 2026-12-31
Next review meeting: 2027-01-05
```

## Improvements Applied

- Fixed variable typo `data_pattern` → `date_pattern` and capitalized output header (`converted text` → `Converted text`).
- Added explicit `encoding="utf-8"` when reading files and `sys.stdout.reconfigure(encoding="utf-8")` so emoji output prints cleanly on Windows consoles.
- Added `FileNotFoundError` handling and included a sample `dates.txt` file.
- Note: The regex matches date shapes (`DD-MM-YYYY`) only and does not validate calendar correctness (such as month/day ranges).
