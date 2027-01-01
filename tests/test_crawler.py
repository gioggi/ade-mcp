from datetime import date
from pathlib import Path

import httpx
import pytest

from ade_mcp.cli import main
from ade_mcp.core.models import TipoDocumento
from ade_mcp.core.validate import valida_contenuti
from ade_mcp.crawler.esegui import _titolo_pdf, esegui_crawl
from ade_mcp.crawler.fetch import Limite
from ade_mcp.crawler.fonti import carica_fonti
from ade_mcp.crawler.html import estrai_html
from ade_mcp.crawler.identita import user_agent
from ade_mcp.crawler.meta import (
    chiave_url,
    differenza_eccessiva,
    estrai_aggiornamento,
    id_documento,
    normalizza_url,
    unisce_sillabe,
)
from ade_mcp.crawler.pdf import pdf_a_markdown, quota_persa, rimuove_link_non_web
from ade_mcp.crawler.robots import interpreta_robots

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "f24"
OGGI = date(2026, 11, 30)
PAGINA = "https://esempio.test/portale/schede/pagamenti/f24/cosa-prova"
FIGLIO = "https://esempio.test/portale/schede/pagamenti/f24/figlio"
MENU = "https://esempio.test/portale/schede/pagamenti/f24/dal-menu"
ESCLUSA = "https://esempio.test/portale/schede/pagamenti/f24/esclusa"
NORMA = "https://def.finanze.it/norma"

HTML = """<!DOCTYPE html>
<html><body>
<h1 class="visually-hidden">Menu</h1>
<div class="journal-content-article">
  <h1 class="underline-blue">Pagina di prova</h1>
  <p><em>Ultimo aggiornamento: 30 ottobre 2026</em></p>
  <p>Testo del documento di prova, con un elenco.</p>
  <ul><li>prima voce</li><li>seconda voce</li></ul>
  <p><a href="/portale/schede/pagamenti/f24/figlio">Figlio</a></p>
  <p><a href="https://def.finanze.it/norma">Norma</a></p>
  <p><a href="/portale/schede/pagamenti/f24/esclusa">Esclusa</a></p>
  <table><tr><th>Codice</th><th>Nome</th></tr><tr><td>1001</td><td>IRPEF</td></tr></table>
</div>
<div class="journal-content-article">
  <h2>Link correlati</h2>
  <a href="https://esempio.test/ignora">Ignora</a>
</div>
<nav><a href="/portale/schede/pagamenti/f24/dal-menu">Dal menu</a></nav>
<footer><a href="https://example.test/footer">Chi siamo</a></footer>
</body></html>
"""

HTML_FIGLIO = """<!DOCTYPE html>
<html><body>
<div class="journal-content-article">
  <h1 class="underline-blue">Pagina figlia</h1>
  <p>Testo della pagina figlia, distinto dal padre e abbastanza lungo.</p>
</div>
</body></html>
"""

FONTI = f"""
sezioni:
  f24:
    titolo: Prova
    pagina_sezione: https://esempio.test/f24
    selettore_contenuto: "div.journal-content-article"
    selettore_titolo: "h1.underline-blue"
    fonti:
      - url: {PAGINA}
        tipo_default: scheda
        link_esterni: riferimento
      - url: {FIGLIO}
        tipo_default: scheda
    hub:
      - url: {PAGINA}
        pattern: "^https://esempio\\\\.test/portale/schede/pagamenti/f24/"
    escludi:
      - "^https://esempio\\\\.test/portale/schede/pagamenti/f24/esclusa$"
"""

SCHEDA = """---
slug: f24
titolo: Prova
descrizione: Scheda minima per il test del crawler.
fonte_url: https://esempio.test/f24
aggiornato_al: 2026-11-30
ordine: 10
generato: false
revisione: 2026-11-30
---

Scheda di test, senza affermazioni fiscali.
"""


class _Orologio:
    def __init__(self) -> None:
        self.istante = 0.0
        self.attese: list[float] = []

    def ora(self) -> float:
        return self.istante

    def dormi(self, secondi: float) -> None:
        self.attese.append(secondi)
        self.istante += secondi


