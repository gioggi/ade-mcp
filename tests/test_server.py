"""Contratti MCP e pagine del sito, senza rete."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient
from mcp.server.transport_security import TransportSecuritySettings

from ade_mcp.indexer import costruisci_indice
from ade_mcp.server.risposte import AVVERTENZA
from ade_mcp.server.web import crea_app
from tests.demo import contenuto_demo
from tests.test_indice import _corpus

SICUREZZA = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["testserver", "127.0.0.1:*", "localhost:*", "[::1]:*"],
    allowed_origins=[
        "http://testserver",
        "http://127.0.0.1:*",
        "http://localhost:*",
        "http://[::1]:*",
    ],
)


def _demo(tmp_path: Path) -> Path:
    db = tmp_path / "index.sqlite"
    costruisci_indice(contenuto_demo(tmp_path), db)
    return db


def _client(db: Path) -> TestClient:
    app = crea_app(db, host="127.0.0.1", transport_security=SICUREZZA)
    return TestClient(app)


def _rpc(
    client: TestClient,
    method: str,
    params: dict[str, object] | None = None,
) -> dict[str, object]:
    response = client.post(
        "/mcp",
        headers={"Accept": "application/json", "Content-Type": "application/json"},
        json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}},
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert isinstance(body, dict)
    return body


def _tool(
    client: TestClient,
    name: str,
    arguments: dict[str, object] | None = None,
) -> dict[str, object]:
    body = _rpc(client, "tools/call", {"name": name, "arguments": arguments or {}})
    result = body["result"]
    assert isinstance(result, dict)
    assert result.get("isError") is not True
    structured = result["structuredContent"]
    assert isinstance(structured, dict)
    assert structured["avvertenza"] == AVVERTENZA
    return structured


def test_catalogo(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        tools = _rpc(client, "tools/list")["result"]
        assert isinstance(tools, dict)
        nomi = {tool["name"] for tool in tools["tools"]}  # type: ignore[index]
        assert nomi == {
            "elenca_sezioni",
            "cerca",
            "ultimi_aggiornamenti",
            "leggi_sezione",
            "documenti_sezione",
            "leggi_documento",
            "calcola_ravvedimento",
        }
        resources = _rpc(client, "resources/list")["result"]
        assert isinstance(resources, dict)
        uri = {risorsa["uri"] for risorsa in resources["resources"]}  # type: ignore[index]
        assert "agenzia://sezioni" in uri
        templates = _rpc(client, "resources/templates/list")["result"]
        assert isinstance(templates, dict)
        modelli = {modello["uriTemplate"] for modello in templates["resourceTemplates"]}  # type: ignore[index]
        assert "agenzia://{slug}" in modelli
        assert "agenzia://{slug}/documenti/{id}" in modelli
        prompts = _rpc(client, "prompts/list")["result"]
        assert isinstance(prompts, dict)
        nomi_prompt = {prompt["name"] for prompt in prompts["prompts"]}  # type: ignore[index]
        assert nomi_prompt == {"spiega_sezione", "confronta_documenti"}


def test_tool_sul_demo(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        sezioni = _tool(client, "elenca_sezioni")
        assert sezioni["sezioni"][0]["slug"] == "f24-demo"  # type: ignore[index]

        ricerca = _tool(client, "cerca", {"query": "guida"})
        assert ricerca["risultati"][0]["documento_id"] == "guida-demo-cose"  # type: ignore[index]
        assert ricerca["risultati"][0]["fonte"]["url_ufficiale"].startswith("https://")  # type: ignore[index]

        scheda = _tool(client, "leggi_sezione", {"slug": "f24-demo"})
        assert "DEMO" in scheda["scheda_markdown"]  # type: ignore[operator]
        assert scheda["fonte"]["url_ufficiale"].startswith("https://")  # type: ignore[index]
        assert scheda["documenti"][0]["id"]  # type: ignore[index]

        documenti = _tool(client, "documenti_sezione", {"slug": "f24-demo"})
        assert [voce["id"] for voce in documenti["documenti"]] == ["guida-demo-cose"]  # type: ignore[index]
        assert documenti["documenti"][0]["fonte"]["url_ufficiale"]  # type: ignore[index]
        anche_superati = _tool(
            client,
            "documenti_sezione",
            {"slug": "f24-demo", "solo_in_vigore": False},
        )
        assert {voce["id"] for voce in anche_superati["documenti"]} == {  # type: ignore[index]
            "guida-demo-cose",
            "circolare-2020-1",
        }

        pagina = _tool(client, "leggi_documento", {"id": "guida-demo-cose"})
        assert pagina["parte"] == 1
        assert len(pagina["testo_markdown"]) <= 20_000  # type: ignore[arg-type]
        assert pagina["fonte"]["stato"] == "in_vigore"  # type: ignore[index]

        aggiornamenti = _tool(client, "ultimi_aggiornamenti")
        assert aggiornamenti["documenti"][0]["fonte"]["url_ufficiale"]  # type: ignore[index]


def test_slug_sbagliato(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        errore = _tool(client, "leggi_sezione", {"slug": "f24"})
        assert errore["errore"] == "sezione_non_trovata"
        assert "f24-demo" in errore["suggerimenti"]  # type: ignore[operator]
        assert "scheda_markdown" not in errore

        novita = _tool(client, "ultimi_aggiornamenti", {"sezione": "730"})
        assert novita["errore"] == "sezione_non_trovata"

        assente = _tool(client, "leggi_documento", {"id": "manca"})
        assert assente["errore"] == "documento_non_trovato"
        assert assente["suggerimenti"] == []


def test_documento_lungo(tmp_path: Path) -> None:
    with _client(_corpus(tmp_path)) as client:
        pagina = _tool(client, "leggi_documento", {"id": "guida-lunga"})
        assert pagina["parti_totali"] > 1  # type: ignore[operator]
        assert len(pagina["testo_markdown"]) <= 20_000  # type: ignore[arg-type]
        seconda = _tool(client, "leggi_documento", {"id": "guida-lunga", "parte": 2})
        assert seconda["parte"] == 2
        oltre = _tool(
            client,
            "leggi_documento",
            {"id": "guida-lunga", "parte": int(pagina["parti_totali"]) + 1},  # type: ignore[arg-type]
        )
        assert oltre["errore"] == "parte_non_valida"
        risorsa = _rpc(
            client,
            "resources/read",
            {"uri": "agenzia://alfa/documenti/guida-lunga"},
        )["result"]
        assert isinstance(risorsa, dict)
        testo = risorsa["contents"][0]["text"]  # type: ignore[index]
        assert isinstance(testo, str)
        assert "Testo parziale" in testo
        assert "leggi_documento" in testo


def test_resource_e_prompt(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        elenco = _rpc(client, "resources/read", {"uri": "agenzia://sezioni"})["result"]
        assert isinstance(elenco, dict)
        testi = elenco["contents"]
        assert isinstance(testi, list)
        assert "f24-demo" in testi[0]["text"]  # type: ignore[index]
        assert AVVERTENZA in testi[0]["text"]  # type: ignore[index]

        scheda = _rpc(client, "resources/read", {"uri": "agenzia://f24-demo"})["result"]
        assert isinstance(scheda, dict)
        assert "DEMO" in scheda["contents"][0]["text"]  # type: ignore[index]

        documento = _rpc(
            client,
            "resources/read",
            {"uri": "agenzia://f24-demo/documenti/guida-demo-cose"},
        )["result"]
        assert isinstance(documento, dict)
        assert "DEMO" in documento["contents"][0]["text"]  # type: ignore[index]

        mancante = _rpc(client, "resources/read", {"uri": "agenzia://f24"})
        assert "error" in mancante

        prompt = _rpc(
            client,
            "prompts/get",
            {"name": "spiega_sezione", "arguments": {"slug": "f24-demo", "livello": "base"}},
        )["result"]
        assert isinstance(prompt, dict)
        assert "leggi_sezione" in prompt["messages"][0]["content"]["text"]  # type: ignore[index]

        # Testo libero dal client (es. "/spiega_sezione f24 ravvedimento"): errore esplicito.
        livello = _rpc(
            client,
            "prompts/get",
            {
                "name": "spiega_sezione",
                "arguments": {"slug": "f24-demo", "livello": "ravvedimento"},
            },
        )
        assert livello["error"]["code"] == -32602  # type: ignore[index]
        assert "livello 'ravvedimento' non valido" in livello["error"]["message"]  # type: ignore[index]

        sezione = _rpc(
            client,
            "prompts/get",
            {"name": "spiega_sezione", "arguments": {"slug": "f24-dem"}},
        )
        assert "sezione 'f24-dem' inesistente" in sezione["error"]["message"]  # type: ignore[index]
        assert "f24-demo" in sezione["error"]["message"]  # type: ignore[index]


def test_pagine(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        home = client.get("/")
        assert home.status_code == 200
        assert "f24-demo" in home.text
        assert AVVERTENZA in home.text

        sezione = client.get("/s/f24-demo")
        assert sezione.status_code == 200
        assert "DEMO" in sezione.text
        assert "guida-demo-cose" in sezione.text

        assente = client.get("/s/f24")
        assert assente.status_code == 404
        assert "f24-demo" in assente.text

        documento = client.get("/d/guida-demo-cose")
        assert documento.status_code == 200
        assert "DEMO" in documento.text
        assert "example.invalid" in documento.text

        cerca = client.get("/cerca", params={"q": "guida"})
        assert cerca.status_code == 200
        assert "guida-demo-cose" in cerca.text

        vuota = client.get("/cerca")
        assert vuota.status_code == 200
        assert "Nessun passaggio" not in vuota.text

        installa = client.get("/installa")
        assert installa.status_code == 200
        assert "claude mcp add" in installa.text
        assert "info@giovanniesposito.it" in installa.text

        health = client.get("/health")
        assert health.status_code == 200
        assert health.json() == {"stato": "ok"}


def test_istruzioni_elencano_le_sezioni(tmp_path: Path) -> None:
    with _client(_demo(tmp_path)) as client:
        risultato = _rpc(
            client,
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "0"},
            },
        )["result"]
        assert isinstance(risultato, dict)
        istruzioni = risultato["instructions"]
        assert isinstance(istruzioni, str)
        assert "Cita sempre fonte.url_ufficiale" in istruzioni
        assert "Sezioni disponibili (slug):" in istruzioni
        assert "f24-demo" in istruzioni
