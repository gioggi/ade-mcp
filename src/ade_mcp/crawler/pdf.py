"""PDF → markdown. Nessun OCR: un PDF senza testo si segnala e non si scrive."""

from __future__ import annotations

import importlib
import re
from typing import Any

from ade_mcp.crawler.errori import ErroreRisorsa
from ade_mcp.crawler.meta import unisce_sillabe

_MINIMO_CARATTERI = 40

# Link markdown con uno schema diverso da http(s)/mailto (es. ``javascript:`` nei PDF delle guide).
# L'href può contenere un livello di parentesi annidate: ``javascript:kernel.go('doc',{...})``.
_LINK_NON_WEB = re.compile(
    r"\[([^\]]*)\]\((?!(?:https?|mailto):)[A-Za-z][A-Za-z0-9+.-]*:(?:[^()\s]|\([^()]*\))*\)"
)


def rimuove_link_non_web(testo: str) -> str:
    """Toglie i link con schemi non web (``javascript:``, ``file:``...) e ne lascia il testo."""
    return _LINK_NON_WEB.sub(r"\1", testo)


def pdf_a_markdown(body: bytes) -> str:
    if not body.startswith(b"%PDF"):
        raise ErroreRisorsa("il file non è un PDF")
    # Librerie senza stub: l'import esplicito non passa mypy --strict.
    pymupdf: Any = importlib.import_module("pymupdf")
    pymupdf4llm: Any = importlib.import_module("pymupdf4llm")
    try:
        documento: Any = pymupdf.open(stream=body, filetype="pdf")
    except Exception as exc:
        raise ErroreRisorsa(f"PDF non leggibile: {exc.__class__.__name__}") from exc
    try:
        estratto: Any = pymupdf4llm.to_markdown(
            documento,
            ignore_images=True,
            show_progress=False,
            write_images=False,
        )
    except Exception as exc:
        raise ErroreRisorsa(f"PDF non leggibile: {exc.__class__.__name__}") from exc
    finally:
        chiudi: Any = getattr(documento, "close", None)
        if callable(chiudi):
            chiudi()
    if not isinstance(estratto, str):
        raise ErroreRisorsa("PDF senza testo")
    testo = rimuove_link_non_web(unisce_sillabe(estratto)).strip()
    if len(testo) < _MINIMO_CARATTERI:
        raise ErroreRisorsa("PDF senza testo")
    return testo
