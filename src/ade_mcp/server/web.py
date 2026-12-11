"""Sito FastAPI e mount del server MCP su ``/mcp``."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from mcp.server.transport_security import TransportSecuritySettings
from starlette.templating import Jinja2Templates

from ade_mcp.core.query import (
    DocumentoNonTrovato,
    Indice,
    ParteNonValida,
    RisultatoRicerca,
    SezioneNonTrovata,
)
from ade_mcp.server import pagine
from ade_mcp.server.mcp_app import crea_server

_HOST_LOCALI = ("127.0.0.1", "localhost", "::1")


def crea_app(
    index: Path,
    *,
    host: str = "127.0.0.1",
    content_root: Path | None = None,
    transport_security: TransportSecuritySettings | None = None,
) -> FastAPI:
    """Apre l'indice in sola lettura e serve sito e MCP.

    Il mount è sulla radice con la route interna ``/mcp``: un mount su ``/mcp``
    costringerebbe lo slash finale, perché Starlette matcha ``/mcp/{path}``.
    """
    indice = Indice(index)
    server = crea_server(indice, content_root=content_root)
    if transport_security is None and host in _HOST_LOCALI:
        transport_security = TransportSecuritySettings(
            enable_dns_rebinding_protection=True,
            allowed_hosts=["127.0.0.1:*", "localhost:*", "[::1]:*"],
            allowed_origins=[
                "http://127.0.0.1:*",
                "http://localhost:*",
                "http://[::1]:*",
            ],
        )
    mcp_http = server.streamable_http_app(
        streamable_http_path="/mcp",
        json_response=True,
        stateless_http=True,
        transport_security=transport_security,
        host=host,
    )
    templates = Jinja2Templates(directory=pagine.DIR_TEMPLATE, context_processors=[_url_web])
    pagine.configura(templates.env)

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        try:
            async with mcp_http.router.lifespan_context(mcp_http):
                yield
        finally:
            indice.close()

    app = FastAPI(title="ade-mcp", lifespan=lifespan)
    app.state.indice = indice
    app.mount("/static", StaticFiles(directory=pagine.DIR_STATIC), name="static")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"stato": "ok"}

    @app.get("/", response_class=HTMLResponse)
    def home(request: Request) -> HTMLResponse:
        return templates.TemplateResponse(
            request,
            "home.html",
            {"sezioni": _indice_http(request).elenca_sezioni(albero=False)},
        )

    @app.get("/installa", response_class=HTMLResponse)
    def installa(request: Request) -> HTMLResponse:
        return templates.TemplateResponse(request, "installa.html", {})

    @app.get("/s/{slug}", response_class=HTMLResponse)
    def sezione(request: Request, slug: str) -> HTMLResponse:
        try:
            scheda = _indice_http(request).leggi_sezione(slug)
        except SezioneNonTrovata as exc:
            return _non_trovata(request, templates, str(exc), exc.suggerimenti)
        return templates.TemplateResponse(request, "sezione.html", {"scheda": scheda})

    @app.get("/d/{id_documento}", response_class=HTMLResponse)
    def documento(request: Request, id_documento: str, parte: int = 1) -> HTMLResponse:
        try:
            pagina = _indice_http(request).leggi_documento(id_documento, parte=parte)
        except DocumentoNonTrovato as exc:
            return _non_trovata(request, templates, str(exc), [])
        except ParteNonValida as exc:
            return _non_trovata(request, templates, str(exc), [], status_code=400)
        return templates.TemplateResponse(request, "documento.html", {"pagina": pagina})

    @app.get("/cerca", response_class=HTMLResponse)
    def cerca(request: Request, q: str = "", sezione: str = "") -> HTMLResponse:
        slug = sezione or None
        risultati: list[RisultatoRicerca] = []
        errore = ""
        suggerimenti: list[str] = []
        status = 200
        if q.strip():
            try:
                risultati = _indice_http(request).cerca(q, sezione=slug)
            except SezioneNonTrovata as exc:
                errore = str(exc)
                suggerimenti = exc.suggerimenti
                status = 404
        return templates.TemplateResponse(
            request,
            "cerca.html",
            {
                "q": q,
                "sezione": sezione,
                "risultati": risultati,
                "errore": errore,
                "suggerimenti": suggerimenti,
                "cercato": bool(q.strip()),
            },
            status_code=status,
        )

    # Ultimo: le route del sito restano più specifiche di questo mount.
    app.mount("", mcp_http)
    return app


def _indice_http(request: Request) -> Indice:
    indice = request.app.state.indice
    if not isinstance(indice, Indice):
        raise RuntimeError("indice non disponibile")
    return indice


def _non_trovata(
    request: Request,
    templates: Jinja2Templates,
    messaggio: str,
    suggerimenti: list[str],
    status_code: int = 404,
) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "errore.html",
        {"messaggio": messaggio, "suggerimenti": suggerimenti},
        status_code=status_code,
    )


def _url_web(request: Request) -> dict[str, Any]:
    """``url(nome, **parametri)`` per i template, risolto con le route di FastAPI."""

    def url(nome: str, **parametri: Any) -> str:
        parte = parametri.pop("parte", None)
        indirizzo = str(request.url_for(nome, **parametri))
        if isinstance(parte, int) and parte > 1:
            indirizzo += f"?parte={parte}"
        return indirizzo

    return {"url": url}
