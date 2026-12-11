"""Scarica Literata e Syne in src/ade_mcp/server/static/fonts/ per ospitarli in locale.

Così il browser di chi visita il sito non contatta Google Fonts (GDPR). Il CSS di
Google viene letto una volta sola qui, i file .woff2 salvati accanto a fonts.css.
Entrambi i font sono sotto SIL Open Font License 1.1 (vedi LEGGIMI.md).

Uso:  uv run python scripts/scarica_font.py
Poi committa la cartella fonts/: da quel momento il sito non dipende più da Google.
"""

from __future__ import annotations

import hashlib
import re
import sys
import urllib.request
from pathlib import Path

CSS_GOOGLE = (
    "https://fonts.googleapis.com/css2?"
    "family=Literata:opsz,wght@7..72,400;7..72,600"
    "&family=Syne:wght@600;700;800&display=swap"
)
# Con un User-Agent moderno Google risponde con file woff2 divisi per alfabeto.
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0 Safari/537.36"
)
DESTINAZIONE = Path(__file__).resolve().parents[1] / "src/ade_mcp/server/static/fonts"
_URL = re.compile(r"url\((https://fonts\.gstatic\.com/[^)]+\.woff2)\)")
# Solo latino e latino esteso: il sito è in italiano.
_BLOCCO = re.compile(r"/\* ([a-z-]+) \*/\s*(@font-face \{.*?\})", re.DOTALL)
_ALFABETI = {"latin", "latin-ext"}


def _scarica(url: str) -> bytes:
    richiesta = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(richiesta, timeout=30) as risposta:
        dati: bytes = risposta.read()
    return dati


def main() -> int:
    css = _scarica(CSS_GOOGLE).decode("utf-8")
    blocchi = [blocco for alfabeto, blocco in _BLOCCO.findall(css) if alfabeto in _ALFABETI]
    if not blocchi:
        print("nessun @font-face latin/latin-ext nel CSS di Google", file=sys.stderr)
        return 1
    DESTINAZIONE.mkdir(parents=True, exist_ok=True)
    for vecchio in DESTINAZIONE.glob("*.woff2"):
        vecchio.unlink()
    scaricati: dict[str, str] = {}
    righe = ["/* Generato da scripts/scarica_font.py: font SIL OFL 1.1, ospitati in locale. */"]
    for blocco in blocchi:
        url = _URL.search(blocco)
        if url is None:
            continue
        remoto = url.group(1)
        if remoto not in scaricati:
            dati = _scarica(remoto)
            famiglia = re.search(r"font-family: '([^']+)'", blocco)
            nome = (famiglia.group(1) if famiglia else "font").lower().replace(" ", "-")
            file = f"{nome}-{hashlib.sha256(dati).hexdigest()[:10]}.woff2"
            (DESTINAZIONE / file).write_bytes(dati)
            scaricati[remoto] = file
        righe.append(_URL.sub(f"url({scaricati[remoto]})", blocco))
    (DESTINAZIONE / "fonts.css").write_text("\n".join(righe) + "\n", encoding="utf-8")
    print(f"OK: {len(scaricati)} file woff2 in {DESTINAZIONE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
