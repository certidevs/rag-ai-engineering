"""Pide la respuesta con un campo que dice si los fragmentos la contienen.

- decidir(pregunta, encontrados): devuelve {"encontrada": bool, "respuesta": str}.
"""

import json

from respuesta import CLIENTE, MODELO_RESPUESTA, contexto

SISTEMA = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Responde solo con lo que dicen los fragmentos. "
    "Si los fragmentos no contienen la respuesta, pon encontrada en false "
    "y deja la respuesta vacía. "
    "Cita entre corchetes el número del fragmento de cada dato, por ejemplo [2]. "
    "Escribe en tono cercano y claro, de tú, sin mencionar los fragmentos. "
    "Responde en tres frases como máximo. "
    "Hoy es viernes 2 de enero de 2026."
)
ESQUEMA = {
    "type": "object",
    "properties": {
        "encontrada": {"type": "boolean"},
        "respuesta": {"type": "string"},
    },
    "required": ["encontrada", "respuesta"],
    "additionalProperties": False,
}


def decidir(pregunta: str, encontrados: list[dict]) -> dict:
    contenido = f"{contexto(encontrados)}\n\nPregunta: {pregunta}"
    mensaje = CLIENTE.messages.create(
        model=MODELO_RESPUESTA,
        max_tokens=4000,
        system=SISTEMA,
        messages=[{"role": "user", "content": contenido}],
        output_config={"format": {"type": "json_schema", "schema": ESQUEMA}},
    )
    texto = "".join(b.text for b in mensaje.content if b.type == "text")
    return json.loads(texto)
