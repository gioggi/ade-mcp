"""Orchestrazione del crawl: allowlist ``fonti`` + hub di sorveglianza."""

from __future__ import annotations

import re
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import unquote_plus, urlsplit

import httpx
import yaml

from ade_mcp.core.calcoli import calcoli_che_dipendono_da
from ade_mcp.core.models import SLUG_RE, StatoCalcolo, TipoDocumento
from ade_mcp.core.validate import valida_contenuti
from ade_mcp.crawler.errori import ErroreCrawl, ErroreRisorsa
from ade_mcp.crawler.fetch import Fetcher, Limite, Risposta, limite_reale
from ade_mcp.crawler.fonti import CatalogoFonti, FonteUrl, Hub, SezioneFonti, carica_fonti
from ade_mcp.crawler.html import estrai_html, link_nel_documento
from ade_mcp.crawler.identita import user_agent
from ade_mcp.crawler.meta import (
    chiave_url,
    estrai_aggiornamento,
    hash_contenuto,
    hash_sorgente,
    id_documento,
    normalizza_url,
    sospetto_stato,
)
from ade_mcp.crawler.pdf import pdf_a_markdown
from ade_mcp.crawler.report import ReportCrawl, Voce
from ade_mcp.crawler.robots import (
    PoliticaRobots,
    interpreta_robots,
    politica_illeggibile,
    url_robots,
)
from ade_mcp.crawler.scrivi import EsitoScrittura, IndiceLocali, applica_documento, carica_locali

_TITOLO_MD = re.compile(r"^#{1,6}\s+(\S.*?)\s*$")
_UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.IGNORECASE)
_TITOLO_MIN_PAROLE = 3
_TITOLO_MAX_CARATTERI = 150
_TITOLO_RIGHE_INIZIALI = 10
_ID_NUMERO = re.compile(r"provvedimento-(\d{4})-(\d{2,8})")
_ID_DATA = re.compile(r"provvedimento-(\d{4})-(\d{2})-(\d{2})")


def esegui_crawl(
    content: Path,
    *,
    cache: Path,
    sezione: str | None = None,
    dry_run: bool = False,
    oggi: date | None = None,
    client: httpx.Client | None = None,
    intervallo: float = 1.0,
    ora: Callable[[], float] | None = None,
    dormi: Callable[[float], None] | None = None,
) -> ReportCrawl:
    if not content.is_dir():
        raise ErroreCrawl(f"directory dei contenuti non trovata: {content}")
    catalogo = carica_fonti(content / "_fonti.yml")
    scelte = _sezioni(catalogo, sezione)
    giorno = oggi if oggi is not None else date.today()
    agente = user_agent()
    if ora is not None and dormi is not None:
        limite = Limite(intervallo, ora, dormi)
    else:
        limite = limite_reale(intervallo)
    proprio = client is None
    if client is None:
        client = _nuovo_client(agente)
    try:
        fetcher = Fetcher(client, cache, limite)
        politiche = _robots(fetcher, scelte, agente)
        _applica_crawl_delay(limite, politiche)
        report = ReportCrawl(
            data=giorno,
            sezioni=[slug for slug, _fonti in scelte],
            robots=_descrizione_robots(politiche),
        )
        ids_modificati: list[str] = []
        for slug, fonti in scelte:
            tocati = _crawl_sezione(
                report,
                fetcher,
                politiche,
                content,
                slug,
                fonti,
                agente,
                giorno,
                dry_run,
            )
            ids_modificati.extend(tocati)
        _invalida_calcoli(report, content, ids_modificati, dry_run)
        return report
    finally:
        if proprio:
            client.close()


def _sezioni(
    catalogo: CatalogoFonti,
    sezione: str | None,
) -> list[tuple[str, SezioneFonti]]:
    if sezione is None:
        scelte = list(catalogo.sezioni.items())
    elif sezione not in catalogo.sezioni:
        note = ", ".join(sorted(catalogo.sezioni))
        raise ErroreCrawl(f"sezione sconosciuta: {sezione}. Sezioni in _fonti.yml: {note}")
    else:
        scelte = [(sezione, catalogo.sezioni[sezione])]
    for slug, _fonti in scelte:
        if SLUG_RE.fullmatch(slug) is None:
            raise ErroreCrawl(f"sezione non valida: {slug}")
    return scelte


def _robots(
    fetcher: Fetcher,
    scelte: list[tuple[str, SezioneFonti]],
    agente: str,
) -> dict[str, PoliticaRobots]:
    politiche: dict[str, PoliticaRobots] = {}
    for _slug, fonti in scelte:
        urls = [fonte.url for fonte in fonti.fonti] + [hub.url for hub in fonti.hub]
        for url in urls:
            parti = urlsplit(url)
            origine = f"{parti.scheme}://{parti.netloc.lower()}"
            if origine in politiche:
                continue
            politiche[origine] = _leggi_robots(fetcher, url_robots(url), agente)
    return politiche


