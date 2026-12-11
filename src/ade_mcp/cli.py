"""Comando `ade-mcp`."""

from __future__ import annotations

import argparse
import sqlite3
import sys
from collections.abc import Sequence
from pathlib import Path

from ade_mcp import __version__
from ade_mcp.core.errori import ContenutoNonValido
from ade_mcp.core.validate import valida_contenuti
from ade_mcp.crawler.errori import ErroreCrawl
from ade_mcp.crawler.esegui import esegui_crawl
from ade_mcp.indexer import costruisci_indice

NON_IMPLEMENTATO = 2


def _non_implementato(nome: str) -> int:
    print(f"ade-mcp {nome}: non ancora implementato (vedi docs/roadmap.md).", file=sys.stderr)
    return NON_IMPLEMENTATO


def _quantita(n: int, singolare: str, plurale: str) -> str:
    return f"{n} {singolare if n == 1 else plurale}"


def _cmd_index_build(content: Path | None, output: Path | None) -> int:
    root = content if content is not None else Path.cwd() / "content"
    destinazione = output if output is not None else Path.cwd() / "index.sqlite"
    if not root.is_dir():
        print(f"directory dei contenuti non trovata: {root}", file=sys.stderr)
        return 1
    try:
        esito = costruisci_indice(root, destinazione)
    except ContenutoNonValido as exc:
        for errore in exc.errori:
            print(errore.testo(root), file=sys.stderr)
        print(f"{_quantita(len(exc.errori), 'errore', 'errori')}.", file=sys.stderr)
        return 1
    except (OSError, sqlite3.Error) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(
        "OK: "
        f"{_quantita(esito.sezioni, 'sezione', 'sezioni')}, "
        f"{_quantita(esito.documenti, 'documento', 'documenti')}, "
        f"{_quantita(esito.chunk, 'chunk', 'chunk')}."
    )
    return 0


def _cmd_serve(host: str, port: int, index: Path | None) -> int:
    percorso = index if index is not None else Path.cwd() / "index.sqlite"
    if not percorso.is_file():
        print(
            f"indice non trovato: {percorso}. Esegui prima `ade-mcp index build`.",
            file=sys.stderr,
        )
        return 1
    # Import tardivo: uvicorn non serve agli altri comandi.
    import uvicorn

    from ade_mcp.server.web import crea_app

    content = Path.cwd() / "content"
    try:
        app = crea_app(percorso, host=host, content_root=content if content.is_dir() else None)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    uvicorn.run(app, host=host, port=port)
    return 0


def _cmd_sito_build(index: Path | None, output: Path | None, base: str) -> int:
    percorso = index if index is not None else Path.cwd() / "index.sqlite"
    destinazione = output if output is not None else Path.cwd() / "_site"
    if not percorso.is_file():
        print(
            f"indice non trovato: {percorso}. Esegui prima `ade-mcp index build`.",
            file=sys.stderr,
        )
        return 1
    from ade_mcp.server.statico import costruisci_sito

    try:
        esito = costruisci_sito(percorso, destinazione, base=base)
    except (OSError, sqlite3.Error) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(
        f"OK: {_quantita(esito.pagine, 'pagina', 'pagine')} in {destinazione} "
        f"({_quantita(esito.sezioni, 'sezione', 'sezioni')}, "
        f"{_quantita(esito.documenti, 'documento', 'documenti')})."
    )
    return 0


def _cmd_crawl(
    sezione: str | None,
    dry_run: bool,
    content: Path | None,
    cache: Path | None,
    report: Path | None,
) -> int:
    root = content if content is not None else Path.cwd() / "content"
    destinazione_cache = cache if cache is not None else Path.cwd() / ".cache"
    destinazione_report = report if report is not None else Path.cwd() / "crawl-report.md"
    try:
        esito = esegui_crawl(
            root,
            cache=destinazione_cache,
            sezione=sezione,
            dry_run=dry_run,
        )
    except ErroreCrawl as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    testo = esito.testo()
    try:
        destinazione_report.write_text(testo, encoding="utf-8")
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(testo, end="" if testo.endswith("\n") else "\n")
    return 0


