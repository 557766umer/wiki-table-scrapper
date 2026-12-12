import csv
from pathlib import Path

TXT_FILE = Path("notes.txt")
CSV_FILE = Path("notes.csv")


def save_text_note(note: str, path: Path = TXT_FILE) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(note.strip() + "\n")


def read_text_notes(path: Path = TXT_FILE) -> list[str]:
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def save_csv_note(title: str, content: str, path: Path = CSV_FILE) -> None:
    file_exists = path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["title", "content"])
        writer.writerow([title.strip(), content.strip()])


def read_csv_notes(path: Path = CSV_FILE) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with open(path, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    # Populate sample text notes
    save_text_note("Review Python file I/O and CSV handling.")
    save_text_note("Practice using the with-statement so files close automatically.")
    save_text_note("Test reading and writing both plain text and CSV notes.")

    print("--- Text Notes ---")
    for line in read_text_notes():
        print(line)

    # Populate sample CSV notes
    save_csv_note("Internship", "Prepare notes saver script and sample files.")
    save_csv_note("Python Basics", 'Use newline="" when opening CSV files in Python on Windows.')
    save_csv_note("Git Workflow", "Verify all scripts and sample files before pushing.")

    print("\n--- CSV Notes ---")
    for row in read_csv_notes():
        print(f"{row['title']}: {row['content']}")
    save_csv_note("Internship", "Prepare notes saver script and sample files.")
    for row in read_csv_notes():
        print("CSV:", row["title"], "->", row["content"])