def _leggi_robots(fetcher: Fetcher, url: str, agente: str) -> PoliticaRobots:
    try:
        risposta = fetcher.scarica(url)
    except ErroreRisorsa as exc:
        return politica_illeggibile(str(exc))
    return interpreta_robots(risposta.status, risposta.body, agente)


def _applica_crawl_delay(limite: Limite, politiche: dict[str, PoliticaRobots]) -> None:
    if limite.intervallo <= 0:
        return
    for politica in politiche.values():
        ritardo = politica.crawl_delay
        if ritardo is not None and ritardo > limite.intervallo:
            limite.intervallo = ritardo


def _descrizione_robots(politiche: dict[str, PoliticaRobots]) -> str:
    if not politiche:
        return "non consultato"
    if len(politiche) == 1:
        return next(iter(politiche.values())).descrizione
    parti = [f"{origine}: {politica.descrizione}" for origine, politica in politiche.items()]
    return "; ".join(parti)


def _crawl_sezione(
    report: ReportCrawl,
    fetcher: Fetcher,
    politiche: dict[str, PoliticaRobots],
    content: Path,
    slug: str,
    fonti: SezioneFonti,
    agente: str,
    giorno: date,
    dry_run: bool,
) -> list[str]:
    cartella = content / slug / "documenti"
    indice = carica_locali(cartella)
    iniziali = list(indice.tutti)
    gestiti: set[str] = set()
    ids_tocati: list[str] = []

    for fonte in fonti.fonti:
        url = normalizza_url(fonte.url)
        chiave = chiave_url(url)
        if fonti.escluso(url):
            gestiti.add(chiave)
            report.saltati.append(Voce(url, "escluso da _fonti.yml"))
            continue
        esito = _scarica_fonte(
            fonte,
            report,
            fetcher,
            politiche,
            fonti,
            indice,
            cartella,
            slug,
            agente,
            giorno,
            dry_run,
            gestiti,
        )
        if esito is not None and esito.categoria in {"nuovo", "modificato"}:
            ids_tocati.append(esito.id)

    allow = fonti.allowlist()
    for hub in fonti.hub:
        _sorveglia_hub(hub, report, fetcher, politiche, fonti, allow, agente, gestiti)

    for esistente in iniziali:
        if not esistente.generato or esistente.illeggibile or not esistente.fonte_url:
            continue
        if chiave_url(esistente.fonte_url) not in gestiti:
            report.assenti.append(Voce(esistente.percorso.stem, esistente.fonte_url))
    return ids_tocati


def _scarica_fonte(
    fonte: FonteUrl,
    report: ReportCrawl,
    fetcher: Fetcher,
    politiche: dict[str, PoliticaRobots],
    fonti: SezioneFonti,
    indice: IndiceLocali,
    cartella: Path,
    slug: str,
    agente: str,
    giorno: date,
    dry_run: bool,
    gestiti: set[str],
) -> EsitoScrittura | None:
    url = normalizza_url(fonte.url)
    gestiti.add(chiave_url(url))
    politica = _politica_di(politiche, url)
    if not politica.consente(url, agente):
        report.saltati.append(Voce(url, "non consentito da robots.txt"))
        return None
    try:
        risposta = fetcher.scarica(url)
    except ErroreRisorsa as exc:
        report.errori.append(Voce(url, str(exc)))
        return None
    gestiti.add(chiave_url(risposta.url_finale))
    if risposta.status != 200:
        report.errori.append(Voce(url, f"HTTP {risposta.status}"))
        return None
    try:
        if _e_pdf(risposta):
            titolo, corpo = _da_pdf(risposta, fonte.titolo)
            link_pagina: tuple[str, ...] = ()
            fonte_hash = hash_sorgente(risposta.body)
        else:
            html = _decodifica(risposta.body, risposta.content_type)
            estratto = estrai_html(
                html,
                selettore_contenuto=fonti.selettore_contenuto,
                selettore_titolo=fonti.selettore_titolo,
                base_url=risposta.url_finale,
            )
            titolo, corpo = fonte.titolo or estratto.titolo, estratto.corpo
            link_pagina = estratto.link
            fonte_hash = hash_contenuto(titolo, corpo)
    except ErroreRisorsa as exc:
        report.errori.append(Voce(risposta.url_finale, str(exc)))
        return None

    if fonte.link_esterni == "riferimento":
        for rif in link_pagina:
            if _esterno(rif, risposta.url_finale):
                report.riferimenti.append(Voce(rif, f"trovato in {risposta.url_finale}"))

    return _pubblica(
        report,
        indice,
        cartella,
        slug,
        fonte.tipo_default,
        risposta,
        titolo,
        corpo,
        giorno,
        dry_run,
        fonte_hash=fonte_hash,
        id_esplicito=fonte.id,
    )


