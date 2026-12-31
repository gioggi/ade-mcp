"""Calcolo ravvedimento e invalidazione dei pin."""

from __future__ import annotations

import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from ade_mcp.core.calcoli import calcolo_allineato, pin_fuori_sync
from ade_mcp.core.models import StatoCalcolo
from ade_mcp.core.query import Indice
from ade_mcp.core.ravvedimento import (
    CalcoloDaRivedere,
    ParametroCalcoloNonValido,
    calcola_ravvedimento,
)
from ade_mcp.core.validate import valida_contenuti
from ade_mcp.indexer import costruisci_indice

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"


def test_calcolo_tabella_ufficiale_due_giorni() -> None:
    """Esempio scheda: 2 giorni di ritardo → 0,2% (regime pre 1/9/2024)."""
    esito = valida_contenuti(CONTENT)
    assert not esito.errori
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("1000.00"),
        data_scadenza=date(2024, 6, 16),
        data_versamento=date(2024, 6, 18),
        content_root=CONTENT,
    )
    assert risultato.giorni_ritardo == 2
    assert risultato.percentuale_sanzione == Decimal("0.2")
    assert risultato.sanzione == Decimal("2.00")
    assert risultato.documentazione_collegata == "ravvedimento-operoso"
    assert risultato.fonte.url_ufficiale.startswith("https://")


def test_calcolo_regime_post_riforma() -> None:
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("1000.00"),
        data_scadenza=date(2024, 9, 16),
        data_versamento=date(2024, 9, 18),
        content_root=CONTENT,
    )
    assert risultato.regime == "dal_2024_09_01"
    assert risultato.percentuale_sanzione == Decimal("0.17")
    # Valore esatto 1/6% (la tabella lo arrotonda a 0,17%): 1000 x 1/6% = 1,666... → 1,67.
    assert risultato.sanzione == Decimal("1.67")


def test_sanzione_con_percentuale_esatta_arrotonda_solo_l_importo() -> None:
    """Oltre 90 giorni: 25%/8 = 3,125% (la tabella mostra 3,12%), non 3,12%."""
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("500.00"),
        data_scadenza=date(2026, 6, 16),
        data_versamento=date(2026, 12, 10),
        content_root=CONTENT,
    )
    assert risultato.giorni_ritardo == 177
    assert risultato.percentuale_sanzione == Decimal("3.12")
    # 500 x 3,125% = 15,625 → 15,63 (con 3,12% verrebbe 15,60).
    assert risultato.sanzione == Decimal("15.63")
    # 500 x 1,6% x 177 / 36500 = 3,879... → 3,88.
    assert risultato.interessi == Decimal("3.88")
    assert risultato.totale == Decimal("519.51")
    assert "Sanzione: 500.00 x 25/8% = 15.63." in risultato.passi


def test_interessi_a_cavallo_d_anno_usano_il_tasso_del_giorno() -> None:
    """Il 1° gennaio è il primo giorno di interessi: vale il tasso del nuovo anno."""
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("10000.00"),
        data_scadenza=date(2024, 12, 31),
        data_versamento=date(2025, 1, 10),
        content_root=CONTENT,
    )
    # 10000 x 2% x 10 / 36500 = 5.479...
    assert risultato.interessi == Decimal("5.48")
    assert [p for p in risultato.passi if p.startswith("Interessi")] == [
        "Interessi dal 2025-01-01 al 2025-01-10: 10000.00 x 2.0% x 10 / 36500 = 5.48."
    ]


def test_interessi_su_piu_anni() -> None:
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("10000.00"),
        data_scadenza=date(2024, 12, 20),
        data_versamento=date(2025, 1, 5),
        content_root=CONTENT,
    )
    # 11 giorni al 2,5% (21-31/12/2024) + 5 giorni al 2% (1-5/1/2025)
    attesi = Decimal("10000") * Decimal("2.5") * 11 / Decimal("36500") + Decimal("10000") * Decimal(
        "2.0"
    ) * 5 / Decimal("36500")
    assert risultato.giorni_ritardo == 16
    assert risultato.interessi == attesi.quantize(Decimal("0.01"))


def test_interessi_a_cavallo_del_2027_usano_il_nuovo_tasso() -> None:
    """La scheda riporta «1,6% (dal 01/01/2026 al 31/12/2026)» e «3,4% (dal 01/01/2027)»."""
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("10000.00"),
        data_scadenza=date(2026, 11, 16),
        data_versamento=date(2027, 1, 10),
        content_root=CONTENT,
    )
    assert risultato.giorni_ritardo == 55
    # 10000 x 1,6% x 45 / 36500 + 10000 x 3,4% x 10 / 36500 = 19,726 + 9,315
    assert risultato.interessi == Decimal("29.04")


