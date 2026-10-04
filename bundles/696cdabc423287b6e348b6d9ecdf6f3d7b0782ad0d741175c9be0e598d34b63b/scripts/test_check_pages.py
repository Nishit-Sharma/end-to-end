"""Run with the same Python as check_pages.py; uses only stdlib and pypdf."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from pypdf import PdfWriter


with TemporaryDirectory() as directory:
    pdf = Path(directory) / "two-pages.pdf"
    writer = PdfWriter()
    for _ in range(2):
        writer.add_blank_page(width=612, height=792)
    writer.write(pdf)
    command = [sys.executable, str(Path(__file__).with_name("check_pages.py")), str(pdf)]
    for budget, mode, expected in [(2, "exact", 0), (1, "exact", 1),
                                   (3, "exact", 1), (3, "max", 0), (1, "max", 1)]:
        result = subprocess.run(command + ["--pages", str(budget), "--mode", mode],
                                capture_output=True, text=True)
        assert result.returncode == expected, result.stderr or result.stdout
        assert json.loads(result.stdout)["pages"] == 2
    for budget in ("0", "-1", "1.5", "two"):
        result = subprocess.run(command + ["--pages", budget], capture_output=True)
        assert result.returncode == 2
    pdf.write_bytes(b"invalid pdf")
    assert subprocess.run(command + ["--pages", "2"], capture_output=True).returncode == 2
    pdf.unlink()
    assert subprocess.run(command + ["--pages", "2"], capture_output=True).returncode == 2

print("Page-budget checks passed: exact, maximum, invalid budget, invalid/missing PDF.")