def _prepara(tmp_path: Path, fonti: str | None = None) -> Path:
    content = tmp_path / "content"
    content.mkdir(parents=True)
    (content / "_fonti.yml").write_text(fonti if fonti is not None else FONTI, encoding="utf-8")
    return content


def _client(
    pagine: dict[str, bytes],
    *,
    etag: str | None = None,
    conta: dict[str, int] | None = None,
) -> httpx.Client:
    robots = (FIXTURES / "robots.txt").read_bytes()

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url).split("?", 1)[0]
        if conta is not None:
            conta[url] = conta.get(url, 0) + 1
        if url.endswith("/robots.txt"):
            return httpx.Response(403, content=robots, headers={"content-type": "text/html"})
        body = pagine.get(url)
        if body is None:
            return httpx.Response(404, content=b"assente")
        if etag is not None and request.headers.get("if-none-match") == etag:
            return httpx.Response(304)
        headers = {"content-type": "text/html; charset=utf-8"}
        if etag is not None:
            headers["etag"] = etag
        return httpx.Response(200, content=body, headers=headers)

    return httpx.Client(transport=httpx.MockTransport(handler))


def _crawl(
    content: Path,
    client: httpx.Client,
    *,
    dry_run: bool = False,
    cache: Path | None = None,
):
    return esegui_crawl(
        content,
        cache=cache if cache is not None else content.parent / "cache",
        sezione="f24",
        dry_run=dry_run,
        oggi=OGGI,
        client=client,
        intervallo=0,
    )


def test_limite_una_richiesta_al_secondo() -> None:
    orologio = _Orologio()
    limite = Limite(1.0, orologio.ora, orologio.dormi)
    limite.attendi()
    limite.attendi()
    assert orologio.attese == [1.0]


def test_fonti_reali_f24() -> None:
    catalogo = carica_fonti(ROOT / "content" / "_fonti.yml")
    f24 = catalogo.sezioni["f24"]
    assert len(f24.fonti) >= 5
    assert f24.hub
    assert f24.selettore_contenuto == "div.journal-content-article"
    assert "h1.underline" in f24.selettore_titolo
    assert any(fonte.link_esterni == "riferimento" for fonte in f24.fonti)
    assert len(f24.escludi) == 2


def test_normalizza_url_toglie_il_cache_buster() -> None:
    prima = "https://www.AgenziaEntrate.gov.it/portale/a.pdf/uuid?t=1575&b=1"
    dopo = "https://www.agenziaentrate.gov.it/portale/a.pdf/uuid?b=1"
    assert normalizza_url(prima) == dopo
    codificato = "https://esempio.test/portale/risposte-alle-domande-pi%C3%B9-frequenti-f24"
    esplicito = "https://esempio.test/portale/risposte-alle-domande-più-frequenti-f24"
    assert chiave_url(codificato) == chiave_url(esplicito)


