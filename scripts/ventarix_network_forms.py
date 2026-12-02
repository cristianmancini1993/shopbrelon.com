# -*- coding: utf-8 -*-
"""Adrice Network form credentials per Ventarix™ offer id."""
from __future__ import annotations

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
ACTION = "https://offers.adricenetwork.com/forms/html/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"

FORMS: dict[str, dict[str, str]] = {
    "1298": {"lp": "1317", "key": "0edd4dadc0e938b7a0d54ffad124a3a2c42d596e"},
    "3061": {"lp": "3095", "key": "a364e60708ae65cd9399694c587dbf0d35f92627"},
    "3063": {"lp": "3097", "key": "b200ae42808261f4984d6826a8c86d4b59ea369c"},
    "3065": {"lp": "3099", "key": "4dd56a1fbff5e5e596425a8ae4d053f946c280b3"},
    "3066": {"lp": "3100", "key": "0c73347af6de8842b1c72233d1d1bd94d21c329b"},
    "3292": {"lp": "3327", "key": "221f69d8a33ccd477f31b6a9bd3a31772d74e348"},
    "3293": {"lp": "3328", "key": "8f28f273d873e02e45850bb1173e2ab74b132588"},
    "3294": {"lp": "3329", "key": "0f61db5394154c55d5f31b942b2555e99779f0f2"},
    "3344": {"lp": "3380", "key": "31781d90c71a580f828c74cf2cd6246a91be450f"},
    "3354": {"lp": "3390", "key": "3ac52a724603ea395a4d6100336c8c857e9ce8e0"},
    "4243": {"lp": "4283", "key": "eaca5ad477ebf9b8e4372946abb91d96d8c3ece2"},
}

CPA: dict[str, float] = {
    "1298": 15.0,
    "3061": 18.0,
    "3063": 16.0,
    "3065": 19.0,
    "3066": 15.0,
    "3292": 15.0,
    "3293": 15.0,
    "3294": 15.0,
    "3344": 16.0,
    "3354": 20.0,
    "4243": 15.0,
}


def resolve_form(offer_id: str) -> tuple[dict[str, str], str | None]:
    """Return (credentials, warning)."""
    oid = str(offer_id)
    if oid not in FORMS or not FORMS[oid].get("key"):
        return {"lp": "", "key": ""}, f"offer {oid}: missing form lp/key"
    return FORMS[oid], None
