"""Report del crawl, in italiano."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Voce:
    etichetta: str
    dettaglio: str


@dataclass
class ReportCrawl:
    data: date
    sezioni: list[str]
    robots: str
    nuovi: list[Voce] = field(default_factory=list)
    modificati: list[Voce] = field(default_factory=list)
    invariati: list[Voce] = field(default_factory=list)
    da_rivedere: list[Voce] = field(default_factory=list)
    nuovi_trovati: list[Voce] = field(default_factory=list)
    calcoli_da_rivedere: list[Voce] = field(default_factory=list)
    errori: list[Voce] = field(default_factory=list)
    saltati: list[Voce] = field(default_factory=list)
    assenti: list[Voce] = field(default_factory=list)
    sospetti: list[Voce] = field(default_factory=list)
    riferimenti: list[Voce] = field(default_factory=list)

    def richiede_revisione(self) -> bool:
        return bool(
            self.errori
            or self.da_rivedere
            or self.sospetti
            or self.calcoli_da_rivedere
            or self.nuovi_trovati
        )

    def testo(self) -> str:
        esito = "da rivedere" if self.richiede_revisione() else "ok"
        sezioni = ", ".join(self.sezioni) if self.sezioni else "nessuna"
        righe = [
            "# Report del crawl",
            "",
            f"Data: {self.data.isoformat()}",
            f"Sezioni: {sezioni}",
            f"Esito: {esito}",
            f"Robots: {self.robots}",
            "",
        ]
        blocchi = (
            ("Nuovi", self.nuovi),
            ("Modificati", self.modificati),
            ("Invariati", self.invariati),
            ("Da rivedere", self.da_rivedere),
            ("Nuovi trovati", self.nuovi_trovati),
            ("Calcoli da rivedere", self.calcoli_da_rivedere),
            ("Errori", self.errori),
            ("Saltati", self.saltati),
            ("Assenti", self.assenti),
            ("Sospetti superato", self.sospetti),
            ("Riferimenti", self.riferimenti),
        )
        for nome, voci in blocchi:
            righe.append(f"## {nome}")
            righe.append("")
            if not voci:
                righe.append("_Nessuno._")
            else:
                righe.extend(f"- {voce.etichetta} — {voce.dettaglio}" for voce in voci)
            righe.append("")
        return "\n".join(righe)
