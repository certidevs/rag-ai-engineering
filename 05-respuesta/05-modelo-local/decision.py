"""Pide la respuesta a Ollama con un campo que dice si los fragmentos la contienen.

- decidir(pregunta, encontrados, sistema): devuelve {"encontrada": bool, "respuesta": str}.
"""

import json

from dotenv import load_dotenv
from openai import OpenAI
from respuesta import contexto

load_dotenv()

MODELO_LOCAL = "qwen3.5:4b"
CLIENTE = OpenAI()

SIN_EJEMPLO = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Responde solo con lo que dicen los fragmentos. "
    "Si los fragmentos no contienen la respuesta, pon encontrada en false "
    "y deja la respuesta vacía. "
    "Cita entre corchetes el número del fragmento de cada dato, por ejemplo [2]. "
    "Escribe en tono cercano y claro, de tú, sin mencionar los fragmentos. "
    "Responde en tres frases como máximo. "
    "Hoy es viernes 2 de enero de 2026."
)
SISTEMA = (
    SIN_EJEMPLO
    + " Ejemplo de salida: "
    + '{"encontrada": true, "respuesta": "La garantía dura 3 años [1]."}'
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


def decidir(pregunta: str, encontrados: list[dict], sistema: str = SISTEMA) -> dict:
    contenido = f"{contexto(encontrados)}\n\nPregunta: {pregunta}"
    mensaje = CLIENTE.chat.completions.create(
        model=MODELO_LOCAL,
        max_tokens=1000,
        temperature=0,
        reasoning_effort="none",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": contenido},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "decision", "schema": ESQUEMA, "strict": True},
        },
    )
    return json.loads(mensaje.choices[0].message.content)
