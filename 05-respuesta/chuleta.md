# Chuleta de respuesta

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Poner límites al modelo | `system=instrucciones` | Mensaje de sistema separado |
| Numerar fuentes | `enumerate(fragmentos, start=1)` | Identificador estable para las citas |
| Marcar el origen | `f'<fragmento fuente="{fuente}">{texto}</fragmento>'` | Contexto con procedencia explícita |
| Limitar la salida | `max_tokens=...` | Presupuesto máximo de generación |
| Extraer solo texto | `"".join(b.text for b in respuesta.content if b.type == "text")` | Texto sin otros bloques |
| Abstenerse antes de generar | `if puntuacion < umbral: return respuesta_vacia` | Evita llamar al modelo sin evidencia |
| Comprobar una cita | `cita in fuentes_recuperadas` | Referencia que se puede verificar |
