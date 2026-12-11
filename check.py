"""Checks that every local file linked from the built site actually exists."""
import re
from pathlib import Path

docs = Path("docs")

if not docs.exists():
    raise SystemExit("No 'docs' folder found. Run python3 freeze.py first.")

problems = 0

for page in docs.glob("*.html"):
    html = page.read_text(encoding="utf-8")
    for link in re.findall(r'(?:src|href|srcset)="([^"]+)"', html):
        if link.startswith(("http", "#", "mailto:", "data:")):
            continue
        target = (page.parent / link.split("#")[0].split("?")[0]).resolve()
        if not target.exists():
            print(f"MISSING in {page.name}: {link}")
            problems += 1

if problems == 0:
    print("All good! Every linked file exists.")
else:
    print(f"{problems} problem(s) found.")