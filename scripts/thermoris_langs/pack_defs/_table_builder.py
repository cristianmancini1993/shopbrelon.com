# -*- coding: utf-8 -*-
"""Shared builder: Thermoris landing tables derived from CS master."""
from __future__ import annotations

from thermoris_langs.pack_defs.build_text_tables import CS, mutate


def _reviews(
    rev1_p: str,
    rev2_p: str,
    rev3_p: str,
    city1: str,
    city2: str,
    city3: str,
    verified: str,
    alt_prefix: str,
) -> dict[str, str]:
    return {
        "rev1_p": rev1_p,
        "rev1_a": f"Andrea Conti — {city1}, {verified}",
        "rev1_alt": f"{alt_prefix} Andrea",
        "rev2_p": rev2_p,
        "rev2_a": f"Giulia Ricci — {city2}, {verified}",
        "rev2_alt": f"{alt_prefix} Giulia",
        "rev3_p": rev3_p,
        "rev3_a": f"Paolo Ferrari — {city3}, {verified}",
        "rev3_alt": f"{alt_prefix} Paolo",
    }


def build_table(**kwargs) -> dict[str, str]:
    return mutate(CS, **kwargs)
