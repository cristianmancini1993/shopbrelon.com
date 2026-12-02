#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate ventarix_langs/*.py from Romanian seed via machine translation."""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

from deep_translator import GoogleTranslator, MyMemoryTranslator

DIR = Path(__file__).resolve().parent
SCRIPTS = DIR.parent

LANG_MAP = {
    "es": "es",
    "de": "de",
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "si": "sl",
    "hr": "hr",
    "pt": "pt",
    "cz": "cs",
    "lv": "lv",
}

MODULE_HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {base!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''


def collect_strings(obj, out: set[str]) -> None:
    if isinstance(obj, str):
        out.add(obj)
    elif isinstance(obj, dict):
        for val in obj.values():
            collect_strings(val, out)
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            collect_strings(item, out)


def deep_map(obj, table: dict[str, str]):
    if isinstance(obj, str):
        return table.get(obj, obj)
    if isinstance(obj, dict):
        return {k: deep_map(v, table) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_map(x, table) for x in obj]
    if isinstance(obj, tuple):
        return tuple(deep_map(x, table) for x in obj)
    return obj


def translate_all(texts: list[str], target: str, source: str = "ro") -> dict[str, str]:
    memory_targets = {
        "es": "es-ES",
        "de": "de-DE",
        "pl": "pl-PL",
        "hu": "hu-HU",
        "sk": "sk-SK",
        "sl": "sl-SI",
        "hr": "hr-HR",
        "pt": "pt-PT",
        "cs": "cs-CZ",
        "lv": "lv-LV",
    }
    google = GoogleTranslator(source=source, target=target)
    memory = MyMemoryTranslator(source="ro-RO", target=memory_targets.get(target, target))
    out: dict[str, str] = {}
    total = len(texts)
    for i, src in enumerate(texts, start=1):
        if not src or src in out:
            continue
        translated = None
        for attempt in range(6):
            try:
                translated = google.translate(src)
                break
            except Exception as exc:
                wait = min(30, 2**attempt)
                print(f"  [{i}/{total}] retry {attempt + 1}: {exc}")
                time.sleep(wait)
        if not translated or translated == src:
            try:
                translated = memory.translate(src)
            except Exception:
                translated = src
        out[src] = translated or src
        if i % 8 == 0 or i == total:
            print(f"  {i}/{total} -> {target}")
        time.sleep(1.8)
    return out


def load_ro_pack() -> tuple[dict, dict]:
    spec = importlib.util.spec_from_file_location("builder", SCRIPTS / "ventarix_lang_packs_builder.py")
    builder = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(builder)
    ga_all = builder._load_ga()
    ro_ga = ga_all["ro"]
    ro_base = builder.build_base("ro", ro_ga, builder.VX["ro"])
    ro_ty = builder._ty_pack(ro_ga)
    return ro_base, ro_ty


def main() -> None:
    ro_base, ro_ty = load_ro_pack()
    # Romanian human seed (do not machine-translate)
    (DIR / "ro.py").write_text(
        MODULE_HEADER.format(base=ro_base, ty=ro_ty),
        encoding="utf-8",
    )
    print("wrote ro.py")

    strings: set[str] = set()
    collect_strings(ro_base, strings)
    collect_strings(ro_ty, strings)
    tpl = ro_base.get("kit_promo_accent_tpl", "")
    if tpl:
        strings.add(tpl)
    ordered = sorted(strings, key=len)

    only = sys.argv[1:] if len(sys.argv) > 1 else list(LANG_MAP.keys())
    cache_path = DIR / "_translation_cache.json"
    cache: dict[str, dict[str, str]] = {}
    if cache_path.exists():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))

    for code in only:
        if code not in LANG_MAP:
            continue
        target = LANG_MAP[code]
        if code in cache:
            table = cache[code]
        else:
            print("LANG", code, "from ro ->", target)
            table = translate_all(ordered, target, source="ro")
            cache[code] = table
            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

        base = deep_map(ro_base, table)
        if "kit_promo_accent_tpl" in base:
            base["kit_promo_accent_tpl"] = table.get(tpl, base["kit_promo_accent_tpl"])
        ty = {k: table.get(v, v) for k, v in ro_ty.items()}

        verified = table.get("Achiziție verificată", "Achiziție verificată")
        review_lbl = table.get("Recenzie", "Recenzie")
        base["rev1_h"] = f"{review_lbl} — Giulia"
        base["rev2_h"] = f"{review_lbl} — Marco"
        base["rev3_h"] = f"{review_lbl} — Anna"
        base["rev1_a"] = f"Giulia Ricci — {verified}"
        base["rev2_a"] = f"Marco Rossi — {verified}"
        base["rev3_a"] = f"Anna Moretti — {verified}"

        text = MODULE_HEADER.format(base=base, ty=ty)
        (DIR / f"{code}.py").write_text(text, encoding="utf-8")
        print("wrote", code)


if __name__ == "__main__":
    main()
