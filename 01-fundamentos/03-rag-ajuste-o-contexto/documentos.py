"""Lee los documentos de la tienda y los parte en fragmentos.

- leer(ruta): devuelve el texto de un documento, sea Markdown, HTML, PDF o Word.
- cargar(carpeta): devuelve {ruta relativa: texto} de todos los documentos de la carpeta.
- trocear(texto): devuelve los párrafos de un texto, uno por fragmento.
"""

from pathlib import Path

import docx
import docx.table
from bs4 import BeautifulSoup
from pypdf import PdfReader

FORMATOS = {".md", ".txt", ".html", ".pdf", ".docx"}


def leer(ruta: Path) -> str:
    """Devuelve el texto de un documento, con una línea en blanco entre párrafos."""
    if ruta.suffix in {".md", ".txt"}:
        return ruta.read_text(encoding="utf-8")
    if ruta.suffix == ".html":
        sopa = BeautifulSoup(ruta.read_text(encoding="utf-8"), "html.parser")
        for sobra in sopa.select("script, style"):
            sobra.decompose()
        return sopa.select_one("main").get_text("\n\n", strip=True)
    if ruta.suffix == ".pdf":
        paginas = PdfReader(ruta).pages
        return "\n\n".join(pagina.extract_text() or "" for pagina in paginas)
    if ruta.suffix == ".docx":
        # Párrafos y tablas en orden. Cada fila de tabla es un renglón de texto.
        bloques = []
        for bloque in docx.Document(ruta).iter_inner_content():
            if isinstance(bloque, docx.table.Table):
                textos = [" ".join(c.text for c in fila.cells) for fila in bloque.rows]
                bloques += textos
            elif bloque.text.strip():
                bloques.append(bloque.text)
        return "\n\n".join(bloques)
    raise ValueError(f"Formato no soportado: {ruta.suffix}")


def cargar(carpeta: Path = Path("datos")) -> dict[str, str]:
    """Lee todos los documentos de la carpeta. La clave es la ruta desde esa carpeta."""
    documentos = {}
    for ruta in sorted(carpeta.rglob("*")):
        if ruta.suffix in FORMATOS and ruta.name != "LEEME.txt":
            documentos[ruta.relative_to(carpeta).as_posix()] = leer(ruta)
    return documentos


def trocear(texto: str) -> list[str]:
    """Un fragmento por párrafo. Los títulos de Markdown no dan información por sí solos."""
    parrafos = [p.strip() for p in texto.split("\n\n")]
    return [p for p in parrafos if p and not p.startswith("#")]
