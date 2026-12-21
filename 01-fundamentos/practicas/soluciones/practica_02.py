"""Enunciado: Construye el contexto para el modelo sin perder la procedencia de los fragmentos.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def montar_contexto(fragmentos: list[dict]) -> str:
    return "\n".join(
        f"[{fragmento['fuente']}] {fragmento['texto']}" for fragmento in fragmentos
    )


fragmentos = [
    {"fuente": "guias/termostato.md", "texto": "Ajusta el modo antes de programar."},
    {"fuente": "avisos/mantenimiento.txt", "texto": "Limpia el filtro cada mes."},
]
resultado = montar_contexto(fragmentos)
assert resultado == (
    "[guias/termostato.md] Ajusta el modo antes de programar.\n"
    "[avisos/mantenimiento.txt] Limpia el filtro cada mes."
), "Incluye fuente y texto en cada fragmento, sin cambiar el orden"
print("Práctica superada.")
