"""Mide el buscador con las preguntas de preguntas.jsonl.

- cargar_preguntas(): lee las preguntas de datos/preguntas.jsonl.
- palabras(texto): solo las palabras, en minúsculas y sin signos.
- evidencias_conservadas(documentos, preguntas): frases que siguen en su documento.
- evidencias_enteras(fragmentos, preguntas): frases que caben enteras en un fragmento.
- medir(buscar, preguntas): aciertos por tipo de pregunta.
- evidencias_en_top(buscar, preguntas, k): frases de las directas entre los k primeros.
- tabla(cifras): imprime los aciertos en una tabla.
"""

import json
import re
from pathlib import Path

TIPOS = ["directa", "otras-palabras", "exacta", "varias-fuentes", "vigencia"]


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


def evidencias_enteras(fragmentos: list[dict], preguntas: list[dict]) -> tuple[int, int]:
    """Devuelve (frases enteras en algún fragmento de su documento, frases en total)."""
    total = enteras = 0
    for pregunta in preguntas:
        trozos = [f["texto"] for f in fragmentos if f["fuente"] in pregunta["documentos"]]
        for frase in pregunta["evidencia"]:
            total += 1
            if any(_dentro(frase, texto) for texto in trozos):
                enteras += 1
    return enteras, total


def documentos_en_orden(fragmentos: list[dict]) -> list[str]:
    vistos = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in vistos:
            vistos.append(fragmento["fuente"])
    return vistos


def medir(buscar, preguntas: list[dict]) -> dict[str, dict[str, int]]:
    cifras = {tipo: {"primero": 0, "cinco": 0, "total": 0} for tipo in TIPOS}
    for pregunta in preguntas:
        if pregunta["tipo"] not in TIPOS:
            continue
        cifra = cifras[pregunta["tipo"]]
        cifra["total"] += 1
        primeros = documentos_en_orden(buscar(pregunta["pregunta"]))[:5]
        if primeros and primeros[0] in pregunta["documentos"]:
            cifra["primero"] += 1
        if any(documento in pregunta["documentos"] for documento in primeros):
            cifra["cinco"] += 1
    return cifras


def evidencias_en_top(buscar, preguntas: list[dict], k: int = 5) -> tuple[int, int, int]:
    """Devuelve (frases de las directas que salen en los k primeros fragmentos, frases,
    caracteres enviados de media por pregunta)."""
    total = encontradas = caracteres = preguntas_directas = 0
    for pregunta in preguntas:
        if pregunta["tipo"] != "directa":
            continue
        preguntas_directas += 1
        primeros = buscar(pregunta["pregunta"])[:k]
        caracteres += sum(len(f["texto"]) for f in primeros)
        for frase in pregunta["evidencia"]:
            total += 1
            if any(_dentro(frase, f["texto"]) for f in primeros):
                encontradas += 1
    return encontradas, total, round(caracteres / preguntas_directas)


def tabla(cifras: dict[str, dict[str, int]]) -> None:
    print(f"{'tipo':<16}{'primero':>8}{'cinco primeros':>16}{'preguntas':>11}")
    for tipo, cifra in cifras.items():
        print(f"{tipo:<16}{cifra['primero']:>8}{cifra['cinco']:>16}{cifra['total']:>11}")
