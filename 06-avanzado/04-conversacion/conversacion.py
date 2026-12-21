"""Una conversación con memoria corta: un resumen y los últimos mensajes.

- contestar(indice, memoria, pregunta): reescribe la pregunta, busca, responde y
  apunta el turno en la memoria.
- recordar(memoria): el resumen y los mensajes recientes, en una sola lista.
"""

import json

import anthropic
from dotenv import load_dotenv

from reescribir import CON_REGLAS, ESQUEMA_CONSULTA
from respuesta import responder

load_dotenv()

CLIENTE = anthropic.Anthropic()
MODELO = "claude-haiku-5-5"
VENTANA = 4
SISTEMA_RESUMEN = (
    "Resume la conversación de atención al cliente de Brújula en tres frases como "
    "máximo. Conserva los nombres de los productos, las cifras, los lotes y las "
    "fechas. No respondas a nada nuevo."
)


def _pedir(sistema: str, historial: list, pregunta: str = "", formato: dict | None = None):
    """Devuelve el texto que contesta Claude y los tokens de entrada."""
    texto = "\n".join(f"{quien}: {mensaje}" for quien, mensaje in historial)
    if pregunta:
        texto = f"Historial:\n{texto}\n\nÚltima pregunta: {pregunta}"
    opciones = {"effort": "low"}
    if formato:
        opciones["format"] = {"type": "json_schema", "schema": formato}
    respuesta = CLIENTE.messages.create(
        model=MODELO,
        max_tokens=1000,
        system=sistema,
        messages=[{"role": "user", "content": texto}],
        output_config=opciones,
    )
    salida = "".join(b.text for b in respuesta.content if b.type == "text")
    return salida, respuesta.usage.input_tokens


def recordar(memoria: dict) -> list:
    resumen = [("resumen", memoria["resumen"])] if memoria["resumen"] else []
    return resumen + memoria["mensajes"]


def contestar(indice, memoria: dict, pregunta: str) -> dict:
    salida, tokens = _pedir(CON_REGLAS, recordar(memoria), pregunta, ESQUEMA_CONSULTA)
    datos = json.loads(salida)
    consulta = datos["consulta"]
    if datos["ambigua"]:
        texto, fragmentos = "¿De qué producto o pedido me hablas?", []
    else:
        fragmentos = indice.buscar(consulta, k=5)
        texto, uso = responder(consulta, fragmentos)
        tokens += uso.input_tokens
    memoria["mensajes"] += [("cliente", pregunta), ("asistente", texto)]
    if len(memoria["mensajes"]) > VENTANA:
        viejos = memoria["mensajes"][:-VENTANA]
        anterior = [("resumen", memoria["resumen"])] if memoria["resumen"] else []
        memoria["resumen"], mas = _pedir(SISTEMA_RESUMEN, anterior + viejos)
        memoria["mensajes"] = memoria["mensajes"][-VENTANA:]
        tokens += mas
    return {
        "consulta": consulta,
        "respuesta": texto,
        "fragmentos": fragmentos,
        "tokens": tokens,
    }
