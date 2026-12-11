"""Chunking, build dell'indice e query."""

from pathlib import Path

import pytest

from ade_mcp.core.models import StatoDocumento, TipoDocumento
from ade_mcp.core.query import (
    MAX_CARATTERI_PARTE,
    DocumentoNonTrovato,
    Indice,
    ParteNonValida,
    SezioneNonTrovata,
)
from ade_mcp.indexer import costruisci_indice, spezza
from tests.demo import contenuto_demo


def _parole(n: int, parola: str = "parola") -> str:
    return " ".join(f"{parola}{i}" for i in range(n))


def _scrivi(root: Path, relativo: str, testo: str) -> None:
    percorso = root / relativo
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.write_text(testo, encoding="utf-8")


def _scheda(slug: str, ordine: int) -> str:
    return (
        f"---\n"
        f"slug: {slug}\n"
        f"titolo: DEMO {slug}\n"
        f"descrizione: Contenuto finto per i test.\n"
        f"fonte_url: https://example.invalid/{slug}\n"
        f"aggiornato_al: 2026-01-01\n"
        f"ordine: {ordine}\n"
        f"generato: false\n"
        f"revisione: 2026-01-01\n"
        f"---\n"
        f"\n"
        f"Scheda {slug}.\n"
    )


def _documento(
    id_documento: str,
    sezione: str,
    corpo: str,
    *,
    tipo: str = "guida",
    stato: str = "in_vigore",
    sostituito_da: str | None = None,
    anno: int | None = None,
    data_pubblicazione: str | None = None,
    scaricato_il: str | None = None,
) -> str:
    extra = ""
    if anno is not None:
        extra += f"anno: {anno}\n"
    if data_pubblicazione is not None:
        extra += f"data_pubblicazione: {data_pubblicazione}\n"
    if scaricato_il is not None:
        extra += f"scaricato_il: {scaricato_il}\n"
    if sostituito_da is None:
        riga_sostituito = "sostituito_da: null\n"
    else:
        riga_sostituito = f"sostituito_da: {sostituito_da}\n"
    return (
        f"---\n"
        f"id: {id_documento}\n"
        f"sezione: {sezione}\n"
        f"tipo: {tipo}\n"
        f"titolo: DEMO {id_documento}\n"
        f"fonte_url: https://example.invalid/{sezione}/{id_documento}\n"
        f"stato: {stato}\n"
        f"{riga_sostituito}"
        f"generato: false\n"
        f"{extra}"
        f"---\n"
        f"\n"
        f"{corpo}"
    )


def test_chunk_paragrafo_lungo() -> None:
    corpo = f"## Sezione lunga\n\n{_parole(900)}\n"
    pezzi = spezza(corpo, "Titolo")
    assert len(pezzi) == 2
    assert pezzi[0].titolo_paragrafo == pezzi[1].titolo_paragrafo == "Sezione lunga"
    assert pezzi[0].testo.startswith("## Sezione lunga")
    assert pezzi[1].testo.startswith("## Sezione lunga")
    assert [pezzo.ordine for pezzo in pezzi] == [0, 1]


def test_chunk_blocchi_corti_si_uniscono() -> None:
    parti = [f"## Parte {n}\n\n{_parole(200)}\n" for n in (1, 2, 3)]
    pezzi = spezza("".join(parti), "Titolo")
    assert len(pezzi) == 1
    assert pezzi[0].titolo_paragrafo == "Parte 1"
    assert "## Parte 2" in pezzi[0].testo
    assert "## Parte 3" in pezzi[0].testo


def test_chunk_corpo_vuoto() -> None:
    assert spezza("", "Titolo") == []
    assert spezza(" \n\t\n", "Titolo") == []


