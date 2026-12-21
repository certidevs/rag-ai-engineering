"""Enunciado: Crea una clave determinista de caché que cambia con el documento o el modelo.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

import hashlib


def huella(documento: str, contenido: str, modelo: str) -> str:
    entrada = "\0".join((documento, contenido, modelo)).encode("utf-8")
    return hashlib.sha256(entrada).hexdigest()


anterior = huella("manual", "Limpia con un paño seco.", "vector-a")
assert anterior == huella("manual", "Limpia con un paño seco.", "vector-a"), (
    "El mismo documento debe producir la misma huella"
)
assert anterior != huella("manual", "Limpia con agua.", "vector-a"), (
    "Un cambio de texto debe invalidar el resultado guardado"
)
assert anterior != huella("manual", "Limpia con un paño seco.", "vector-b"), (
    "Un cambio de modelo debe invalidar el resultado guardado"
)
print("Práctica superada.")
