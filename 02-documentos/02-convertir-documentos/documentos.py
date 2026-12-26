"""Extrae el texto de los documentos de la tienda y lo deja en Markdown sencillo.

- extraer(ruta): devuelve el texto de un documento. Los párrafos van separados por líneas.
- cargar(carpeta): devuelve {ruta relativa: texto} de todos los documentos de la carpeta.
"""

import re
from collections import Counter
from pathlib import Path

import docx
import docx.table
from bs4 import BeautifulSoup
from pypdf import PdfReader

FORMATOS = {".md", ".txt", ".html", ".pdf", ".docx"}


def extraer_html(ruta: Path) -> str:
    """Solo el producto: fuera el menú, el pie y los productos relacionados."""
    sopa = BeautifulSoup(ruta.read_text(encoding="utf-8"), "html.parser")
    producto = sopa.select_one("article.producto")
    for sobra in producto.select("section.relacionados"):
        sobra.decompose()
    bloques = []
    for nodo in producto.select("h1, h2, p, table"):
        if nodo.name == "table":
            filas = [fila.select("th, td") for fila in nodo.select("tr")]
            celdas = [" | ".join(c.get_text(" ", strip=True) for c in f) for f in filas]
            bloques.append("\n".join(celdas))
        else:
            marca = {"h1": "# ", "h2": "## "}.get(nodo.name, "")
            bloques.append(marca + nodo.get_text(" ", strip=True))
    return "\n\n".join(bloques)


def extraer_pdf(ruta: Path) -> str:
    """Quita la cabecera y el pie, que se repiten en casi todas las páginas.

    Las líneas del índice, en la segunda página, marcan los títulos.
    """
    paginas = [
        [re.sub(r" ?Página \d+$", "", x) for x in pagina.extract_text().splitlines()]
        for pagina in PdfReader(ruta).pages
    ]
    veces = Counter(linea for pagina in paginas for linea in set(pagina))
    repetidas = {linea for linea, n in veces.items() if n > len(paginas) / 2}
    indice = [re.sub(r"^\d+", "", linea) for linea in paginas[1]]
    titulos = {linea for linea in indice if len(linea) > 3} - repetidas
    lineas = []
    for pagina in paginas[:1] + paginas[2:]:
        for linea in pagina:
            if not linea or linea in repetidas:
                continue
            lineas.append(f"\n## {linea}\n" if linea in titulos else linea)
    return "\n".join(lineas).strip()


def extraer_word(ruta: Path) -> str:
    """Párrafos y tablas en su orden. El estilo del párrafo dice si es un título."""
    marcas = {"Title": "# ", "Heading 1": "## ", "List Bullet": "- "}
    bloques = []
    for bloque in docx.Document(ruta).iter_inner_content():
        if isinstance(bloque, docx.table.Table):
            filas = [" | ".join(celda.text for celda in fila.cells) for fila in bloque.rows]
            bloques.append("\n".join(filas))
        elif bloque.text.strip():
            bloques.append(marcas.get(bloque.style.name, "") + bloque.text.strip())
    return "\n\n".join(bloques)


def extraer(ruta: Path) -> str:
    """Devuelve el texto de un documento según su formato."""
    if ruta.suffix in {".md", ".txt"}:
        return ruta.read_text(encoding="utf-8").strip()
    if ruta.suffix == ".html":
        return extraer_html(ruta)
    if ruta.suffix == ".pdf":
        return extraer_pdf(ruta)
    if ruta.suffix == ".docx":
        return extraer_word(ruta)
    raise ValueError(f"Formato no soportado: {ruta.suffix}")


def cargar(carpeta: Path = Path("datos")) -> dict[str, str]:
    """Extrae todos los documentos de la carpeta. La clave es la ruta desde esa carpeta."""
    documentos = {}
    for ruta in sorted(carpeta.rglob("*")):
        if ruta.suffix in FORMATOS and ruta.name != "LEEME.txt":
            documentos[ruta.relative_to(carpeta).as_posix()] = extraer(ruta)
    return documentos
