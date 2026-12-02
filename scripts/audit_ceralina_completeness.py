#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ensure hero lead + why blocks have full paragraphs (no Italian leftovers, min length)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IT = ROOT / "it" / "ceralina" / "landing.html"

LANDINGS = [
    ROOT / "de/ceralina-3177/landing.html",
    ROOT / "pl/ceralina-1386/landing.html",
    ROOT / "hu/ceralina-1382/landing.html",
    ROOT / "ro/ceralina-1387/landing.html",
    ROOT / "es/ceralina-3176/landing.html",
    ROOT / "pt/ceralina-1476/landing.html",
    ROOT / "lt/ceralina-3178/landing.html",
    ROOT / "lv/ceralina-4095/landing.html",
    ROOT / "cz/ceralina-1873/landing.html",
    ROOT / "sk/ceralina-1874/landing.html",
    ROOT / "si/ceralina-1875/landing.html",
    ROOT / "hr/ceralina-1876/landing.html",
]


def hero_len(html: str) -> int:
    m = re.search(r'class="lead hero-lead-intro">(.*?)</p>', html, re.DOTALL)
    return len(m.group(1)) if m else 0


def why_paras(html: str) -> list[int]:
    block = re.findall(r'<section class="why-block.*?</section>', html, re.DOTALL)
    lens = []
    for sec in block[:3]:
        ps = re.findall(r"<p(?:[^>]*)>(.*?)</p>", sec, re.DOTALL)
        # body paras exclude benefit-tags and italic count separately
        for p in ps:
            if "benefit-tags" in p:
                continue
            text = re.sub(r"<[^>]+>", "", p).strip()
            if text:
                lens.append(len(text))
    return lens


def main() -> None:
    it_html = IT.read_text(encoding="utf-8")
    it_hero = hero_len(it_html)
    it_why = why_paras(it_html)
    print(f"IT hero chars={it_hero}, why para lens={it_why}")
    errors = 0
    for path in LANDINGS:
        html = path.read_text(encoding="utf-8")
        h = hero_len(html)
        w = why_paras(html)
        issues = []
        if h < it_hero * 0.55:
            issues.append(f"hero too short ({h} vs IT {it_hero})")
        if len(w) < 6:
            issues.append(f"why blocks missing paragraphs ({len(w)})")
        elif min(w) < 40:
            issues.append(f"short why para min={min(w)}")
        posix = path.as_posix()
        if "FÜR DEN TÄGLICHEN" in html and "/de/ceralina" not in posix:
            issues.append("German leak in non-DE page")
        if "graças ao" in html and "/pt/ceralina" not in posix:
            issues.append("Portuguese leak on non-PT page")
        if "řeší přilnavost" in html and "cz/ceralina" not in str(path) and "sk/ceralina" not in str(path):
            issues.append("Czech leak")
        if issues:
            errors += 1
            print("FAIL", path.relative_to(ROOT), "; ".join(issues))
        else:
            print("OK", path.relative_to(ROOT))
    if errors:
        raise SystemExit(errors)


if __name__ == "__main__":
    main()
