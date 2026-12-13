from pathlib import Path

log_path = Path("log.txt")
if not log_path.exists():
    print("Create a log.txt file in this folder first.")
else:
    lines = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
    errors = [line for line in lines if "ERROR" in line.upper()]
    print("Total errors:", len(errors))
    for line in errors:
        print(line)
