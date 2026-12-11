"""Parti comuni a sito dinamico (FastAPI) e sito statico (GitHub Pages).

Le pagine costruiscono i link con ``url(nome, **parametri)``: il sito dinamico lo
risolve con le route di FastAPI, quello statico con percorsi di file.
"""

from __future__ import annotations

import html
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import markdown
from jinja2 import Environment, pass_context
from jinja2.runtime import Context
from markupsafe import Markup

from ade_mcp.core.query import Indice, VoceFiglio, VoceSezione
from ade_mcp.crawler.identita import CONTATTO
from ade_mcp.server.risposte import AVVERTENZA

DIR_SERVER = Path(__file__).resolve().parent
DIR_TEMPLATE = DIR_SERVER / "templates"
DIR_STATIC = DIR_SERVER / "static"
# Font ospitati in locale (niente richieste a Google dal browser): li scarica
# scripts/scarica_font.py. Se mancano, il CSS usa i font di sistema.
CSS_FONT = DIR_STATIC / "fonts" / "fonts.css"

REPO = CONTATTO
SUPPORTO = "info@giovanniesposito.it"
URL_MCP_LOCALE = "http://127.0.0.1:8000/mcp"

Url = Callable[..., str]

_HREF = re.compile(r"""href=(["'])(.*?)\1""", re.IGNORECASE)
_AGENZIA = re.compile(r"^agenzia://([a-z0-9-]+)(?:/documenti/([A-Za-z0-9._-]+))?/?$")
# Link relativi nelle schede: documenti/<id>.md punta a un documento della sezione.
_RELATIVO = re.compile(r"^documenti/([A-Za-z0-9._-]+)\.md$")


def configura(env: Environment) -> None:
    """Globali e filtri che ogni pagina si aspetta, salvo ``url``."""
    env.globals["avvertenza"] = AVVERTENZA
    env.globals["repo"] = REPO
    env.globals["supporto"] = SUPPORTO
    env.globals["url_mcp"] = URL_MCP_LOCALE
    env.globals["font_locali"] = CSS_FONT.is_file()
    env.filters["md"] = _filtro_md


@pass_context
def _filtro_md(ctx: Context, testo: str) -> Markup:
    url = ctx.get("url")
    return markdown_sicuro(testo, url if callable(url) else None)


def markdown_sicuro(testo: str, url: Url | None = None) -> Markup:
    """Il corpo è testo di terzi: si escapa l'HTML prima del markdown.

    I link ``agenzia://sezione``, ``agenzia://sezione/documenti/id`` e
    ``documenti/id.md`` diventano link alle pagine del sito; gli altri link non web
    diventano ``#``.
    """
    reso = markdown.markdown(html.escape(testo))

    def _href(match: re.Match[str]) -> str:
        quote, valore = match.group(1), match.group(2)
        if valore.startswith(("https://", "http://", "/", "#")):
            return match.group(0)
        if url is None:
            return f"href={quote}#{quote}"
        relativo = _RELATIVO.match(valore)
        if relativo is not None:
            destinazione = url("documento", id_documento=relativo.group(1))
            return f"href={quote}{html.escape(destinazione)}{quote}"
        interno = _AGENZIA.match(valore)
        if interno is not None:
            slug, documento = interno.group(1), interno.group(2)
            destinazione = (
                url("documento", id_documento=documento) if documento else url("sezione", slug=slug)
            )
            return f"href={quote}{html.escape(destinazione)}{quote}"
        return f"href={quote}#{quote}"

    return Markup(_HREF.sub(_href, reso))


def contesto(url: Url, **valori: Any) -> dict[str, Any]:
    return {"url": url, **valori}


@dataclass(frozen=True)
class VoceHome:
    """Sezione radice in home, con i totali dell'intero ramo."""

    slug: str
    titolo: str
    descrizione: str
    n_documenti: int
    aggiornato_al: date
    figli: list[VoceFiglio]


def voci_home(indice: Indice) -> list[VoceHome]:
    """Le radici dell'albero con documenti e data contati su tutte le sottosezioni.

    Le radici (``documentazione``, ``calcoli``) non hanno documenti propri: il
    conteggio diretto direbbe sempre 0.
    """
    voci: list[VoceHome] = []
    for voce in indice.elenca_sezioni(albero=False):
        if not isinstance(voce, VoceSezione):
            continue
        riepilogo = indice.riepilogo_albero(voce.slug)
        voci.append(
            VoceHome(
                slug=voce.slug,
                titolo=voce.titolo,
                descrizione=voce.descrizione,
                n_documenti=riepilogo.n_documenti,
                aggiornato_al=riepilogo.aggiornato_al,
                figli=indice.leggi_sezione(voce.slug, includi_elenco_documenti=False).figli,
            )
        )
    return voci
