"""Enunciado: Comprueba una condición de abstención con una función generadora falsa.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def responder_si_hay_evidencia(puntuacion: float, umbral: float, generar) -> str:
    if puntuacion < umbral:
        return "No hay evidencia suficiente."
    return generar()


llamadas = []
def generar():
    llamadas.append(True)
    return "Respuesta respaldada"

assert responder_si_hay_evidencia(0.2, 0.5, generar) == "No hay evidencia suficiente.", (
    "Una puntuación baja debe producir una abstencion clara"
)
assert not llamadas, "No llames al generador cuando la evidencia no alcanza el umbral"
assert responder_si_hay_evidencia(0.8, 0.5, generar) == "Respuesta respaldada"
assert len(llamadas) == 1, "Con evidencia suficiente se permite una llamada"
print("Práctica superada.")
