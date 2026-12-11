"""Scrittura dei documenti. Non tocca ``index.md`` né i file ``generato: false``."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import frontmatter
from yaml import YAMLError, safe_dump

from ade_mcp.core.models import SLUG_RE, StatoDocumento
from ade_mcp.crawler.meta import chiave_url, differenza_eccessiva

_ORDINE = (
    "id",
    "sezione",
    "tipo",
    "titolo",
    "numero",
    "anno",
    "data_pubblicazione",
    "fonte_url",
    "fonte_hash",
    "scaricato_il",
    "stato",
    "sostituito_da",
    "argomenti",
    "sezioni_collegate",
    "generato",
)
_STATI = {stato.value for stato in StatoDocumento}
_CONSERVATI_LISTA = ("argomenti", "sezioni_collegate")


@dataclass
class Esistente:
    percorso: Path
    meta: dict[str, Any]
    corpo: str
    illeggibile: bool = False

    @property
    def generato(self) -> bool:
        return self.meta.get("generato") is True

    @property
    def fonte_url(self) -> str:
        valore = self.meta.get("fonte_url")
        return valore if isinstance(valore, str) else ""

    @property
    def fonte_hash(self) -> str | None:
        valore = self.meta.get("fonte_hash")
        return valore if isinstance(valore, str) else None


@dataclass
class IndiceLocali:
    tutti: list[Esistente] = field(default_factory=list)
    per_url: dict[str, Esistente] = field(default_factory=dict)
    per_id: dict[str, Esistente] = field(default_factory=dict)

    def registra(self, esistente: Esistente) -> None:
        self.tutti.append(esistente)
        if esistente.illeggibile:
            self.per_id.setdefault(esistente.percorso.stem, esistente)
            return
        if esistente.fonte_url:
            self.per_url.setdefault(chiave_url(esistente.fonte_url), esistente)
        id_doc = esistente.meta.get("id")
        chiave = id_doc if isinstance(id_doc, str) and id_doc else esistente.percorso.stem
        self.per_id.setdefault(chiave, esistente)


@dataclass(frozen=True)
class EsitoScrittura:
    categoria: str
    id: str
    dettaglio: str


def carica_locali(cartella: Path) -> IndiceLocali:
    indice = IndiceLocali()
    if not cartella.is_dir():
        return indice
    for voce in sorted(cartella.iterdir(), key=lambda percorso: percorso.name):
        if not voce.is_file() or voce.suffix != ".md":
            continue
        indice.registra(_leggi(voce))
    return indice


def applica_documento(
    indice: IndiceLocali,
    cartella: Path,
    *,
    id_nuovo: str,
    meta: dict[str, Any],
    corpo: str,
    fonte_url: str,
    fonte_hash: str,
    dry_run: bool,
) -> EsitoScrittura:
    esistente = indice.per_url.get(chiave_url(fonte_url))
    if esistente is None:
        return _crea(indice, cartella, id_nuovo, meta, corpo, fonte_url, dry_run)
    id_tenuto = esistente.percorso.stem
    if esistente.illeggibile:
        return EsitoScrittura("errore", id_tenuto, "file non leggibile, non sovrascritto")
    if SLUG_RE.fullmatch(id_tenuto) is None:
        return EsitoScrittura("errore", id_tenuto, "nome del file non è uno slug valido")
    if not esistente.generato:
        if esistente.fonte_hash == fonte_hash:
            return EsitoScrittura("invariato", id_tenuto, "hash invariato")
        return EsitoScrittura("da_rivedere", id_tenuto, "generato: false, non sovrascritto")
    if esistente.fonte_hash == fonte_hash:
        return EsitoScrittura("invariato", id_tenuto, "hash invariato")
    if differenza_eccessiva(esistente.corpo, corpo):
        return EsitoScrittura("da_rivedere", id_tenuto, "differenza del corpo oltre il 70%")
    meta["id"] = id_tenuto
    _conserva(meta, esistente.meta)
    if not dry_run:
        _scrivi(esistente.percorso, meta, corpo)
        esistente.meta = meta
        esistente.corpo = corpo
    return EsitoScrittura("modificato", id_tenuto, fonte_url)


def _crea(
    indice: IndiceLocali,
    cartella: Path,
    id_nuovo: str,
    meta: dict[str, Any],
    corpo: str,
    fonte_url: str,
    dry_run: bool,
) -> EsitoScrittura:
    occupato = indice.per_id.get(id_nuovo)
    destinazione = cartella / f"{id_nuovo}.md"
    if occupato is not None or destinazione.exists():
        return EsitoScrittura("errore", id_nuovo, "id già usato da un altro documento")
    if not dry_run:
        _scrivi(destinazione, meta, corpo)
    indice.registra(Esistente(destinazione, meta, corpo))
    return EsitoScrittura("nuovo", id_nuovo, fonte_url)


def _conserva(meta: dict[str, Any], vecchio: dict[str, Any]) -> None:
    stato = vecchio.get("stato")
    if isinstance(stato, str) and stato in _STATI:
        meta["stato"] = stato
    sostituito = vecchio.get("sostituito_da")
    if isinstance(sostituito, str) and sostituito:
        meta["sostituito_da"] = sostituito
    for nome in _CONSERVATI_LISTA:
        valore = vecchio.get(nome)
        if isinstance(valore, list) and valore and all(isinstance(pezzo, str) for pezzo in valore):
            meta[nome] = valore


def _scrivi(path: Path, meta: dict[str, Any], corpo: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ordinato = {chiave: meta[chiave] for chiave in _ORDINE if chiave in meta}
    blocco = safe_dump(ordinato, allow_unicode=True, sort_keys=False, width=10_000)
    path.write_text(f"---\n{blocco}---\n\n{corpo.strip()}\n", encoding="utf-8")


def _leggi(path: Path) -> Esistente:
    try:
        testo = path.read_text(encoding="utf-8")
        caricati = frontmatter.loads(testo)
    except OSError, UnicodeError, YAMLError, ValueError:
        return Esistente(path, {}, "", illeggibile=True)
    meta_raw: Any = caricati.metadata
    corpo_raw: Any = caricati.content
    meta: dict[str, Any] = {}
    if isinstance(meta_raw, dict):
        for chiave, valore in meta_raw.items():
            if isinstance(chiave, str):
                meta[chiave] = valore
    corpo = corpo_raw if isinstance(corpo_raw, str) else ""
    return Esistente(path, meta, corpo)
