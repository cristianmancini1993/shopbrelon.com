# -*- coding: utf-8 -*-
"""Footer navigation labels for Autronix™ localized landings."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_LABELS as _VX_LABELS

FOOTER_LABELS: dict[str, tuple[str, ...]] = {
    k: _VX_LABELS[k]
    for k in ("hu", "sl", "cs", "es", "pt", "pl", "de", "sk", "lv")
}