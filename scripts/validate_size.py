"""Check a desktop ZIP against an illustrative package budget."""
import sys
from pathlib import Path
file = Path(sys.argv[1])
limit = 10 * 1024 * 1024
size = file.stat().st_size
if not 0 < size <= limit:
    raise SystemExit(f"Desktop package outside budget: {size} bytes")
print(f"Desktop package: {size} / {limit} bytes")