def test_id_pagina_pdf_e_provvedimento() -> None:
    pagina = "https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/cosa-f24"
    assert id_documento(TipoDocumento.SCHEDA, pagina, "Titolo", "testo") == "scheda-cosa-f24"
    faq = "https://www.agenziaentrate.gov.it/portale/risposte-alle-domande-pi%C3%B9-frequenti-f24"
    assert id_documento(TipoDocumento.FAQ, faq, "FAQ", "testo") == (
        "faq-risposte-alle-domande-piu-frequenti-f24"
    )
    pdf = (
        "https://www.agenziaentrate.gov.it/portale/documents/20143/251856/"
        "Informativa+F24_03_12_2019.pdf/984aa6cf?t=1575"
    )
    assert id_documento(TipoDocumento.MODELLO, pdf, "Informativa", "testo") == (
        "modello-informativa-f24-03-12-2019"
    )
    neutro = "https://www.agenziaentrate.gov.it/portale/documents/20143/1/atto.pdf/uuid"
    atto = "Provvedimento del 16 dicembre 2020 n. 381176"
    assert (
        id_documento(TipoDocumento.PROVVEDIMENTO, neutro, atto, atto) == "provvedimento-2020-381176"
    )
    solo_data = "Provvedimento del 31 gennaio 2025"
    assert (
        id_documento(TipoDocumento.PROVVEDIMENTO, neutro, solo_data, solo_data)
        == "provvedimento-2025-01-31"
    )
    ambiguo = "n. 12 del 1 gennaio 2020 e n. 99 del 2 febbraio 2021"
    assert id_documento(TipoDocumento.PROVVEDIMENTO, neutro, ambiguo, ambiguo) is None
    citazione = "visto il decreto legislativo n. 241 del 9 luglio 1997"
    con_data = (
        "https://www.agenziaentrate.gov.it/portale/documents/20143/1/"
        "Provvedimento+26062018+estensione.pdf/uuid"
    )
    assert (
        id_documento(TipoDocumento.PROVVEDIMENTO, con_data, "Estensione", citazione)
        == "provvedimento-2018-06-26"
    )
    protocollo = (
        "https://www.agenziaentrate.gov.it/portale/documents/20143/1/"
        "provvedimento_381176_16.12.20.pdf/uuid"
    )
    assert (
        id_documento(TipoDocumento.PROVVEDIMENTO, protocollo, "Atto", citazione)
        == "provvedimento-2020-381176"
    )
    numerato = (
        "https://www.agenziaentrate.gov.it/portale/documents/20143/1/"
        "provvedimento+n.+75075+del+19.6.2013.pdf/uuid"
    )
    assert (
        id_documento(TipoDocumento.PROVVEDIMENTO, numerato, "Atto", citazione)
        == "provvedimento-2013-75075"
    )


def test_differenza_e_sillabe() -> None:
    assert unisce_sillabe("versa-\nmento e co\u00addice") == "versamento e codice"
    assert not differenza_eccessiva("stesso testo", "stesso testo")
    assert differenza_eccessiva("a" * 50, "b" * 50)
    assert not differenza_eccessiva("a" * 100 + "b" * 10, "a" * 100 + "c" * 10)


def test_parser_cosa_f24() -> None:
    html = (FIXTURES / "cosa-f24.html").read_text(encoding="utf-8")
    estratto = estrai_html(
        html,
        selettore_contenuto="div.journal-content-article",
        selettore_titolo="h1.underline-blue",
        base_url="https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24/cosa-f24",
    )
    assert estratto.titolo.startswith("Modello di versamento F24")
    assert "Che cos" in estratto.titolo
    assert "## Quali tributi e contributi si possono pagare" in estratto.corpo
    assert "imposte sui redditi" in estratto.corpo
    assert "Link correlati" not in estratto.corpo
    assert "YouTube" not in estratto.corpo
    assert "Chi siamo" not in estratto.corpo
    assert "Amministrazione trasparente" not in estratto.corpo
    assert estrai_aggiornamento(f"{estratto.titolo}\n{estratto.corpo}") == date(2026, 10, 30)


def test_parser_faq_f24() -> None:
    html = (FIXTURES / "faq-f24.html").read_text(encoding="utf-8")
    estratto = estrai_html(
        html,
        selettore_contenuto="div.journal-content-article",
        selettore_titolo="h1.underline-blue",
        base_url="https://www.agenziaentrate.gov.it/portale/risposte-alle-domande-piu-frequenti-f24",
    )
    assert estratto.titolo.startswith("Risposte alle domande")
    for giorno in ("31 luglio 2026", "23 giugno 2026", "29 aprile 2026"):
        assert giorno in estratto.corpo
    assert estratto.corpo.count("\n### ") >= 3
    assert "Link correlati" not in estratto.corpo
    assert "Chi siamo" not in estratto.corpo
    assert estrai_aggiornamento(f"{estratto.titolo}\n{estratto.corpo}") is None


