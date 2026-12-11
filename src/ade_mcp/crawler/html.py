"""HTML del portale (Liferay) → markdown. Si tiene solo il contenuto principale."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any
from urllib.parse import urljoin, urlsplit

from selectolax.lexbor import LexborHTMLParser

from ade_mcp.crawler.errori import ErroreRisorsa
from ade_mcp.crawler.meta import normalizza_url

_SALTATI = {"script", "style", "noscript", "svg", "form", "iframe", "nav", "footer"}
_TITOLI = {"h1", "h2", "h3", "h4", "h5", "h6"}
_BLOCCHI = _TITOLI | {"p", "ul", "ol", "table", "blockquote", "pre"}


@dataclass(frozen=True)
class Estratto:
    titolo: str
    corpo: str
    link: tuple[str, ...]


def estrai_html(
    html: str,
    *,
    selettore_contenuto: str,
    selettore_titolo: str,
    base_url: str,
) -> Estratto:
    parser = LexborHTMLParser(html)
    titolo_nodo = parser.css_first(selettore_titolo)
    titolo = _collassa_inline(_stringa(titolo_nodo)) if titolo_nodo is not None else ""
    if not titolo:
        raise ErroreRisorsa("titolo non trovato")

    blocchi = [
        nodo
        for nodo in parser.css(selettore_contenuto)
        if not _e_link_correlati(nodo)
        and not _e_banner_your_europe(nodo)
        and _collassa_inline(_stringa(nodo))
    ]
    if not blocchi:
        raise ErroreRisorsa("selettore senza contenuto")

    corpo = _pulisci("".join(_render(nodo, base_url) for nodo in blocchi))
    if not corpo:
        raise ErroreRisorsa("selettore senza contenuto")
    return Estratto(titolo=titolo, corpo=corpo, link=tuple(_link_tenuti(blocchi, base_url)))


def link_nel_documento(html: str, base_url: str) -> tuple[str, ...]:
    """Tutti i link della pagina, menu compreso. Il corpo resta solo il contenuto."""
    return tuple(_link_tenuti([LexborHTMLParser(html)], base_url))


def _e_link_correlati(nodo: Any) -> bool:
    return _collassa_inline(_stringa(nodo)).lower().startswith("link correlati")


def _e_banner_your_europe(nodo: Any) -> bool:
    """Riquadro della Commissione europea in fondo ad alcune pagine: non è contenuto."""
    testo = _collassa_inline(_stringa(nodo)).lower()
    return "portale your europe" in testo and len(testo) < 400


def _link_tenuti(nodi: list[Any], base_url: str) -> list[str]:
    trovati: list[str] = []
    visti: set[str] = set()
    for nodo in nodi:
        for ancora in nodo.css("a"):
            assoluto = _href_assoluto(ancora, base_url)
            if assoluto is None or assoluto in visti:
                continue
            visti.add(assoluto)
            trovati.append(assoluto)
    return trovati


def _href_assoluto(nodo: Any, base_url: str) -> str | None:
    href = _attr(nodo, "href").strip()
    if not href or href.startswith(("#", "javascript:", "mailto:")):
        return None
    assoluto = urljoin(base_url, href)
    parti = urlsplit(assoluto)
    if parti.scheme not in {"http", "https"} or not parti.netloc:
        return None
    return normalizza_url(assoluto)


def _render(nodo: Any, base_url: str) -> str:
    if _e_testo(nodo):
        testo = _collassa_inline(_stringa(nodo))
        return f"{testo}\n\n" if testo else ""
    if not _e_elemento(nodo):
        return ""
    tag = _tag(nodo)
    if tag in _SALTATI or _e_icona(nodo):
        return ""
    if tag in _TITOLI:
        testo = _inline(nodo, base_url)
        if not testo:
            return ""
        return f"{'#' * int(tag[1])} {testo}\n\n"
    if tag == "p":
        testo = _inline(nodo, base_url)
        return f"{testo}\n\n" if testo else ""
    if tag in {"ul", "ol"}:
        return _lista(nodo, ordinata=tag == "ol", base_url=base_url)
    if tag == "table":
        return _tabella(nodo, base_url)
    if tag == "blockquote":
        interno = _pulisci(_blocchi(nodo, base_url))
        if not interno:
            return ""
        citazione = "\n".join(f"> {riga}" if riga else ">" for riga in interno.splitlines())
        return f"{citazione}\n\n"
    if tag == "pre":
        testo = _collassa_inline(_stringa(nodo))
        return f"{testo}\n\n" if testo else ""
    if tag == "a":
        testo = _ancora(nodo, base_url)
        return f"{testo}\n\n" if testo else ""
    if _ha_blocchi(nodo):
        return _blocchi(nodo, base_url)
    testo = _inline(nodo, base_url)
    return f"{testo}\n\n" if testo else ""


def _blocchi(nodo: Any, base_url: str) -> str:
    parti: list[str] = []
    for figlio in _figli(nodo):
        parti.append(_render(figlio, base_url))
    return "".join(parti)


def _lista(nodo: Any, *, ordinata: bool, base_url: str) -> str:
    voci: list[str] = []
    indice = 1
    for figlio in _figli(nodo):
        if not _e_elemento(figlio) or _tag(figlio) != "li":
            continue
        if _ha_blocchi(figlio):
            testo = _pulisci(_blocchi(figlio, base_url))
        else:
            testo = _inline(figlio, base_url)
        if not testo:
            continue
        prefisso = f"{indice}. " if ordinata else "- "
        righe = testo.splitlines()
        prima = prefisso + righe[0]
        altre = [f"  {riga}" if riga else "" for riga in righe[1:]]
        voci.append("\n".join([prima, *altre]))
        indice += 1
    if not voci:
        return ""
    return "\n".join(voci) + "\n\n"


def _tabella(nodo: Any, base_url: str) -> str:
    righe = [_celle(riga, base_url) for riga in _righe_tabella(nodo)]
    righe = [riga for riga in righe if riga]
    if not righe:
        return ""
    larghezza = max(len(riga) for riga in righe)
    allineate = [riga + [""] * (larghezza - len(riga)) for riga in righe]
    linee = [
        _riga_markdown(allineate[0]),
        _riga_markdown(["---"] * larghezza),
    ]
    linee.extend(_riga_markdown(riga) for riga in allineate[1:])
    return "\n".join(linee) + "\n\n"


def _righe_tabella(nodo: Any) -> list[Any]:
    righe: list[Any] = []
    for figlio in _figli(nodo):
        if not _e_elemento(figlio):
            continue
        tag = _tag(figlio)
        if tag == "tr":
            righe.append(figlio)
        elif tag in {"thead", "tbody", "tfoot"}:
            righe.extend(
                nipote for nipote in _figli(figlio) if _e_elemento(nipote) and _tag(nipote) == "tr"
            )
    return righe


def _celle(riga: Any, base_url: str) -> list[str]:
    celle: list[str] = []
    for figlio in _figli(riga):
        if _e_elemento(figlio) and _tag(figlio) in {"td", "th"}:
            celle.append(_inline(figlio, base_url).replace("|", "\\|"))
    return celle


def _riga_markdown(celle: list[str]) -> str:
    return "| " + " | ".join(celle) + " |"


def _ha_blocchi(nodo: Any) -> bool:
    for figlio in _figli(nodo):
        if not _e_elemento(figlio):
            continue
        if _tag(figlio) in _BLOCCHI or _ha_blocchi(figlio):
            return True
    return False


def _inline(nodo: Any, base_url: str) -> str:
    return _collassa_inline(_pezzi(nodo, base_url))


def _pezzi(nodo: Any, base_url: str) -> str:
    parti: list[str] = []
    for figlio in _figli(nodo):
        if _e_testo(figlio):
            parti.append(_stringa(figlio).replace("\xa0", " "))
            continue
        if not _e_elemento(figlio):
            continue
        tag = _tag(figlio)
        if tag in _SALTATI or _e_icona(figlio):
            continue
        if tag == "br":
            parti.append("\n")
        elif tag == "a":
            parti.append(_ancora(figlio, base_url))
        elif tag in {"strong", "b"}:
            interno = _collassa_inline(_pezzi(figlio, base_url))
            if interno:
                parti.append(f"**{interno}**")
        elif tag in {"em", "i"}:
            interno = _collassa_inline(_pezzi(figlio, base_url))
            if interno:
                parti.append(f"*{interno}*")
        else:
            parti.append(_pezzi(figlio, base_url))
    return "".join(parti)


def _ancora(nodo: Any, base_url: str) -> str:
    testo = _collassa_inline(_pezzi(nodo, base_url)).replace("]", "\\]")
    href = _attr(nodo, "href").strip()
    if not testo and not href:
        return ""
    assoluto = _href_assoluto(nodo, base_url)
    if assoluto is None:
        return testo
    if not testo:
        testo = assoluto
    return f"[{testo}]({assoluto})"


def _e_icona(nodo: Any) -> bool:
    token = _attr(nodo, "class").split()
    return any(pezzo == "fa" or pezzo.startswith("fa-") for pezzo in token)


def _pulisci(testo: str) -> str:
    righe = [riga.rstrip() for riga in testo.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    unito = re.sub(r"\n{3,}", "\n\n", "\n".join(righe))
    return unito.strip()


def _collassa_inline(testo: str) -> str:
    testo = testo.replace("\xa0", " ").replace("\r", "")
    testo = re.sub(r"[ \t]*\n[ \t]*", " ", testo)
    testo = re.sub(r"[ \t]{2,}", " ", testo)
    return testo.strip()


def _figli(nodo: Any) -> list[Any]:
    figli: list[Any] = []
    figlio: Any = nodo.child
    while figlio is not None:
        figli.append(figlio)
        figlio = figlio.next
    return figli


def _stringa(nodo: Any) -> str:
    if nodo is None:
        return ""
    if _e_testo(nodo):
        valore: Any = nodo.text_content
    else:
        valore = nodo.text(separator=" ", strip=False)
    if isinstance(valore, str):
        return valore
    return ""


def _attr(nodo: Any, nome: str) -> str:
    attributi: Any = nodo.attributes
    if not isinstance(attributi, dict):
        return ""
    valore: Any = attributi.get(nome)
    if isinstance(valore, str):
        return valore
    return ""


def _tag(nodo: Any) -> str:
    valore: Any = nodo.tag
    if isinstance(valore, str):
        return valore
    return ""


def _e_testo(nodo: Any) -> bool:
    return bool(nodo.is_text_node)


def _e_elemento(nodo: Any) -> bool:
    return bool(nodo.is_element_node)