def _sorveglia_hub(
    hub: Hub,
    report: ReportCrawl,
    fetcher: Fetcher,
    politiche: dict[str, PoliticaRobots],
    fonti: SezioneFonti,
    allow: set[str],
    agente: str,
    gestiti: set[str],
) -> None:
    url = normalizza_url(hub.url)
    politica = _politica_di(politiche, url)
    if not politica.consente(url, agente):
        report.saltati.append(Voce(url, "hub non consentito da robots.txt"))
        return
    try:
        risposta = fetcher.scarica(url)
    except ErroreRisorsa as exc:
        report.errori.append(Voce(url, f"hub: {exc}"))
        return
    if risposta.status != 200:
        report.errori.append(Voce(url, f"hub HTTP {risposta.status}"))
        return
    if _e_pdf(risposta):
        return
    html = _decodifica(risposta.body, risposta.content_type)
    for link in link_nel_documento(html, risposta.url_finale):
        normalizzato = normalizza_url(link)
        chiave = chiave_url(normalizzato)
        if not hub.corrisponde(normalizzato):
            continue
        if fonti.escluso(normalizzato):
            continue
        if chiave in allow or chiave in gestiti:
            continue
        report.nuovi_trovati.append(Voce(normalizzato, f"hub {url}"))


def _invalida_calcoli(
    report: ReportCrawl,
    content: Path,
    ids_modificati: list[str],
    dry_run: bool,
) -> None:
    if not ids_modificati:
        return
    esito = valida_contenuti(content)
    tocati = set(ids_modificati)
    invalidati: set[str] = set()
    for documento_id in tocati:
        for calcolo in calcoli_che_dipendono_da(esito.contenuti, documento_id):
            if calcolo.slug in invalidati:
                continue
            invalidati.add(calcolo.slug)
            report.calcoli_da_rivedere.append(
                Voce(
                    calcolo.slug,
                    f"documento fonte aggiornato: {documento_id}",
                )
            )
            if dry_run or calcolo.stato_calcolo is StatoCalcolo.DA_RIVEDERE:
                continue
            _imposta_da_rivedere(calcolo.percorso)


def _imposta_da_rivedere(percorso: Path) -> None:
    testo = percorso.read_text(encoding="utf-8")
    if not testo.startswith("---\n"):
        return
    fine = testo.index("\n---\n", 3)
    meta = yaml.safe_load(testo[4:fine])
    if not isinstance(meta, dict):
        return
    meta["stato_calcolo"] = StatoCalcolo.DA_RIVEDERE.value
    corpo = testo[fine + 5 :]
    nuovo = "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n" + corpo
    percorso.write_text(nuovo, encoding="utf-8")


def _pubblica(
    report: ReportCrawl,
    indice: IndiceLocali,
    cartella: Path,
    slug: str,
    tipo: TipoDocumento,
    risposta: Risposta,
    titolo: str,
    corpo: str,
    giorno: date,
    dry_run: bool,
    *,
    fonte_hash: str,
    id_esplicito: str | None = None,
) -> EsitoScrittura:
    url = risposta.url_finale
    avviso = sospetto_stato(f"{titolo}\n{corpo}")
    id_doc = id_esplicito or id_documento(tipo, url, titolo, corpo)
    if id_doc is None:
        report.errori.append(Voce(url, "id non determinabile"))
        if avviso is not None:
            report.sospetti.append(Voce(url, avviso))
        return EsitoScrittura(id="?", categoria="errore", dettaglio="id non determinabile")
    meta = _meta(id_doc, slug, tipo, titolo, url, fonte_hash, corpo, giorno)
    esito = applica_documento(
        indice,
        cartella,
        id_nuovo=id_doc,
        meta=meta,
        corpo=corpo,
        fonte_url=url,
        fonte_hash=str(meta["fonte_hash"]),
        dry_run=dry_run,
    )
    _registra(report, esito)
    if avviso is not None:
        report.sospetti.append(Voce(esito.id, avviso))
    return esito


