"""Controlli di ``ade-mcp content validate``.

Oltre allo schema pydantic applicato in caricamento, qui si verificano:
id univoci (già segnalati dal repository) e coerenti col nome file, slug
coerente con la cartella, sezione esistente, ``fonte_url`` (nello schema),
link interni, ``sostituito_da`` e sezioni collegate.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from ade_mcp.core.calcoli import pin_fuori_sync
from ade_mcp.core.errori import ContenutoNonValido, ErroreValidazione
from ade_mcp.core.models import Documento, Sezione, StatoCalcolo, StatoDocumento, TipoNodo
from ade_mcp.core.repository import Contenuti, RepositoryContenuti

_LINK_MD = re.compile(r"(?<!!)\[(?:\\\]|[^\]])*\]\(([^)]*)\)")
_SCHEMA_ESTERNI = ("http://", "https://", "mailto:")


@dataclass(frozen=True)
class EsitoValidazione:
    contenuti: Contenuti
    errori: tuple[ErroreValidazione, ...]

    @property
    def n_sezioni(self) -> int:
        return len(self.contenuti.sezioni)

    @property
    def n_documenti(self) -> int:
        return len(self.contenuti.documenti)


def valida_contenuti(root: Path) -> EsitoValidazione:
    repository = RepositoryContenuti(root)
    contenuti, errori = repository.carica()
    errori.extend(_controlli_incrociati(repository.root, contenuti))
    ordinati = tuple(
        sorted(
            errori,
            key=lambda errore: (
                errore.percorso.as_posix() if errore.percorso is not None else "",
                errore.messaggio,
            ),
        )
    )
    return EsitoValidazione(contenuti, ordinati)


def leggi_contenuti(root: Path) -> Contenuti:
    """Carica ``content/`` e fallisce se la validazione non passa."""
    esito = valida_contenuti(root)
    if esito.errori:
        raise ContenutoNonValido(esito.errori)
    return esito.contenuti


def _controlli_incrociati(root: Path, contenuti: Contenuti) -> list[ErroreValidazione]:
    errori: list[ErroreValidazione] = []
    for sezione in contenuti.sezioni.values():
        errori.extend(_controlla_sezione(sezione, root, contenuti))
    for documento in contenuti.documenti.values():
        errori.extend(_controlla_documento(documento, root, contenuti))
    errori.extend(_controlla_calcoli(contenuti))
    return errori


def _controlla_sezione(
    sezione: Sezione,
    root: Path,
    contenuti: Contenuti,
) -> list[ErroreValidazione]:
    errori: list[ErroreValidazione] = []
    cartella = sezione.percorso.parent.name
    if sezione.slug != cartella:
        errori.append(
            ErroreValidazione(
                f"lo slug '{sezione.slug}' non coincide con la cartella '{cartella}'",
                sezione.percorso,
            )
        )
    if sezione.padre is not None:
        if sezione.padre not in contenuti.sezioni:
            errori.append(
                ErroreValidazione(
                    f"padre '{sezione.padre}' inesistente",
                    sezione.percorso,
                )
            )
        elif _ciclo_padre(sezione.slug, contenuti):
            errori.append(
                ErroreValidazione(
                    f"ciclo nell'albero dei padre a partire da '{sezione.slug}'",
                    sezione.percorso,
                )
            )
    if sezione.tipo_nodo is TipoNodo.CALCOLO:
        collegata = sezione.documentazione_collegata
        if collegata is not None and collegata not in contenuti.sezioni:
            errori.append(
                ErroreValidazione(
                    f"documentazione_collegata '{collegata}' inesistente",
                    sezione.percorso,
                )
            )
        for pin in sezione.documenti_fonte:
            if pin.id not in contenuti.documenti:
                errori.append(
                    ErroreValidazione(
                        f"documento fonte '{pin.id}' inesistente",
                        sezione.percorso,
                    )
                )
    errori.extend(_link_interni(sezione.corpo, sezione.percorso, root, contenuti))
    return errori


def _ciclo_padre(slug: str, contenuti: Contenuti) -> bool:
    visti: set[str] = set()
    corrente: str | None = slug
    while corrente is not None:
        if corrente in visti:
            return True
        visti.add(corrente)
        padre = contenuti.sezioni.get(corrente)
        if padre is None:
            return False
        corrente = padre.padre
    return False


def _controlla_calcoli(contenuti: Contenuti) -> list[ErroreValidazione]:
    """I pin fuori sync non falliscono validate: devono solo risultare ``da_rivedere``.

    Fallisce se ``stato_calcolo: ok`` ma gli hash non coincidono (pin dimenticato).
    """
    errori: list[ErroreValidazione] = []
    for pin in pin_fuori_sync(contenuti):
        sezione = contenuti.sezioni[pin.calcolo_slug]
        if sezione.stato_calcolo is StatoCalcolo.OK:
            attuale = pin.hash_attuale if pin.hash_attuale is not None else "assente"
            errori.append(
                ErroreValidazione(
                    "stato_calcolo è 'ok' ma il pin di "
                    f"'{pin.documento_id}' non coincide "
                    f"(hash_sync={pin.hash_sync}, attuale={attuale}): "
                    "imposta da_rivedere o aggiorna hash_sync",
                    sezione.percorso,
                )
            )
    return errori


def _controlla_documento(
    documento: Documento,
    root: Path,
    contenuti: Contenuti,
) -> list[ErroreValidazione]:
    errori: list[ErroreValidazione] = []
    nome_file = documento.percorso.name
    if documento.percorso.stem != documento.id:
        errori.append(
            ErroreValidazione(
                f"l'id '{documento.id}' non coincide con il nome del file '{nome_file}'",
                documento.percorso,
            )
        )

    cartella = documento.percorso.parent.parent.name
    if documento.sezione != cartella:
        errori.append(
            ErroreValidazione(
                f"la sezione '{documento.sezione}' non coincide con la cartella '{cartella}'",
                documento.percorso,
            )
        )
    if documento.sezione not in contenuti.sezioni:
        errori.append(
            ErroreValidazione(
                f"sezione '{documento.sezione}' inesistente",
                documento.percorso,
            )
        )

    if documento.stato is StatoDocumento.SUPERATO and documento.sostituito_da is None:
        errori.append(
            ErroreValidazione("stato 'superato' richiede sostituito_da", documento.percorso)
        )
    if documento.sostituito_da is not None:
        if documento.sostituito_da == documento.id:
            errori.append(
                ErroreValidazione(
                    "sostituito_da non può puntare al documento stesso",
                    documento.percorso,
                )
            )
        elif documento.sostituito_da not in contenuti.documenti:
            errori.append(
                ErroreValidazione(
                    f"sostituito_da '{documento.sostituito_da}' inesistente",
                    documento.percorso,
                )
            )

    for collegata in documento.sezioni_collegate:
        if collegata not in contenuti.sezioni:
            errori.append(
                ErroreValidazione(
                    f"sezione collegata '{collegata}' inesistente",
                    documento.percorso,
                )
            )

    errori.extend(_link_interni(documento.corpo, documento.percorso, root, contenuti))
    return errori


def _link_interni(
    corpo: str,
    percorso: Path,
    root: Path,
    contenuti: Contenuti,
) -> list[ErroreValidazione]:
    errori: list[ErroreValidazione] = []
    visti: set[str] = set()
    for raw in _LINK_MD.findall(corpo):
        target = _pulisci_target(raw)
        if not target or target in visti:
            continue
        visti.add(target)
        messaggio = _giudica_link(target, percorso, root, contenuti)
        if messaggio is not None:
            errori.append(ErroreValidazione(messaggio, percorso))
    return errori


def _pulisci_target(raw: str) -> str:
    testo = raw.strip()
    if not testo:
        return ""
    if testo.startswith("<"):
        fine = testo.find(">")
        if fine != -1:
            return testo[1:fine].strip()
    if " " in testo:
        return testo.split(maxsplit=1)[0]
    return testo


def _giudica_link(
    target: str,
    percorso: Path,
    root: Path,
    contenuti: Contenuti,
) -> str | None:
    base = target.partition("#")[0].strip()
    if not base:
        return None
    if base.startswith(_SCHEMA_ESTERNI):
        return None
    if base.startswith("agenzia://"):
        return _giudica_agenzia(base, target, contenuti)
    if "://" in base or base.startswith("//") or base.startswith("/"):
        return f"link interno non valido: '{target}'"
    destinazione = (percorso.parent / base).resolve()
    radice = root.resolve()
    if not _e_dentro(destinazione, radice) or not destinazione.is_file():
        return f"link interno non valido: '{target}'"
    return None


def _giudica_agenzia(uri: str, target: str, contenuti: Contenuti) -> str | None:
    resto = uri.removeprefix("agenzia://").strip("/")
    if resto == "sezioni":
        return None
    parti = resto.split("/") if resto else []
    if len(parti) == 1 and parti[0] in contenuti.sezioni:
        return None
    if len(parti) == 3 and parti[1] == "documenti":
        slug, _, id_documento = parti
        documento = contenuti.documenti.get(id_documento)
        if documento is not None and documento.sezione == slug:
            return None
    return f"link interno non valido: '{target}'"


def _e_dentro(percorso: Path, root: Path) -> bool:
    try:
        percorso.relative_to(root)
    except ValueError:
        return False
    return True