def _cmd_validate(content: Path | None) -> int:
    root = content if content is not None else Path.cwd() / "content"
    if not root.is_dir():
        print(f"directory dei contenuti non trovata: {root}", file=sys.stderr)
        return 1
    esito = valida_contenuti(root)
    if esito.errori:
        for errore in esito.errori:
            print(errore.testo(root), file=sys.stderr)
        n = len(esito.errori)
        print(f"{_quantita(n, 'errore', 'errori')}.", file=sys.stderr)
        return 1
    print(
        "OK: "
        f"{_quantita(esito.n_sezioni, 'sezione', 'sezioni')}, "
        f"{_quantita(esito.n_documenti, 'documento', 'documenti')}."
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ade-mcp",
        description="Documentazione dell'Agenzia delle Entrate via MCP (progetto non ufficiale).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="comando", metavar="COMANDO", required=True)

    index = sub.add_parser("index", help="Gestione dell'indice SQLite.")
    index_sub = index.add_subparsers(dest="azione", metavar="AZIONE", required=True)
    index_build = index_sub.add_parser(
        "build",
        help="Costruisce index.sqlite a partire da content/.",
    )
    index_build.add_argument(
        "--content",
        type=Path,
        default=None,
        help="Directory content/ da indicizzare (default: ./content).",
    )
    index_build.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Percorso di index.sqlite (default: ./index.sqlite).",
    )

    serve = sub.add_parser("serve", help="Avvia il sito e il server MCP su /mcp.")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    serve.add_argument(
        "--index",
        type=Path,
        default=None,
        help="Percorso di index.sqlite (default: ./index.sqlite).",
    )

    sito = sub.add_parser("sito", help="Sito statico (GitHub Pages).")
    sito_sub = sito.add_subparsers(dest="azione", metavar="AZIONE", required=True)
    sito_build = sito_sub.add_parser(
        "build",
        help="Genera il sito statico in HTML a partire da index.sqlite.",
    )
    sito_build.add_argument(
        "--index",
        type=Path,
        default=None,
        help="Percorso di index.sqlite (default: ./index.sqlite).",
    )
    sito_build.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Directory di destinazione, svuotata prima (default: ./_site).",
    )
    sito_build.add_argument(
        "--base",
        default="/",
        help="Percorso da cui è servito il sito, es. /ade-mcp/ (default: /).",
    )

    crawl = sub.add_parser("crawl", help="Scarica e aggiorna i contenuti in content/.")
    crawl.add_argument("--sezione", help="Slug della sezione (es. f24). Default: tutte.")
    crawl.add_argument(
        "--dry-run",
        action="store_true",
        help="Non modifica content/; scrive solo il report.",
    )
    crawl.add_argument(
        "--content",
        type=Path,
        default=None,
        help="Directory content/ (default: ./content).",
    )
    crawl.add_argument(
        "--cache",
        type=Path,
        default=None,
        help="Directory della cache HTTP (default: ./.cache).",
    )
    crawl.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Percorso del report (default: ./crawl-report.md).",
    )

    content = sub.add_parser("content", help="Operazioni sui contenuti.")
    content_sub = content.add_subparsers(dest="azione", metavar="AZIONE", required=True)
    validate = content_sub.add_parser(
        "validate",
        help="Valida frontmatter, id e link di content/.",
    )
    validate.add_argument(
        "--content",
        type=Path,
        default=None,
        help="Directory content/ da validare (default: ./content).",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.comando == "content" and getattr(args, "azione", None) == "validate":
        content = getattr(args, "content", None)
        percorso = content if isinstance(content, Path) else None
        return _cmd_validate(percorso)
    if args.comando == "index" and getattr(args, "azione", None) == "build":
        content = getattr(args, "content", None)
        output = getattr(args, "output", None)
        return _cmd_index_build(
            content if isinstance(content, Path) else None,
            output if isinstance(output, Path) else None,
        )
    if args.comando == "sito" and getattr(args, "azione", None) == "build":
        index = getattr(args, "index", None)
        output = getattr(args, "output", None)
        base = getattr(args, "base", "/")
        return _cmd_sito_build(
            index if isinstance(index, Path) else None,
            output if isinstance(output, Path) else None,
            base if isinstance(base, str) else "/",
        )
    if args.comando == "serve":
        host = getattr(args, "host", "127.0.0.1")
        port = getattr(args, "port", 8000)
        index = getattr(args, "index", None)
        return _cmd_serve(
            host if isinstance(host, str) else "127.0.0.1",
            port if isinstance(port, int) else 8000,
            index if isinstance(index, Path) else None,
        )
    if args.comando == "crawl":
        content = getattr(args, "content", None)
        cache = getattr(args, "cache", None)
        report = getattr(args, "report", None)
        sezione = getattr(args, "sezione", None)
        return _cmd_crawl(
            sezione if isinstance(sezione, str) else None,
            bool(getattr(args, "dry_run", False)),
            content if isinstance(content, Path) else None,
            cache if isinstance(cache, Path) else None,
            report if isinstance(report, Path) else None,
        )
    azione = getattr(args, "azione", None)
    nome = f"{args.comando} {azione}" if azione else str(args.comando)
    return _non_implementato(nome)


if __name__ == "__main__":
    sys.exit(main())
