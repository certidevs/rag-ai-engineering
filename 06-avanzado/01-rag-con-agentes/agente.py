"""Responde con varias búsquedas: el modelo escribe cada consulta y decide cuándo parar.

- HERRAMIENTAS: la búsqueda que Claude puede pedir y la forma de su consulta.
- responder_con_agente(pregunta, indice): devuelve la respuesta, las consultas, los
  fragmentos en orden y los tokens de todas las vueltas.
"""

import anthropic
from dotenv import load_dotenv

load_dotenv()

CLIENTE = anthropic.Anthropic()
MODELO = "claude-haiku-5-5"
MAX_VUELTAS = 4
SISTEMA = (
    "Eres el asistente de atención de Brújula, una tienda de material de montaña. "
    "Busca con la herramienta tantas veces como necesites, con consultas distintas, "
    "y responde solo con lo que digan los fragmentos. Si no lo encuentras, dilo. "
    "Cita entre corchetes la ruta del documento de cada dato, "
    "por ejemplo [politicas/garantia.md]. Hoy es viernes 2 de enero de 2026."
)
HERRAMIENTAS = [
    {
        "name": "buscar",
        "description": (
            "Busca en la documentación de Brújula y devuelve los fragmentos más "
            "parecidos a la consulta, cada uno con su documento."
        ),
        "strict": True,
        "input_schema": {
            "type": "object",
            "properties": {"consulta": {"type": "string"}},
            "required": ["consulta"],
            "additionalProperties": False,
        },
    }
]


def _buscar(indice, consulta: str, encontrados: list[dict]) -> str:
    fragmentos = indice.buscar(consulta, k=3)
    encontrados.extend(fragmentos)
    return "\n\n".join(f"[{f['fuente']}]\n{f['texto']}" for f in fragmentos)


def responder_con_agente(pregunta: str, indice) -> dict:
    mensajes = [{"role": "user", "content": pregunta}]
    texto = "No he llegado a una respuesta con las búsquedas permitidas."
    consultas, encontrados = [], []
    uso = {"entrada": 0, "salida": 0}
    for _ in range(MAX_VUELTAS):
        respuesta = CLIENTE.messages.create(
            model=MODELO,
            max_tokens=4000,
            system=SISTEMA,
            tools=HERRAMIENTAS,
            messages=mensajes,
        )
        uso["entrada"] += respuesta.usage.input_tokens
        uso["salida"] += respuesta.usage.output_tokens
        mensajes.append({"role": "assistant", "content": respuesta.content})
        if respuesta.stop_reason != "tool_use":
            texto = "".join(b.text for b in respuesta.content if b.type == "text")
            break
        resultados = []
        for bloque in respuesta.content:
            if bloque.type == "tool_use":
                consulta = bloque.input["consulta"]
                consultas.append(consulta)
                contenido = _buscar(indice, consulta, encontrados)
                resultados.append(
                    {"type": "tool_result", "tool_use_id": bloque.id, "content": contenido}
                )
        mensajes.append({"role": "user", "content": resultados})
    return {
        "respuesta": texto,
        "consultas": consultas,
        "fragmentos": encontrados,
        "uso": uso,
    }
