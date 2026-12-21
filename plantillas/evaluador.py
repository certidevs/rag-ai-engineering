"""Evaluador inyectable para pruebas de recuperación y fidelidad.

Las funciones de búsqueda, respuesta y juez se proporcionan desde fuera. Las pruebas
pueden pasar respuestas escritas y no necesitan una clave ni una llamada remota.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

Fragmento = dict[str, Any]
Caso = dict[str, Any]


def evaluar(
    casos: Iterable[Caso],
    recuperar: Callable[[str], list[Fragmento]],
    responder: Callable[[str, list[Fragmento]], str],
    juez: Callable[[str, str, list[Fragmento]], bool],
) -> dict[str, Any]:
    """Devuelve métricas agregadas y detalle por caso, sin crear un juez remoto."""
    detalle = []
    for caso in casos:
        pregunta = caso["pregunta"]
        fragmentos = recuperar(pregunta)
        fuentes = {fragmento["fuente"] for fragmento in fragmentos}
        esperadas = set(caso["documentos"])
        recuperacion_completa = esperadas <= fuentes
        respuesta = responder(pregunta, fragmentos)
        fiel = juez(pregunta, respuesta, fragmentos)
        detalle.append(
            {
                "id": caso["id"],
                "recuperacion_completa": recuperacion_completa,
                "fiel": bool(fiel),
            }
        )

    total = len(detalle)
    completas = sum(item["recuperacion_completa"] for item in detalle)
    fieles = sum(item["fiel"] for item in detalle)
    return {
        "total": total,
        "recuperacion_completa": completas,
        "respuestas_fieles": fieles,
        "detalle": detalle,
    }


def informe_texto(informe: dict[str, Any]) -> str:
    """Formatea un resumen sencillo para guardar o revisar."""
    total = informe["total"]
    if total == 0:
        return "No hay casos para evaluar."
    recuperadas = informe["recuperacion_completa"]
    fieles = informe["respuestas_fieles"]
    return (
        f"Casos: {total}\n"
        f"Recuperación completa: {recuperadas}/{total}\n"
        f"Respuestas fieles: {fieles}/{total}"
    )