def _corpus(tmp_path: Path) -> Path:
    root = tmp_path / "content"
    _scrivi(root, "alfa/index.md", _scheda("alfa", 1))
    _scrivi(root, "beta/index.md", _scheda("beta", 2))
    _scrivi(
        root,
        "alfa/documenti/guida-ripetuta.md",
        _documento(
            "guida-ripetuta",
            "alfa",
            f"{'zqrarissimo ' * 8}{_parole(40, 'riempitivo')}\n",
            anno=2024,
            data_pubblicazione="2024-06-01",
            scaricato_il="2026-06-01",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/guida-una.md",
        _documento(
            "guida-una",
            "alfa",
            f"zqrarissimo {_parole(40, 'riempitivo')}\n",
            anno=2023,
            data_pubblicazione="2023-01-01",
            scaricato_il="2026-01-15",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/guida-accento.md",
        _documento(
            "guida-accento",
            "alfa",
            "La prova è conclusa davvero.\n",
            anno=2022,
            data_pubblicazione="2022-05-01",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/circolare-vecchia.md",
        _documento(
            "circolare-vecchia",
            "alfa",
            "filtrocomune nel testo superato.\n",
            tipo="circolare",
            stato="superato",
            sostituito_da="guida-una",
            anno=2020,
            scaricato_il="2024-01-01",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/guida-ignota.md",
        _documento(
            "guida-ignota",
            "alfa",
            "statoignoto appena scaricato dal crawler.\n",
            stato="sconosciuto",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/guida-lunga.md",
        _documento(
            "guida-lunga",
            "alfa",
            f"{'x' * 25_000}\n",
            anno=2025,
            scaricato_il="2026-11-01",
        ),
    )
    _scrivi(
        root,
        "alfa/documenti/guida-senzadata.md",
        _documento("guida-senzadata", "alfa", "Senza data di aggiornamento.\n"),
    )
    _scrivi(
        root,
        "beta/documenti/guida-beta.md",
        _documento(
            "guida-beta",
            "beta",
            "filtrocomune nella seconda sezione.\n",
            anno=2024,
            scaricato_il="2026-03-01",
        ),
    )
    db = tmp_path / "index.sqlite"
    costruisci_indice(root, db)
    return db


def test_ranking_diacritici_e_filtri(tmp_path: Path) -> None:
    with Indice(_corpus(tmp_path)) as indice:
        ranking = indice.cerca("zqrarissimo")
        assert [voce.documento_id for voce in ranking] == ["guida-ripetuta", "guida-una"]
        assert ranking[0].punteggio > ranking[1].punteggio
        assert "zqrarissimo" in ranking[0].snippet
        assert ranking[0].fonte.stato is StatoDocumento.IN_VIGORE

        accento = indice.cerca("e")
        assert [voce.documento_id for voce in accento] == ["guida-accento"]

        assert [voce.documento_id for voce in indice.cerca("filtrocomune")] == ["guida-beta"]
        superati = indice.cerca("filtrocomune", solo_in_vigore=False)
        assert {voce.documento_id for voce in superati} == {"circolare-vecchia", "guida-beta"}
        solo_alfa = indice.cerca("filtrocomune", sezione="alfa", solo_in_vigore=False)
        assert [voce.documento_id for voce in solo_alfa] == ["circolare-vecchia"]
        solo_circolare = indice.cerca(
            "filtrocomune",
            tipo=TipoDocumento.CIRCOLARE,
            solo_in_vigore=False,
        )
        assert [voce.documento_id for voce in solo_circolare] == ["circolare-vecchia"]
        assert indice.cerca("???") == []

        # Lo stato «sconosciuto» (default del crawler) non è un motivo per nascondere.
        ignoti = indice.cerca("statoignoto")
        assert [voce.documento_id for voce in ignoti] == ["guida-ignota"]
        assert ignoti[0].fonte.stato is StatoDocumento.SCONOSCIUTO


def test_elenchi_aggiornamenti_e_paginazione(tmp_path: Path) -> None:
    with Indice(_corpus(tmp_path)) as indice:
        anno = indice.documenti_sezione("alfa", anno=2024)
        assert [voce.id for voce in anno] == ["guida-ripetuta"]

        prima = indice.documenti_sezione("alfa", limite=1, offset=0)
        seconda = indice.documenti_sezione("alfa", limite=1, offset=1)
        assert prima[0].id == "guida-lunga"
        assert seconda[0].id == "guida-ripetuta"
        predefiniti = {voce.id for voce in indice.documenti_sezione("alfa", limite=20)}
        assert "circolare-vecchia" not in predefiniti
        assert "guida-ignota" in predefiniti
        tutti = indice.documenti_sezione("alfa", solo_in_vigore=False, limite=20)
        assert "circolare-vecchia" in {voce.id for voce in tutti}

        aggiornamenti = indice.ultimi_aggiornamenti()
        assert [voce.id for voce in aggiornamenti] == [
            "guida-lunga",
            "guida-ripetuta",
            "guida-beta",
            "guida-una",
            "circolare-vecchia",
            "guida-accento",
            "guida-ignota",
            "guida-senzadata",
        ]
        assert aggiornamenti[-1].aggiornato_al is None
        solo_beta = indice.ultimi_aggiornamenti(sezione="beta")
        assert [voce.id for voce in solo_beta] == ["guida-beta"]

        elenco = indice.elenca_sezioni()
        assert isinstance(elenco[0], type(elenco[0]))
        assert [voce.slug for voce in elenco] == ["alfa", "beta"]  # type: ignore[union-attr]
        assert elenco[0].n_documenti == 7  # type: ignore[union-attr]
        assert elenco[1].n_documenti == 1  # type: ignore[union-attr]

        scheda = indice.leggi_sezione("alfa")
        assert scheda.fonte.url_ufficiale == "https://example.invalid/alfa"
        assert scheda.figli == []
        assert scheda.documenti is not None
        assert "circolare-vecchia" in {voce.id for voce in scheda.documenti}
        senza_elenco = indice.leggi_sezione("alfa", includi_elenco_documenti=False)
        assert senza_elenco.documenti is None
        assert "Scheda alfa." in senza_elenco.scheda_markdown

        pagina = indice.leggi_documento("guida-lunga")
        assert pagina.parti_totali >= 2
        assert len(pagina.testo_markdown) <= MAX_CARATTERI_PARTE
        resto = indice.leggi_documento("guida-lunga", parte=2)
        assert len(resto.testo_markdown) <= MAX_CARATTERI_PARTE
        with pytest.raises(ParteNonValida):
            indice.leggi_documento("guida-lunga", parte=pagina.parti_totali + 1)

        circolare = indice.leggi_documento("circolare-vecchia")
        assert circolare.sostituito_da == "guida-una"
        assert circolare.fonte.stato is StatoDocumento.SUPERATO

        with pytest.raises(SezioneNonTrovata) as sezione:
            indice.leggi_sezione("alfa-x")
        assert "alfa" in sezione.value.suggerimenti
        with pytest.raises(DocumentoNonTrovato):
            indice.leggi_documento("manca")


def test_query_sul_demo(tmp_path: Path) -> None:
    db = tmp_path / "index.sqlite"
    costruisci_indice(contenuto_demo(tmp_path), db)
    with Indice(db) as indice:
        guida = indice.cerca("guida")
        assert [voce.documento_id for voce in guida] == ["guida-demo-cose"]
        assert guida[0].snippet
        assert guida[0].fonte.url_ufficiale.startswith("https://")

        assert indice.cerca("circolare") == []
        superata = indice.cerca("circolare", solo_in_vigore=False)
        assert [voce.documento_id for voce in superata] == ["circolare-2020-1"]

        with pytest.raises(SezioneNonTrovata) as exc:
            indice.leggi_sezione("f24-dem")
        assert "f24-demo" in exc.value.suggerimenti

        elenco = indice.elenca_sezioni()
        assert [voce.slug for voce in elenco] == ["f24-demo"]
        assert elenco[0].n_documenti == 2
        assert elenco[0].url_ufficiale == "https://example.invalid/demo/f24"
        assert elenco[0].descrizione.startswith("Contenuto inventato")


def test_termini_query_naturale() -> None:
    from ade_mcp.core.query import _termini

    assert _termini("quando si paga l'acconto IVA") == ['"paga"', '"accont"*', '"iva"']
    assert _termini("come si calcola") == ['"calcol"*']
    # Solo parole vuote: si tengono, altrimenti la ricerca sarebbe vuota.
    assert _termini("come") == ['"come"']
    assert _termini("   ") == []


def test_ricerca_con_parole_vuote_e_ripiego_or(tmp_path: Path) -> None:
    db = tmp_path / "index.sqlite"
    costruisci_indice(contenuto_demo(tmp_path), db)
    with Indice(db) as indice:
        # «quando», «si», «la» sono parole vuote: resta «guida».
        assert [v.documento_id for v in indice.cerca("quando si legge la guida")] == [
            "guida-demo-cose"
        ]
        # Nessun passaggio contiene entrambi i termini: il ripiego OR trova comunque la guida.
        assert [v.documento_id for v in indice.cerca("guida inesistentissima")] == [
            "guida-demo-cose"
        ]


def _scheda_figlia(slug: str, padre: str, ordine: int) -> str:
    return _scheda(slug, ordine).replace(
        f"ordine: {ordine}\n", f"ordine: {ordine}\npadre: {padre}\n"
    )


def test_ricerca_prima_nella_sezione_nominata(tmp_path: Path) -> None:
    root = tmp_path / "content"
    _scrivi(root, "documentazione/index.md", _scheda("documentazione", 1))
    _scrivi(root, "iva/index.md", _scheda_figlia("iva", "documentazione", 1))
    _scrivi(root, "partita-iva/index.md", _scheda_figlia("partita-iva", "documentazione", 2))
    _scrivi(root, "altro/index.md", _scheda_figlia("altro", "documentazione", 3))
    _scrivi(
        root,
        "iva/documenti/guida-iva.md",
        _documento("guida-iva", "iva", f"Versamento trimestrale iva. {_parole(60, 'testo')}\n"),
    )
    _scrivi(
        root,
        "partita-iva/documenti/guida-apertura.md",
        _documento("guida-apertura", "partita-iva", "Apertura della partita iva.\n"),
    )
    # Molto più denso di termini: senza la sezione nominata sarebbe il primo.
    _scrivi(
        root,
        "altro/documenti/guida-altro.md",
        _documento("guida-altro", "altro", "versamento trimestrale iva apertura " * 5 + "\n"),
    )
    db = tmp_path / "index.sqlite"
    costruisci_indice(root, db)
    with Indice(db) as indice:
        assert indice._sezione_nella_query("Come si versa l'IVA trimestrale?") == "iva"
        # Vince lo slug più lungo: «partita iva» e non «iva».
        assert indice._sezione_nella_query("apertura partita IVA") == "partita-iva"
        assert indice._sezione_nella_query("versamento trimestrale") is None
        # Le radici non contano: «documentazione» non restringe nulla.
        assert indice._sezione_nella_query("documentazione") is None

        ids = [v.documento_id for v in indice.cerca("versamento trimestrale iva")]
        assert ids[0] == "guida-iva"
        assert "guida-altro" in ids
        ids = [v.documento_id for v in indice.cerca("apertura partita iva")]
        assert ids[0] == "guida-apertura"
        # Con sezione esplicita conta solo quella.
        ids = [v.documento_id for v in indice.cerca("versamento trimestrale iva", sezione="altro")]
        assert ids == ["guida-altro"]


def test_riepilogo_albero_conta_le_sottosezioni() -> None:
    # Indice versionato del repository: le radici hanno documenti solo nei figli.
    with Indice(Path(__file__).resolve().parents[1] / "index.sqlite") as indice:
        assert indice.elenca_sezioni()[0].n_documenti == 0  # type: ignore[union-attr]
        radice = indice.riepilogo_albero("documentazione")
        assert radice.n_documenti > 0
        figli = indice.elenca_sezioni(padre="documentazione")
        assert radice.n_documenti >= sum(
            indice.riepilogo_albero(voce.slug).n_documenti  # type: ignore[union-attr]
            for voce in figli
        )
        assert radice.aggiornato_al >= max(voce.aggiornato_al for voce in figli)  # type: ignore[union-attr]
