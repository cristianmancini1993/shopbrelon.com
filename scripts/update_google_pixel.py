#!/usr/bin/env python3
"""Replace Google Ads gtag pixel ID across shopbrelon.com."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD_ID = "AW-18308074207"
NEW_ID = "AW-18369062499"
EXTENSIONS = {".html", ".py", ".js", ".md"}


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        if path.name == "update_google_pixel.py":
            continue
        original = path.read_text(encoding="utf-8")
        updated = original.replace(OLD_ID, NEW_ID)
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
            print(f"updated: {path.relative_to(ROOT)}")
    print(f"\nDone. {changed} files updated.")


if __name__ == "__main__":
    main()
