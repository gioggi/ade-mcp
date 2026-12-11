"""Costruzione di ``index.sqlite`` a partire da ``content/``."""

from __future__ import annotations

import os
import sqlite3
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from ade_mcp.core.models import Documento
from ade_mcp.core.repository import Contenuti
from ade_mcp.core.validate import leggi_contenuti
from ade_mcp.indexer.chunking import spezza

_SCHEMA = """
CREATE TABLE sezioni (
    slug TEXT PRIMARY KEY,
    titolo TEXT NOT NULL,
    descrizione TEXT NOT NULL,
    fonte_url TEXT NOT NULL,
    aggiornato_al TEXT NOT NULL,
    ordine INTEGER NOT NULL,
    corpo TEXT NOT NULL,
    padre TEXT,
    tipo_nodo TEXT NOT NULL
);

CREATE TABLE documenti (
    id TEXT PRIMARY KEY,
    sezione TEXT NOT NULL REFERENCES sezioni(slug),
    tipo TEXT NOT NULL,
    titolo TEXT NOT NULL,
    numero TEXT,
    anno INTEGER,
    data_pubblicazione TEXT,
    stato TEXT NOT NULL,
    fonte_url TEXT NOT NULL,
    aggiornato_al TEXT,
    percorso TEXT NOT NULL,
    corpo TEXT NOT NULL,
    sostituito_da TEXT
);

CREATE TABLE chunk (
    id INTEGER PRIMARY KEY,
    documento_id TEXT NOT NULL REFERENCES documenti(id),
    ordine INTEGER NOT NULL,
    titolo_paragrafo TEXT NOT NULL,
    testo TEXT NOT NULL
);

CREATE VIRTUAL TABLE chunk_fts USING fts5(
    titolo_paragrafo,
    testo,
    content='chunk',
    content_rowid='id',
    tokenize = 'unicode61 remove_diacritics 2'
);
"""


@dataclass(frozen=True)
class EsitoIndice:
    sezioni: int
    documenti: int
    chunk: int
    percorso: Path


def costruisci_indice(content: Path, output: Path) -> EsitoIndice:
    """Valida ``content/`` e sostituisce ``output`` con un indice nuovo.

    Se la validazione fallisce il file di destinazione non viene toccato.
    """
    contenuti = leggi_contenuti(content)
    destinazione = output.resolve()
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    temporaneo = destinazione.with_name(destinazione.name + ".tmp")
    temporaneo.unlink(missing_ok=True)
    try:
        sezioni, documenti, n_chunk = _popola(temporaneo, contenuti, content.resolve())
        os.replace(temporaneo, destinazione)
    finally:
        temporaneo.unlink(missing_ok=True)
        for suffisso in ("-journal", "-wal", "-shm"):
            Path(f"{temporaneo}{suffisso}").unlink(missing_ok=True)
    for suffisso in ("-wal", "-shm"):
        Path(f"{destinazione}{suffisso}").unlink(missing_ok=True)
    return EsitoIndice(sezioni, documenti, n_chunk, destinazione)


def _popola(path: Path, contenuti: Contenuti, root: Path) -> tuple[int, int, int]:
    conn = sqlite3.connect(path)
    try:
        conn.execute("PRAGMA journal_mode=DELETE")
        conn.execute("PRAGMA foreign_keys=ON")
        conn.executescript(_SCHEMA)
        n_chunk = 0
        with conn:
            for sezione in contenuti.sezioni.values():
                conn.execute(
                    """
                    INSERT INTO sezioni (
                        slug, titolo, descrizione, fonte_url, aggiornato_al, ordine, corpo,
                        padre, tipo_nodo
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        sezione.slug,
                        sezione.titolo,
                        sezione.descrizione,
                        sezione.fonte_url,
                        sezione.aggiornato_al.isoformat(),
                        sezione.ordine,
                        sezione.corpo,
                        sezione.padre,
                        sezione.tipo_nodo.value,
                    ),
                )
            for documento in contenuti.documenti.values():
                conn.execute(
                    """
                    INSERT INTO documenti (
                        id, sezione, tipo, titolo, numero, anno, data_pubblicazione, stato,
                        fonte_url, aggiornato_al, percorso, corpo, sostituito_da
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    _riga_documento(documento, root),
                )
                for pezzo in spezza(documento.corpo, documento.titolo):
                    conn.execute(
                        """
                        INSERT INTO chunk (documento_id, ordine, titolo_paragrafo, testo)
                        VALUES (?, ?, ?, ?)
                        """,
                        (documento.id, pezzo.ordine, pezzo.titolo_paragrafo, pezzo.testo),
                    )
                    n_chunk += 1
            conn.execute("INSERT INTO chunk_fts(chunk_fts) VALUES('rebuild')")
        return len(contenuti.sezioni), len(contenuti.documenti), n_chunk
    finally:
        conn.close()


def _riga_documento(documento: Documento, root: Path) -> tuple[object, ...]:
    return (
        documento.id,
        documento.sezione,
        documento.tipo.value,
        documento.titolo,
        documento.numero,
        documento.anno,
        _iso(documento.data_pubblicazione),
        documento.stato.value,
        documento.fonte_url,
        _iso(_aggiornato(documento)),
        documento.percorso.resolve().relative_to(root).as_posix(),
        documento.corpo,
        documento.sostituito_da,
    )


def _aggiornato(documento: Documento) -> date | None:
    if documento.scaricato_il is not None:
        return documento.scaricato_il
    return documento.data_pubblicazione


def _iso(valore: date | None) -> str | None:
    if valore is None:
        return None
    return valore.isoformat()
