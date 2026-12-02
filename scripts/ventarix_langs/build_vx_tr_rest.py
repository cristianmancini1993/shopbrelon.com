#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit vx_tr_rest.py with PL->target tables (maintain translations in REST_PATCH)."""
from __future__ import annotations

import json
from pathlib import Path

from ventarix_langs.vx_tr_pl import _TR_PL
from ventarix_langs.vx_native_data import _map, _finish, _IT
import copy

ROOT = Path(__file__).resolve().parent
PATCH = json.loads((ROOT / "vx_rest_patch.json").read_text(encoding="utf-8"))


def _build_tr(pl_to: dict[str, str]) -> dict[str, str]:
    return {it: pl_to.get(pl, pl) for it, pl in _TR_PL.items()}


def main() -> None:
    lines = [
        "# -*- coding: utf-8 -*-",
        '"""Italian → locale tables derived from Polish seed."""',
        "from __future__ import annotations",
        "",
        "from ventarix_langs.vx_tr_pl import _TR_PL",
        "",
    ]
    for lang in ("hu", "sk", "si", "hr", "pt", "cz", "lv"):
        pl_to = PATCH[lang]
        tr = _build_tr(pl_to)
        missing = [pl for pl in _TR_PL.values() if pl not in pl_to]
        if missing:
            raise SystemExit(f"{lang} missing {len(missing)} pl strings, e.g. {missing[0][:60]!r}")
        lines.append(f"TR_{lang.upper()} = {tr!r}")
        lines.append("")
    (ROOT / "vx_tr_rest.py").write_text("\n".join(lines), encoding="utf-8")
    print("wrote vx_tr_rest.py")


if __name__ == "__main__":
    main()