def _registra(report: ReportCrawl, esito: EsitoScrittura) -> None:
    voce = Voce(esito.id, esito.dettaglio)
    if esito.categoria == "nuovo":
        report.nuovi.append(voce)
    elif esito.categoria == "modificato":
        report.modificati.append(voce)
    elif esito.categoria == "invariato":
        report.invariati.append(voce)
    elif esito.categoria == "da_rivedere":
        report.da_rivedere.append(voce)
    else:
        report.errori.append(voce)


def _meta(
    id_doc: str,
    slug: str,
    tipo: TipoDocumento,
    titolo: str,
    fonte_url: str,
    fonte_hash: str,
    corpo: str,
    giorno: date,
) -> dict[str, Any]:
    dati: dict[str, Any] = {
        "id": id_doc,
        "sezione": slug,
        "tipo": tipo.value,
        "titolo": titolo,
        "fonte_url": fonte_url,
        "fonte_hash": fonte_hash,
        "scaricato_il": giorno.isoformat(),
        "stato": "sconosciuto",
        "generato": True,
    }
    numero, anno = _estremi(id_doc)
    if numero is not None:
        dati["numero"] = numero
    if anno is not None:
        dati["anno"] = anno
    aggiornamento = estrai_aggiornamento(f"{titolo}\n{corpo}")
    if aggiornamento is not None:
        dati["data_pubblicazione"] = aggiornamento.isoformat()
    return dati


def _estremi(id_doc: str) -> tuple[str | None, int | None]:
    if _ID_DATA.fullmatch(id_doc):
        match_data = _ID_DATA.fullmatch(id_doc)
        if match_data is None:
            return None, None
        return None, int(match_data.group(1))
    match = _ID_NUMERO.fullmatch(id_doc)
    if match is None:
        return None, None
    return match.group(2), int(match.group(1))


def _da_pdf(risposta: Risposta, titolo_esplicito: str | None = None) -> tuple[str, str]:
    corpo = pdf_a_markdown(risposta.body)
    titolo = titolo_esplicito or _titolo_pdf(corpo, risposta.url_finale)
    if not titolo:
        raise ErroreRisorsa("titolo non trovato")
    return titolo, corpo


def _titolo_pdf(corpo: str, url: str) -> str:
    righe = [riga.strip() for riga in corpo.splitlines() if riga.strip()]
    for riga in righe[:_TITOLO_RIGHE_INIZIALI]:
        match = _TITOLO_MD.match(riga)
        if match is None:
            continue
        testo = match.group(1)
        if "`" not in testo:
            testo = re.sub(r"[*_]{1,3}", "", testo)
            testo = re.sub(r"\s+", " ", testo).strip()
            if _titolo_plausibile(testo):
                return testo
        break
    return _titolo_da_url(url)


def _titolo_plausibile(testo: str) -> bool:
    parole = re.findall(r"\w+", testo)
    return len(parole) >= _TITOLO_MIN_PAROLE and len(testo) <= _TITOLO_MAX_CARATTERI


def _titolo_da_url(url: str) -> str:
    segmenti = [s for s in urlsplit(url).path.split("/") if s]
    for segmento in reversed(segmenti):
        nome = unquote_plus(segmento)
        if _UUID.fullmatch(nome) or nome.isdigit():
            continue
        nome = re.sub(r"\.pdf$", "", nome, flags=re.IGNORECASE)
        nome = nome.replace("_", " ")
        return re.sub(r"\s+", " ", nome).strip()
    return ""


def _e_pdf(risposta: Risposta) -> bool:
    tipo = risposta.content_type.split(";")[0].strip().lower()
    return tipo in {"application/pdf", "application/x-pdf"} or risposta.body.startswith(b"%PDF")


def _decodifica(body: bytes, content_type: str) -> str:
    charset = "utf-8"
    match = re.search(r"charset=([^;\s]+)", content_type, re.IGNORECASE)
    if match is not None:
        charset = match.group(1).strip("\"'")
    try:
        return body.decode(charset)
    except LookupError, UnicodeDecodeError:
        return body.decode("utf-8", errors="replace")


def _politica_di(politiche: dict[str, PoliticaRobots], url: str) -> PoliticaRobots:
    parti = urlsplit(url)
    origine = f"{parti.scheme}://{parti.netloc.lower()}"
    politica = politiche.get(origine)
    if politica is not None:
        return politica
    return politica_illeggibile("host senza robots.txt")


def _esterno(url: str, base: str) -> bool:
    return urlsplit(url).netloc.lower() != urlsplit(base).netloc.lower()


def _nuovo_client(agente: str) -> httpx.Client:
    return httpx.Client(
        headers={
            "User-Agent": agente,
            "Accept": "text/html,application/pdf;q=0.9,*/*;q=0.8",
        },
        timeout=httpx.Timeout(30.0),
        follow_redirects=True,
    )
