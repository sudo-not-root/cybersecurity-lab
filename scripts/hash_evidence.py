import hashlib
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Usage: python3 hash_evidence.py <file>")
    sys.exit(1)

file_path = Path(sys.argv[1])

if not file_path.is_file():
    print("Error: File not found.")
    sys.exit(1)

sha256 = hashlib.sha256()

with file_path.open("rb") as file:
    for block in iter(lambda: file.read(65536), b""):
        sha256.update(block)

print("=== Digital Evidence Hashing ===")
print(f"File: {file_path.name}")
print(f"Size: {file_path.stat().st_size} bytes")
print(f"SHA-256: {sha256.hexdigest()}")
