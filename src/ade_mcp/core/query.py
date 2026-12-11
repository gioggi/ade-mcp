"""Query in sola lettura su ``index.sqlite``."""

from __future__ import annotations

import difflib
import re
import sqlite3
import threading
from datetime import date
from pathlib import Path
from urllib.parse import quote

from pydantic import BaseModel, ConfigDict

from ade_mcp.core.models import StatoDocumento, TipoDocumento, TipoNodo

MAX_CARATTERI_PARTE = 20_000

_TOKEN_QUERY = re.compile(r"[^\W_]+", re.UNICODE)


class Fonte(BaseModel):
    """Provenienza di una scheda o di un documento."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    url_ufficiale: str
    titolo: str
    data_pubblicazione: date | None = None
    aggiornato_al: date | None = None
    stato: StatoDocumento | None = None


class RisultatoRicerca(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    documento_id: str
    sezione: str
    tipo: TipoDocumento
    titolo: str
    snippet: str
    punteggio: float
    fonte: Fonte


class VoceDocumento(BaseModel):
    """Voce breve nell'elenco di una scheda di sezione."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str
    tipo: TipoDocumento
    titolo: str
    anno: int | None
    stato: StatoDocumento


class VoceFiglio(BaseModel):
    """Figlio diretto nell'albero delle sezioni."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    slug: str
    titolo: str
    descrizione: str
    tipo_nodo: TipoNodo


class NodoAlbero(BaseModel):
    """Nodo compatto per ``elenca_sezioni(albero=True)``."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    slug: str
    titolo: str
    descrizione: str
    tipo_nodo: TipoNodo
    figli: list[NodoAlbero]


