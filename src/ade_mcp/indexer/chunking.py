"""Spezzatura del markdown in chunk da indicizzare.

Un token è una parola separata da spazi. Il target è 500-800 token.
Le intestazioni ATX restano nel testo e danno il titolo del paragrafo.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

MIN_TOKEN = 500
MAX_TOKEN = 800

_INTESTAZIONE = re.compile(r"^(#{1,6})[ \t]+(.+?)\s*$")
_PARAGRAFI = re.compile(r"\n(?:[ \t]*\n)+")
_CHIUSURA_ATX = re.compile(r"\s+#+\s*$")


@dataclass(frozen=True)
class Pezzo:
    ordine: int
    titolo_paragrafo: str
    testo: str


@dataclass(frozen=True)
class _Bozza:
    titolo: str
    intestazione: str | None
    testo: str


def spezza(corpo: str, titolo_documento: str) -> list[Pezzo]:
    """Divide il corpo di un documento. Un corpo vuoto non produce pezzi."""
    if not corpo.strip():
        return []
    bozze: list[_Bozza] = []
    for blocco in _blocchi(corpo, titolo_documento):
        bozze.extend(_spezza_blocco(blocco))
    return [
        Pezzo(ordine=indice, titolo_paragrafo=bozza.titolo, testo=bozza.testo)
        for indice, bozza in enumerate(_unisci(bozze))
        if bozza.testo.strip()
    ]


def _token(testo: str) -> int:
    return len(testo.split())


def _pulisci_titolo(testo: str) -> str:
    return _CHIUSURA_ATX.sub("", testo).strip()


def _blocchi(corpo: str, titolo_documento: str) -> list[_Bozza]:
    blocchi: list[_Bozza] = []
    preambolo: list[str] = []
    titolo = titolo_documento
    intestazione: str | None = None
    linee: list[str] = []
    visto = False

    def chiudi_preambolo() -> None:
        testo = "".join(preambolo)
        if testo.strip():
            blocchi.append(_Bozza(titolo_documento, None, testo))

    def chiudi_sezione() -> None:
        if intestazione is None:
            return
        testo = "".join(linee)
        if testo.strip():
            blocchi.append(_Bozza(titolo, intestazione, testo))

    for linea in corpo.splitlines(keepends=True):
        match = _INTESTAZIONE.match(linea.rstrip("\r\n"))
        if match is None:
            if visto:
                linee.append(linea)
            else:
                preambolo.append(linea)
            continue
        if visto:
            chiudi_sezione()
        else:
            chiudi_preambolo()
            visto = True
        titolo = _pulisci_titolo(match.group(2)) or titolo_documento
        intestazione = linea.rstrip("\r\n")
        linee = [linea if linea.endswith(("\n", "\r")) else f"{linea}\n"]

    if visto:
        chiudi_sezione()
    else:
        chiudi_preambolo()
    return blocchi


def _spezza_blocco(blocco: _Bozza) -> list[_Bozza]:
    if _token(blocco.testo) <= MAX_TOKEN:
        return [blocco]
    corpo = _senza_intestazione(blocco)
    extra = _token(blocco.intestazione) if blocco.intestazione else 0
    budget = max(1, MAX_TOKEN - extra)
    pezzi: list[_Bozza] = []
    for parte in _spezza_testo(corpo, budget):
        if not parte.strip():
            continue
        if blocco.intestazione and not parte.lstrip().startswith(blocco.intestazione):
            testo = f"{blocco.intestazione}\n\n{parte.strip()}"
        else:
            testo = parte
        pezzi.append(_Bozza(blocco.titolo, blocco.intestazione, testo))
    return pezzi


def _senza_intestazione(blocco: _Bozza) -> str:
    if blocco.intestazione is None:
        return blocco.testo
    linee = blocco.testo.splitlines(keepends=True)
    if linee and linee[0].rstrip("\r\n") == blocco.intestazione:
        return "".join(linee[1:]).lstrip("\n")
    return blocco.testo


def _spezza_testo(testo: str, budget: int) -> list[str]:
    if not testo.strip():
        return []
    if _token(testo) <= budget:
        return [testo]
    paragrafi = [parte for parte in _PARAGRAFI.split(testo) if parte.strip()]
    gruppi: list[str] = []
    corrente: list[str] = []
    n = 0
    for paragrafo in paragrafi:
        n_paragrafo = _token(paragrafo)
        if n_paragrafo > budget:
            if corrente:
                gruppi.append("\n\n".join(corrente))
                corrente = []
                n = 0
            gruppi.extend(_spezza_parole(paragrafo, budget))
            continue
        if corrente and n + n_paragrafo > budget:
            gruppi.append("\n\n".join(corrente))
            corrente = [paragrafo]
            n = n_paragrafo
        else:
            corrente.append(paragrafo)
            n += n_paragrafo
    if corrente:
        gruppi.append("\n\n".join(corrente))
    return gruppi


def _spezza_parole(paragrafo: str, budget: int) -> list[str]:
    parole = paragrafo.split()
    return [" ".join(parole[inizio : inizio + budget]) for inizio in range(0, len(parole), budget)]


def _unisci(pezzi: list[_Bozza]) -> list[_Bozza]:
    if not pezzi:
        return []
    uniti: list[_Bozza] = []
    corrente = pezzi[0]
    for prossimo in pezzi[1:]:
        if _unibili(corrente, prossimo):
            corrente = _Bozza(
                corrente.titolo,
                corrente.intestazione,
                _concatena(corrente, prossimo),
            )
        else:
            uniti.append(corrente)
            corrente = prossimo
    uniti.append(corrente)
    return uniti


def _concatena(corrente: _Bozza, prossimo: _Bozza) -> str:
    sinistra = corrente.testo.rstrip("\n")
    destra = prossimo.testo.lstrip("\n")
    return f"{sinistra}\n\n{destra}"


def _unibili(corrente: _Bozza, prossimo: _Bozza) -> bool:
    n_corrente = _token(corrente.testo)
    n_prossimo = _token(prossimo.testo)
    somma = n_corrente + n_prossimo
    return n_corrente < MIN_TOKEN and n_prossimo < MIN_TOKEN and somma <= MAX_TOKEN
