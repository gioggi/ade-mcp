"""Modelli, parsing del frontmatter, repository dei contenuti e query sull'indice."""

from ade_mcp.core.errori import ContenutoNonValido, ErroreValidazione
from ade_mcp.core.models import Documento, Sezione, StatoDocumento, TipoDocumento
from ade_mcp.core.query import (
    DocumentoNonTrovato,
    Fonte,
    Indice,
    PaginaDocumento,
    ParteNonValida,
    RigaDocumento,
    RisultatoRicerca,
    SchedaSezione,
    SezioneNonTrovata,
    VoceDocumento,
    VoceSezione,
)
from ade_mcp.core.repository import Contenuti, RepositoryContenuti
from ade_mcp.core.validate import EsitoValidazione, leggi_contenuti, valida_contenuti

__all__ = [
    "Contenuti",
    "ContenutoNonValido",
    "Documento",
    "DocumentoNonTrovato",
    "ErroreValidazione",
    "EsitoValidazione",
    "Fonte",
    "Indice",
    "PaginaDocumento",
    "ParteNonValida",
    "RepositoryContenuti",
    "RigaDocumento",
    "RisultatoRicerca",
    "SchedaSezione",
    "Sezione",
    "SezioneNonTrovata",
    "StatoDocumento",
    "TipoDocumento",
    "VoceDocumento",
    "VoceSezione",
    "leggi_contenuti",
    "valida_contenuti",
]