def test_parser_tabella_e_link_assoluto() -> None:
    estratto = estrai_html(
        HTML,
        selettore_contenuto="div.journal-content-article",
        selettore_titolo="h1.underline-blue",
        base_url=PAGINA,
    )
    assert "| Codice | Nome |" in estratto.corpo
    assert "| 1001 | IRPEF |" in estratto.corpo
    assert f"[Figlio]({FIGLIO})" in estratto.corpo
    assert "Ignora" not in estratto.corpo
    assert "Chi siamo" not in estratto.corpo
    assert FIGLIO in estratto.link
    assert NORMA in estratto.link
    assert "https://esempio.test/ignora" not in estratto.link


def test_robots_403_non_blocca() -> None:
    politica = interpreta_robots(403, (FIXTURES / "robots.txt").read_bytes(), user_agent())
    assert politica.illeggibile
    assert "illeggibile" in politica.descrizione
    assert politica.consente(PAGINA, user_agent())


def test_robots_disallow() -> None:
    corpo = b"User-agent: *\nDisallow: /portale/segreto\nCrawl-delay: 5\n"
    politica = interpreta_robots(200, corpo, user_agent())
    assert not politica.illeggibile
    assert politica.crawl_delay == 5
    assert not politica.consente("https://esempio.test/portale/segreto", user_agent())
    assert politica.consente(PAGINA, user_agent())


def test_crawl_scrive_valida_e_non_tocca_index(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))
    (content / "f24").mkdir()
    scheda = content / "f24" / "index.md"
    scheda.write_text(SCHEDA, encoding="utf-8")
    prima = scheda.read_text(encoding="utf-8")
    with _client({PAGINA: HTML.encode()}) as client:
        report = _crawl(content, client)
    assert [voce.etichetta for voce in report.nuovi] == ["scheda-cosa-prova"]
    assert report.errori == []
    assert "illeggibile" in report.robots
    documento = (content / "f24" / "documenti" / "scheda-cosa-prova.md").read_text(encoding="utf-8")
    assert "generato: true" in documento
    assert "stato: sconosciuto" in documento
    assert "data_pubblicazione: '2026-10-30'" in documento
    assert "Chi siamo" not in documento
    assert scheda.read_text(encoding="utf-8") == prima
    assert valida_contenuti(content).errori == ()


def test_crawl_hash_invariato_e_richiesta_condizionale(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))
    cache = tmp_path / "cache"
    with _client({PAGINA: HTML.encode()}, etag='"abc"') as client:
        primo = _crawl(content, client, cache=cache)
    percorso = content / "f24" / "documenti" / "scheda-cosa-prova.md"
    modificato = percorso.stat().st_mtime_ns

    def condizionale(request: httpx.Request) -> httpx.Response:
        if str(request.url).endswith("/robots.txt"):
            return httpx.Response(403, content=b"<html>Access Denied</html>")
        if request.headers.get("if-none-match") != '"abc"':
            return httpx.Response(500, content=b"manca If-None-Match")
        return httpx.Response(304)

    with httpx.Client(transport=httpx.MockTransport(condizionale)) as client:
        secondo = _crawl(content, client, cache=cache)
    assert primo.nuovi
    assert [voce.etichetta for voce in secondo.invariati] == ["scheda-cosa-prova"]
    assert percorso.stat().st_mtime_ns == modificato
    assert secondo.testo().startswith("# Report del crawl\n")
    assert "Esito: ok" in secondo.testo()


