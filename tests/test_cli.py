from pathlib import Path

import pytest

from ade_mcp import __version__
from ade_mcp.cli import main
from tests.demo import contenuto_demo

ROOT = Path(__file__).resolve().parents[1]


def test_help(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    for comando in ("index", "serve", "crawl", "content"):
        assert comando in out


def test_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        main(["--version"])
    assert __version__ in capsys.readouterr().out


def test_crawl_sezione_sconosciuta(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    content = tmp_path / "content"
    content.mkdir()
    (content / "_fonti.yml").write_text(
        (ROOT / "content" / "_fonti.yml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    codice = main(
        [
            "crawl",
            "--sezione",
            "inesistente",
            "--content",
            str(content),
            "--cache",
            str(tmp_path / "cache"),
            "--report",
            str(tmp_path / "report.md"),
        ]
    )
    assert codice == 1
    assert "sezione sconosciuta: inesistente" in capsys.readouterr().err
    assert not (tmp_path / "report.md").exists()


def test_content_validate(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    codice = main(["content", "validate", "--content", str(contenuto_demo(tmp_path))])
    assert codice == 0
    assert capsys.readouterr().out == "OK: 1 sezione, 2 documenti.\n"


def test_sottocomando_mancante() -> None:
    with pytest.raises(SystemExit) as exc:
        main(["index"])
    assert exc.value.code == 2


def test_index_build(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    output = tmp_path / "index.sqlite"
    demo = contenuto_demo(tmp_path)
    codice = main(["index", "build", "--content", str(demo), "--output", str(output)])
    assert codice == 0
    assert capsys.readouterr().out == "OK: 1 sezione, 2 documenti, 2 chunk.\n"
    assert output.is_file()


def test_index_build_non_valido(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    content = tmp_path / "content"
    scheda = content / "rotta" / "index.md"
    scheda.parent.mkdir(parents=True)
    scheda.write_text("---\nslug: rotta\n---\n\nTesto.\n", encoding="utf-8")
    output = tmp_path / "index.sqlite"
    output.write_bytes(b"integro")
    codice = main(["index", "build", "--content", str(content), "--output", str(output)])
    assert codice == 1
    assert output.read_bytes() == b"integro"
    assert not output.with_name(output.name + ".tmp").exists()
    assert "errori." in capsys.readouterr().err


def test_serve_indice_assente(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    codice = main(["serve", "--index", str(tmp_path / "manca.sqlite")])
    assert codice == 1
    assert "ade-mcp index build" in capsys.readouterr().err


def test_index_build_directory_assente(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    codice = main(["index", "build", "--content", str(tmp_path / "manca")])
    assert codice == 1
    assert "directory dei contenuti non trovata" in capsys.readouterr().err
