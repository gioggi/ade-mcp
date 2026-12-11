"""Validazione dei contenuti: demo del repo e casi di errore."""

from pathlib import Path

import pytest

from ade_mcp.cli import main
from ade_mcp.core.errori import ContenutoNonValido
from ade_mcp.core.models import StatoDocumento, TipoDocumento
from ade_mcp.core.validate import leggi_contenuti, valida_contenuti
from tests.demo import contenuto_demo


def _scrivi(root: Path, relativo: str, testo: str) -> None:
    percorso = root / relativo
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.write_text(testo, encoding="utf-8")


def _indice(slug: str, corpo: str = "Testo demo, senza link.\n") -> str:
    return (
        f"---\n"
        f"slug: {slug}\n"
        f"titolo: DEMO {slug}\n"
        f"descrizione: Contenuto finto per i test.\n"
        f"fonte_url: https://example.invalid/{slug}\n"
        f"aggiornato_al: 2026-11-30\n"
        f"ordine: 1\n"
        f"generato: false\n"
        f"revisione: 2026-11-30\n"
        f"---\n"
        f"\n"
        f"{corpo}"
    )


def _documento(
    id_documento: str,
    sezione: str,
    *,
    stato: str = "in_vigore",
    sostituito_da: str | None = None,
    corpo: str = "Testo demo.\n",
    campi: str = "",
) -> str:
    if sostituito_da is None:
        riga_sostituito = "sostituito_da: null\n"
    else:
        riga_sostituito = f"sostituito_da: {sostituito_da}\n"
    return (
        f"---\n"
        f"id: {id_documento}\n"
        f"sezione: {sezione}\n"
        f"tipo: guida\n"
        f"titolo: DEMO {id_documento}\n"
        f"fonte_url: https://example.invalid/{sezione}/{id_documento}\n"
        f"stato: {stato}\n"
        f"{riga_sostituito}"
        f"generato: false\n"
        f"{campi}"
        f"---\n"
        f"\n"
        f"{corpo}"
    )


def _sezione_minima(root: Path, slug: str = "alfa", id_documento: str = "guida-alfa") -> None:
    _scrivi(root, f"{slug}/index.md", _indice(slug))
    _scrivi(
        root,
        f"{slug}/documenti/{id_documento}.md",
        _documento(id_documento, slug),
    )


def _messaggi(root: Path) -> list[str]:
    return [errore.messaggio for errore in valida_contenuti(root).errori]


def test_demo_del_repo(tmp_path: Path) -> None:
    demo = contenuto_demo(tmp_path)
    esito = valida_contenuti(demo)
    assert esito.errori == ()
    assert esito.n_sezioni == 1
    assert esito.n_documenti == 2

    contenuti = leggi_contenuti(demo)
    sezione = contenuti.sezioni["f24-demo"]
    assert sezione.generato is False
    assert "DEMO" in sezione.titolo
    assert "DEMO" in sezione.corpo
    assert "Non proviene dall'Agenzia delle Entrate" in sezione.corpo

    guida = contenuti.documenti["guida-demo-cose"]
    circolare = contenuti.documenti["circolare-2020-1"]
    assert guida.tipo is TipoDocumento.GUIDA
    assert guida.stato is StatoDocumento.IN_VIGORE
    assert "DEMO" in guida.corpo
    assert circolare.tipo is TipoDocumento.CIRCOLARE
    assert circolare.stato is StatoDocumento.SUPERATO
    assert circolare.sostituito_da == "guida-demo-cose"
    assert circolare.anno == 2020
    assert "DEMO" in circolare.corpo


def test_solo_fonti_e_valido(tmp_path: Path) -> None:
    _scrivi(tmp_path, "_fonti.yml", "sezioni: {}\n")
    assert valida_contenuti(tmp_path).errori == ()


def test_albero_minimo_con_link_validi(tmp_path: Path) -> None:
    corpo = (
        "Vedi [la guida](documenti/guida-alfa.md), "
        "[la scheda](agenzia://alfa) e [il sito](https://example.invalid/x).\n"
        "Ancora: [qui](#ancora).\n"
        "Immagine ignorata: ![manca](non-esiste.png).\n"
    )
    _scrivi(tmp_path, "alfa/index.md", _indice("alfa", corpo))
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-alfa.md",
        _documento("guida-alfa", "alfa", corpo="Torna alla [scheda](../index.md).\n"),
    )
    assert valida_contenuti(tmp_path).errori == ()


def test_frontmatter_incompleto(tmp_path: Path) -> None:
    _scrivi(
        tmp_path,
        "alfa/index.md",
        "---\n"
        "slug: alfa\n"
        "descrizione: Contenuto finto per i test.\n"
        "fonte_url: https://example.invalid/alfa\n"
        "aggiornato_al: 2026-11-30\n"
        "ordine: 1\n"
        "generato: false\n"
        "revisione: 2026-11-30\n"
        "---\n"
        "\n"
        "Testo demo.\n",
    )
    assert "frontmatter incompleto: manca il campo 'titolo'" in _messaggi(tmp_path)


def test_fonte_url_mancante(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-senza-url.md",
        "---\n"
        "id: guida-senza-url\n"
        "sezione: alfa\n"
        "tipo: guida\n"
        "titolo: DEMO senza url\n"
        "stato: in_vigore\n"
        "generato: false\n"
        "---\n"
        "\n"
        "Testo demo.\n",
    )
    assert "frontmatter incompleto: manca il campo 'fonte_url'" in _messaggi(tmp_path)