def test_crawl_generato_false_e_differenza(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))
    documenti = content / "f24" / "documenti"
    documenti.mkdir(parents=True)
    protetto = documenti / "scheda-cosa-prova.md"
    testo = (
        "---\n"
        "id: scheda-cosa-prova\n"
        "sezione: f24\n"
        "tipo: scheda\n"
        "titolo: Scritto a mano\n"
        f"fonte_url: {PAGINA}\n"
        "fonte_hash: sha256:0000000000000000000000000000000000000000000000000000000000000000\n"
        "stato: in_vigore\n"
        "generato: false\n"
        "---\n\n"
        "Testo umano che non va toccato.\n"
    )
    protetto.write_text(testo, encoding="utf-8")
    with _client({PAGINA: HTML.encode()}) as client:
        report = _crawl(content, client)
    assert protetto.read_text(encoding="utf-8") == testo
    assert report.da_rivedere[0].dettaglio == "generato: false, non sovrascritto"

    diversi = tmp_path / "altri"
    altri = _prepara(diversi, _fonti(profondita=0))
    cartella = altri / "f24" / "documenti"
    cartella.mkdir(parents=True)
    esistente = cartella / "scheda-cosa-prova.md"
    esistente.write_text(
        "---\n"
        "id: scheda-cosa-prova\n"
        "sezione: f24\n"
        "tipo: scheda\n"
        "titolo: Vecchio\n"
        f"fonte_url: {PAGINA}\n"
        "fonte_hash: sha256:1111111111111111111111111111111111111111111111111111111111111111\n"
        "stato: sconosciuto\n"
        "generato: true\n"
        "---\n\n" + ("vecchio contenuto diverso " * 40) + "\n",
        encoding="utf-8",
    )
    prima = esistente.read_text(encoding="utf-8")
    with _client({PAGINA: HTML.encode()}) as client:
        report_diff = _crawl(altri, client)
    assert esistente.read_text(encoding="utf-8") == prima
    assert report_diff.da_rivedere[0].dettaglio == "differenza del corpo oltre il 70%"


def test_crawl_conserva_stato_e_dry_run(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))
    with _client({PAGINA: HTML.encode()}) as client:
        _crawl(content, client)
    percorso = content / "f24" / "documenti" / "scheda-cosa-prova.md"
    testo = percorso.read_text(encoding="utf-8").replace(
        "stato: sconosciuto",
        "stato: in_vigore\nargomenti:\n- compensazione",
        1,
    )
    percorso.write_text(testo, encoding="utf-8")
    aggiornato = HTML.replace(
        "con un elenco.",
        "con un elenco e una frase aggiunta.",
    )
    with _client({PAGINA: aggiornato.encode()}) as client:
        report = _crawl(content, client)
    assert [voce.etichetta for voce in report.modificati] == ["scheda-cosa-prova"]
    riscritto = percorso.read_text(encoding="utf-8")
    assert "stato: in_vigore" in riscritto
    assert "compensazione" in riscritto
    assert "frase aggiunta" in riscritto

    vuoto = tmp_path / "vuoto"
    destinazione = _prepara(vuoto, _fonti(profondita=0))
    with _client({PAGINA: HTML.encode()}) as client:
        report_secco = _crawl(destinazione, client, dry_run=True)
    assert report_secco.nuovi
    assert not (destinazione / "f24" / "documenti").exists()


def test_crawl_link_riferimenti_ed_esclusi(tmp_path: Path) -> None:
    content = _prepara(tmp_path)
    visti: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        visti.append(str(request.url))
        url = str(request.url).split("?", 1)[0]
        if url.endswith("/robots.txt"):
            return httpx.Response(403, content=b"<html>Access Denied</html>")
        if url == PAGINA:
            return httpx.Response(200, text=HTML)
        if url == FIGLIO:
            return httpx.Response(200, text=HTML_FIGLIO)
        return httpx.Response(500, content=b"non previsto")

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        report = _crawl(content, client)
    assert {voce.etichetta for voce in report.nuovi} == {
        "scheda-cosa-prova",
        "scheda-figlio",
    }
    assert any(voce.etichetta == MENU for voce in report.nuovi_trovati)
    assert all(voce.etichetta != ESCLUSA for voce in report.nuovi_trovati)
    assert any(voce.etichetta == NORMA for voce in report.riferimenti)
    assert all(voce.etichetta != "https://example.test/footer" for voce in report.riferimenti)
    assert all(NORMA not in url and ESCLUSA not in url and MENU not in url for url in visti)
    assert report.errori == []


