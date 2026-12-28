"""Record and verify the SHA-256 of a desktop simulation ZIP."""
import argparse
import hashlib
from pathlib import Path

def digest(file):
    with file.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["create", "verify"])
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    archive = args.archive
    manifest = archive.with_name(archive.name + ".sha256")
    expected = f"{digest(archive)}  {archive.name}\n"
    if args.mode == "create":
        manifest.write_text(expected, encoding="utf-8")
    elif manifest.read_text(encoding="utf-8") != expected:
        raise SystemExit("Checksum mismatch")
    print(f"{args.mode}: {archive.name} OK")
if __name__ == "__main__":
    main()
