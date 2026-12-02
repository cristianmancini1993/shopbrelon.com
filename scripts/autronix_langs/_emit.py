# -*- coding: utf-8 -*-
"""Write autronix_langs/{geo}.py modules from pack definitions."""
from __future__ import annotations

from pathlib import Path

from autronix_langs._pack_util import faq_block, live_html, ty_pack

ROOT = Path(__file__).resolve().parent

MODULE = """# -*- coding: utf-8 -*-
from __future__ import annotations

from autronix_langs._shared import with_prices

_BASE = {landing!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
"""


def write_geo(geo: str, landing: dict, ty: dict[str, str]) -> None:
    path = ROOT / f"{geo}.py"
    path.write_text(MODULE.format(landing=landing, ty=ty), encoding="utf-8")
    print("wrote", path.name)


if __name__ == "__main__":
    from autronix_langs.packs import hu, si, cz, es, pt, pl, de, sk, lv

    for geo, mod in [
        ("hu", hu),
        ("si", si),
        ("cz", cz),
        ("es", es),
        ("pt", pt),
        ("pl", pl),
        ("de", de),
        ("sk", sk),
        ("lv", lv),
    ]:
        write_geo(geo, mod.LANDING, mod.TY)