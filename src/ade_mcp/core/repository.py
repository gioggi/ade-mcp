"""Caricamento di ``content/``: frontmatter e file delle sezioni."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TypeVar

import frontmatter
from pydantic import ValidationError
from yaml import YAMLError

from ade_mcp.core.errori import ErroreValidazione, da_pydantic
from ade_mcp.core.models import SLUG_RE, Documento, Sezione

M = TypeVar("M", Sezione, Documento)

_CAMPI_RISERVATI = ("corpo", "percorso")
_FILE_ROOT_CONSENTITI = frozenset({"_fonti.yml"})
_VOCI_SEZIONE = frozenset({"index.md", "documenti", "dati"})


@dataclass(frozen=True)
class Contenuti:
    sezioni: dict[str, Sezione] = field(default_factory=dict)
    documenti: dict[str, Documento] = field(default_factory=dict)


class RepositoryContenuti:
    """Legge le sezioni e i documenti da una directory ``content/``."""

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    def carica(self) -> tuple[Contenuti, list[ErroreValidazione]]:
        errori: list[ErroreValidazione] = []
        if not self.root.is_dir():
            return Contenuti(), [
                ErroreValidazione(f"directory dei contenuti non trovata: {self.root}"),
            ]

        sezioni: dict[str, Sezione] = {}
        documenti: dict[str, Documento] = {}
        for voce in sorted(self.root.iterdir(), key=lambda percorso: percorso.name):
            if voce.name.startswith("."):
                continue
            if voce.is_file():
                if voce.name not in _FILE_ROOT_CONSENTITI:
                    errori.append(ErroreValidazione(f"file inatteso '{voce.name}'", voce.resolve()))
                continue
            if voce.is_dir():
                self._carica_sezione(voce, sezioni, documenti, errori)
        return Contenuti(sezioni, documenti), errori

    def _carica_sezione(
        self,
        cartella: Path,
        sezioni: dict[str, Sezione],
        documenti: dict[str, Documento],
        errori: list[ErroreValidazione],
    ) -> None:
        if SLUG_RE.fullmatch(cartella.name) is None:
            errori.append(
                ErroreValidazione(
                    f"nome della cartella '{cartella.name}' non è uno slug valido",
                    cartella.resolve(),
                )
            )

        index = cartella / "index.md"
        if not index.is_file():
            errori.append(ErroreValidazione("manca index.md", cartella.resolve()))
        else:
            sezione = self._leggi(index, Sezione, errori)
            if sezione is not None:
                if sezione.slug in sezioni:
                    errori.append(
                        ErroreValidazione(
                            f"slug '{sezione.slug}' duplicato",
                            sezione.percorso,
                        )
                    )
                else:
                    sezioni[sezione.slug] = sezione

        documenti_dir = cartella / "documenti"
        if documenti_dir.exists() and not documenti_dir.is_dir():
            errori.append(
                ErroreValidazione("'documenti' non è una cartella", documenti_dir.resolve())
            )
        elif documenti_dir.is_dir():
            self._carica_documenti(documenti_dir, documenti, errori)

        dati = cartella / "dati"
        if dati.exists() and not dati.is_dir():
            errori.append(ErroreValidazione("'dati' non è una cartella", dati.resolve()))

        for voce in sorted(cartella.iterdir(), key=lambda percorso: percorso.name):
            if voce.name.startswith(".") or voce.name in _VOCI_SEZIONE:
                continue
            errori.append(ErroreValidazione(f"elemento inatteso '{voce.name}'", voce.resolve()))

    def _carica_documenti(
        self,
        documenti_dir: Path,
        documenti: dict[str, Documento],
        errori: list[ErroreValidazione],
    ) -> None:
        for voce in sorted(documenti_dir.iterdir(), key=lambda percorso: percorso.name):
            if voce.is_file() and voce.suffix == ".md":
                documento = self._leggi(voce, Documento, errori)
                if documento is None:
                    continue
                gia_presente = documenti.get(documento.id)
                if gia_presente is not None:
                    errori.append(
                        ErroreValidazione(
                            "id "
                            f"'{documento.id}' duplicato: "
                            f"{self._relativo(gia_presente.percorso)} e "
                            f"{self._relativo(documento.percorso)}",
                            documento.percorso,
                        )
                    )
                    continue
                documenti[documento.id] = documento
                continue
            errori.append(ErroreValidazione(f"elemento inatteso '{voce.name}'", voce.resolve()))

    def _leggi(
        self,
        path: Path,
        modello: type[M],
        errori: list[ErroreValidazione],
    ) -> M | None:
        try:
            testo = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errori.append(ErroreValidazione("il file non è testo UTF-8", path.resolve()))
            return None
        except OSError as exc:
            dettagli = exc.strerror or "errore di lettura"
            errori.append(
                ErroreValidazione(f"impossibile leggere il file: {dettagli}", path.resolve())
            )
            return None

        try:
            meta, corpo = _frontmatter(testo)
        except YAMLError as exc:
            dettagli = str(exc).splitlines()[0] if str(exc) else "errore di sintassi"
            errori.append(ErroreValidazione(f"YAML non valido: {dettagli}", path.resolve()))
            return None
        except ValueError as exc:
            errori.append(ErroreValidazione(str(exc), path.resolve()))
            return None

        for nome in _CAMPI_RISERVATI:
            if nome in meta:
                errori.append(
                    ErroreValidazione(
                        f"il campo '{nome}' non è ammesso nel frontmatter",
                        path.resolve(),
                    )
                )
                del meta[nome]

        meta["corpo"] = corpo
        meta["percorso"] = path.resolve()
        try:
            return modello.model_validate(meta)
        except ValidationError as exc:
            errori.extend(da_pydantic(exc, path.resolve()))
            return None

    def _relativo(self, path: Path) -> str:
        try:
            return path.resolve().relative_to(self.root).as_posix()
        except ValueError:
            return path.as_posix()


def _frontmatter(testo: str) -> tuple[dict[str, Any], str]:
    caricati: Any = frontmatter.loads(testo)
    meta_raw: Any = caricati.metadata
    corpo_raw: Any = caricati.content
    if not isinstance(meta_raw, dict):
        raise ValueError("il frontmatter non è un dizionario")
    meta: dict[str, Any] = {}
    for chiave, valore in meta_raw.items():
        if not isinstance(chiave, str):
            raise ValueError("il frontmatter ha una chiave non testuale")
        meta[chiave] = valore
    if isinstance(corpo_raw, str):
        corpo = corpo_raw
    elif corpo_raw is None:
        corpo = ""
    else:
        corpo = str(corpo_raw)
    return meta, corpo
