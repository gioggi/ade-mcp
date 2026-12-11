"""Errori del crawler. I messaggi sono in italiano."""

from __future__ import annotations


class ErroreCrawl(Exception):
    """Errore che interrompe il crawl (fonti, sezione, directory)."""


class ErroreRisorsa(Exception):
    """Errore di una singola risorsa: il crawl delle altre continua."""
