"""Fetch con cache, richieste condizionali e al massimo una richiesta al secondo."""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

import httpx

from ade_mcp.crawler.errori import ErroreRisorsa
from ade_mcp.crawler.meta import chiave_url, normalizza_url

_TENTATIVI = 3
_STATI_RIPROVA = frozenset({429, 500, 502, 503, 504})


@dataclass(frozen=True)
class Risposta:
    url: str
    url_finale: str
    status: int
    body: bytes
    content_type: str


class Limite:
    """Distanza minima fra l'inizio di una richiesta e la successiva."""

    def __init__(
        self,
        intervallo: float,
        ora: Callable[[], float],
        dormi: Callable[[float], None],
    ) -> None:
        self.intervallo = intervallo
        self._ora = ora
        self._dormi = dormi
        self._ultima: float | None = None

    def attendi(self) -> None:
        if self.intervallo <= 0:
            return
        adesso = self._ora()
        if self._ultima is not None:
            manca = self.intervallo - (adesso - self._ultima)
            if manca > 0:
                self._dormi(manca)
                adesso = self._ora()
        self._ultima = adesso

    def pausa(self, secondi: float) -> None:
        if secondi > 0:
            self._dormi(secondi)


class Fetcher:
    def __init__(self, client: httpx.Client, cache: Path, limite: Limite) -> None:
        self._client = client
        self._cache = cache
        self._limite = limite

    def scarica(self, url: str) -> Risposta:
        richiesto = normalizza_url(url)
        meta, body = _leggi_cache(self._cache, richiesto)
        headers: dict[str, str] = {}
        if meta is not None and body is not None:
            etag = meta.get("etag")
            modificato = meta.get("last_modified")
            if isinstance(etag, str) and etag:
                headers["If-None-Match"] = etag
            if isinstance(modificato, str) and modificato:
                headers["If-Modified-Since"] = modificato
        ultimo = "richiesta fallita"
        for tentativo in range(_TENTATIVI):
            self._limite.attendi()
            try:
                risposta = self._client.get(richiesto, headers=headers)
            except httpx.HTTPError as exc:
                ultimo = f"richiesta fallita: {exc.__class__.__name__}"
                self._pausa(tentativo)
                continue
            finale = str(risposta.url)
            if _host(finale) != _host(richiesto):
                raise ErroreRisorsa("reindirizzamento verso un altro host")
            if risposta.status_code == 304 and body is not None and meta is not None:
                return _da_cache(richiesto, meta, body)
            if risposta.status_code in _STATI_RIPROVA:
                ultimo = f"HTTP {risposta.status_code}"
                self._pausa(tentativo)
                continue
            tipo = risposta.headers.get("content-type", "")
            if risposta.status_code == 200:
                _scrivi_cache(self._cache, richiesto, risposta, finale, tipo)
            return Risposta(
                url=richiesto,
                url_finale=normalizza_url(finale),
                status=risposta.status_code,
                body=risposta.content,
                content_type=tipo,
            )
        raise ErroreRisorsa(ultimo)

    def _pausa(self, tentativo: int) -> None:
        if tentativo + 1 >= _TENTATIVI:
            return
        self._limite.pausa(float(2**tentativo))


def limite_reale(intervallo: float) -> Limite:
    return Limite(intervallo, time.monotonic, time.sleep)


def _da_cache(url: str, meta: dict[str, object], body: bytes) -> Risposta:
    finale = meta.get("url_finale")
    tipo = meta.get("content_type")
    return Risposta(
        url=url,
        url_finale=finale if isinstance(finale, str) and finale else url,
        status=200,
        body=body,
        content_type=tipo if isinstance(tipo, str) else "",
    )


def _leggi_cache(cache: Path, url: str) -> tuple[dict[str, object] | None, bytes | None]:
    cartella = _cartella(cache, url)
    meta_path = cartella / "meta.json"
    body_path = cartella / "body"
    if not meta_path.is_file() or not body_path.is_file():
        return None, None
    try:
        caricati = json.loads(meta_path.read_text(encoding="utf-8"))
        body = body_path.read_bytes()
    except OSError, json.JSONDecodeError, UnicodeError:
        return None, None
    if not isinstance(caricati, dict):
        return None, None
    meta: dict[str, object] = {}
    for chiave, valore in caricati.items():
        if isinstance(chiave, str):
            meta[chiave] = valore
    return meta, body


def _scrivi_cache(
    cache: Path,
    url: str,
    risposta: httpx.Response,
    finale: str,
    content_type: str,
) -> None:
    cartella = _cartella(cache, url)
    cartella.mkdir(parents=True, exist_ok=True)
    meta = {
        "etag": risposta.headers.get("etag"),
        "last_modified": risposta.headers.get("last-modified"),
        "content_type": content_type,
        "url_finale": normalizza_url(finale),
    }
    (cartella / "body").write_bytes(risposta.content)
    (cartella / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False),
        encoding="utf-8",
    )


def _cartella(cache: Path, url: str) -> Path:
    digest = sha256(chiave_url(url).encode("utf-8")).hexdigest()
    return cache / "http" / digest


def _host(url: str) -> str:
    return urlsplit(url).netloc.lower()
