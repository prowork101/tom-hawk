import subprocess
import sys
import tempfile
from pathlib import Path
script = Path(__file__).resolve().parents[2] / "scripts" / "package_manifest.py"
with tempfile.TemporaryDirectory() as tmp:
    archive = Path(tmp) / "example.zip"
    archive.write_bytes(b"example")
    for mode in ("create", "verify"):
        subprocess.run([sys.executable, str(script), mode, str(archive)], check=True)
    archive.write_bytes(b"changed")
    assert subprocess.run([sys.executable, str(script), "verify", str(archive)], capture_output=True).returncode != 0
print("Package helper: PASS")

size_script = script.with_name("validate_size.py")
with tempfile.TemporaryDirectory() as tmp:
    sample = Path(tmp) / "small.zip"
    sample.write_bytes(b"sample")
    subprocess.run([sys.executable, str(size_script), str(sample)], check=True)
    with sample.open("wb") as handle:
        handle.truncate(10 * 1024 * 1024 + 1)
    assert subprocess.run([sys.executable, str(size_script), str(sample)], capture_output=True).returncode != 0
print("Desktop size budget: PASS")
