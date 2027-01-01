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


# Nelle pagine con molti disegni vettoriali (riquadri, tabelle grafiche) pymupdf4llm può scartare
# il testo che considera parte della grafica. Si confronta ogni pagina con il testo semplice di
# pymupdf: se manca più di questa quota di parole, la pagina si rifà con i ripieghi sotto, in
# ordine. ``table_strategy="lines"`` recupera il testo e tiene le tabelle; ``ignore_graphics``
# recupera anche i casi peggiori ma appiattisce le tabelle. Se nessuno basta, vince chi perde meno.
_PERDITA_MASSIMA = 0.2
_RIPIEGHI: tuple[dict[str, object], ...] = (
    {"table_strategy": "lines"},
    {"ignore_graphics": True},
)
_PAROLE_MINIME = 30
_PAROLA = re.compile(r"[a-zàèéìòù0-9]{3,}")


def _parole(testo: str) -> list[str]:
    return _PAROLA.findall(re.sub(r"-\s*\n\s*", "", testo.lower()))


def quota_persa(testo_pagina: str, markdown: str) -> float:
    """Quota delle parole di ``testo_pagina`` che non compaiono nel markdown estratto."""
    attese = _parole(testo_pagina)
    if len(attese) < _PAROLE_MINIME:
        return 0.0
    presenti = set(_parole(markdown))
    return sum(1 for parola in attese if parola not in presenti) / len(attese)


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
    opzioni = {"ignore_images": True, "show_progress": False, "write_images": False}
    try:
        pagine: Any = pymupdf4llm.to_markdown(documento, page_chunks=True, **opzioni)
        testi: list[str] = []
        for numero, pagina in enumerate(pagine):
            semplice = str(documento[numero].get_text())
            migliore = str(pagina.get("text", ""))
            perdita = quota_persa(semplice, migliore)
            for ripiego in _RIPIEGHI:
                if perdita <= _PERDITA_MASSIMA:
                    break
                candidato = str(
                    pymupdf4llm.to_markdown(documento, pages=[numero], **ripiego, **opzioni)
                )
                if (nuova := quota_persa(semplice, candidato)) < perdita:
                    migliore, perdita = candidato, nuova
            testi.append(migliore)
    except Exception as exc:
        raise ErroreRisorsa(f"PDF non leggibile: {exc.__class__.__name__}") from exc
    finally:
        chiudi: Any = getattr(documento, "close", None)
        if callable(chiudi):
            chiudi()
    estratto = "\n\n".join(testi)
    testo = rimuove_link_non_web(unisce_sillabe(estratto)).strip()
    if len(testo) < _MINIMO_CARATTERI:
        raise ErroreRisorsa("PDF senza testo")
    return testo
