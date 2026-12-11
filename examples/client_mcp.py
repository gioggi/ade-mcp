"""Esempio: le chiamate che un'AI fa a ade-mcp per rispondere a una domanda.

Domanda: «Come vengono gestiti gli F24 in Italia?»

Avvia prima il server (``uv run ade-mcp serve``), poi:

    uv run python examples/client_mcp.py [URL]

URL di default: http://127.0.0.1:8000/mcp. Usa solo l'SDK ``mcp`` già tra le
dipendenze del progetto: nessun modello AI, le chiamate sono quelle che un
modello fa di solito seguendo le istruzioni del server.
"""

from __future__ import annotations

import asyncio
import json
import sys
from typing import Any

from mcp import Client

DOMANDA = "Come vengono gestiti gli F24 in Italia?"


async def chiama(client: Client, nome: str, argomenti: dict[str, Any]) -> dict[str, Any]:
    print(f"\n>>> {nome}({json.dumps(argomenti, ensure_ascii=False)})")
    risultato = await client.call_tool(nome, argomenti)
    dati = risultato.structured_content
    if not isinstance(dati, dict):
        raise RuntimeError(f"risposta inattesa da {nome}")
    return dati


async def main(url: str) -> None:
    async with Client(url) as client:
        # 0. Il client legge le istruzioni del server (cosa copre, come usarlo).
        print("Istruzioni del server:\n", client.instructions)

        # 1. Ricerca con le parole della domanda. La domanda nomina «F24»: la
        #    ricerca restituisce prima i documenti della sezione f24.
        ricerca = await chiama(client, "cerca", {"query": DOMANDA, "limite": 5})
        for voce in ricerca["risultati"]:
            print(f"  - [{voce['sezione']}] {voce['titolo']}")
            print(f"    {voce['fonte']['url_ufficiale']}")

        # 2. La scheda della sezione: riassunto, sottosezioni e documenti.
        sezione = await chiama(
            client, "leggi_sezione", {"slug": "f24", "includi_elenco_documenti": False}
        )
        print(f"  {sezione['titolo']}: {len(sezione['scheda_markdown'])} caratteri")
        print("  Sottosezioni:", ", ".join(figlio["slug"] for figlio in sezione["figli"]))

        # 3. Il testo integrale della scheda ufficiale più pertinente.
        documento = await chiama(client, "leggi_documento", {"id": "scheda-cosa-f24"})
        print(f"  {documento['titolo']} (parte {documento['parte']}/{documento['parti_totali']})")
        print("  " + documento["testo_markdown"][:600].replace("\n", "\n  "))
        print("  Fonte:", documento["fonte"]["url_ufficiale"])
        print("  Avvertenza:", documento["avvertenza"])


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/mcp"))
