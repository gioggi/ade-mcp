"""Calcoli IVA deterministici: nessuna rete, nessun LLM, solo libreria standard.

Il modello linguistico raccoglie i dati e spiega il risultato; i numeri li fa questo
file. Le regole vengono dai documenti ufficiali indicati in ``FONTI_LIQUIDAZIONE``.
"""

from __future__ import annotations

from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

PORTALE = "https://www.agenziaentrate.gov.it/portale"
FONTI_LIQUIDAZIONE = [
    # Formula, soglia di 100 euro, riporto al periodo successivo.
    f"{PORTALE}/schede/pagamenti/f24ivap10/cosa-versivaperiodica",
    # Scadenze, maggiorazione dell'1%, trimestrali speciali.
    f"{PORTALE}/schede/pagamenti/f24ivap10/come-e-quando-si-versa",
    # Istruzioni LIPE, righi VP4-VP14.
    f"{PORTALE}/documents/20143/5986193/IVA+period_2024.pdf/04990f53-edc9-048a-c953-49592ebea05f",
    # Istruzioni IVA 2026: proroga di sabati, festivi e termini dall'1 al 20 agosto.
    f"{PORTALE}/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514",
]

ALIQUOTE = (Decimal(4), Decimal(5), Decimal(10), Decimal(22))
SOGLIA_VERSAMENTO = Decimal(100)
MAGGIORAZIONE_TRIMESTRALE = Decimal("0.01")
ZERO = Decimal(0)


class DatoNonValido(ValueError):
    """Un dato in ingresso manca o non è utilizzabile."""


def _centesimi(valore: Decimal) -> Decimal:
    return valore.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _controlla(nome: str, valore: Decimal) -> None:
    if not valore.is_finite() or valore < 0:
        raise DatoNonValido(f"{nome}: serve un importo maggiore o uguale a zero.")
    if valore != _centesimi(valore):
        # «1.000» scritto all'italiana verrebbe letto come 1 euro, ma con tre decimali.
        raise DatoNonValido(f"{nome}: al massimo due decimali.")
    esponente = valore.as_tuple().exponent
    if isinstance(esponente, int) and esponente < -2:
        raise DatoNonValido(f"{nome}: scrivi 1000 e non 1.000 (il punto separa i decimali).")


def iva_su_importo(importo: Decimal, aliquota: Decimal, iva_inclusa: bool) -> dict[str, Any]:
    """Aggiunge l'IVA a un imponibile oppure la scorpora da un totale."""
    _controlla("importo", importo)
    if aliquota not in ALIQUOTE:
        raise DatoNonValido("aliquota: valori ammessi 4, 5, 10, 22.")
    if iva_inclusa:
        totale = _centesimi(importo)
        imponibile = _centesimi(importo * 100 / (100 + aliquota))
        iva = totale - imponibile
        passo = f"imponibile = {totale} x 100 / {100 + aliquota} = {imponibile}"
    else:
        imponibile = _centesimi(importo)
        iva = _centesimi(importo * aliquota / 100)
        totale = imponibile + iva
        passo = f"iva = {imponibile} x {aliquota}% = {iva}"
    return {
        "imponibile": str(imponibile),
        "aliquota": str(aliquota),
        "iva": str(iva),
        "totale": str(totale),
        "passi": [passo],
    }


def scadenza_versamento(anno: int, periodicita: str, periodo: int) -> date:
    """Termine di versamento, già spostato per agosto, sabati e domeniche."""
    mese = periodo + 1 if periodicita == "mensile" else periodo * 3 + 2
    termine = date(anno + 1, 1, 16) if mese == 13 else date(anno, mese, 16)
    if termine.month == 8:
        termine = termine.replace(day=20)
    while termine.weekday() >= 5:
        termine += timedelta(days=1)
    return termine


