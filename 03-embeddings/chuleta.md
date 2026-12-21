# Chuleta de embeddings

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Calcular vectores locales | `TextEmbedding(nombre).embed(textos)` | Iterador de vectores |
| Normalizar filas | `vectores / np.linalg.norm(vectores, axis=1, keepdims=True)` | Vectores de longitud uno |
| Medir similitud coseno | `vectores @ consulta_normalizada` | Una puntuación por fragmento |
| Crear una colección | `client.create_collection(collection_name=nombre, vectors_config=...)` | Espacio para puntos y vectores |
| Guardar contenido | `client.upsert(collection_name=nombre, points=puntos)` | Inserción o sustitución por ID |
| Hacer una consulta | `client.query_points(collection_name=nombre, query=vector, limit=k)` | Puntos ordenados por similitud |
| Mantener correspondencia | `payload={"fuente": fuente, "texto": texto}` | Vector vinculado al fragmento |
