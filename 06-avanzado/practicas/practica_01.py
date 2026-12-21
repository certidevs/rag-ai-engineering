"""Enunciado: Expande un pequeño grafo de componentes y relaciones escritas a mano.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

def relacionados(grafo: dict[str, set[str]], inicio: str, saltos: int) -> set[str]:
    # TODO: devuelve nodos alcanzables en uno o más saltos, sin incluir el inicio.
    return set()


grafo = {"sensor": {"bateria"}, "bateria": {"cargador"}, "cargador": set()}
assert relacionados(grafo, "sensor", 2) == {"bateria", "cargador"}, (
    "Sigue las relaciones hasta el número de saltos indicado"
)
assert relacionados(grafo, "sensor", 1) == {"bateria"}
print("Práctica superada.")
