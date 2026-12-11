"""URL, hash, date, id e confronto del corpo. Nessun valore inventato."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from datetime import date
from difflib import SequenceMatcher
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit, urlunsplit

from ade_mcp.core.models import SLUG_RE, TipoDocumento

# Oltre questa quota di differenza il file non si riscrive.
SOGLIA_DIFFERENZA = 0.70

_MESI = {
    "gennaio": 1,
    "febbraio": 2,
    "marzo": 3,
    "aprile": 4,
    "maggio": 5,
    "giugno": 6,
    "luglio": 7,
    "agosto": 8,
    "settembre": 9,
    "ottobre": 10,
    "novembre": 11,
    "dicembre": 12,
}
_AGGIORNAMENTO = re.compile(
    r"ultimo aggiornamento:\s*(\d{1,2})\s+([^\s\d]+)\s+(\d{4})",
    re.IGNORECASE,
)
_DATA_ITA = re.compile(
    r"\b(\d{1,2})\s+(gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|"
    r"settembre|ottobre|novembre|dicembre)\s+(\d{4})\b",
    re.IGNORECASE,
)
_DATA_NUM = re.compile(r"\b(\d{1,2})[./](\d{1,2})[./](\d{4})\b")
_DATA_SPAZI = re.compile(r"\b(\d{1,2}) (\d{1,2}) (\d{4})\b")
_DATA_CORTA = re.compile(r"\b(\d{1,2})[./](\d{1,2})[./](\d{2})\b")
_DATA_COMPATTA = re.compile(r"(?<!\d)(\d{8})(?!\d)")
_NUMERO = re.compile(r"\b(?:n\.?\s*|numero\s+)(\d{2,8})(?:\s*/\s*E)?\b", re.IGNORECASE)
_NUMERO_LIBERO = re.compile(r"(?<!\d)(\d{5,8})(?!\d)")
_SOSPETTO = re.compile(r"\b(superat[oaie]|abrogat[oaie])\b", re.IGNORECASE)
_TRATTINO_FINE_RIGA = re.compile(r"(\w)-\n(\w)")


def normalizza_url(url: str) -> str:
    """Toglie il frammento e il parametro ``t`` (cache-buster di Liferay)."""
    parti = urlsplit(url.strip())
    coppie = [(k, v) for k, v in parse_qsl(parti.query, keep_blank_values=True) if k != "t"]
    path = parti.path
    if len(path) > 1 and path.endswith("/"):
        path = path[:-1]
    return urlunsplit((parti.scheme.lower(), parti.netloc.lower(), path, urlencode(coppie), ""))


def chiave_url(url: str) -> str:
    """Chiave di dedup: path decodificato, così le varianti percent-encoded coincidono."""
    parti = urlsplit(normalizza_url(url))
    return urlunsplit((parti.scheme, parti.netloc, unquote(parti.path), parti.query, ""))


def hash_sorgente(body: bytes) -> str:
    """Hash dei byte scaricati: stabile per i PDF, che il portale serve sempre uguali."""
    return "sha256:" + hashlib.sha256(body).hexdigest()


def hash_contenuto(titolo: str, corpo: str) -> str:
    """Hash del testo estratto da una pagina HTML.

    L'HTML del portale cambia a ogni richiesta (``Liferay.authToken``, parametri ``t=``
    nei CSS): l'hash dei byte segnalerebbe una modifica a ogni crawl e invaliderebbe
    i calcoli pinnati. Conta solo il contenuto che finisce in ``content/``.
    """
    testo = f"{titolo.strip()}\n{corpo.strip()}\n"
    return "sha256:" + hashlib.sha256(testo.encode("utf-8")).hexdigest()


def slugify(testo: str) -> str:
    normale = unicodedata.normalize("NFKD", testo)
    senza_accenti = "".join(
        carattere for carattere in normale if not unicodedata.combining(carattere)
    )
    slug = re.sub(r"[^a-z0-9]+", "-", senza_accenti.lower()).strip("-")
    return slug


def unisce_sillabe(testo: str) -> str:
    """Ricompatta le parole spezzate dal trattino di fine riga, tipico dei PDF."""
    senza_morbidi = testo.replace("\u00ad", "")
    return _TRATTINO_FINE_RIGA.sub(r"\1\2", senza_morbidi)


def differenza_eccessiva(prima: str, dopo: str) -> bool:
    """True se i due corpi differiscono per più della soglia."""
    vecchio = " ".join(prima.split())
    nuovo = " ".join(dopo.split())
    if vecchio == nuovo:
        return False
    if not vecchio or not nuovo:
        return True
    rapporto = SequenceMatcher(a=vecchio, b=nuovo).ratio()
    return (1 - rapporto) > SOGLIA_DIFFERENZA


def estrai_aggiornamento(testo: str) -> date | None:
    """Data di «Ultimo aggiornamento», solo se nel testo ce n'è una sola."""
    trovate: set[date] = set()
    for match in _AGGIORNAMENTO.finditer(testo):
        giorno = _data_italiana(int(match.group(1)), match.group(2), int(match.group(3)))
        if giorno is not None:
            trovate.add(giorno)
    if len(trovate) != 1:
        return None
    return next(iter(trovate))