def test_ultimo_tasso_resta_in_vigore_negli_anni_successivi() -> None:
    """La scheda riporta «3,4% (dal 01/01/2027)» senza termine: il 2028 non deve fallire."""
    esito = valida_contenuti(CONTENT)
    risultato = calcola_ravvedimento(
        esito.contenuti,
        imposta=Decimal("10000.00"),
        data_scadenza=date(2027, 11, 16),
        data_versamento=date(2028, 1, 10),
        content_root=CONTENT,
    )
    assert risultato.giorni_ritardo == 55
    assert risultato.interessi == Decimal("51.23")  # 10000 x 3,4% x 55 / 36500


def test_scadenza_prima_dei_tassi_pubblicati_e_fuori_ambito() -> None:
    esito = valida_contenuti(CONTENT)
    with pytest.raises(ParametroCalcoloNonValido, match="dal 2019-01-01"):
        calcola_ravvedimento(
            esito.contenuti,
            imposta=Decimal("1000.00"),
            data_scadenza=date(2018, 6, 16),
            data_versamento=date(2019, 1, 10),
            content_root=CONTENT,
        )


def test_buco_nei_tassi_e_calcolo_da_rivedere(tmp_path: Path) -> None:
    esito = valida_contenuti(CONTENT)
    parametri = CONTENT / "calcolo-ravvedimento-operoso" / "dati" / "parametri.json"
    dati = json.loads(parametri.read_text(encoding="utf-8"))
    dati["tassi_legali"][-1]["al"] = "2027-12-31"
    copia = tmp_path / "calcolo-ravvedimento-operoso" / "dati" / "parametri.json"
    copia.parent.mkdir(parents=True)
    copia.write_text(json.dumps(dati), encoding="utf-8")
    with pytest.raises(CalcoloDaRivedere, match="2028-01-01"):
        calcola_ravvedimento(
            esito.contenuti,
            imposta=Decimal("1000.00"),
            data_scadenza=date(2027, 12, 16),
            data_versamento=date(2028, 1, 10),
            content_root=tmp_path,
        )


def test_pin_fuori_sync_blocca_il_tool(tmp_path: Path) -> None:
    # Copia minima: riusa content reale e altera solo hash_sync in memoria via validate path
    esito = valida_contenuti(CONTENT)
    sezione = esito.contenuti.sezioni["calcolo-ravvedimento-operoso"]
    assert calcolo_allineato(sezione, esito.contenuti)

    # Simula doc cambiata: pin diverso
    from ade_mcp.core.models import PinDocumentoFonte, Sezione

    rotto = Sezione(
        slug=sezione.slug,
        titolo=sezione.titolo,
        descrizione=sezione.descrizione,
        fonte_url=sezione.fonte_url,
        aggiornato_al=sezione.aggiornato_al,
        ordine=sezione.ordine,
        generato=sezione.generato,
        revisione=sezione.revisione,
        corpo=sezione.corpo,
        percorso=sezione.percorso,
        padre=sezione.padre,
        tipo_nodo=sezione.tipo_nodo,
        documentazione_collegata=sezione.documentazione_collegata,
        documenti_fonte=[
            PinDocumentoFonte(
                id="scheda-come-regolarizzare-versimpo",
                hash_sync="sha256:" + ("ab" * 32),
            )
        ],
        stato_calcolo=StatoCalcolo.OK,
    )
    contenuti = type(esito.contenuti)(
        sezioni={**esito.contenuti.sezioni, rotto.slug: rotto},
        documenti=esito.contenuti.documenti,
    )
    assert pin_fuori_sync(contenuti)
    assert not calcolo_allineato(rotto, contenuti)
    with pytest.raises(CalcoloDaRivedere):
        calcola_ravvedimento(
            contenuti,
            imposta=Decimal("100"),
            data_scadenza=date(2024, 1, 1),
            data_versamento=date(2024, 1, 10),
            content_root=CONTENT,
        )


def test_indice_nested_documentazione(tmp_path: Path) -> None:
    db = tmp_path / "index.sqlite"
    costruisci_indice(CONTENT, db)
    with Indice(db) as indice:
        radici = indice.elenca_sezioni()
        slug = {voce.slug for voce in radici}  # type: ignore[union-attr]
        assert "documentazione" in slug
        assert "calcoli" in slug
        figli_f24 = indice.elenca_sezioni(padre="f24")
        assert {voce.slug for voce in figli_f24} == {  # type: ignore[union-attr]
            "ravvedimento-operoso",
            "codici-tributo",
        }
        scheda = indice.leggi_sezione("f24")
        assert {f.slug for f in scheda.figli} == {"ravvedimento-operoso", "codici-tributo"}
        hit = indice.cerca("ravvedimento", sezione="f24")
        assert hit  # cerca nei discendenti
