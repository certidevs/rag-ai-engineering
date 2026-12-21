# Piezas reutilizables

| Fichero | Uso | Prueba |
|---|---|---|
| `cliente_con_reintentos.py` | Reintentos limitados y registro de errores transitorios | `tests/test_plantillas.py` |
| `evaluador.py` | Métricas y un informe con funciones de evaluación inyectables | `tests/test_plantillas.py` |
| `aplicacion_rag.py` | Filtro de permisos y paso controlado al generador | `tests/test_plantillas.py` |

Las tres piezas son independientes de proveedores. Los tests usan funciones y respuestas escritas; no necesitan claves y no envían peticiones.
