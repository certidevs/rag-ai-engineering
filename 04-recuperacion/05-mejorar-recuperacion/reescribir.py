"""Prepara la pregunta del cliente antes de buscarla, con Claude Haiku.

- reescribir_sin_reglas(historial, pregunta): pide la pregunta completa, sin más.
- reescribir(historial, pregunta): devuelve la pregunta completa y si el historial no
  basta para escribirla.
- descomponer(pregunta): devuelve una o varias preguntas, una por tema, y el uso de tokens.
- combinar(listas, k): mezcla listas de documentos por turnos, sin repetidos.
"""

import json

import anthropic
from dotenv import load_dotenv

load_dotenv()

MODELO = "claude-haiku-5-5"
CLIENTE = anthropic.Anthropic()

SIN_REGLAS = (
    "Reescribe la última pregunta del cliente para que se entienda sin el historial. "
    "Responde solo con la pregunta."
)
CON_REGLAS = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Recibes el historial de la conversación y la última pregunta del cliente. "
    "Escribe la pregunta como una frase completa que se entienda sin el historial, "
    "usando solo nombres de productos que aparezcan en el historial. "
    'Si la pregunta dice "el otro" o "la otra" y el historial no nombra dos productos, '
    "es ambigua: devuelve la pregunta igual y marca ambigua como verdadero. "
    "Si la pregunta ya se entiende sola, devuélvela igual. No respondas."
)
SEPARAR = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Recibes una pregunta de un cliente. Si pregunta por varios temas que se buscan "
    "por separado, devuelve una pregunta completa por cada tema. Si trata de un solo "
    "tema, devuelve solo esa pregunta. No respondas."
)
ESQUEMA_CONSULTA = {
    "type": "object",
    "properties": {"consulta": {"type": "string"}, "ambigua": {"type": "boolean"}},
    "required": ["consulta", "ambigua"],
    "additionalProperties": False,
}
ESQUEMA_PARTES = {
    "type": "object",
    "properties": {"partes": {"type": "array", "items": {"type": "string"}}},
    "required": ["partes"],
    "additionalProperties": False,
}


def _pedir(sistema: str, texto: str, esquema: dict | None = None):
    """Devuelve el texto de la respuesta y el uso de tokens."""
    opciones = {"effort": "low"}
    if esquema:
        opciones["format"] = {"type": "json_schema", "schema": esquema}
    respuesta = CLIENTE.messages.create(
        model=MODELO,
        max_tokens=1000,
        system=sistema,
        messages=[{"role": "user", "content": texto}],
        output_config=opciones,
    )
    texto_final = "".join(b.text for b in respuesta.content if b.type == "text")
    return texto_final, respuesta.usage


def _conversacion(historial: list[tuple[str, str]], pregunta: str) -> str:
    turnos = "\n".join(f"{quien}: {texto}" for quien, texto in historial)
    return f"Historial:\n{turnos}\n\nÚltima pregunta: {pregunta}"


def reescribir_sin_reglas(historial: list[tuple[str, str]], pregunta: str) -> str:
    texto, _ = _pedir(SIN_REGLAS, _conversacion(historial, pregunta))
    return texto.strip()


def reescribir(historial: list[tuple[str, str]], pregunta: str) -> tuple[str, bool]:
    """historial es una lista de (quien, texto), con quien "cliente" o "asistente"."""
    texto, _ = _pedir(CON_REGLAS, _conversacion(historial, pregunta), ESQUEMA_CONSULTA)
    datos = json.loads(texto)
    return datos["consulta"], datos["ambigua"]


def descomponer(pregunta: str):
    """Devuelve las partes y el uso de tokens. Con un solo tema, la pregunta original."""
    texto, uso = _pedir(SEPARAR, f"Pregunta: {pregunta}", ESQUEMA_PARTES)
    partes = [p for p in json.loads(texto)["partes"] if p.strip()][:3]
    return (partes if len(partes) > 1 else [pregunta]), uso


def combinar(listas: list[list[str]], k: int = 5) -> list[str]:
    """Toma un puesto de cada lista por turnos y deja fuera los repetidos."""
    vistos, resultado = set(), []
    for puesto in range(max(map(len, listas), default=0)):
        for lista in listas:
            if puesto < len(lista) and lista[puesto] not in vistos:
                vistos.add(lista[puesto])
                resultado.append(lista[puesto])
    return resultado[:k]
