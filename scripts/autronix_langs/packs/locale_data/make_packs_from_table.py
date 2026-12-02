#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLE = ROOT / "translations_table.py"


def main() -> None:
    spec = importlib.util.spec_from_file_location("translations_table", TABLE)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)

    build = ROOT.parent / "build_native_packs.py"
    spec2 = importlib.util.spec_from_file_location("build_native_packs", build)
    b = importlib.util.module_from_spec(spec2)
    assert spec2.loader is not None
    spec2.loader.exec_module(b)

    for geo in ("si", "cz", "es", "pt", "pl", "de", "sk", "lv"):
        vals = [mod.T[geo][k] for k in b.KEYS]
        faq = mod.FAQ[geo]
        ty = mod.TY_KW[geo]
        b._emit(geo, b._landing(vals), faq, ty)


if __name__ == "__main__":
    main()