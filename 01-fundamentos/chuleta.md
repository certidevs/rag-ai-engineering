# Chuleta de fundamentos

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Representar un fragmento | `{"fuente": "guia.md", "texto": "..."}` | Texto con su origen |
| Dejar los párrafos separados | `texto.split("\n\n")` | Posibles fragmentos |
| Ordenar similitudes con NumPy | `np.argsort(-puntuaciones)[:k]` | Posiciones de los primeros resultados |
| Adjuntar fuentes al contexto | `f"[{f['fuente']}] {f['texto']}"` | Evidencia rastreable |
| Pedir abstención | `Si falta la respuesta, dilo.` | Instrucción para el modelo, no una garantía |
| Revisar un fallo | `fragmentos -> prompt -> respuesta` | Localiza la etapa que hay que comprobar |
