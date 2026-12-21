"""Enunciado: Combina dos rankings sin consultar modelos ni un almacén remoto.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def fusionar_rrf(listas: list[list[str]], constante: int = 60) -> list[str]:
    # TODO: suma 1 / (constante + posición) para cada elemento.
    return []


ranking_a = ["manual-luz", "guia-carga", "aviso-cables"]
ranking_b = ["aviso-cables", "manual-luz", "tabla-consumo"]
assert fusionar_rrf([ranking_a, ranking_b])[:2] == ["manual-luz", "aviso-cables"], (
    "La fusion debe sumar posiciones de todos los rankings"
)
print("Práctica superada.")
