"""Enunciado: Lee una página de práctica y descarta el contenido ajeno al artículo.

Completa la función indicada y ejecuta el fichero. Las comprobaciones del final
fallan hasta que la función cumple el contrato.
"""

from bs4 import BeautifulSoup


def extraer_articulo(html: str) -> str:
    sopa = BeautifulSoup(html, "html.parser")
    for sobra in sopa.select("nav, script"):
        sobra.decompose()
    articulo = sopa.select_one("article")
    return "\n".join(nodo.get_text(" ", strip=True) for nodo in articulo.select("h1, p"))


pagina = """<nav>Menu</nav><article><h1>Riego interior</h1>
<p>Revisa la humedad.</p><script>dato privado</script></article>"""
assert extraer_articulo(pagina) == "Riego interior\nRevisa la humedad.", (
    "Devuelve solo el título y el parrafo del artículo"
)
print("Práctica superada.")
