#!/usr/bin/env python3
"""Install Google Tag Manager container GTM-5BRP4RBS across all HTML pages."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GTM_ID = "GTM-5BRP4RBS"

HEAD_SNIPPET = f"""<!-- Google Tag Manager -->
<script async src="https://www.googletagmanager.com/gtm.js?id={GTM_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<!-- End Google Tag Manager -->
"""

BODY_SNIPPET = f"""<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


def patch(html: str) -> str:
    if GTM_ID in html:
        return html
    if "<head>" not in html.lower():
        return html

    html = re.sub(
        r"(<head>\s*)",
        r"\1\n" + HEAD_SNIPPET + "\n",
        html,
        count=1,
        flags=re.IGNORECASE,
    )

    if "ns.html?id=" + GTM_ID not in html:
        html = re.sub(
            r"(<body[^>]*>)",
            r"\1\n" + BODY_SNIPPET + "\n",
            html,
            count=1,
            flags=re.IGNORECASE,
        )
    return html


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*.html"):
        if ".backup" in path.parts:
            continue
        original = path.read_text(encoding="utf-8")
        updated = patch(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"GTM installed/updated on {changed} HTML files.")


if __name__ == "__main__":
    main()