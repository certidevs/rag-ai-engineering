# Pruebas del repositorio

`test_plantillas.py` prueba reintentos, registro, métricas, formato del informe y aislamiento por permisos. Los datos y las respuestas son valores escritos en el propio test; no se llama a proveedores.

El flujo también ejecuta `herramientas/comprobar_practicas.py`: confirma que los enunciados fallan con una comprobación y que las soluciones terminan correctamente. `herramientas/comprobar_cuadernos.py` compila todos los cuadernos y ejecuta los locales, salvo los marcados con `requires_extended_local_run` porque comparan varios modelos o reconstruyen un índice completo. Esos cuadernos se dejan para ejecución manual.
