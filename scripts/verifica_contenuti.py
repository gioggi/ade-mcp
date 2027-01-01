"""Confronto indipendente tra i documenti in content/ e il portale dell'Agenzia.

Per ogni documento riscarica `fonte_url` (una richiesta ogni 1,5 s, User-Agent del crawler),
ne estrae il testo con un metodo diverso dal crawler e misura quante parole del portale
si ritrovano nel markdown salvato:

- HTML: `html.parser` della libreria standard (il crawler usa selectolax), blocchi
  `div.journal-content-article`, senza script/style e senza il blocco «Link correlati».
- PDF: sha256 dei byte confrontato con `fonte_hash` e testo con `get_text()` di pymupdf
  (il crawler usa pymupdf4llm).

Non modifica content/: scrive solo un report markdown. Righe da guardare a mano:
copertura sotto il 97% circa, «HASH DIVERSO», HTTP diverso da 200.

Uso:
  uv run python scripts/verifica_contenuti.py --da main            # documenti cambiati da main
  uv run python scripts/verifica_contenuti.py ID [ID ...]          # documenti indicati
  uv run python scripts/verifica_contenuti.py --tutti              # tutto content/
Opzioni: --content DIR (default content), --report FILE (default verifica-report.md).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import re
import statistics
import subprocess
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import httpx
import yaml

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "src"))
from ade_mcp.crawler.identita import user_agent  # noqa: E402

PAUSA_SECONDI = 1.5
PAROLA = re.compile(r"[a-zàèéìòù0-9]{3,}")


class _Articoli(HTMLParser):
    """Raccoglie il testo dei div.journal-content-article (anche annidati)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocchi: list[list[str]] = []
        self._profondita = 0
        self._salta = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self._salta += 1
        if tag == "div":
            classi = (dict(attrs).get("class") or "").split()
            if self._profondita:
                self._profondita += 1
            elif "journal-content-article" in classi:
                self._profondita = 1
                self.blocchi.append([])

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self._salta:
            self._salta -= 1
        if tag == "div" and self._profondita:
            self._profondita -= 1

    def handle_data(self, data: str) -> None:
        if self._profondita and not self._salta:
            self.blocchi[-1].append(data)


def testo_html(body: bytes) -> str:
    parser = _Articoli()
    parser.feed(body.decode("utf-8", "replace"))
    blocchi = [" ".join(b).strip() for b in parser.blocchi]
    return " ".join(b for b in blocchi if not b.startswith("Link correlati"))


def testo_pdf(body: bytes) -> str:
    pymupdf: Any = importlib.import_module("pymupdf")
    with pymupdf.open(stream=body, filetype="pdf") as documento:
        return "\n".join(pagina.get_text() for pagina in documento)


def parole(testo: str) -> list[str]:
    testo = re.sub(r"-\s*\n\s*", "", testo.lower().replace("\u2019", "'"))
    return PAROLA.findall(testo)


def id_cambiati(content: Path, ref: str) -> list[str]:
    uscita = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AM", ref, "--", "*/documenti/*.md"],
        cwd=content,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return [Path(riga).stem for riga in uscita.split()]


def verifica(content: Path, ids: list[str], report: Path) -> None:
    client = httpx.Client(headers={"User-Agent": user_agent()}, follow_redirects=True, timeout=60)
    righe: list[str] = []
    coperture: list[float] = []
    for n, doc_id in enumerate(ids, 1):
        trovati = list(content.glob(f"*/documenti/{doc_id}.md"))
        if len(trovati) != 1:
            righe.append(f"| {doc_id} | ? | - | - | - | file non trovato | |")
            continue
        _, fm, corpo = trovati[0].read_text(encoding="utf-8").split("---", 2)
        meta = yaml.safe_load(fm)
        try:
            risposta = client.get(meta["fonte_url"])
        except httpx.HTTPError as exc:
            righe.append(f"| {doc_id} | ? | errore | - | - | {exc.__class__.__name__} | |")
            print(f"[{n}/{len(ids)}] {doc_id}: errore di rete", flush=True)
            time.sleep(PAUSA_SECONDI)
            continue
        nota = ""
        if risposta.content.startswith(b"%PDF"):
            tipo = "PDF"
            hash_ = "sha256:" + hashlib.sha256(risposta.content).hexdigest()
            nota = "hash uguale" if hash_ == meta.get("fonte_hash") else "HASH DIVERSO"
            ufficiale = testo_pdf(risposta.content)
        else:
            tipo = "HTML"
            ufficiale = testo_html(risposta.content)
        nostre = set(parole(corpo))
        loro = parole(ufficiale)
        mancanti = [p for p in loro if p not in nostre]
        copertura = 100 * (1 - len(mancanti) / len(loro)) if loro else 0.0
        coperture.append(copertura)
        esempi = ", ".join(sorted(set(mancanti))[:12])
        righe.append(
            f"| {doc_id} | {tipo} | {risposta.status_code} | {len(loro)} "
            f"| {copertura:.1f}% | {nota} | {esempi} |"
        )
        print(f"[{n}/{len(ids)}] {doc_id}: {copertura:.1f}% {nota}", flush=True)
        time.sleep(PAUSA_SECONDI)
    sintesi = (
        f"Documenti: {len(ids)}. Mediana copertura: {statistics.median(coperture):.1f}%, "
        f"minimo {min(coperture):.1f}%."
        if coperture
        else f"Documenti: {len(ids)}. Nessun confronto riuscito."
    )
    report.write_text(
        "# Verifica contenuti\n\n"
        + sintesi
        + "\n\n| documento | tipo | HTTP | parole portale | copertura | hash | mancanti |\n"
        + "|---|---|---|---:|---:|---|---|\n"
        + "\n".join(righe)
        + "\n",
        encoding="utf-8",
    )
    print(sintesi)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("ids", nargs="*", help="id dei documenti da verificare")
    parser.add_argument("--da", metavar="REF", help="documenti aggiunti o cambiati da REF (git)")
    parser.add_argument("--tutti", action="store_true", help="tutti i documenti di content/")
    parser.add_argument("--content", type=Path, default=RADICE / "content")
    parser.add_argument("--report", type=Path, default=Path("verifica-report.md"))
    args = parser.parse_args()
    if args.tutti:
        ids = sorted(p.stem for p in args.content.glob("*/documenti/*.md"))
    elif args.da:
        ids = id_cambiati(args.content, args.da)
    else:
        ids = args.ids
    if not ids:
        parser.error("nessun documento: indica degli id, --da REF oppure --tutti")
    verifica(args.content, ids, args.report)


if __name__ == "__main__":
    main()
