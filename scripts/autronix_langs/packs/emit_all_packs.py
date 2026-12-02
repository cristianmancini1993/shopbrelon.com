#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

from autronix_langs._pack_util import ty_pack
from autronix_langs.packs.build_native_packs import KEYS, _emit, _landing
from autronix_langs.packs.locale_data.faq_native import FAQ
from autronix_langs.packs.locale_data.translations_table import GEOS, TY_KW
from autronix_langs.packs.locale_data import t_landing


def main() -> None:
    for geo in GEOS:
        if geo == "hu":
            continue
        vals = [t_landing.T[geo][k] for k in KEYS]
        ty = ty_pack(**TY_KW[geo])
        _emit(geo, _landing(vals), FAQ[geo], ty)


if __name__ == "__main__":
    main()