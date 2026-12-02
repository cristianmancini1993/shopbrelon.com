#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate {code}.json maps from es_strings.json via translation with tag protection."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

from deep_translator import GoogleTranslator, MyMemoryTranslator

MAPS = Path(__file__).resolve().parent
ES_PATH = MAPS / "es_strings.json"

LANG_MAP = {
    "pt": ("pt", "pt-PT"),
    "de": ("de", "de-DE"),
    "pl": ("pl", "pl-PL"),
    "hu": ("hu", "hu-HU"),
    "sk": ("sk", "sk-SK"),
    "cz": ("cs", "cs-CZ"),
    "lv": ("lv", "lv-LV"),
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

# Tokens to keep verbatim during translation
TOKEN_RE = re.compile(
    r"(<[^>]+>|Zerovex™|__PRICE__|−50%|2500 W|1200 ml|→|"
    r"[⚡💧🌿✔✖👇📋📞🔐🔒🔥🕒🛡️⏰⚠️🚚]+|"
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
        text = text.replace(f"⟦{i}⟧", tok)
        text = text.replace(f"[[{i}]]", tok)
        text = text.replace(f"{{{i}}}", tok)
    return text


def translate_one(src: str, google: GoogleTranslator, memory: MyMemoryTranslator) -> str:
    if src == "placeholder":
        return "placeholder"
    protected, tokens = protect(src)
    for attempt in range(5):
        try:
            out = google.translate(protected)
            if out:
                return unprotect(out, tokens)
        except Exception as exc:
            print(f"    google retry {attempt + 1}: {exc}")
            time.sleep(min(20, 2 ** attempt))
    try:
        out = memory.translate(protected)
        return unprotect(out or src, tokens)
    except Exception:
        return src


def build_map(code: str, sources: list[str]) -> dict[str, str]:
    google_tgt, memory_tgt = LANG_MAP[code]
    google = GoogleTranslator(source="es", target=google_tgt)
    memory = MyMemoryTranslator(source="es-ES", target=memory_tgt)
    table: dict[str, str] = {}
    total = len(sources)
    for i, src in enumerate(sources, 1):
        table[src] = translate_one(src, google, memory)
        if src == DELIVERY_ES and code in FEAT1_P:
            table[src] = FEAT1_P[code]
        if i % 20 == 0 or i == total:
            print(f"  {code}: {i}/{total}")
        time.sleep(0.35)
    return table


def main() -> None:
    sources: list[str] = json.loads(ES_PATH.read_text(encoding="utf-8"))
    assert len(sources) == 160
    for code in LANG_MAP:
        print("LANG", code)
        table = build_map(code, sources)
        assert len(table) == 160
        assert all(k in table for k in sources)
        out = MAPS / f"{code}.json"
        out.write_text(
            json.dumps(table, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print("wrote", out.name)


if __name__ == "__main__":
    main()
