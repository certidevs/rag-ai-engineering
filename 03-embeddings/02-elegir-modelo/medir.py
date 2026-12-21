"""Mide cuántas preguntas acierta un buscador, en primer puesto y entre los tres primeros.

- cargar_preguntas(): lee las preguntas con respuesta de datos/preguntas.jsonl.
- documentos_en_orden(fragmentos): los documentos de una lista de fragmentos,
  sin repetir y en orden.
- medir(buscar, preguntas): buscar(pregunta) devuelve fragmentos; devuelve
  (aciertos en el primero, aciertos entre los tres primeros).
"""

import json
from pathlib import Path

TIPOS = ["directa", "otras-palabras", "exacta", "varias-fuentes", "vigencia"]


def cargar_preguntas(ruta: Path = Path("datos/preguntas.jsonl")) -> list[dict]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [p for p in map(json.loads, lineas) if p["tipo"] in TIPOS]


def documentos_en_orden(fragmentos: list[dict]) -> list[str]:
    documentos = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in documentos:
            documentos.append(fragmento["fuente"])
    return documentos


def medir(buscar, preguntas: list[dict], puestos: int = 3) -> tuple[int, int]:
    primero = entre_primeros = 0
    for pregunta in preguntas:
        documentos = documentos_en_orden(buscar(pregunta["pregunta"]))[:puestos]
        primero += documentos[0] in pregunta["documentos"]
        entre_primeros += any(d in pregunta["documentos"] for d in documentos)
    return primero, entre_primeros