def sospetto_stato(testo: str) -> str | None:
    """Parole che suggeriscono un atto superato o abrogato, senza cambiarne lo stato."""
    trovate: list[str] = []
    for match in _SOSPETTO.finditer(testo):
        parola = match.group(0).lower()
        if parola not in trovate:
            trovate.append(parola)
    if not trovate:
        return None
    elenco = ", ".join(f"«{parola}»" for parola in trovate)
    return f"contiene {elenco}"


def id_documento(tipo: TipoDocumento, url: str, titolo: str, corpo: str) -> str | None:
    if _e_atto(tipo, url):
        return _id_provvedimento(titolo, url, corpo)
    nome_pdf = _nome_pdf(url)
    if nome_pdf is not None:
        base = re.sub(r"\.pdf$", "", nome_pdf, flags=re.IGNORECASE)
        return _id_con_tipo(tipo.value, slugify(base))
    segmento = _ultimo_segmento(url)
    if segmento is None:
        return None
    return _id_con_tipo(tipo.value, slugify(segmento))


def _nome_pdf(url: str) -> str | None:
    """Nome del file, anche negli URL Liferay ``.../nome.pdf/<uuid>``."""
    path = unquote(urlsplit(normalizza_url(url)).path)
    for pezzo in reversed(path.split("/")):
        if pezzo.lower().endswith(".pdf"):
            return pezzo
    return None


def _e_atto(tipo: TipoDocumento, url: str) -> bool:
    if tipo is not TipoDocumento.PROVVEDIMENTO:
        return False
    path = unquote(urlsplit(normalizza_url(url)).path).lower()
    return _nome_pdf(url) is not None or "/-/provvedimento-" in path


def _id_provvedimento(titolo: str, url: str, corpo: str) -> str | None:
    """Nome del file, poi lo slug dell'URL, poi il titolo. Il corpo non copre una data già letta."""
    for testo in _fonti_id(url, titolo):
        trovato, fermo = _id_da_etichetta(testo)
        if trovato is not None or fermo:
            return trovato
    return _id_dal_corpo(titolo, corpo)


def _fonti_id(url: str, titolo: str) -> list[str]:
    fonti: list[str] = []
    nome = _nome_pdf(url)
    if nome:
        fonti.append(nome)
    segmento = _ultimo_segmento(url)
    if segmento and segmento != nome:
        fonti.append(segmento)
    if titolo.strip():
        fonti.append(titolo)
    return fonti


def _id_da_etichetta(testo: str) -> tuple[str | None, bool]:
    """(id, fermo). ``fermo`` blocca le fonti successive, corpo compreso."""
    giorni = _date_nome(testo)
    numeri = _numeri_nome(testo)
    if len(giorni) > 1:
        return None, True
    if len(giorni) != 1:
        return None, False
    if len(numeri) == 1:
        return _id_se_valido(f"provvedimento-{giorni[0].year}-{numeri[0]}"), True
    return f"provvedimento-{giorni[0].isoformat()}", True


