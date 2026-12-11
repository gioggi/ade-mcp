"""Sito statico per GitHub Pages e parti comuni ai due siti."""

from __future__ import annotations

import re
from pathlib import Path

from ade_mcp.cli import main
from ade_mcp.indexer import costruisci_indice
from ade_mcp.server.pagine import SUPPORTO, markdown_sicuro
from ade_mcp.server.risposte import AVVERTENZA
from ade_mcp.server.statico import costruisci_sito
from tests.demo import contenuto_demo


def _demo(tmp_path: Path) -> Path:
    db = tmp_path / "index.sqlite"
    costruisci_indice(contenuto_demo(tmp_path), db)
    return db


def _url(nome: str, **parametri: object) -> str:
    if nome == "documento":
        return f"/d/{parametri['id_documento']}/"
    return f"/s/{parametri['slug']}/"


def test_sito_statico(tmp_path: Path) -> None:
    sito = tmp_path / "sito"
    esito = costruisci_sito(_demo(tmp_path), sito, base="ade-mcp")

    assert esito.sezioni == 1
    assert esito.documenti >= 1
    home = (sito / "index.html").read_text(encoding="utf-8")
    assert AVVERTENZA in home
    assert 'href="/ade-mcp/s/f24-demo/"' in home
    assert 'href="/ade-mcp/static/sito.css"' in home
    assert "fonts.googleapis.com" not in home
    assert f"mailto:{SUPPORTO}" in home

    sezione = (sito / "s" / "f24-demo" / "index.html").read_text(encoding="utf-8")
    assert 'href="/ade-mcp/d/guida-demo-cose/"' in sezione
    assert (sito / "d" / "guida-demo-cose" / "index.html").is_file()

    installa = (sito / "installa" / "index.html").read_text(encoding="utf-8")
    assert "claude mcp add --transport http" in installa
    assert "http://127.0.0.1:8000/mcp" in installa
    assert SUPPORTO in installa

    cerca = (sito / "cerca" / "index.html").read_text(encoding="utf-8")
    assert "guida-demo-cose" in cerca
    assert (sito / "static" / "filtro.js").is_file()
    assert (sito / "404.html").is_file()


def test_link_interni_del_sito_statico(tmp_path: Path) -> None:
    sito = tmp_path / "sito"
    costruisci_sito(_demo(tmp_path), sito, base="/ade-mcp/")
    for pagina in sito.rglob("*.html"):
        for link in re.findall(r'(?:href|src)="(/ade-mcp/[^"#?]*)', pagina.read_text("utf-8")):
            destinazione = sito / link.removeprefix("/ade-mcp/")
            assert destinazione.is_file() or (destinazione / "index.html").is_file(), (
                f"{pagina}: link rotto {link}"
            )


def test_comando_sito_build(tmp_path: Path) -> None:
    sito = tmp_path / "_site"
    assert main(["sito", "build", "--index", str(_demo(tmp_path)), "--output", str(sito)]) == 0
    assert 'href="/s/f24-demo/"' in (sito / "index.html").read_text(encoding="utf-8")
    assert main(["sito", "build", "--index", str(tmp_path / "manca.sqlite")]) == 1


def test_markdown_link_interni() -> None:
    testo = (
        "[a](agenzia://f24) [b](agenzia://f24/documenti/scheda-x) "
        "[c](documenti/scheda-y.md) [d](https://example.invalid) [e](javascript:alert(1))"
    )
    reso = markdown_sicuro(testo, _url)
    assert 'href="/s/f24/"' in reso
    assert 'href="/d/scheda-x/"' in reso
    assert 'href="/d/scheda-y/"' in reso
    assert 'href="https://example.invalid"' in reso
    assert "javascript" not in reso.split(">e<")[0]
    assert 'href="#"' in markdown_sicuro("[a](agenzia://f24)")
