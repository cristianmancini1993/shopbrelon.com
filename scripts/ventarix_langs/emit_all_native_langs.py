#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-shot: vx JSON + lang .py modules + optional geo regen."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
LANGS_DIR = SCRIPTS / "ventarix_langs"


def main() -> None:
    sys.path.insert(0, str(SCRIPTS))
    subprocess.check_call([sys.executable, str(LANGS_DIR / "write_native_vx.py")], cwd=SCRIPTS)
    subprocess.check_call([sys.executable, str(LANGS_DIR / "emit_manual_native.py")], cwd=SCRIPTS)


if __name__ == "__main__":
    main()