class SchedaSezione(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    slug: str
    titolo: str
    scheda_markdown: str
    figli: list[VoceFiglio]
    documenti: list[VoceDocumento] | None
    fonte: Fonte


class RigaDocumento(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str
    sezione: str
    tipo: TipoDocumento
    titolo: str
    anno: int | None
    stato: StatoDocumento
    aggiornato_al: date | None
    fonte: Fonte


class PaginaDocumento(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str
    titolo: str
    tipo: TipoDocumento
    testo_markdown: str
    parte: int
    parti_totali: int
    sostituito_da: str | None
    fonte: Fonte


class VoceSezione(BaseModel):
    """Voce di ``elenca_sezioni``."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    slug: str
    titolo: str
    descrizione: str
    n_documenti: int
    aggiornato_al: date
    url_ufficiale: str
    padre: str | None = None
    tipo_nodo: TipoNodo = TipoNodo.SEZIONE


class RiepilogoAlbero(BaseModel):
    """Totali di una sezione con tutte le sue sottosezioni."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    n_documenti: int
    aggiornato_al: date


class SezioneNonTrovata(Exception):
    """Lo slug non è nell'indice."""

    def __init__(self, slug: str, suggerimenti: list[str]) -> None:
        self.slug = slug
        self.suggerimenti = suggerimenti
        if suggerimenti:
            elenco = ", ".join(suggerimenti)
            messaggio = f"sezione '{slug}' inesistente. Suggerimenti: {elenco}."
        else:
            messaggio = f"sezione '{slug}' inesistente."
        super().__init__(messaggio)


class DocumentoNonTrovato(Exception):
    """L'id non è nell'indice."""

    def __init__(self, id_documento: str) -> None:
        self.id_documento = id_documento
        super().__init__(f"documento '{id_documento}' inesistente.")


class ParteNonValida(Exception):
    """La parte richiesta non esiste."""

    def __init__(self, parte: int, parti_totali: int) -> None:
        self.parte = parte
        self.parti_totali = parti_totali
        super().__init__(f"parte {parte} fuori intervallo (parti: {parti_totali}).")


class Indice:
    """Apre ``index.sqlite`` in sola lettura."""

    def __init__(self, path: Path) -> None:
        if not path.is_file():
            raise FileNotFoundError(f"indice non trovato: {path}")
        uri = "file:" + quote(path.resolve().as_posix(), safe="/") + "?mode=ro"
        # Le route sincrone di FastAPI girano nel threadpool: la connessione
        # è in sola lettura e le query passano dal lock.
        self._conn = sqlite3.connect(uri, uri=True, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._lock = threading.RLock()
        try:
            self._una("SELECT 1 FROM sezioni LIMIT 1")
        except sqlite3.Error as exc:
            self._conn.close()
            raise ValueError(f"indice non valido: {path}") from exc

    def close(self) -> None:
        with self._lock:
            self._conn.close()

    def _una(self, sql: str, params: tuple[object, ...] = ()) -> sqlite3.Row | None:
        with self._lock:
            riga = self._conn.execute(sql, params).fetchone()
        if riga is None:
            return None
        if not isinstance(riga, sqlite3.Row):
            raise TypeError("riga inattesa")
        return riga

    def _tutte(self, sql: str, params: tuple[object, ...] = ()) -> list[sqlite3.Row]:
        with self._lock:
            return list(self._conn.execute(sql, params).fetchall())

    def __enter__(self) -> Indice:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def elenca_sezioni(
        self,
        padre: str | None = None,
        albero: bool = False,
    ) -> list[VoceSezione] | list[NodoAlbero]:
        if albero:
            return self._albero()
        if padre is not None:
            self._esigi_sezione(padre)
        righe = self._tutte(
            """
            SELECT
                s.slug AS slug,
                s.titolo AS titolo,
                s.descrizione AS descrizione,
                s.fonte_url AS fonte_url,
                s.aggiornato_al AS aggiornato_al,
                s.padre AS padre,
                s.tipo_nodo AS tipo_nodo,
                (
                    SELECT COUNT(*)
                    FROM documenti AS d
                    WHERE d.sezione = s.slug
                ) AS n_documenti
            FROM sezioni AS s
            WHERE (? IS NULL AND s.padre IS NULL) OR s.padre = ?
            ORDER BY s.ordine, s.slug
            """,
            (padre, padre),
        )
        return [_voce_sezione(riga) for riga in righe]

    def cerca(
        self,
        query: str,
        sezione: str | None = None,
        tipo: TipoDocumento | None = None,
        solo_in_vigore: bool = True,
        limite: int = 10,
    ) -> list[RisultatoRicerca]:
        """Il chunk con BM25 migliore per ogni documento. ``punteggio`` è ``-bm25``."""
        ambito: set[str] | None = None
        if sezione is not None:
            self._esigi_sezione(sezione)
            ambito = self._discendenti(sezione)
        limite_sql = _limite(limite)
        termini = _termini(query)
        if not termini:
            return []
        tipo_sql = None if tipo is None else tipo.value
        ignora_stato = 0 if solo_in_vigore else 1
        risultati: list[RisultatoRicerca] = []
        # Se la domanda nomina una sezione («come funziona l'F24», «partita iva
        # forfettaria») e il client non ha passato sezione, prima i risultati di
        # quella sezione e dei discendenti, poi il resto del corpus.
        if ambito is None:
            rilevata = self._sezione_nella_query(query)
            if rilevata is not None:
                self._aggiungi_risultati(
                    risultati,
                    termini,
                    self._discendenti(rilevata),
                    tipo_sql,
                    ignora_stato,
                    limite_sql,
                )
        self._aggiungi_risultati(risultati, termini, ambito, tipo_sql, ignora_stato, limite_sql)
        return risultati

    def _aggiungi_risultati(
        self,
        risultati: list[RisultatoRicerca],
        termini: list[str],
        ambito: set[str] | None,
        tipo_sql: str | None,
        ignora_stato: int,
        limite_sql: int,
    ) -> None:
        # Prima i documenti che contengono tutti i termini; se non bastano, quelli che ne
        # contengono almeno uno, ordinati per BM25. Una domanda in linguaggio naturale
        # raramente ha tutte le parole nello stesso passaggio.
        espressioni = [" AND ".join(termini)]
        if len(termini) > 1:
            espressioni.append(" OR ".join(termini))
        for espressione in espressioni:
            if len(risultati) >= limite_sql:
                return
            visti = {voce.documento_id for voce in risultati}
            for voce in self._cerca_espressione(
                espressione, ambito, tipo_sql, ignora_stato, limite_sql + len(visti)
            ):
                if voce.documento_id not in visti and len(risultati) < limite_sql:
                    risultati.append(voce)
                    visti.add(voce.documento_id)

    def _sezione_nella_query(self, query: str) -> str | None:
        """Sezione (non radice) il cui slug compare per intero nella domanda.

        «partita iva» trova ``partita-iva``, «F24» trova ``f24``. Se più slug
        compaiono, vince il più lungo (il più specifico).
        """
        token = [pezzo.lower() for pezzo in _TOKEN_QUERY.findall(query)]
        testo = f" {' '.join(token)} "
        migliore: str | None = None
        for riga in self._tutte("SELECT slug FROM sezioni WHERE padre IS NOT NULL ORDER BY slug"):
            slug = _testo(riga, "slug")
            parti = slug.split("-")
            if f" {' '.join(parti)} " not in testo:
                continue
            if migliore is None or len(parti) > len(migliore.split("-")):
                migliore = slug
        return migliore

    def _cerca_espressione(
        self,
        espressione: str,
        ambito: set[str] | None,
        tipo_sql: str | None,
        ignora_stato: int,
        limite_sql: int,
    ) -> list[RisultatoRicerca]:
        # snippet() e bm25() vanno nello stesso SELECT del MATCH: una finestra
        # o una CTE le rende inutilizzabili. Il chunk migliore si sceglie dopo.
        righe = self._tutte(
            """
            SELECT
                d.id AS documento_id,
                d.sezione AS sezione,
                d.tipo AS tipo,
                d.titolo AS titolo,
                snippet(chunk_fts, 1, '', '', ' ... ', 24) AS snippet,
                bm25(chunk_fts) AS bm25,
                d.fonte_url AS fonte_url,
                d.data_pubblicazione AS data_pubblicazione,
                d.aggiornato_al AS aggiornato_al,
                d.stato AS stato
            FROM chunk_fts
            JOIN chunk ON chunk.id = chunk_fts.rowid
            JOIN documenti AS d ON d.id = chunk.documento_id
            WHERE chunk_fts MATCH ?
              AND (? IS NULL OR d.tipo = ?)
              AND (? = 1 OR d.stato NOT IN ('superato', 'abrogato'))
            ORDER BY bm25(chunk_fts), chunk.ordine
            """,
            (espressione, tipo_sql, tipo_sql, ignora_stato),
        )
        if ambito is not None:
            righe = [riga for riga in righe if _testo(riga, "sezione") in ambito]
        migliori: dict[str, sqlite3.Row] = {}
        for riga in righe:
            documento_id = _testo(riga, "documento_id")
            if documento_id not in migliori:
                migliori[documento_id] = riga
        ordinati = sorted(
            migliori.values(),
            key=lambda riga: (_decimale(riga, "bm25"), _testo(riga, "documento_id")),
        )
        return [_risultato(riga) for riga in ordinati[:limite_sql]]

    def leggi_sezione(
        self,
        slug: str,
        includi_elenco_documenti: bool = True,
    ) -> SchedaSezione:
        self._esigi_sezione(slug)
        riga = self._una(
            """
            SELECT slug, titolo, corpo, fonte_url, aggiornato_al
            FROM sezioni
            WHERE slug = ?
            """,
            (slug,),
        )
        if riga is None:
            raise SezioneNonTrovata(slug, self._suggerimenti(slug))
        documenti = self._voci(slug) if includi_elenco_documenti else None
        return SchedaSezione(
            slug=_testo(riga, "slug"),
            titolo=_testo(riga, "titolo"),
            scheda_markdown=_testo(riga, "corpo"),
            figli=self._figli(slug),
            documenti=documenti,
            fonte=Fonte(
                url_ufficiale=_testo(riga, "fonte_url"),
                titolo=_testo(riga, "titolo"),
                aggiornato_al=_data(riga, "aggiornato_al"),
            ),
        )

    def documenti_sezione(
        self,
        slug: str,
        tipo: TipoDocumento | None = None,
        anno: int | None = None,
        solo_in_vigore: bool = True,
        limite: int = 50,
        offset: int = 0,
    ) -> list[RigaDocumento]:
        self._esigi_sezione(slug)
        tipo_sql = None if tipo is None else tipo.value
        ignora_stato = 0 if solo_in_vigore else 1
        righe = self._tutte(
            """
            SELECT
                id, sezione, tipo, titolo, anno, stato, fonte_url,
                data_pubblicazione, aggiornato_al
            FROM documenti
            WHERE sezione = ?
              AND (? IS NULL OR tipo = ?)
              AND (? IS NULL OR anno = ?)
              AND (? = 1 OR stato NOT IN ('superato', 'abrogato'))
            ORDER BY anno IS NULL, anno DESC, titolo, id
            LIMIT ? OFFSET ?
            """,
            (
                slug,
                tipo_sql,
                tipo_sql,
                anno,
                anno,
                ignora_stato,
                _limite(limite),
                _offset(offset),
            ),
        )
        return [_riga_documento(riga) for riga in righe]

    def sezione_documento(self, id_documento: str) -> str:
        """Sezione a cui appartiene il documento."""
        riga = self._una("SELECT sezione FROM documenti WHERE id = ?", (id_documento,))
        if riga is None:
            raise DocumentoNonTrovato(id_documento)
        return _testo(riga, "sezione")

    def leggi_documento(self, id_documento: str, parte: int = 1) -> PaginaDocumento:
        riga = self._una(
            """
            SELECT
                id, titolo, tipo, corpo, sostituito_da, fonte_url,
                data_pubblicazione, aggiornato_al, stato
            FROM documenti
            WHERE id = ?
            """,
            (id_documento,),
        )
        if riga is None:
            raise DocumentoNonTrovato(id_documento)
        parti = _parti(_testo(riga, "corpo"))
        if parte < 1 or parte > len(parti):
            raise ParteNonValida(parte, len(parti))
        return PaginaDocumento(
            id=_testo(riga, "id"),
            titolo=_testo(riga, "titolo"),
            tipo=TipoDocumento(_testo(riga, "tipo")),
            testo_markdown=parti[parte - 1],
            parte=parte,
            parti_totali=len(parti),
            sostituito_da=_testo_opzionale(riga, "sostituito_da"),
            fonte=_fonte_documento(riga),
        )

    def ultimi_aggiornamenti(
        self,
        sezione: str | None = None,
        limite: int = 20,
    ) -> list[RigaDocumento]:
        ambito: set[str] | None = None
        if sezione is not None:
            self._esigi_sezione(sezione)
            ambito = self._discendenti(sezione)
        righe = self._tutte(
            """
            SELECT
                id, sezione, tipo, titolo, anno, stato, fonte_url,
                data_pubblicazione, aggiornato_al
            FROM documenti
            ORDER BY aggiornato_al IS NULL, aggiornato_al DESC, id
            """
        )
        if ambito is not None:
            righe = [riga for riga in righe if _testo(riga, "sezione") in ambito]
        return [_riga_documento(riga) for riga in righe[: _limite(limite)]]

    def _esigi_sezione(self, slug: str) -> None:
        riga = self._una("SELECT 1 FROM sezioni WHERE slug = ?", (slug,))
        if riga is None:
            raise SezioneNonTrovata(slug, self._suggerimenti(slug))

    def _suggerimenti(self, slug: str) -> list[str]:
        noti = [
            _testo(riga, "slug")
            for riga in self._tutte("SELECT slug FROM sezioni ORDER BY ordine, slug")
        ]
        return difflib.get_close_matches(slug, noti, n=5, cutoff=0.4)

    def _voci(self, slug: str) -> list[VoceDocumento]:
        righe = self._tutte(
            """
            SELECT id, tipo, titolo, anno, stato
            FROM documenti
            WHERE sezione = ?
            ORDER BY anno IS NULL, anno DESC, titolo, id
            """,
            (slug,),
        )
        return [
            VoceDocumento(
                id=_testo(riga, "id"),
                tipo=TipoDocumento(_testo(riga, "tipo")),
                titolo=_testo(riga, "titolo"),
                anno=_intero_opzionale(riga, "anno"),
                stato=StatoDocumento(_testo(riga, "stato")),
            )
            for riga in righe
        ]

    def _figli(self, slug: str) -> list[VoceFiglio]:
        righe = self._tutte(
            """
            SELECT slug, titolo, descrizione, tipo_nodo
            FROM sezioni
            WHERE padre = ?
            ORDER BY ordine, slug
            """,
            (slug,),
        )
        return [
            VoceFiglio(
                slug=_testo(riga, "slug"),
                titolo=_testo(riga, "titolo"),
                descrizione=_testo(riga, "descrizione"),
                tipo_nodo=TipoNodo(_testo(riga, "tipo_nodo")),
            )
            for riga in righe
        ]

    def riepilogo_albero(self, slug: str) -> RiepilogoAlbero:
        """Documenti e ultimo aggiornamento della sezione con tutte le sottosezioni.

        ``VoceSezione.n_documenti`` conta solo i documenti diretti: per le radici
        (``documentazione``, ``calcoli``) è 0, perché i documenti stanno nei figli.
        """
        self._esigi_sezione(slug)
        slugs = sorted(self._discendenti(slug))
        segnaposto = ", ".join("?" for _ in slugs)
        riga = self._una(
            f"""
            SELECT
                (SELECT COUNT(*) FROM documenti WHERE sezione IN ({segnaposto})) AS n,
                (SELECT MAX(aggiornato_al) FROM sezioni WHERE slug IN ({segnaposto})) AS data
            """,
            (*slugs, *slugs),
        )
        if riga is None:
            raise SezioneNonTrovata(slug, self._suggerimenti(slug))
        return RiepilogoAlbero(
            n_documenti=_intero(riga, "n"),
            aggiornato_al=_data_obbligatoria(riga, "data"),
        )

    def _discendenti(self, slug: str) -> set[str]:
        """La sezione e tutti i discendenti nell'albero ``padre``."""
        figli_di: dict[str | None, list[str]] = {}
        for riga in self._tutte("SELECT slug, padre FROM sezioni"):
            padre = _testo_opzionale(riga, "padre")
            figli_di.setdefault(padre, []).append(_testo(riga, "slug"))
        trovati: set[str] = set()
        coda = [slug]
        while coda:
            corrente = coda.pop()
            if corrente in trovati:
                continue
            trovati.add(corrente)
            coda.extend(figli_di.get(corrente, []))
        return trovati

    def _albero(self) -> list[NodoAlbero]:
        nodi: dict[str, tuple[str, str, TipoNodo, str | None]] = {}
        for riga in self._tutte(
            """
            SELECT slug, titolo, descrizione, tipo_nodo, padre, ordine
            FROM sezioni
            ORDER BY ordine, slug
            """
        ):
            nodi[_testo(riga, "slug")] = (
                _testo(riga, "titolo"),
                _testo(riga, "descrizione"),
                TipoNodo(_testo(riga, "tipo_nodo")),
                _testo_opzionale(riga, "padre"),
            )

        def costruisci(slug: str) -> NodoAlbero:
            titolo, descrizione, tipo_nodo, _padre = nodi[slug]
            figli = [costruisci(altro) for altro, meta in nodi.items() if meta[3] == slug]
            figli.sort(key=lambda n: n.slug)
            return NodoAlbero(
                slug=slug,
                titolo=titolo,
                descrizione=descrizione,
                tipo_nodo=tipo_nodo,
                figli=figli,
            )

        radici = [slug for slug, meta in nodi.items() if meta[3] is None]
        radici.sort()
        return [costruisci(slug) for slug in radici]


def _voce_sezione(riga: sqlite3.Row) -> VoceSezione:
    return VoceSezione(
        slug=_testo(riga, "slug"),
        titolo=_testo(riga, "titolo"),
        descrizione=_testo(riga, "descrizione"),
        n_documenti=_intero(riga, "n_documenti"),
        aggiornato_al=_data_obbligatoria(riga, "aggiornato_al"),
        url_ufficiale=_testo(riga, "fonte_url"),
        padre=_testo_opzionale(riga, "padre"),
        tipo_nodo=TipoNodo(_testo(riga, "tipo_nodo")),
    )


def _termini(query: str) -> list[str]:
    """Termini FTS5 della query: senza parole vuote, con prefisso per le parole lunghe.

    Le parole di almeno 6 lettere perdono le vocali finali e diventano un prefisso
    (``"calcol"*``): così «calcola», «calcolo» e «calcolato» si trovano a vicenda.
    Se la query è fatta solo di parole vuote, le tiene tutte.
    """
    token = [pezzo.lower() for pezzo in _TOKEN_QUERY.findall(query)]
    utili = [pezzo for pezzo in token if len(pezzo) > 1 and pezzo not in _PAROLE_VUOTE]
    scelti = utili or token
    termini: list[str] = []
    for pezzo in scelti:
        termine = _termine(pezzo)
        if termine not in termini:
            termini.append(termine)
    return termini


def _termine(pezzo: str) -> str:
    if len(pezzo) >= 6 and pezzo.isalpha():
        radice = pezzo.rstrip("aeiouàèéìòóù")
        if len(radice) >= 4:
            return f'"{radice}"*'
    return f'"{pezzo}"'


_PAROLE_VUOTE = frozenset(
    [
        "il",
        "lo",
        "la",
        "i",
        "gli",
        "le",
        "un",
        "uno",
        "una",
        "di",
        "da",
        "in",
        "con",
        "su",
        "per",
        "tra",
        "fra",
        "ed",
        "od",
        "che",
        "chi",
        "cui",
        "come",
        "cosa",
        "quando",
        "dove",
        "quale",
        "quali",
        "quanto",
        "quanta",
        "quanti",
        "quante",
        "perche",
        "perché",
        "se",
        "si",
        "ci",
        "mi",
        "ti",
        "vi",
        "ne",
        "non",
        "del",
        "dello",
        "della",
        "dei",
        "degli",
        "delle",
        "al",
        "allo",
        "alla",
        "ai",
        "agli",
        "alle",
        "dal",
        "dallo",
        "dalla",
        "dai",
        "dagli",
        "dalle",
        "nel",
        "nello",
        "nella",
        "nei",
        "negli",
        "nelle",
        "sul",
        "sullo",
        "sulla",
        "sui",
        "sugli",
        "sulle",
        "col",
        "coi",
        "mio",
        "mia",
        "miei",
        "mie",
        "tuo",
        "tua",
        "suo",
        "sua",
        "nostro",
        "vostro",
        "loro",
        "questo",
        "questa",
        "questi",
        "queste",
        "quello",
        "quella",
        "quelli",
        "quelle",
        "ogni",
        "sono",
        "sei",
        "siamo",
        "siete",
        "ho",
        "hai",
        "ha",
        "abbiamo",
        "avete",
        "hanno",
        "posso",
        "puoi",
        "può",
        "possiamo",
        "devo",
        "devi",
        "deve",
        "dobbiamo",
        "devono",
        "bisogna",
        "serve",
        "servono",
        "fare",
        "faccio",
        "fa",
        "anche",
        "più",
        "molto",
        "già",
        "ancora",
        "essere",
        "stato",
        "stata",
    ]
)


def _limite(limite: int) -> int:
    if limite < 1:
        raise ValueError("limite deve essere almeno 1")
    return limite


def _offset(offset: int) -> int:
    if offset < 0:
        raise ValueError("offset non può essere negativo")
    return offset


def _parti(testo: str, limite: int = MAX_CARATTERI_PARTE) -> list[str]:
    if len(testo) <= limite:
        return [testo]
    parti: list[str] = []
    resto = testo
    while len(resto) > limite:
        taglio = _taglio(resto[:limite])
        parti.append(resto[:taglio].rstrip())
        resto = resto[taglio:].lstrip("\n")
    if resto:
        parti.append(resto)
    return parti or [""]


def _taglio(finestra: str) -> int:
    limite = len(finestra)
    minimo = limite // 2
    paragrafo = finestra.rfind("\n\n")
    if paragrafo >= minimo:
        return paragrafo
    spazio = finestra.rfind(" ")
    if spazio >= minimo:
        return spazio + 1
    return limite


def _risultato(riga: sqlite3.Row) -> RisultatoRicerca:
    return RisultatoRicerca(
        documento_id=_testo(riga, "documento_id"),
        sezione=_testo(riga, "sezione"),
        tipo=TipoDocumento(_testo(riga, "tipo")),
        titolo=_testo(riga, "titolo"),
        snippet=_testo(riga, "snippet"),
        punteggio=-_decimale(riga, "bm25"),
        fonte=_fonte_documento(riga),
    )


def _riga_documento(riga: sqlite3.Row) -> RigaDocumento:
    return RigaDocumento(
        id=_testo(riga, "id"),
        sezione=_testo(riga, "sezione"),
        tipo=TipoDocumento(_testo(riga, "tipo")),
        titolo=_testo(riga, "titolo"),
        anno=_intero_opzionale(riga, "anno"),
        stato=StatoDocumento(_testo(riga, "stato")),
        aggiornato_al=_data(riga, "aggiornato_al"),
        fonte=_fonte_documento(riga),
    )


def _fonte_documento(riga: sqlite3.Row) -> Fonte:
    return Fonte(
        url_ufficiale=_testo(riga, "fonte_url"),
        titolo=_testo(riga, "titolo"),
        data_pubblicazione=_data(riga, "data_pubblicazione"),
        aggiornato_al=_data(riga, "aggiornato_al"),
        stato=StatoDocumento(_testo(riga, "stato")),
    )


def _testo(riga: sqlite3.Row, colonna: str) -> str:
    valore = riga[colonna]
    if isinstance(valore, str):
        return valore
    raise TypeError(f"colonna '{colonna}' non testuale")


def _testo_opzionale(riga: sqlite3.Row, colonna: str) -> str | None:
    valore = riga[colonna]
    if valore is None:
        return None
    if isinstance(valore, str):
        return valore
    raise TypeError(f"colonna '{colonna}' non testuale")


def _intero(riga: sqlite3.Row, colonna: str) -> int:
    valore = riga[colonna]
    if isinstance(valore, int) and not isinstance(valore, bool):
        return valore
    raise TypeError(f"colonna '{colonna}' non intera")


def _intero_opzionale(riga: sqlite3.Row, colonna: str) -> int | None:
    valore = riga[colonna]
    if valore is None:
        return None
    if isinstance(valore, int) and not isinstance(valore, bool):
        return valore
    raise TypeError(f"colonna '{colonna}' non intera")


def _data_obbligatoria(riga: sqlite3.Row, colonna: str) -> date:
    valore = _data(riga, colonna)
    if valore is None:
        raise TypeError(f"colonna '{colonna}' non è una data")
    return valore


def _data(riga: sqlite3.Row, colonna: str) -> date | None:
    valore = riga[colonna]
    if valore is None:
        return None
    if isinstance(valore, str):
        return date.fromisoformat(valore)
    raise TypeError(f"colonna '{colonna}' non è una data")


def _decimale(riga: sqlite3.Row, colonna: str) -> float:
    valore = riga[colonna]
    if isinstance(valore, int | float) and not isinstance(valore, bool):
        return float(valore)
    raise TypeError(f"colonna '{colonna}' non numerica")