def test_crawl_assente_e_sospetto(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))
    documenti = content / "f24" / "documenti"
    documenti.mkdir(parents=True)
    sparito = documenti / "scheda-vecchia.md"
    sparito.write_text(
        "---\n"
        "id: scheda-vecchia\n"
        "sezione: f24\n"
        "tipo: scheda\n"
        "titolo: Non piu sul sito\n"
        "fonte_url: https://esempio.test/portale/schede/pagamenti/f24/vecchia\n"
        "stato: sconosciuto\n"
        "generato: true\n"
        "---\n\n"
        "Testo rimasto nel repo.\n",
        encoding="utf-8",
    )
    pagina = HTML.replace(
        "Testo del documento di prova, con un elenco.",
        "Testo del documento abrogato, con un elenco.",
    )
    with _client({PAGINA: pagina.encode()}) as client:
        report = _crawl(content, client)
    assert any(voce.etichetta == "scheda-vecchia" for voce in report.assenti)
    assert sparito.is_file()
    assert any("abrogato" in voce.dettaglio for voce in report.sospetti)
    documento = (documenti / "scheda-cosa-prova.md").read_text(encoding="utf-8")
    assert "stato: sconosciuto" in documento
    assert report.richiede_revisione()


def test_crawl_robots_che_vieta(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _fonti(profondita=0))

    def handler(request: httpx.Request) -> httpx.Response:
        if str(request.url).endswith("/robots.txt"):
            return httpx.Response(
                200,
                text="User-agent: *\nDisallow: /portale/schede/\n",
                headers={"content-type": "text/plain"},
            )
        return httpx.Response(500, content=b"non doveva scaricare")

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        report = _crawl(content, client)
    assert report.nuovi == []
    assert any("robots.txt" in voce.dettaglio for voce in report.saltati)
    assert not (content / "f24" / "documenti").exists()


def test_pdf_reale() -> None:
    testo = pdf_a_markdown((FIXTURES / "informativa-f24.pdf").read_bytes())
    assert "Informativa sul trattamento" in testo
    assert "2016/679" in testo
    assert len(testo) > 1000


def test_pdf_link_javascript_rimossi() -> None:
    testo = (
        "[art. 9 del TUIR.](javascript:kernel.go('doc',%7bmask:'',id:'I00',notxt:1%7d)) e "
        "[sito](https://www.agenziaentrate.gov.it/portale) [posta](mailto:a@example.invalid) "
        "[file](file:///etc/passwd)"
    )
    assert rimuove_link_non_web(testo) == (
        "art. 9 del TUIR. e [sito](https://www.agenziaentrate.gov.it/portale) "
        "[posta](mailto:a@example.invalid) file"
    )


def test_pdf_quota_persa() -> None:
    pagina = " ".join(f"parola{i}" for i in range(40))
    assert quota_persa(pagina, pagina) == 0.0
    assert quota_persa(pagina, " ".join(f"parola{i}" for i in range(20))) == 0.5
    # Pagine quasi vuote (intestazioni, numeri di pagina): non si giudicano.
    assert quota_persa("solo poche parole qui", "") == 0.0


