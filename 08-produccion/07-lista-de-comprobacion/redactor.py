"""Redacta la respuesta con el proveedor que diga el `.env`. Es lo único que lo sabe.

- redactar(sistema, pregunta, fragmentos): devuelve el texto y los tokens que ha gastado.
- redactar_en_trozos(sistema, pregunta, fragmentos): va devolviendo el texto según llega.
- Cada una tiene una función por proveedor, con la misma entrada y la misma salida.
"""

import os

from dotenv import load_dotenv

load_dotenv()

MODELOS = {"openai": "gpt-6-luna", "claude": "claude-haiku-5-5"}
PROVEEDOR = os.getenv("PROVEEDOR", "openai")
MODELO = os.getenv("MODELO", MODELOS.get(PROVEEDOR, ""))


def contexto(fragmentos: list[dict]) -> str:
    partes = [
        f'<fragmento numero="{n}" fuente="{f["fuente"]}">\n{f["texto"]}\n</fragmento>'
        for n, f in enumerate(fragmentos, start=1)
    ]
    return "<fragmentos>\n" + "\n".join(partes) + "\n</fragmentos>"


def mensaje(pregunta: str, fragmentos: list[dict]) -> str:
    return f"{contexto(fragmentos)}\n\nPregunta: {pregunta}"


def redactar_con_openai(sistema: str, pregunta: str, fragmentos: list[dict]):
    from openai import OpenAI

    respuesta = OpenAI().responses.create(
        model=MODELO,
        instructions=sistema,
        input=mensaje(pregunta, fragmentos),
        max_output_tokens=4000,
    )
    uso = {"entrada": respuesta.usage.input_tokens, "salida": respuesta.usage.output_tokens}
    return respuesta.output_text, uso


def trozos_con_openai(sistema: str, pregunta: str, fragmentos: list[dict]):
    from openai import OpenAI

    flujo = OpenAI().responses.create(
        model=MODELO,
        instructions=sistema,
        input=mensaje(pregunta, fragmentos),
        max_output_tokens=4000,
        stream=True,
    )
    for evento in flujo:
        if evento.type == "response.output_text.delta":
            yield evento.delta


def redactar_con_claude(sistema: str, pregunta: str, fragmentos: list[dict]):
    import anthropic

    respuesta = anthropic.Anthropic().messages.create(
        model=MODELO,
        max_tokens=4000,
        system=sistema,
        messages=[{"role": "user", "content": mensaje(pregunta, fragmentos)}],
    )
    texto = "".join(b.text for b in respuesta.content if b.type == "text")
    uso = {"entrada": respuesta.usage.input_tokens, "salida": respuesta.usage.output_tokens}
    return texto, uso


def trozos_con_claude(sistema: str, pregunta: str, fragmentos: list[dict]):
    import anthropic

    with anthropic.Anthropic().messages.stream(
        model=MODELO,
        max_tokens=4000,
        system=sistema,
        messages=[{"role": "user", "content": mensaje(pregunta, fragmentos)}],
    ) as flujo:
        yield from flujo.text_stream


def redactar(sistema: str, pregunta: str, fragmentos: list[dict]):
    if PROVEEDOR == "openai":
        return redactar_con_openai(sistema, pregunta, fragmentos)
    if PROVEEDOR == "claude":
        return redactar_con_claude(sistema, pregunta, fragmentos)
    raise ValueError(f"PROVEEDOR tiene que ser openai o claude, no {PROVEEDOR!r}")


def redactar_en_trozos(sistema: str, pregunta: str, fragmentos: list[dict]):
    if PROVEEDOR == "openai":
        return trozos_con_openai(sistema, pregunta, fragmentos)
    if PROVEEDOR == "claude":
        return trozos_con_claude(sistema, pregunta, fragmentos)
    raise ValueError(f"PROVEEDOR tiene que ser openai o claude, no {PROVEEDOR!r}")
