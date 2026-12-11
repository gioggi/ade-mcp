"""Lettura di robots.txt. Una risposta illeggibile non blocca e non apre tutto il sito."""

from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser


@dataclass(frozen=True)
class PoliticaRobots:
    descrizione: str
    illeggibile: bool
    crawl_delay: float | None = None
    _parser: RobotFileParser | None = None

    def consente(self, url: str, user_agent: str) -> bool:
        if self.illeggibile or self._parser is None:
            return True
        return bool(self._parser.can_fetch(user_agent, url))


def interpreta_robots(status: int, body: bytes, user_agent: str) -> PoliticaRobots:
    if status != 200 or _sembra_html(body):
        return _illeggibile(status)
    testo = body.decode("utf-8", errors="replace")
    if testo.strip() and "user-agent" not in testo.lower():
        return _illeggibile(status)
    parser = RobotFileParser()
    parser.parse(testo.splitlines())
    ritardo = parser.crawl_delay(user_agent)
    secondi: float | None = None
    if isinstance(ritardo, int | float) and not isinstance(ritardo, bool):
        secondi = float(ritardo)
    return PoliticaRobots(
        descrizione="rispettato",
        illeggibile=False,
        crawl_delay=secondi,
        _parser=parser,
    )


def politica_illeggibile(dettaglio: str) -> PoliticaRobots:
    return PoliticaRobots(
        descrizione=f"illeggibile ({dettaglio}): si prosegue solo dentro i pattern di _fonti.yml",
        illeggibile=True,
    )


def url_robots(url: str) -> str:
    parti = urlsplit(url)
    return f"{parti.scheme}://{parti.netloc}/robots.txt"


def _illeggibile(status: int) -> PoliticaRobots:
    return politica_illeggibile(f"HTTP {status}")


def _sembra_html(body: bytes) -> bool:
    campione = body.lstrip()[:300].lower()
    return campione.startswith((b"<", b"<!doctype")) or b"<html" in campione
