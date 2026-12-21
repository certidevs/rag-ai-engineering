"""Citas de la API: cada fragmento viaja como un resultado de búsqueda.

- responder_con_citas(pregunta, encontrados): la respuesta de la API, con sus citas.
- fuentes(respuesta): título, ruta y texto de cada fragmento citado, sin repetir.
"""

from respuesta import CLIENTE, INSTRUCCIONES, MODELO_RESPUESTA


def responder_con_citas(pregunta: str, encontrados: list[dict]):
    resultados = [
        {
            "type": "search_result",
            "source": f["fuente"],
            "title": f["texto"].split("\n", 1)[0],
            "content": [{"type": "text", "text": f["texto"]}],
            "citations": {"enabled": True},
        }
        for f in encontrados
    ]
    consulta = {"type": "text", "text": f"Pregunta: {pregunta}"}
    return CLIENTE.messages.create(
        model=MODELO_RESPUESTA,
        max_tokens=4000,
        system=INSTRUCCIONES,
        messages=[{"role": "user", "content": resultados + [consulta]}],
    )


def fuentes(respuesta) -> list[dict]:
    vistas, lista = set(), []
    for bloque in respuesta.content:
        for cita in getattr(bloque, "citations", None) or []:
            if (cita.source, cita.cited_text) not in vistas:
                vistas.add((cita.source, cita.cited_text))
                lista.append(
                    {"titulo": cita.title, "fuente": cita.source, "texto": cita.cited_text}
                )
    return lista
