#!/usr/bin/env python3
"""Update Google Ads purchase conversion snippet on all thank-you pages."""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEND_TO = "AW-18460426465/y8WRCJmyucQdEOGBz-JE"
GOOGLE_ADS_ID = "AW-18460426465"
LEGACY_GOOGLE_ADS_ID = "AW-18369062499"


def _load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


_glacierair = _load_module("glacierair_network_forms", "glacierair_network_forms.py")
_fresha = _load_module("fresha_network_forms", "fresha_network_forms.py")
_skyvora = _load_module("skyvora_network_forms", "skyvora_network_forms.py")
_cozano = _load_module("cozano_network_forms", "cozano_network_forms.py")

GLACIERAIR_CPA: dict[str, float] = _glacierair.CPA
FRESHA_CPA: dict[str, float] = _fresha.CPA
SKYVORA_CPA: dict[str, float] = _skyvora.CPA
COZANO_CPA: dict[str, float] = _cozano.CPA

FOLD360_CPA = {
    "it": 1.0,
    "pl": 19.0,
    "si": 19.0,
    "cz": 20.0,
    "sk": 20.0,
    "hu": 20.0,
}

HYPERTRIMMER_CPA = {
    "pl": 21.0,
    "cz": 21.0,
    "hu": 21.0,
    "sk": 21.0,
}

BRIGHTEYE_CPA = {
    "2351": 17.0,
    "2353": 17.0,
    "2359": 17.0,
    "3849": 17.0,
    "2583": 16.0,
    "2584": 16.0,
    "2585": 16.0,
    "3092": 16.0,
    "3850": 16.0,
}

TRANSLY_CPA = {
    "2930": 19.0,
    "2931": 16.0,
    "2932": 16.0,
    "2933": 16.0,
    "3153": 16.0,
    "3154": 16.0,
    "3155": 16.0,
}

DEFAULT_HYPERTRIMMER_CPA = 1.0
DEFAULT_DUSTRO_CPA = 13.0
DEFAULT_BRIGHTEYE_CPA = 13.0
DEFAULT_TRANSLY_CPA = 13.0
DEFAULT_FRESHA_CPA = 13.0
DEFAULT_SKYVORA_CPA = 18.0
DEFAULT_COZANO_CPA = 13.0

CONVERSION_SNIPPET_RE = re.compile(
    r"\n(?:<!-- (?:CPA|Google Ads|Event snippet)[^\n]*-->\n)?\n*"
    r"<script>\n"
    r"(?:  \(function \(\) \{[\s\S]*?gtag\('event', 'conversion', \{[\s\S]*?\}\);\n  \}\)\(\);\n|"
    r"  gtag\('event', 'conversion', \{[\s\S]*?\}\);\n)"
    r"</script>\n*",
    re.MULTILINE,
)


def cpa_for_path(path: Path) -> float:
    parts = path.parts
    geo = parts[-3] if len(parts) >= 3 else ""
    slug = parts[-2] if len(parts) >= 2 else ""

    prefix_map = (
        ("glacierair-", GLACIERAIR_CPA, 15.0),
        ("fresha-", FRESHA_CPA, DEFAULT_FRESHA_CPA),
        ("transly-", TRANSLY_CPA, DEFAULT_TRANSLY_CPA),
        ("brighteye-", BRIGHTEYE_CPA, DEFAULT_BRIGHTEYE_CPA),
        ("cozano-", COZANO_CPA, DEFAULT_COZANO_CPA),
    )

    for prefix, cpa_dict, default in prefix_map:
        if slug.startswith(prefix):
            offer_id = slug.replace(prefix, "")
            return float(cpa_dict.get(offer_id, default))

    if slug.endswith("-skyvora"):
        offer_id = slug.replace("-skyvora", "")
        return float(SKYVORA_CPA.get(offer_id, DEFAULT_SKYVORA_CPA))

    if slug.startswith("dustro-"):
        return DEFAULT_DUSTRO_CPA

    if slug == "fold360":
        return float(FOLD360_CPA.get(geo, 1.0))

    if slug == "hypertrimmer":
        return float(HYPERTRIMMER_CPA.get(geo, DEFAULT_HYPERTRIMMER_CPA))

    if slug == "dustro":
        return DEFAULT_DUSTRO_CPA

    if slug == "fresha":
        return DEFAULT_FRESHA_CPA

    if slug == "brighteye":
        return DEFAULT_BRIGHTEYE_CPA

    if slug == "transly":
        return DEFAULT_TRANSLY_CPA

    if slug == "skyvora":
        return DEFAULT_SKYVORA_CPA

    if slug == "cozano":
        return DEFAULT_COZANO_CPA

    return 15.0


