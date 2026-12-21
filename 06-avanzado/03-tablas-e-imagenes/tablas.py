"""Tablas e imágenes del corpus: Claude las convierte en texto que la búsqueda encuentra.

- filas_de_tablas(texto): una frase por fila de cada tabla, con los encabezados delante.
- transcribir_pagina(ruta, numero): el texto de una página que es solo una imagen.
"""

import base64
import json
from pathlib import Path

import anthropic
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

CLIENTE = anthropic.Anthropic()
MODELO = "claude-haiku-5-5"
SISTEMA_FILAS = (
    "Recibes el texto de un documento con tablas. Escribe una frase por fila de cada "
    "tabla, con el título de la tabla al principio y el nombre de cada columna delante "
    "de su valor, separado por ' | '. Usa solo datos del texto."
)
SISTEMA_IMAGEN = (
    "Transcribe el texto de la imagen tal como está escrito, línea a línea. "
    "No añadas nada."
)
ESQUEMA_FILAS = {
    "type": "object",
    "properties": {"filas": {"type": "array", "items": {"type": "string"}}},
    "required": ["filas"],
    "additionalProperties": False,
}


def filas_de_tablas(texto: str) -> list[str]:
    respuesta = CLIENTE.messages.create(
        model=MODELO,
        max_tokens=4000,
        system=SISTEMA_FILAS,
        messages=[{"role": "user", "content": texto}],
        output_config={
            "effort": "low",
            "format": {"type": "json_schema", "schema": ESQUEMA_FILAS},
        },
    )
    salida = "".join(b.text for b in respuesta.content if b.type == "text")
    return json.loads(salida)["filas"]


def transcribir_pagina(ruta: Path, numero: int) -> str:
    imagen = PdfReader(ruta).pages[numero - 1].images[0]
    media = "image/png" if imagen.name.endswith(".png") else "image/jpeg"
    datos = base64.standard_b64encode(imagen.data).decode()
    respuesta = CLIENTE.messages.create(
        model=MODELO,
        max_tokens=2000,
        system=SISTEMA_IMAGEN,
        messages=[{"role": "user", "content": [
            {
                "type": "image",
                "source": {"type": "base64", "media_type": media, "data": datos},
            },
            {"type": "text", "text": "Transcribe la página."},
        ]}],
        output_config={"effort": "low"},
    )
    return "".join(b.text for b in respuesta.content if b.type == "text")
