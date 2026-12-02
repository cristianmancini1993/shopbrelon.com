#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WAS_BY_NOW = {
    "79 €": "158 €",
    "89 €": "178 €",
    "69 €": "138 €",
    "329 zł": "658 zł",
    "1 799 Kč": "3 598 Kč",
    "397 lei": "794 lei",
    "29 999 Ft": "59 998 Ft",
}


def patch_price_blocks(html: str) -> str:
    for now, was in WAS_BY_NOW.items():
        html = re.sub(
            rf'<span class="was">[^<]*</span>\s*<span class="now">{re.escape(now)}</span>\s*<span class="pct">[^<]*</span>',
            f'<span class="was">{was}</span>\n      <span class="now">{now}</span>\n      <span class="pct">-50%</span>',
            html,
        )
        html = re.sub(
            rf'<span class="was">[^<]*</span>\s*<span class="now">{re.escape(now)}</span>\s*<span class="pct">[^<]*</span>',
            f'<span class="was">{was}</span>\n        <span class="now">{now}</span>\n        <span class="pct">-50%</span>',
            html,
        )
    html = html.replace('<span class="was">163 €</span>', '<span class="was">158 €</span>')
    return html


def main() -> None:
    for path in sorted(ROOT.glob("**/trevix*/landing.html")):
        html = path.read_text(encoding="utf-8")
        html = html.replace("-70%", "-50%")
        html = html.replace("−70%", "−50%")
        html = patch_price_blocks(html)
        html = re.sub(r'<span class="pct">[^<]*</span>', '<span class="pct">-50%</span>', html)
        path.write_text(html, encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
