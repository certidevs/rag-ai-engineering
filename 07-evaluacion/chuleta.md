# Chuleta de evaluación

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Cargar un caso por línea | `json.loads(linea)` | Registro de pregunta y referencias |
| Reciprocal rank | `1 / posicion_del_primer_relevante` | Puntuación que premia puestos altos |
| Recall en k | `len(encontrados & relevantes) / len(relevantes)` | Fracción de referencias recuperadas |
| Comparar una respuesta | `juez(pregunta, respuesta, evidencia)` | Veredicto que debe poder revisarse |
| Resumir aciertos | `sum(resultados) / len(resultados)` | Tasa de éxito del conjunto |
| Guardar configuración | `{"modelo": nombre, "k": k, "preguntas": total}` | Contexto para repetir la evaluación |
| Evitar una falsa mejora | `comparar los mismos casos y filtros` | Diferencia atribuible al cambio probado |
