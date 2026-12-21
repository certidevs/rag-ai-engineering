# Chuleta de producción

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Filtrar antes de generar | `buscar(pregunta, filtro=permisos)` | Recuperación limitada por el usuario autenticado |
| Verificar de nuevo el acceso | `doc.organizacion == principal.organizacion` | Segunda barrera antes del prompt |
| Actualizar un punto | `client.upsert(collection_name=nombre, points=[punto])` | Sustitución idempotente por ID |
| Borrar un punto | `client.delete(collection_name=nombre, points_selector=selector)` | Retirada de contenido del índice |
| Identificar una versión | `hashlib.sha256(texto.encode()).hexdigest()` | Huella para detectar cambios |
| Reintentar un fallo transitorio | `llamar_con_reintentos(peticion, intentos=3)` | Reintentos acotados con registro |
| Medir latencia | `time.perf_counter()` antes y después | Duración observada por petición |
| Mantener el secreto fuera del código | `load_dotenv()` y variable de entorno | Clave no incluida en el repositorio |
