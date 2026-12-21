# Chuleta de recuperación

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Limitar candidatos | `resultados[:k]` | Los primeros k resultados |
| Convertir BM25 en consulta | `next(modelo.query_embed(pregunta))` | Vector disperso de palabras |
| Fusionar listas | `models.FusionQuery(fusion=models.Fusion.RRF)` | Ranking combinado por posiciones |
| Filtrar por metadatos | `models.Filter(must=[models.FieldCondition(...)])` | Solo puntos que cumplen el filtro |
| Medir un acierto | `documento in documentos_relevantes` | Booleano por pregunta |
| Evitar duplicados manteniendo orden | `list(dict.fromkeys(fuentes))` | Fuentes únicas en orden de llegada |
| Descomponer una consulta | `preguntas = reescribir(pregunta)` | Consultas que se pueden buscar por separado |
