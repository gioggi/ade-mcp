"""Copia della sezione finta ``tests/fixtures/f24-demo``.

Così i test non dipendono dai contenuti reali scritti dal crawler.
"""

from __future__ import annotations

import shutil
from pathlib import Path

DEMO = Path(__file__).resolve().parent / "fixtures" / "f24-demo"


def contenuto_demo(tmp_path: Path) -> Path:
    root = tmp_path / "content-demo"
    shutil.copytree(DEMO, root / DEMO.name)
    return root
