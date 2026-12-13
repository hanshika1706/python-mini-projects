from pathlib import Path

word = input("Search word: ")
file_path = Path("file.txt")

if not file_path.exists():
    print("Create a file.txt in this folder first.")
else:
    for line_number, line in enumerate(file_path.read_text(encoding="utf-8").splitlines(), 1):
        if word.casefold() in line.casefold():
            print(f"Line {line_number}: {line}")