def _id_dal_corpo(titolo: str, corpo: str) -> str | None:
    apertura = f"{titolo}\n{corpo[:800]}"
    numeri = list(dict.fromkeys(_NUMERO.findall(apertura)))
    giorni = _date_certe(apertura)
    if len(numeri) > 1 or len(giorni) > 1:
        return None
    if len(numeri) == 1 and len(giorni) == 1:
        return _id_se_valido(f"provvedimento-{giorni[0].year}-{numeri[0]}")
    if len(giorni) == 1:
        return f"provvedimento-{giorni[0].isoformat()}"
    return None


def _id_se_valido(candidato: str) -> str | None:
    if SLUG_RE.fullmatch(candidato) is None:
        return None
    return candidato


def _spazi_nome(testo: str) -> str:
    return testo.replace("+", " ").replace("_", " ").replace("-", " ")


def _date_nome(testo: str) -> list[date]:
    spazioso = _spazi_nome(testo)
    trovate: dict[date, None] = {}

    def aggiungi(giorno: date | None) -> None:
        if giorno is not None:
            trovate[giorno] = None

    for match in _DATA_ITA.finditer(spazioso):
        aggiungi(_data_italiana(int(match.group(1)), match.group(2), int(match.group(3))))
    for match in _DATA_NUM.finditer(spazioso):
        aggiungi(_data_numerica(int(match.group(1)), int(match.group(2)), int(match.group(3))))
    for match in _DATA_SPAZI.finditer(spazioso):
        aggiungi(_data_numerica(int(match.group(1)), int(match.group(2)), int(match.group(3))))
    for match in _DATA_CORTA.finditer(spazioso):
        anno = _secolo(int(match.group(3)))
        aggiungi(_data_numerica(int(match.group(1)), int(match.group(2)), anno))
    for token in _DATA_COMPATTA.findall(testo):
        aggiungi(_data_numerica(int(token[0:2]), int(token[2:4]), int(token[4:8])))
    return list(trovate)


def _numeri_nome(testo: str) -> list[str]:
    spazioso = _spazi_nome(testo)
    date_compatte = {
        token
        for token in _DATA_COMPATTA.findall(testo)
        if _data_numerica(int(token[0:2]), int(token[2:4]), int(token[4:8])) is not None
    }
    numeri: list[str] = []
    for numero in _NUMERO.findall(spazioso):
        if numero not in numeri:
            numeri.append(numero)
    for numero in _NUMERO_LIBERO.findall(spazioso):
        if numero in date_compatte or numero in numeri:
            continue
        numeri.append(numero)
    return numeri


def _secolo(anno: int) -> int:
    if anno >= 100:
        return anno
    return 2000 + anno if anno <= 69 else 1900 + anno


def _id_con_tipo(tipo: str, slug: str) -> str | None:
    if not slug or SLUG_RE.fullmatch(slug) is None:
        return None
    if slug == tipo or slug.startswith(f"{tipo}-"):
        return slug
    candidato = f"{tipo}-{slug}"
    if SLUG_RE.fullmatch(candidato) is None:
        return None
    return candidato


def _ultimo_segmento(url: str) -> str | None:
    path = unquote(urlsplit(normalizza_url(url)).path)
    pezzi = [pezzo for pezzo in path.split("/") if pezzo]
    if not pezzi:
        return None
    return pezzi[-1]


def _date_certe(testo: str) -> list[date]:
    trovate: dict[date, None] = {}
    for match in _DATA_ITA.finditer(testo):
        giorno = _data_italiana(int(match.group(1)), match.group(2), int(match.group(3)))
        if giorno is not None:
            trovate[giorno] = None
    for match in _DATA_NUM.finditer(testo):
        giorno = _data_numerica(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        if giorno is not None:
            trovate[giorno] = None
    return list(trovate)


def _data_italiana(giorno: int, mese: str, anno: int) -> date | None:
    numero = _MESI.get(mese.lower())
    if numero is None:
        return None
    return _data_numerica(giorno, numero, anno)


def _data_numerica(giorno: int, mese: int, anno: int) -> date | None:
    try:
        return date(anno, mese, giorno)
    except ValueError:
        return None
