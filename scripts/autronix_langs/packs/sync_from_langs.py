#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Restore packs/{geo}.py from hand-written autronix_langs/{geo}.py (_BASE/TY)."""
from __future__ import annotations

import ast
import re
from pathlib import Path

PACKS = Path(__file__).resolve().parent
LANGS = PACKS.parent


def _parse(path: Path) -> tuple[dict, dict]:
    src = path.read_text(encoding="utf-8")
    m = re.search(r"^_BASE = (\{.*?\})\n\nTY", src, re.S | re.M)
    m2 = re.search(r"^TY: dict\[str, str\] = (\{.*\})\n\n\ndef build", src, re.S | re.M)
    if not m or not m2:
        raise ValueError(f"Cannot parse {path}")
    return ast.literal_eval(m.group(1)), ast.literal_eval(m2.group(1))


def main() -> None:
    for geo in ("si", "cz", "es", "pt", "pl", "de", "sk", "lv", "hu"):
        lang = LANGS / f"{geo}.py"
        if not lang.exists():
            print("skip", geo, "(no lang module)")
            continue
        base, ty = _parse(lang)
        body = (
            "# -*- coding: utf-8 -*-\n"
            "from autronix_langs._pack_util import ty_pack\n\n"
            f"LANDING = {base!r}\n\n"
            f"TY = {ty!r}\n"
        )
        out = PACKS / f"{geo}.py"
        out.write_text(body, encoding="utf-8")
        print("synced", out.name, len(base), "keys")


if __name__ == "__main__":
    main()