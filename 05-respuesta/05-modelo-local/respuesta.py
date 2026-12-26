"""Monta el prompt con los fragmentos y pide la respuesta a Claude.

- contexto(encontrados): los fragmentos numerados, con su fuente, entre etiquetas.
- responder(pregunta, encontrados, instrucciones): devuelve el texto y el uso de tokens.
"""

import anthropic
from dotenv import load_dotenv

load_dotenv()

MODELO_RESPUESTA = "claude-haiku-5-5"
CLIENTE = anthropic.Anthropic()

INSTRUCCIONES_BREVES = "Responde a la pregunta con los fragmentos."

INSTRUCCIONES = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Responde solo con lo que dicen los fragmentos. "
    "Si los fragmentos no contienen la respuesta, dilo y no supongas nada. "
    "Escribe en tono cercano y claro, de tú. "
    "Responde en tres frases como máximo, salvo que la pregunta pida una lista. "
    "Hoy es viernes 2 de enero de 2026."
)


def contexto(encontrados: list[dict]) -> str:
    partes = [
        f'<fragmento numero="{n}" fuente="{f["fuente"]}">\n{f["texto"]}\n</fragmento>'
        for n, f in enumerate(encontrados, start=1)
    ]
    return "<fragmentos>\n" + "\n".join(partes) + "\n</fragmentos>"


def responder(pregunta: str, encontrados: list[dict], instrucciones: str = INSTRUCCIONES):
    """Devuelve el texto de la respuesta y el uso de tokens de la petición."""
    contenido = f"{contexto(encontrados)}\n\nPregunta: {pregunta}"
    respuesta = CLIENTE.messages.create(
        model=MODELO_RESPUESTA,
        max_tokens=4000,
        system=instrucciones,
        messages=[{"role": "user", "content": contenido}],
    )
    texto = "".join(b.text for b in respuesta.content if b.type == "text")
    return texto, respuesta.usage
