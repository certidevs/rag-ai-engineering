"""Mide cuántas preguntas acierta un buscador.

Una pregunta acierta en el primero si el documento de arriba contiene la respuesta.
Acierta entre los cinco primeros si alguno de los cinco la contiene. Las de tipo
varias-fuentes necesitan todos sus documentos entre los cinco.

- cargar_preguntas(ruta): lee preguntas.jsonl y deja las que tienen respuesta.
- documentos_en_orden(fragmentos): los documentos de esos fragmentos, sin repetir.
- completa(pregunta, documentos): si los cinco primeros bastan para contestar.
- medir(buscar, preguntas): buscar(pregunta) devuelve documentos en orden.
- total(cifras, clave): suma una columna.
- tabla(cifras): imprime las cifras por tipo, con una fila de totales.
"""

import json
from pathlib import Path

TIPOS = ["directa", "otras-palabras", "exacta", "varias-fuentes", "vigencia", "permiso"]


def cargar_preguntas(ruta: Path = Path("datos/preguntas.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [p for p in map(json.loads, lineas) if p["tipo"] in TIPOS]


def documentos_en_orden(fragmentos: list[dict]) -> list[str]:
    return list(dict.fromkeys(f["fuente"] for f in fragmentos))


def completa(pregunta: dict, documentos: list[str]) -> bool:
    primeros = documentos[:5]
    if pregunta["tipo"] == "varias-fuentes":
        return all(d in primeros for d in pregunta["documentos"])
    return any(d in primeros for d in pregunta["documentos"])


def medir(buscar, preguntas: list[dict]) -> dict[str, dict[str, int]]:
    cifras = {tipo: {"preguntas": 0, "primero": 0, "cinco": 0} for tipo in TIPOS}
    for pregunta in preguntas:
        cifra = cifras[pregunta["tipo"]]
        documentos = buscar(pregunta["pregunta"])
        cifra["preguntas"] += 1
        cifra["primero"] += documentos[0] in pregunta["documentos"]
        cifra["cinco"] += completa(pregunta, documentos)
    return cifras


def total(cifras: dict, clave: str) -> int:
    return sum(cifra[clave] for cifra in cifras.values())


def tabla(cifras: dict) -> None:
    print(f"{'tipo':<16}{'preguntas':>10}{'primero':>9}{'cinco':>7}")
    for tipo, c in cifras.items():
        print(f"{tipo:<16}{c['preguntas']:>10}{c['primero']:>9}{c['cinco']:>7}")
    print(
        f"{'total':<16}{total(cifras, 'preguntas'):>10}"
        f"{total(cifras, 'primero'):>9}{total(cifras, 'cinco'):>7}"
    )