def format_cpa(value: float) -> str:
    if value == int(value):
        return f"{int(value)}.0"
    return f"{value:g}"


def build_snippet(cpa: float) -> str:
    value = format_cpa(15.0)
    return f"""
<!-- Event snippet for CONVERSIONI ACC - 1217 - MARYNA conversion page -->
<script>
  gtag('event', 'conversion', {{
      'send_to': '{SEND_TO}',
      'value': {value},
      'currency': 'USD',
      'transaction_id': ''
      // 'new_customer': true /* calculate dynamically, populate with true/false */,
  }});
</script>
"""


def ensure_gtag_ads_account(text: str) -> str:
    loader = f"https://www.googletagmanager.com/gtag/js?id={GOOGLE_ADS_ID}"
    if loader not in text:
        legacy_loader = f"https://www.googletagmanager.com/gtag/js?id={LEGACY_GOOGLE_ADS_ID}"
        text = text.replace(
            legacy_loader + '"></script>',
            legacy_loader + '"></script>\n'
            f'<script async src="{loader}"></script>',
            1,
        )
    config_line = f"gtag('config', '{GOOGLE_ADS_ID}');"
    if config_line not in text:
        text = text.replace(
            f"gtag('config', '{LEGACY_GOOGLE_ADS_ID}');",
            f"gtag('config', '{LEGACY_GOOGLE_ADS_ID}');\n\n  {config_line}",
            1,
        )
    return text


def update_site_config(text: str, cpa: float) -> str:
    value = format_cpa(15.0)
    text = text.replace("CONVERSION_CURRENCY: 'EUR'", "CONVERSION_CURRENCY: 'USD'")
    text = re.sub(
        r"GOOGLE_ADS_CONVERSION_SEND_TO:\s*'[^']*'",
        f"GOOGLE_ADS_CONVERSION_SEND_TO: '{SEND_TO}'",
        text,
    )
    if "CONVERSION_VALUE:" in text:
        text = re.sub(r"CONVERSION_VALUE:\s*[0-9.]+", f"CONVERSION_VALUE: {value}", text)
    return text


def update_thank_you(path: Path) -> float:
    cpa = cpa_for_path(path)
    text = path.read_text(encoding="utf-8")
    text = CONVERSION_SNIPPET_RE.sub("\n", text)
    for old_send in (
        "AW-18369062499/Jh_TCPLf2fEcEN-V_JlE",
        "AW-18369062499/9FfVCL3IloEdEOPMhrdE",
        "AW-18369062499/oAeTCOrzo-gcEK3K5KlE",
        SEND_TO,
    ):
        text = text.replace(old_send, "__SEND_TO_PLACEHOLDER__")
    text = text.replace("__SEND_TO_PLACEHOLDER__", SEND_TO)
    text = re.sub(
        r"<!-- Event snippet for CONVERSIONI[^>]*-->",
        "<!-- Event snippet for CONVERSIONI ACC - 1217 - MARYNA conversion page -->",
        text,
    )
    text = text.replace("'currency': 'EUR'", "'currency': 'USD'")
    text = ensure_gtag_ads_account(text)
    text = update_site_config(text, cpa)

    snippet = build_snippet(cpa)
    if snippet.strip() not in text:
        text = text.replace("</body>", snippet + "\n</body>")

    path.write_text(text, encoding="utf-8")
    return cpa


def main() -> None:
    updated = 0
    for path in sorted(ROOT.glob("**/thank-you.html")):
        cpa = update_thank_you(path)
        print(f"{path.relative_to(ROOT)} -> CPA {cpa}")
        updated += 1
    print(f"\nUpdated {updated} thank-you pages.")


if __name__ == "__main__":
    main()
