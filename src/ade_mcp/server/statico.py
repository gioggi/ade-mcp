"""Sito statico per GitHub Pages: le stesse pagine del sito FastAPI, in file HTML.

Il server MCP non gira su Pages: il sito statico serve a consultare i documenti e
a spiegare come avviare l'MCP in locale (pagina ``installa``). La ricerca a testo
pieno resta nel server; qui ``cerca/`` è un elenco di tutti i documenti con un
filtro sul titolo.
"""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from ade_mcp.core.query import Indice, VoceSezione
from ade_mcp.server import pagine


@dataclass(frozen=True)
class EsitoSito:
    pagine: int
    sezioni: int
    documenti: int


@dataclass(frozen=True)
class VoceElenco:
    id: str
    titolo: str
    sezione: str
    titolo_sezione: str
    tipo: str


def costruisci_sito(index: Path, destinazione: Path, base: str = "/") -> EsitoSito:
    """Scrive il sito in ``destinazione`` (svuotata prima). ``base`` è il percorso
    da cui il sito è servito, per esempio ``/ade-mcp/`` per un sito di progetto."""
    base = _normalizza_base(base)
    url = _url_statico(base)
    env = Environment(
        loader=FileSystemLoader(pagine.DIR_TEMPLATE),
        autoescape=select_autoescape(["html"]),
    )
    pagine.configura(env)
    env.globals["statico"] = True

    if destinazione.exists():
        shutil.rmtree(destinazione)
    destinazione.mkdir(parents=True)
    shutil.copytree(
        pagine.DIR_STATIC,
        destinazione / "static",
        ignore=shutil.ignore_patterns(".gitkeep", "LEGGIMI.md"),
    )
    (destinazione / ".nojekyll").write_text("", encoding="utf-8")

    scritte = 0

    def scrivi(percorso: str, template: str, **valori: Any) -> None:
        nonlocal scritte
        file = destinazione / percorso
        file.parent.mkdir(parents=True, exist_ok=True)
        html = env.get_template(template).render(pagine.contesto(url, **valori))
        file.write_text(html, encoding="utf-8")
        scritte += 1

    with Indice(index) as indice:
        radici = _voci_sezione(indice.elenca_sezioni(albero=False))
        scrivi("index.html", "home.html", sezioni=pagine.voci_home(indice))
        scrivi("installa/index.html", "installa.html")
        scrivi(
            "404.html",
            "errore.html",
            messaggio="Pagina non trovata.",
            suggerimenti=[],
        )

        documenti: dict[str, VoceElenco] = {}
        slug_sezioni = _tutte_le_sezioni(indice, radici)
        for slug in slug_sezioni:
            scheda = indice.leggi_sezione(slug)
            scrivi(f"s/{slug}/index.html", "sezione.html", scheda=scheda)
            for voce in scheda.documenti or []:
                documenti.setdefault(
                    voce.id,
                    VoceElenco(
                        id=voce.id,
                        titolo=voce.titolo,
                        sezione=slug,
                        titolo_sezione=scheda.titolo,
                        tipo=voce.tipo.value,
                    ),
                )

        for id_documento in documenti:
            prima = indice.leggi_documento(id_documento)
            for parte in range(1, prima.parti_totali + 1):
                pagina = prima if parte == 1 else indice.leggi_documento(id_documento, parte)
                scrivi(_percorso_documento(id_documento, parte), "documento.html", pagina=pagina)

        elenco = sorted(documenti.values(), key=lambda v: (v.titolo_sezione, v.titolo, v.id))
        scrivi("cerca/index.html", "cerca_statico.html", documenti=elenco)

    return EsitoSito(pagine=scritte, sezioni=len(slug_sezioni), documenti=len(documenti))


def _voci_sezione(voci: object) -> list[VoceSezione]:
    if not isinstance(voci, list):
        return []
    return [voce for voce in voci if isinstance(voce, VoceSezione)]


def _tutte_le_sezioni(indice: Indice, radici: list[VoceSezione]) -> list[str]:
    """Slug di tutte le sezioni, in profondità, nell'ordine dell'albero."""
    ordine: list[str] = []

    def visita(voci: list[VoceSezione]) -> None:
        for voce in voci:
            if voce.slug in ordine:
                continue
            ordine.append(voce.slug)
            visita(_voci_sezione(indice.elenca_sezioni(padre=voce.slug)))

    visita(radici)
    return ordine


def _normalizza_base(base: str) -> str:
    base = "/" + base.strip("/")
    return base if base == "/" else base + "/"


def _percorso_documento(id_documento: str, parte: int) -> str:
    if parte <= 1:
        return f"d/{id_documento}/index.html"
    return f"d/{id_documento}/{parte}/index.html"


def _url_statico(base: str) -> pagine.Url:
    def url(nome: str, **parametri: Any) -> str:
        if nome == "home":
            return base
        if nome == "static":
            return f"{base}static/{parametri['path']}"
        if nome == "sezione":
            return f"{base}s/{parametri['slug']}/"
        if nome == "documento":
            percorso = _percorso_documento(
                str(parametri["id_documento"]), int(parametri.get("parte") or 1)
            )
            return base + percorso.removesuffix("index.html")
        if nome in ("cerca", "installa"):
            return f"{base}{nome}/"
        raise KeyError(f"pagina sconosciuta nel sito statico: {nome}")

    return url