def test_id_duplicato(tmp_path: Path) -> None:
    _sezione_minima(tmp_path, "alfa", "guida-x")
    _sezione_minima(tmp_path, "beta", "guida-x")
    messaggi = _messaggi(tmp_path)
    assert any(messaggio.startswith("id 'guida-x' duplicato:") for messaggio in messaggi)


def test_sezione_inesistente(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-orfana.md",
        _documento("guida-orfana", "fantasma"),
    )
    assert "sezione 'fantasma' inesistente" in _messaggi(tmp_path)


def test_id_non_coincide_con_il_file(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-alfa.md",
        _documento("guida-altro", "alfa"),
    )
    assert "l'id 'guida-altro' non coincide con il nome del file 'guida-alfa.md'" in _messaggi(
        tmp_path
    )


def test_slug_non_coincide_con_la_cartella(tmp_path: Path) -> None:
    _scrivi(tmp_path, "alfa/index.md", _indice("beta"))
    assert "lo slug 'beta' non coincide con la cartella 'alfa'" in _messaggi(tmp_path)


def test_link_interno_non_valido(tmp_path: Path) -> None:
    _scrivi(
        tmp_path,
        "alfa/index.md",
        _indice("alfa", "Vedi [manca](documenti/manca.md).\n"),
    )
    assert "link interno non valido: 'documenti/manca.md'" in _messaggi(tmp_path)


def test_link_fuori_da_content(tmp_path: Path) -> None:
    fuori = tmp_path / "fuori.txt"
    fuori.write_text("x", encoding="utf-8")
    root = tmp_path / "content"
    _scrivi(root, "alfa/index.md", _indice("alfa", "Vedi [fuori](../../fuori.txt).\n"))
    assert "link interno non valido: '../../fuori.txt'" in _messaggi(root)


def test_link_agenzia_inesistente(tmp_path: Path) -> None:
    _scrivi(tmp_path, "alfa/index.md", _indice("alfa", "Vedi [x](agenzia://manca).\n"))
    assert "link interno non valido: 'agenzia://manca'" in _messaggi(tmp_path)


def test_sostituito_da_inesistente(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-vecchia.md",
        _documento("guida-vecchia", "alfa", stato="superato", sostituito_da="guida-che-non-esiste"),
    )
    assert "sostituito_da 'guida-che-non-esiste' inesistente" in _messaggi(tmp_path)


def test_superato_senza_sostituito(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-vecchia.md",
        _documento("guida-vecchia", "alfa", stato="superato"),
    )
    assert "stato 'superato' richiede sostituito_da" in _messaggi(tmp_path)


def test_sostituito_da_valido(tmp_path: Path) -> None:
    _sezione_minima(tmp_path, "alfa", "guida-nuova")
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-vecchia.md",
        _documento("guida-vecchia", "alfa", stato="superato", sostituito_da="guida-nuova"),
    )
    assert valida_contenuti(tmp_path).errori == ()


def test_sezione_collegata_inesistente(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-collegata.md",
        _documento("guida-collegata", "alfa", campi="sezioni_collegate: [nessuna]\n"),
    )
    assert "sezione collegata 'nessuna' inesistente" in _messaggi(tmp_path)


def test_yaml_non_valido(tmp_path: Path) -> None:
    _scrivi(tmp_path, "alfa/index.md", "---\nslug: [unclosed\n---\n\nTesto.\n")
    assert any(messaggio.startswith("YAML non valido:") for messaggio in _messaggi(tmp_path))


def test_campo_sconosciuto(tmp_path: Path) -> None:
    indice = _indice("alfa").replace("ordine: 1\n", "ordine: 1\nfoo: 1\n")
    _scrivi(tmp_path, "alfa/index.md", indice)
    assert "campo sconosciuto 'foo'" in _messaggi(tmp_path)


def test_hash_non_valido(tmp_path: Path) -> None:
    _sezione_minima(tmp_path)
    _scrivi(
        tmp_path,
        "alfa/documenti/guida-hash.md",
        _documento("guida-hash", "alfa", campi='fonte_hash: "sha256:abc"\n'),
    )
    messaggi = _messaggi(tmp_path)
    assert any("fonte_hash" in messaggio and "non valido" in messaggio for messaggio in messaggi)


def test_file_inatteso(tmp_path: Path) -> None:
    _scrivi(tmp_path, "appunti.md", "x\n")
    assert "file inatteso 'appunti.md'" in _messaggi(tmp_path)


def test_leggi_contenuti_fallisce(tmp_path: Path) -> None:
    _scrivi(tmp_path, "alfa/index.md", "---\nslug: alfa\n---\n")
    with pytest.raises(ContenutoNonValido) as exc:
        leggi_contenuti(tmp_path)
    assert exc.value.errori
    assert "titolo" in exc.value.errori[0].messaggio or any(
        "titolo" in errore.messaggio for errore in exc.value.errori
    )


def test_cli_validate_fallisce(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _scrivi(tmp_path, "alfa/index.md", "---\nslug: alfa\n---\n")
    assert main(["content", "validate", "--content", str(tmp_path)]) == 1
    err = capsys.readouterr().err
    assert "alfa/index.md:" in err
    assert "frontmatter incompleto" in err
    assert err.strip().endswith("errori.") or err.strip().endswith("errore.")


def test_content_reale_senza_sezioni_demo() -> None:
    """La sezione finta vive in tests/fixtures: non deve finire nell'indice servito."""
    contenuti = leggi_contenuti(Path(__file__).resolve().parents[1] / "content")
    assert "f24-demo" not in contenuti.sezioni
    for sezione in contenuti.sezioni.values():
        assert "example.invalid" not in sezione.fonte_url, sezione.slug
