import hashlib
import os

seen = {}

for root, _, filenames in os.walk("."):
    for filename in filenames:
        path = os.path.join(root, filename)
        try:
            digest = hashlib.sha256()
            with open(path, "rb") as file:
                for chunk in iter(lambda: file.read(8192), b""):
                    digest.update(chunk)
            file_hash = digest.hexdigest()
        except (OSError, PermissionError):
            continue

        if file_hash in seen:
            print(f"Possible duplicate: {path} (matches {seen[file_hash]})")
        else:
            seen[file_hash] = path
