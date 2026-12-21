"""Citas por número: se piden en las instrucciones y se comprueban con código.

- INSTRUCCIONES_CITAS: las instrucciones completas, más la petición de citar.
- citas_validas(texto, n_fragmentos): si cada cita [n] apunta a un fragmento enviado.
"""

import re

from respuesta import INSTRUCCIONES

INSTRUCCIONES_CITAS = (
    INSTRUCCIONES
    + " Cita entre corchetes el número del fragmento de cada dato, por ejemplo [2]."
)


def citas_validas(texto: str, n_fragmentos: int) -> tuple[bool, str]:
    numeros = [int(n) for n in re.findall(r"\[(\d+)\]", texto)]
    if not numeros:
        return False, "la respuesta no cita ninguna fuente"
    malas = [n for n in numeros if not 1 <= n <= n_fragmentos]
    if malas:
        return False, f"citas fuera de rango: {malas}"
    return True, "todas las citas apuntan a fragmentos enviados"
