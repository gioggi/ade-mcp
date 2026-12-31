"""Calcoli dell'esempio ``examples/consulente_iva`` (senza LangGraph né rete)."""

from __future__ import annotations

import importlib.util
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest

PERCORSO = Path(__file__).resolve().parents[1] / "examples/consulente_iva/calcolo_iva.py"
_spec = importlib.util.spec_from_file_location("calcolo_iva", PERCORSO)
assert _spec is not None and _spec.loader is not None
iva = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(iva)


def liquida(vendite: str, acquisti: str, **altri: Any) -> dict[str, Any]:
    dati: dict[str, Any] = {"anno": 2026, "periodicita": "mensile", "periodo": 3} | altri
    esito: dict[str, Any] = iva.liquidazione_iva(
        iva_vendite=Decimal(vendite), iva_acquisti=Decimal(acquisti), **dati
    )
    return esito


def test_aggiunta_e_scorporo() -> None:
    aggiunta = iva.iva_su_importo(Decimal("1000"), Decimal(22), False)
    assert (aggiunta["iva"], aggiunta["totale"]) == ("220.00", "1220.00")
    scorporo = iva.iva_su_importo(Decimal("100"), Decimal(22), True)
    assert (scorporo["imponibile"], scorporo["iva"]) == ("81.97", "18.03")


def test_trimestrale_con_maggiorazione() -> None:
    esito = liquida("2200", "880", periodicita="trimestrale", periodo=1)
    assert esito["esito"] == "da_versare"
    assert esito["maggiorazione_1_per_cento"] == "13.20"
    assert esito["importo"] == "1333.20"
    assert esito["codice_tributo_f24"] == "6031"
    # Il 16 maggio 2026 è sabato.
    assert esito["scadenza"] == "2026-05-18"


def test_trimestrale_speciale_senza_maggiorazione() -> None:
    esito = liquida("2200", "880", periodicita="trimestrale_speciale", periodo=1)
    assert esito["importo"] == "1320.00"


def test_credito_senza_scadenza_ne_interessi() -> None:
    esito = liquida("500", "800", periodicita="trimestrale", periodo=2)
    assert (esito["esito"], esito["importo"]) == ("credito", "300.00")
    assert esito["maggiorazione_1_per_cento"] == "0"
    assert "scadenza" not in esito


def test_riporti_del_periodo_precedente() -> None:
    esito = liquida(
        "1000",
        "200",
        debito_periodo_precedente=Decimal("50"),
        credito_periodo_precedente=Decimal("100"),
        credito_anno_precedente=Decimal("250"),
    )
    assert esito["importo"] == "500.00"


@pytest.mark.parametrize(
    ("vendite", "periodo", "atteso"),
    [
        ("99.99", 3, "da_riportare"),
        ("100", 3, "da_versare"),
        ("50", 10, "da_versare"),
        ("50", 11, "da_riportare"),
        ("50", 12, "da_versare"),
        ("0", 3, "zero"),
    ],
)
def test_soglia_cento_euro(vendite: str, periodo: int, atteso: str) -> None:
    assert liquida(vendite, "0", periodo=periodo)["esito"] == atteso


@pytest.mark.parametrize(
    ("anno", "periodicita", "periodo", "attesa"),
    [
        (2026, "mensile", 1, date(2026, 2, 16)),
        (2026, "mensile", 7, date(2026, 8, 20)),
        (2027, "mensile", 12, date(2028, 1, 17)),
        (2026, "trimestrale", 2, date(2026, 8, 20)),
        (2026, "trimestrale", 3, date(2026, 11, 16)),
    ],
)
def test_scadenze(anno: int, periodicita: str, periodo: int, attesa: date) -> None:
    assert iva.scadenza_versamento(anno, periodicita, periodo) == attesa


def test_acconto_solo_a_dicembre() -> None:
    dicembre = liquida("1000", "0", periodo=12, acconto_dicembre=Decimal("880"))
    assert (dicembre["importo"], dicembre["codice_tributo_f24"]) == ("120.00", "6012")
    with pytest.raises(iva.DatoNonValido):
        liquida("1000", "0", periodo=3, acconto_dicembre=Decimal("880"))


@pytest.mark.parametrize(
    "sbagliato",
    [
        {"periodicita": "trimestrale", "periodo": 4},
        {"periodo": 13},
        {"periodicita": "annuale"},
        {"debito_periodo_precedente": Decimal("150")},
        {"credito_periodo_precedente": Decimal("-1")},
    ],
)
def test_dati_non_validi(sbagliato: dict[str, Any]) -> None:
    with pytest.raises(iva.DatoNonValido):
        liquida("1000", "0", **sbagliato)


@pytest.mark.parametrize("importo", ["1.000", "1.234", "NaN", "-5"])
def test_importi_ambigui_rifiutati(importo: str) -> None:
    with pytest.raises(iva.DatoNonValido):
        iva.iva_su_importo(Decimal(importo), Decimal(22), False)
