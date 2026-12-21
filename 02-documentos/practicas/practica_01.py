"""Enunciado: Lee una página de práctica y descarta el contenido ajeno al artículo.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

from bs4 import BeautifulSoup


def extraer_articulo(html: str) -> str:
    # TODO: conserva el título y los párrafos del artículo; elimina navegación y script.
    return ""


pagina = """<nav>Menu</nav><article><h1>Riego interior</h1>
<p>Revisa la humedad.</p><script>dato privado</script></article>"""
assert extraer_articulo(pagina) == "Riego interior\nRevisa la humedad.", (
    "Devuelve solo el título y el parrafo del artículo"
)
print("Práctica superada.")