def liquidazione_iva(
    *,
    anno: int,
    periodicita: str,
    periodo: int,
    iva_vendite: Decimal,
    iva_acquisti: Decimal,
    credito_periodo_precedente: Decimal = ZERO,
    credito_anno_precedente: Decimal = ZERO,
    debito_periodo_precedente: Decimal = ZERO,
    acconto_dicembre: Decimal = ZERO,
) -> dict[str, Any]:
    """Liquidazione IVA di un mese (1-12) o di un trimestre (1-3)."""
    if periodicita not in ("mensile", "trimestrale", "trimestrale_speciale"):
        raise DatoNonValido("periodicita: mensile, trimestrale o trimestrale_speciale.")
    if not 2025 <= anno <= 2100:
        raise DatoNonValido("anno: serve un anno dal 2025 in poi.")
    mensile = periodicita == "mensile"
    if not mensile and periodo == 4:
        raise DatoNonValido(
            "quarto trimestre non gestito: i trimestrali ordinari lo versano con il "
            "conguaglio annuale (16 marzo), gli speciali entro il 16 febbraio."
        )
    if not 1 <= periodo <= (12 if mensile else 3):
        raise DatoNonValido("periodo: 1-12 per i mesi, 1-3 per i trimestri.")
    importi = {
        "iva_vendite": iva_vendite,
        "iva_acquisti": iva_acquisti,
        "credito_periodo_precedente": credito_periodo_precedente,
        "credito_anno_precedente": credito_anno_precedente,
        "debito_periodo_precedente": debito_periodo_precedente,
        "acconto_dicembre": acconto_dicembre,
    }
    for nome, valore in importi.items():
        _controlla(nome, valore)
    if debito_periodo_precedente > SOGLIA_VERSAMENTO:
        raise DatoNonValido(
            "debito_periodo_precedente: si riporta solo un debito fino a 100 euro. Se è più "
            "alto ed è scaduto non va sommato qui: serve il ravvedimento."
        )
    if acconto_dicembre and not (mensile and periodo == 12):
        raise DatoNonValido("acconto_dicembre: ammesso solo per la liquidazione di dicembre.")

    crediti = credito_periodo_precedente + credito_anno_precedente + acconto_dicembre
    saldo = iva_vendite - iva_acquisti + debito_periodo_precedente - crediti
    passi = [
        f"saldo = {iva_vendite} (iva vendite) - {iva_acquisti} (iva acquisti detraibile) "
        f"+ {debito_periodo_precedente} (debito riportato) "
        f"- {crediti} (crediti riportati e acconto) = {saldo}"
    ]
    interessi = ZERO
    if periodicita == "trimestrale" and saldo > 0:
        interessi = _centesimi(saldo * MAGGIORAZIONE_TRIMESTRALE)
        passi.append(f"maggiorazione trimestrale = {saldo} x 1% = {interessi}")
    risultato = _centesimi(saldo + interessi)

    # Sotto soglia si riporta, ma non oltre il 16 novembre, e dicembre si versa comunque.
    ultimo_riporto = periodo in (10, 12) if mensile else periodo == 3
    if risultato <= 0:
        esito = "credito" if risultato < 0 else "zero"
    elif risultato >= SOGLIA_VERSAMENTO:
        esito = "da_versare"
    elif ultimo_riporto:
        esito = "da_versare"
        passi.append("sotto 100 euro, ma a questa scadenza si versa comunque")
    else:
        esito = "da_riportare"
        passi.append("sotto 100 euro: si riporta a debito nel periodo successivo")

    risposta: dict[str, Any] = {
        "periodo": f"{periodicita} {periodo}/{anno}",
        "esito": esito,
        "importo": str(abs(risultato)),
        "maggiorazione_1_per_cento": str(interessi),
        "passi": passi,
        "fonti": FONTI_LIQUIDAZIONE,
        "avvertenza": (
            "Risultato indicativo per il regime ordinario, da verificare con un professionista."
        ),
    }
    if esito == "da_versare":
        risposta["scadenza"] = scadenza_versamento(anno, periodicita, periodo).isoformat()
        risposta["codice_tributo_f24"] = f"60{periodo:02d}" if mensile else f"603{periodo}"
    return risposta
