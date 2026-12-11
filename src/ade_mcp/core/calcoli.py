"""Sincronia e stato dei nodi ``tipo_nodo: calcolo`` rispetto alla documentazione."""

from __future__ import annotations

from dataclasses import dataclass

from ade_mcp.core.models import Sezione, StatoCalcolo, TipoNodo
from ade_mcp.core.repository import Contenuti


@dataclass(frozen=True)
class PinFuoriSync:
    calcolo_slug: str
    documento_id: str
    hash_sync: str
    hash_attuale: str | None


def pin_fuori_sync(contenuti: Contenuti) -> list[PinFuoriSync]:
    """Pin il cui ``hash_sync`` non coincide con ``fonte_hash`` del documento."""
    fuori: list[PinFuoriSync] = []
    for sezione in contenuti.sezioni.values():
        if sezione.tipo_nodo is not TipoNodo.CALCOLO:
            continue
        for pin in sezione.documenti_fonte:
            documento = contenuti.documenti.get(pin.id)
            hash_attuale = None if documento is None else documento.fonte_hash
            if hash_attuale != pin.hash_sync:
                fuori.append(
                    PinFuoriSync(
                        calcolo_slug=sezione.slug,
                        documento_id=pin.id,
                        hash_sync=pin.hash_sync,
                        hash_attuale=hash_attuale,
                    )
                )
    return fuori


def calcolo_allineato(sezione: Sezione, contenuti: Contenuti) -> bool:
    """True se il calcolo è ``ok`` e tutti i pin coincidono con i documenti."""
    if sezione.tipo_nodo is not TipoNodo.CALCOLO:
        return False
    if sezione.stato_calcolo is not StatoCalcolo.OK:
        return False
    for pin in sezione.documenti_fonte:
        documento = contenuti.documenti.get(pin.id)
        if documento is None or documento.fonte_hash != pin.hash_sync:
            return False
    return True


def calcoli_che_dipendono_da(contenuti: Contenuti, documento_id: str) -> list[Sezione]:
    """Nodi calcolo che pinnano ``documento_id``."""
    return [
        sezione
        for sezione in contenuti.sezioni.values()
        if sezione.tipo_nodo is TipoNodo.CALCOLO
        and any(pin.id == documento_id for pin in sezione.documenti_fonte)
    ]
