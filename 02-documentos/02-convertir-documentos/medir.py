"""Mide el buscador con las preguntas de preguntas.jsonl.

- cargar_preguntas(): lee las preguntas de datos/preguntas.jsonl.
- palabras(texto): solo las palabras, en minúsculas y sin signos.
- evidencias_conservadas(documentos, preguntas): frases que siguen en su documento.
"""

import json
import re
from pathlib import Path


def cargar_preguntas(ruta: Path = Path("datos/preguntas.jsonl")) -> list[dict]:
    with ruta.open(encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def palabras(texto: str) -> str:
    return " ".join(re.findall(r"\w+", texto.lower()))


def _dentro(frase: str, texto: str) -> bool:
    return f" {palabras(frase)} " in f" {palabras(texto)} "


def evidencias_conservadas(
    documentos: dict[str, str], preguntas: list[dict]
) -> tuple[int, int]:
    """Devuelve (frases que siguen en su documento, frases en total)."""
    total = conservadas = 0
    for pregunta in preguntas:
        for frase in pregunta["evidencia"]:
            total += 1
            textos = [documentos.get(ruta, "") for ruta in pregunta["documentos"]]
            if any(_dentro(frase, texto) for texto in textos):
                conservadas += 1
    return conservadas, total
