import re
import sys


def read_file(filepath):
    """Read and return the UTF-8 contents of filepath."""
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def convert_dates(text):
    """Convert dates from DD-MM-YYYY format to YYYY-MM-DD format."""
    date_pattern = r"\b(\d{2})-(\d{2})-(\d{4})\b"
    return re.sub(date_pattern, r"\3-\2-\1", text)


def main(filepath="dates.txt"):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        text = read_file(filepath)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return

    converted_text = convert_dates(text)
    print("🗓  Converted text:")
    print(converted_text)


if __name__ == "__main__":
    main()
