"""Relaciones entre documentos: Claude las lee en el texto y el inventario las da.

- extraer_relaciones(ruta): relaciones que el documento declara con otros.
- relaciones_del_texto(): lista de (origen, relacion, destino, fecha) leída por Claude.
- relaciones_del_inventario(): la misma lista, según documentos.csv.
- construir(relaciones): el grafo, con una arista por relación.
- vecinos(grafo, documento): documentos enlazados con él en cualquier sentido.
- ampliar(grafo, documentos): la lista con los vecinos de cada uno tras él.
"""

import csv
import json
from pathlib import Path

import anthropic
import networkx as nx
from dotenv import load_dotenv

from documentos import extraer

load_dotenv()

CLIENTE = anthropic.Anthropic()
MODELO = "claude-haiku-5-5"
CARPETA = Path("datos")
RELACIONES = ["corrige_a", "sustituido_por", "menciona"]
SISTEMA = (
    "Lees un documento de la tienda Brújula y devuelves las relaciones que declara "
    "con otros documentos del catálogo. Usa corrige_a si corrige o anula una parte de "
    "otro documento, sustituido_por si otro documento lo reemplaza por completo y "
    "menciona si solo remite a otro. Usa solo rutas del catálogo. Si no hay "
    "relaciones, devuelve una lista vacía. La fecha es el día en que la relación "
    "tiene efecto, AAAA-MM-DD, o cadena vacía si no consta."
)

with open(CARPETA / "documentos.csv", encoding="utf-8") as f:
    INVENTARIO = list(csv.DictReader(f))
RUTAS = [fila["documento"] for fila in INVENTARIO]
RELACION = {
    "type": "object",
    "properties": {
        "relacion": {"type": "string", "enum": RELACIONES},
        "destino": {"type": "string", "enum": RUTAS},
        "fecha_efecto": {"type": "string"},
    },
    "required": ["relacion", "destino", "fecha_efecto"],
    "additionalProperties": False,
}
ESQUEMA = {
    "type": "object",
    "properties": {"relaciones": {"type": "array", "items": RELACION}},
    "required": ["relaciones"],
    "additionalProperties": False,
}


def extraer_relaciones(ruta: str) -> list[dict]:
    texto = extraer(CARPETA / ruta)
    catalogo = "\n".join(RUTAS)
    mensaje = f"Catálogo:\n{catalogo}\n\nDocumento ({ruta}):\n{texto}"
    formato = {"type": "json_schema", "schema": ESQUEMA}
    respuesta = CLIENTE.messages.create(
        model=MODELO,
        max_tokens=1500,
        system=SISTEMA,
        messages=[{"role": "user", "content": mensaje}],
        output_config={"effort": "low", "format": formato},
    )
    salida = "".join(b.text for b in respuesta.content if b.type == "text")
    return json.loads(salida)["relaciones"]


def relaciones_del_texto() -> list[tuple[str, str, str, str]]:
    relaciones = []
    for fila in INVENTARIO:
        if fila["tipo"] in ("aviso", "politica", "procedimiento"):
            for rel in extraer_relaciones(fila["documento"]):
                origen, destino = fila["documento"], rel["destino"]
                relaciones.append((origen, rel["relacion"], destino, rel["fecha_efecto"]))
    return relaciones


def relaciones_del_inventario() -> list[tuple[str, str, str, str]]:
    relaciones = []
    for fila in INVENTARIO:
        if fila["corrige_a"]:
            relaciones.append((fila["documento"], "corrige_a", fila["corrige_a"], ""))
        if fila["sustituido_por"]:
            destino = fila["sustituido_por"]
            relaciones.append((fila["documento"], "sustituido_por", destino, ""))
    return relaciones


def construir(relaciones: list[tuple[str, str, str, str]]) -> nx.DiGraph:
    grafo = nx.DiGraph()
    for origen, relacion, destino, fecha in relaciones:
        grafo.add_edge(origen, destino, relacion=relacion)
        if fecha:
            grafo[origen][destino]["fecha"] = fecha
    return grafo


def vecinos(grafo: nx.DiGraph, documento: str) -> set[str]:
    if documento not in grafo:
        return set()
    return set(grafo.successors(documento)) | set(grafo.predecessors(documento))


def ampliar(grafo: nx.DiGraph, documentos: list[str]) -> list[str]:
    """Pone cada documento seguido de sus vecinos, sin repetir ninguno."""
    ampliada = []
    for documento in documentos:
        for d in [documento, *sorted(vecinos(grafo, documento))]:
            if d not in ampliada:
                ampliada.append(d)
    return ampliada