def test_cli_senza_fonti(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    content = tmp_path / "content"
    content.mkdir()
    codice = main(["crawl", "--content", str(content), "--report", str(tmp_path / "report.md")])
    assert codice == 1
    assert "fonti non trovate" in capsys.readouterr().err


@pytest.mark.live
def test_pagina_f24_raggiungibile() -> None:
    url = "https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24"
    headers = {"User-Agent": user_agent()}
    with httpx.Client(timeout=30, headers=headers, follow_redirects=True) as client:
        risposta = client.get(url)
    assert risposta.status_code == 200
    assert "journal-content-article" in risposta.text


def _fonti(profondita: int) -> str:
    del profondita  # compat: i test usavano la profondità del vecchio segui_link
    return f"""
sezioni:
  f24:
    titolo: Prova
    pagina_sezione: https://esempio.test/f24
    selettore_contenuto: "div.journal-content-article"
    selettore_titolo: "h1.underline-blue"
    fonti:
      - url: {PAGINA}
        tipo_default: scheda
"""


_URL_LIFERAY = (
    "https://www.agenziaentrate.gov.it/portale/documents/20143/250689/"
    "Avvertenze+per+la+compilazione+del+modello_Avvertenze+modello+F24.pdf/"
    "fa5458b1-c37b-23db-a395-a730fe393fc5"
)


def test_titolo_pdf_prima_intestazione() -> None:
    corpo = "## **Provvedimento del 31 gennaio 2025**\n\nTesto.\n"
    assert _titolo_pdf(corpo, _URL_LIFERAY) == "Provvedimento del 31 gennaio 2025"


@pytest.mark.parametrize(
    "corpo",
    [
        "Solo testo, nessuna intestazione.\n",
        "# **`ntrate`**\n\n## Titolo vero ma secondo\n",
        "# ALLEGATO 1\n",
        f"### Prot. 2010/1 {'parola ' * 40}\n",
        f"{'riga\n' * 12}# Intestazione di un allegato lontano\n",
    ],
)
def test_titolo_pdf_dal_nome_file_senza_uuid(corpo: str) -> None:
    atteso = "Avvertenze per la compilazione del modello Avvertenze modello F24"
    assert _titolo_pdf(corpo, _URL_LIFERAY) == atteso


_FONTI_ID = f"""
sezioni:
  f24:
    titolo: Prova
    pagina_sezione: https://esempio.test/f24
    selettore_contenuto: "div.journal-content-article"
    selettore_titolo: "h1.underline-blue"
    fonti:
      - url: {PAGINA}
        tipo_default: scheda
        id: scheda-prova-esplicita
        titolo: Titolo scelto in _fonti.yml
"""


def test_crawl_id_e_titolo_espliciti(tmp_path: Path) -> None:
    """Pagine diverse con lo stesso ultimo segmento (es. che-cos-cittadini) non collidono."""
    content = _prepara(tmp_path, _FONTI_ID)
    with _client({PAGINA: HTML.encode()}) as client:
        report = _crawl(content, client)
    assert [voce.etichetta for voce in report.nuovi] == ["scheda-prova-esplicita"]
    documento = (content / "f24" / "documenti" / "scheda-prova-esplicita.md").read_text(
        encoding="utf-8"
    )
    assert "titolo: Titolo scelto in _fonti.yml" in documento


def test_fonti_id_non_slug_rifiutato(tmp_path: Path) -> None:
    content = _prepara(tmp_path, _FONTI_ID.replace("scheda-prova-esplicita", "Scheda Prova"))
    with pytest.raises(Exception, match="id"):
        carica_fonti(content / "_fonti.yml")


def test_crawl_hash_html_ignora_token_dinamici(tmp_path: Path) -> None:
    """L'HTML del portale cambia a ogni richiesta (authToken, t=...): non è una modifica."""
    content = _prepara(tmp_path, _fonti(profondita=0))
    prima = HTML.replace("<body>", "<body><script>Liferay.authToken = 'AAAA';</script>")
    dopo = HTML.replace("<body>", "<body><script>Liferay.authToken = 'BBBB';</script>")
    with _client({PAGINA: prima.encode()}) as client:
        primo = _crawl(content, client, cache=tmp_path / "c1")
    with _client({PAGINA: dopo.encode()}) as client:
        secondo = _crawl(content, client, cache=tmp_path / "c2")
    assert primo.nuovi
    assert secondo.modificati == []
    assert [voce.etichetta for voce in secondo.invariati] == ["scheda-cosa-prova"]

    cambiato = dopo.replace("prima voce", "voce cambiata")
    with _client({PAGINA: cambiato.encode()}) as client:
        terzo = _crawl(content, client, cache=tmp_path / "c3")
    assert [voce.etichetta for voce in terzo.modificati] == ["scheda-cosa-prova"]


def test_parser_scarta_banner_your_europe() -> None:
    html = HTML.replace(
        "<nav>",
        '<div class="journal-content-article"><p>Questa pagina fa parte del portale '
        "<strong>Your Europe</strong> della Commissione europea.</p></div><nav>",
    )
    estratto = estrai_html(
        html,
        selettore_contenuto="div.journal-content-article",
        selettore_titolo="h1.underline-blue",
        base_url=PAGINA,
    )
    assert "Your Europe" not in estratto.corpo
    assert "seconda voce" in estratto.corpo
