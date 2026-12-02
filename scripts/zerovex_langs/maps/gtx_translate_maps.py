#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build locale JSON maps via Google gtx translate (Spanish -> target)."""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

MAPS = Path(__file__).resolve().parent
ES_PATH = MAPS / "es_strings.json"

LANG_TARGETS = {
    "pt": "pt-PT",
    "de": "de",
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "cz": "cs",
    "lv": "lv",
}

FEAT1_P = {
    "pt": "Entrega cómoda em todo Portugal",
    "de": "Bequeme Lieferung in ganz Deutschland",
    "pl": "Wygodna dostawa w całej Polsce",
    "hu": "Kényelmes kiszállítás egész Magyarországon",
    "sk": "Pohodné doručenie po celom Slovensku",
    "cz": "Pohodlné doručení po celé České republice",
    "lv": "Ērta piegāde visā Latvijā",
}

DELIVERY_ES = "Entrega cómoda en toda España"

TOKEN_RE = re.compile(
    r"(<[^>]+>|Zerovex™|__PRICE__|−50%|2500 W|1200 ml|→|"
    r"[⚡💧🌿✔✖👇📋📞🔐🔒🔥🕒🛡️⏰⚠️]+|"
    r"\d+[.,]\d+|\d+–\d+|\d+–\d+ h|\d+ segundos|\d+ niveles)"
)


def protect(text: str) -> tuple[str, list[str]]:
    tokens: list[str] = []

    def repl(m: re.Match[str]) -> str:
        tokens.append(m.group(0))
        return f"⟦{len(tokens) - 1}⟧"

    return TOKEN_RE.sub(repl, text), tokens


def unprotect(text: str, tokens: list[str]) -> str:
    for i, tok in enumerate(tokens):
        for pat in (f"⟦{i}⟧", f"[[{i}]]", f"{{{i}}}", f"＜{i}＞"):
            text = text.replace(pat, tok)
    return text


def gtx_translate(text: str, target: str) -> str:
    q = urllib.parse.quote(text)
    url = (
        "https://translate.googleapis.com/translate_a/single"
        f"?client=gtx&sl=es&tl={target}&dt=t&q={q}"
    )
    for attempt in range(6):
        try:
            raw = urllib.request.urlopen(url, timeout=30).read().decode("utf-8")
            data = json.loads(raw)
            parts = [chunk[0] for chunk in data[0] if chunk[0]]
            return "".join(parts)
        except Exception as exc:
            wait = min(15, 1.5 ** attempt)
            print(f"    retry {attempt + 1} ({wait:.1f}s): {exc}")
            time.sleep(wait)
    raise RuntimeError(f"translate failed: {text[:40]}...")


def translate_one(src: str, target: str) -> str:
    if src == "placeholder":
        return "placeholder"
    protected, tokens = protect(src)
    out = gtx_translate(protected, target)
    return unprotect(out, tokens)


def build_map(code: str, sources: list[str]) -> dict[str, str]:
    target = LANG_TARGETS[code]
    table: dict[str, str] = {}
    for i, src in enumerate(sources, 1):
        table[src] = translate_one(src, target)
        if src == DELIVERY_ES:
            table[src] = FEAT1_P[code]
        if i % 25 == 0 or i == len(sources):
            print(f"  {code}: {i}/{len(sources)}")
        time.sleep(0.12)
    return table


def main() -> None:
    import sys

    sources: list[str] = json.loads(ES_PATH.read_text(encoding="utf-8"))
    assert len(sources) == 160
    codes = [c for c in LANG_TARGETS if c in (sys.argv[1:] or LANG_TARGETS)]
    for code in codes:
        print("LANG", code)
        table = build_map(code, sources)
        path = MAPS / f"{code}.json"
        path.write_text(json.dumps(table, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
