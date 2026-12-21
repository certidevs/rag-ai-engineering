"""Enunciado: Combina dos rankings sin consultar modelos ni un almacén remoto.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def fusionar_rrf(listas: list[list[str]], constante: int = 60) -> list[str]:
    puntos = {}
    for lista in listas:
        for posicion, elemento in enumerate(lista, start=1):
            puntos[elemento] = puntos.get(elemento, 0) + 1 / (constante + posicion)
    return sorted(puntos, key=puntos.get, reverse=True)


ranking_a = ["manual-luz", "guia-carga", "aviso-cables"]
ranking_b = ["aviso-cables", "manual-luz", "tabla-consumo"]
assert fusionar_rrf([ranking_a, ranking_b])[:2] == ["manual-luz", "aviso-cables"], (
    "La fusion debe sumar posiciones de todos los rankings"
)
print("Práctica superada.")
