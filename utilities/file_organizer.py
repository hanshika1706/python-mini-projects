from pathlib import Path
import shutil

folder = Path(input("Folder to organise: ")).expanduser()
if not folder.is_dir():
    raise SystemExit("That folder does not exist.")

for item in folder.iterdir():
    if not item.is_file():
        continue
    extension = item.suffix.lower().lstrip(".") or "no_extension"
    destination = folder / extension
    destination.mkdir(exist_ok=True)
    target = destination / item.name
    if target.exists():
        print(f"Skipping existing file: {target}")
        continue
    shutil.move(str(item), str(target))
    print(f"Moved {item.name} -> {destination.name}/")
