# Chuleta de RAG avanzado

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Definir una herramienta | `{"name": nombre, "input_schema": esquema}` | Contrato de una acción disponible |
| Validar argumentos | `modelo = Esquema.model_validate(argumentos)` | Datos validados antes de actuar |
| Buscar vecinos de un nodo | `grafo.neighbors(nodo)` | Relaciones salientes |
| Evitar ciclos | `visitados: set[str] = set()` | Nodos procesados una sola vez |
| Guardar memoria de turno | `historial.append({"role": rol, "content": texto})` | Mensaje que se incluye en el siguiente turno |
| Representar una tabla | `" | ".join(celdas)` | Fila en texto legible |
| Separar extracción de respuesta | `extraer -> fragmentar -> recuperar -> generar` | Puntos donde comprobar errores |
