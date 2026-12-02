# -*- coding: utf-8 -*-
"""Adrice Network form credentials per Thermoris™ offer id."""
from __future__ import annotations

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
ACTION = "https://offers.adricenetwork.com/forms/html/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"

FORMS: dict[str, dict[str, str]] = {
    "763": {"lp": "777", "key": "00fc620ca8846b41bae0296ad3141e5b66f9405f"},
    "1077": {"lp": "1096", "key": "4dc4ac09eae6242c2b65293023869def26e40866"},
    "1078": {"lp": "1097", "key": "61933477be6b774a30b2cf1755c258d403fbd801"},
    "1079": {"lp": "1098", "key": "834c1ee576cbb4a6de76ed9c3c3e736cb092aad6"},
    "1262": {"lp": "1281", "key": "6d186179cb8520a129a582216097ce91a7740764"},
    "1673": {"lp": "1693", "key": "8685745fc73468ae0dd061e62e5b25772dcaf27a"},
    "1737": {"lp": "1757", "key": "bbb091dc86087e47fd8bb7355e730a5f72820d7a"},
    "1851": {"lp": "1871", "key": "f0c6cee43ab145ee5317caa7bbf924c2e09aba50"},
    "2283": {"lp": "2308", "key": "da9ed3d6b2df0295a65354d21c568dfc3b702763"},
    "2285": {"lp": "2310", "key": "fa92727184172d470d621b1e78690fea4be33a4d"},
    "2919": {"lp": "2952", "key": "ff5da9ba68064256af08311eaa45653e215ddf14"},
    "3343": {"lp": "3379", "key": "5a721119b6e44ca2e47c0ad424006a7266de71bf"},
    "3426": {"lp": "3462", "key": "132064b1312ec293c50fd83e36741694c63566b5"},
    "3990": {"lp": "4030", "key": "1a3bc1f27e85ce75c2c8dcbf481c0c36dc3ffd6c"},
}

CPA: dict[str, float] = {oid: 15.0 for oid in FORMS}


def resolve_form(offer_id: str) -> tuple[dict[str, str], str | None]:
    oid = str(offer_id)
    creds = FORMS.get(oid)
    if creds is None:
        return {"lp": "", "key": ""}, f"offer {oid}: missing FORMS entry"
    if not creds.get("key"):
        return creds, f"offer {oid}: empty form key"
    return creds, None
