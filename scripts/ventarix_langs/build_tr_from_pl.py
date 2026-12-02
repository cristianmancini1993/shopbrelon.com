#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build vx_tr_{cz,sk,hr,si,pt,lv}.py from Polish value lists."""
from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
LANGS = SCRIPTS / "ventarix_langs"
sys.path.insert(0, str(SCRIPTS))

from ventarix_langs.vx_tr_pl import _TR_PL

KEYS = list(_TR_PL.keys())
PL_VALS = list(_TR_PL.values())

HEADER = '# -*- coding: utf-8 -*-\nfrom __future__ import annotations\n\nTR_{code} = {{\n'

FOOTER = "\n}\n"


def emit(code: str, values: list[str]) -> None:
    if len(values) != len(KEYS):
        raise ValueError(f"{code}: need {len(KEYS)} values, got {len(values)}")
    tr = dict(zip(KEYS, values, strict=True))
    lines = [HEADER.format(code=code.upper())]
    for k, v in tr.items():
        lines.append(f"    {k!r}: {v!r},\n")
    lines.append(FOOTER)
    (LANGS / f"vx_tr_{code}.py").write_text("".join(lines), encoding="utf-8")
    print("wrote", f"vx_tr_{code}.py")


# European Portuguese, Czech, Slovak, Croatian, Slovenian, Latvian — native values (parallel to PL pack)
from ventarix_langs import tr_locale_values as tv  # noqa: E402

emit("pt", tv.PT)
emit("cz", tv.CZ)
emit("sk", tv.SK)
emit("hr", tv.HR)
emit("si", tv.SI)
emit("lv", tv.LV)
