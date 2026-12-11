"""Calcolo ravvedimento per omesso/tardivo versamento (tabelle ufficiali)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path
from typing import Any

from ade_mcp.core.calcoli import calcolo_allineato
from ade_mcp.core.models import Sezione
from ade_mcp.core.query import Fonte
from ade_mcp.core.repository import Contenuti

SLUG_CALCOLO = "calcolo-ravvedimento-operoso"
_REGIME_PRIMA = "prima_2024_09_01"
_REGIME_DOPO = "dal_2024_09_01"
_SOGLIA_REGIME = date(2024, 9, 1)
_CENTESIMO = Decimal("0.01")


class CalcoloDaRivedere(Exception):
    """Il calcolo non è allineato alla documentazione pinnata."""

    def __init__(self, messaggio: str, documenti: list[str]) -> None:
        self.documenti = documenti
        super().__init__(messaggio)


class ParametroCalcoloNonValido(Exception):
    """Input del calcolo non utilizzabile."""


@dataclass(frozen=True)
class EsitoRavvedimento:
    imposta: Decimal
    data_scadenza: date
    data_versamento: date
    giorni_ritardo: int
    regime: str
    percentuale_sanzione: Decimal
    sanzione: Decimal
    interessi: Decimal
    totale: Decimal
    passi: list[str]
    documentazione_collegata: str
    fonte: Fonte


def calcola_ravvedimento(
    contenuti: Contenuti,
    *,
    imposta: Decimal | float | str,
    data_scadenza: date,
    data_versamento: date,
    content_root: Path | None = None,
) -> EsitoRavvedimento:
    sezione = contenuti.sezioni.get(SLUG_CALCOLO)
    if sezione is None:
        raise CalcoloDaRivedere(
            f"sezione calcolo '{SLUG_CALCOLO}' assente",
            [],
        )
    if not calcolo_allineato(sezione, contenuti):
        docs = [pin.id for pin in sezione.documenti_fonte]
        raise CalcoloDaRivedere(
            "calcolo da rivedere: documentazione pinnata cambiata o stato_calcolo non ok",
            docs,
        )
    importo = _importo(imposta)
    if data_versamento < data_scadenza:
        raise ParametroCalcoloNonValido("data_versamento non può precedere data_scadenza")
    giorni = (data_versamento - data_scadenza).days
    if giorni < 1:
        raise ParametroCalcoloNonValido(
            "nessun ritardo: data_versamento coincide con data_scadenza"
        )
    root = content_root if content_root is not None else _root_da_sezione(sezione)
    parametri = _carica_parametri(root / SLUG_CALCOLO / "dati" / "parametri.json")
    regime = _REGIME_DOPO if data_scadenza >= _SOGLIA_REGIME else _REGIME_PRIMA
    percentuale, esatta = _percentuale_sanzione(parametri, regime, giorni)
    # Percentuale esatta (es. 25/8 = 3,125%): si arrotonda solo l'importo finale.
    sanzione = _arrotonda(importo * Decimal(esatta.numerator) / (Decimal(esatta.denominator) * 100))
    interessi, passi_int = _interessi(importo, data_scadenza, data_versamento, parametri)
    totale = _arrotonda(importo + sanzione + interessi)
    if esatta == Fraction(percentuale):
        testo_esatta, nota_esatta = str(percentuale), ""
    else:
        testo_esatta = f"{esatta.numerator}/{esatta.denominator}"
        nota_esatta = f" (valore esatto {testo_esatta}%, usato nel calcolo)"
    da_a = f"{data_scadenza.isoformat()} a {data_versamento.isoformat()}"
    passi = [
        f"Giorni di ritardo: {giorni} (da {da_a}).",
        f"Regime: {parametri['regimi'][regime]['descrizione']}.",
        f"Percentuale sanzione da tabella ufficiale: {percentuale}%{nota_esatta}.",
        f"Sanzione: {importo} x {testo_esatta}% = {sanzione}.",
        *passi_int,
        f"Totale da versare (imposta + sanzione + interessi): {totale}.",
    ]
    documento = contenuti.documenti.get("scheda-come-regolarizzare-versimpo")
    fonte = Fonte(
        url_ufficiale=sezione.fonte_url,
        titolo=sezione.titolo if documento is None else documento.titolo,
        data_pubblicazione=None if documento is None else documento.data_pubblicazione,
        aggiornato_al=sezione.aggiornato_al,
        stato=None if documento is None else documento.stato,
    )
    assert sezione.documentazione_collegata is not None
    return EsitoRavvedimento(
        imposta=importo,
        data_scadenza=data_scadenza,
        data_versamento=data_versamento,
        giorni_ritardo=giorni,
        regime=regime,
        percentuale_sanzione=percentuale,
        sanzione=sanzione,
        interessi=interessi,
        totale=totale,
        passi=passi,
        documentazione_collegata=sezione.documentazione_collegata,
        fonte=fonte,
    )


def _root_da_sezione(sezione: Sezione) -> Path:
    return sezione.percorso.parent.parent


def _importo(value: Decimal | float | str) -> Decimal:
    try:
        importo = Decimal(str(value))
    except Exception as exc:
        raise ParametroCalcoloNonValido("imposta non numerica") from exc
    if importo <= 0:
        raise ParametroCalcoloNonValido("imposta deve essere maggiore di zero")
    return _arrotonda(importo)


def _arrotonda(value: Decimal) -> Decimal:
    return value.quantize(_CENTESIMO, rounding=ROUND_HALF_UP)


def _carica_parametri(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise CalcoloDaRivedere(f"parametri assenti: {path}", [])
    dati = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(dati, dict):
        raise CalcoloDaRivedere("parametri.json non è un oggetto", [])
    return dati


def _percentuale_sanzione(
    parametri: dict[str, Any], regime: str, giorni: int
) -> tuple[Decimal, Fraction]:
    """Percentuale della tabella ufficiale e valore esatto da usare nel calcolo.

    La tabella arrotonda a due decimali (es. 3,12% per 25%/8 = 3,125%): il campo
    ``esatta`` riporta la frazione esatta, altrimenti vale la percentuale stessa.
    """
    regimi = parametri["regimi"]
    if not isinstance(regimi, dict) or regime not in regimi:
        raise CalcoloDaRivedere(f"regime '{regime}' assente nei parametri", [])
    fasce = regimi[regime]["fasce_sanzione_percentuale"]
    if not isinstance(fasce, list):
        raise CalcoloDaRivedere("fasce sanzione non valide", [])
    for fascia in fasce:
        if not isinstance(fascia, dict):
            continue
        massimo = fascia.get("giorni_max")
        percentuale = Decimal(str(fascia["percentuale"]))
        if massimo is None or giorni <= int(massimo):
            esatta = fascia.get("esatta")
            try:
                frazione = Fraction(str(esatta)) if esatta is not None else Fraction(percentuale)
            except (ValueError, ZeroDivisionError) as exc:
                raise CalcoloDaRivedere(f"percentuale esatta non valida: {esatta}", []) from exc
            if abs(frazione - Fraction(percentuale)) >= Fraction(1, 100):
                raise CalcoloDaRivedere(
                    f"percentuale esatta {esatta} incoerente con la tabella ({percentuale}%)",
                    [],
                )
            return percentuale, frazione
    raise CalcoloDaRivedere("nessuna fascia sanzione applicabile", [])


def _interessi(
    imposta: Decimal,
    scadenza: date,
    versamento: date,
    parametri: dict[str, Any],
) -> tuple[Decimal, list[str]]:
    """Interessi giorno per giorno con tasso legale pro tempore.

    Formula ufficiale sulla scheda: imposta x tasso% x giorni / 36500.
    Gli interessi maturano dal giorno successivo alla scadenza fino al giorno del
    versamento incluso: ogni giorno usa il tasso legale in vigore in quel giorno.
    Qui si spezza per fascia di tasso legale.
    """
    tassi = _fasce_tassi(parametri)
    totale = Decimal("0")
    passi: list[str] = []
    giorno = scadenza + timedelta(days=1)
    while giorno <= versamento:
        tasso, al = _fascia_al(tassi, giorno)
        ultimo = versamento if al is None else min(versamento, al)
        giorni = (ultimo - giorno).days + 1
        pezzo = imposta * tasso * Decimal(giorni) / Decimal("36500")
        totale += pezzo
        intervallo = f"dal {giorno.isoformat()} al {ultimo.isoformat()}"
        passi.append(
            f"Interessi {intervallo}: "
            f"{imposta} x {tasso}% x {giorni} / 36500 = {_arrotonda(pezzo)}."
        )
        giorno = ultimo + timedelta(days=1)
    return _arrotonda(totale), passi


def _fasce_tassi(parametri: dict[str, Any]) -> list[tuple[date, date | None, Decimal]]:
    """Fasce ``(dal, al, percentuale)`` ordinate; ``al`` nullo = in vigore senza termine."""
    grezze = parametri.get("tassi_legali")
    if not isinstance(grezze, list) or not grezze:
        raise CalcoloDaRivedere("tassi_legali assenti", [])
    fasce: list[tuple[date, date | None, Decimal]] = []
    for fascia in grezze:
        if not isinstance(fascia, dict):
            raise CalcoloDaRivedere("fascia tassi_legali non valida", [])
        al = fascia.get("al")
        fasce.append(
            (
                date.fromisoformat(str(fascia["dal"])),
                None if al is None else date.fromisoformat(str(al)),
                Decimal(str(fascia["percentuale"])),
            )
        )
    return sorted(fasce, key=lambda voce: voce[0])


def _fascia_al(
    fasce: list[tuple[date, date | None, Decimal]],
    giorno: date,
) -> tuple[Decimal, date | None]:
    for dal, al, percentuale in fasce:
        if dal <= giorno and (al is None or giorno <= al):
            return percentuale, al
    if giorno < fasce[0][0]:
        # Fuori ambito: la scheda ufficiale pubblica i tassi solo da una certa data.
        raise ParametroCalcoloNonValido(
            f"tasso legale non disponibile per {giorno.isoformat()}: la scheda ufficiale "
            f"riporta i tassi dal {fasce[0][0].isoformat()}"
        )
    # Buco nei parametri: è un problema dei dati, non della richiesta.
    raise CalcoloDaRivedere(
        f"nessun tasso legale nei parametri per {giorno.isoformat()}",
        [],
    )
