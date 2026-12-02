# -*- coding: utf-8 -*-
from __future__ import annotations

import json
from pathlib import Path

_VX = Path(__file__).resolve().parent / "vx"


def _load(name: str) -> list[str]:
    return json.loads((_VX / f"{name}.json").read_text(encoding="utf-8"))


PT = _load("pt")
CZ = _load("cz")
SK = _load("sk")
HR = _load("hr")
SI = _load("si")
LV = _load("lv")
