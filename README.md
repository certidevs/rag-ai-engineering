# rag-ai-engineering

Código, datos y prácticas del curso de RAG de [CertiDevs](https://certidevs.com/itinerarios/ai-engineering/), dentro de la carrera de AI Engineering.

Este repositorio reúne los cuadernos, scripts, datos descargables y prácticas para que puedas probar cada técnica. No sustituye al curso: aquí no están las explicaciones, las capturas, los diagramas ni los retos evaluables.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y un editor con soporte para Python y Jupyter. Abre la raíz de este repositorio como carpeta de trabajo para que los cuadernos encuentren `datos/`.

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos desde el módulo 4 buscan en `corpus.jsonl`, el fichero con los fragmentos ya preparados. Si vas a empezar por uno de ellos, créalo antes:

```bash
uv run python 02-documentos/05-preparar-corpus/preparar.py
```

Elige el entorno del proyecto en tu editor. Los ficheros descargados no se guardan en Git. Los cuadernos se ejecutan sin salidas guardadas; los índices y ficheros generados también quedan fuera del repositorio.

## Módulos y lecciones

| Módulo | Lecciones | Carpeta |
|---|---:|---|
| 1. Fundamentos | 4 | [`01-fundamentos/`](01-fundamentos/) |
| 2. Documentos | 5 | [`02-documentos/`](02-documentos/) |
| 3. Embeddings | 4 | [`03-embeddings/`](03-embeddings/) |
| 4. Recuperación | 5 | [`04-recuperacion/`](04-recuperacion/) |
| 5. Respuesta | 5 | [`05-respuesta/`](05-respuesta/) |
| 6. Avanzado | 4 | [`06-avanzado/`](06-avanzado/) |
| 7. Evaluación | 4 | [`07-evaluacion/`](07-evaluacion/) |
| 8. Producción | 8 | [`08-produccion/`](08-produccion/) |

### Módulo 1. Fundamentos

| Lección | Carpeta |
|---|---|
| 01. Qué es RAG y qué problema resuelve | [`01-introduccion`](01-fundamentos/01-introduccion/) |
| 02. Piezas de un sistema RAG: ingesta, recuperación y respuesta | [`02-arquitectura`](01-fundamentos/02-arquitectura/) |
| 03. RAG, ajuste fino o contexto largo: cuál elegir | [`03-rag-ajuste-o-contexto`](01-fundamentos/03-rag-ajuste-o-contexto/) |
| 04. Tu primer RAG en una tarde | [`04-primer-rag`](01-fundamentos/04-primer-rag/) |

### Módulo 2. Documentos

| Lección | Carpeta |
|---|---|
| 01. Extraer texto de PDF, ofimática y páginas web | [`01-extraccion`](02-documentos/01-extraccion/) |
| 02. Convertir documentos: tablas y páginas escaneadas | [`02-convertir-documentos`](02-documentos/02-convertir-documentos/) |
| 03. Estrategias de troceado y sus efectos | [`03-troceado`](02-documentos/03-troceado/) |
| 04. Metadatos, títulos y contexto de cada fragmento | [`04-metadatos`](02-documentos/04-metadatos/) |
| 05. Preparar un corpus de documentación | [`05-preparar-corpus`](02-documentos/05-preparar-corpus/) |

### Módulo 3. Embeddings

| Lección | Carpeta |
|---|---|
| 01. Qué es un embedding y cómo se compara | [`01-embeddings`](03-embeddings/01-embeddings/) |
| 02. Elegir modelo de embeddings: idioma, tamaño y coste | [`02-elegir-modelo`](03-embeddings/02-elegir-modelo/) |
| 03. Almacenes vectoriales e índices | [`03-almacen-vectorial`](03-embeddings/03-almacen-vectorial/) |
| 04. Indexar el corpus y mantenerlo al día | [`04-indexar`](03-embeddings/04-indexar/) |

### Módulo 4. Recuperación

| Lección | Carpeta |
|---|---|
| 01. Búsqueda semántica y sus límites | [`01-busqueda-semantica`](04-recuperacion/01-busqueda-semantica/) |
| 02. Búsqueda léxica e híbrida | [`02-busqueda-hibrida`](04-recuperacion/02-busqueda-hibrida/) |
| 03. Reordenar los resultados | [`03-reordenacion`](04-recuperacion/03-reordenacion/) |
| 04. Reescribir y descomponer la pregunta | [`04-reescribir-consulta`](04-recuperacion/04-reescribir-consulta/) |
| 05. Mejorar la recuperación de un caso real | [`05-mejorar-recuperacion`](04-recuperacion/05-mejorar-recuperacion/) |

### Módulo 5. Respuesta

| Lección | Carpeta |
|---|---|
| 01. El prompt de respuesta y el contexto que recibe | [`01-prompt-de-respuesta`](05-respuesta/01-prompt-de-respuesta/) |
| 02. Citar la fuente de cada afirmación | [`02-citas`](05-respuesta/02-citas/) |
| 03. Cuándo el sistema debe decir que no lo sabe | [`03-no-lo-se`](05-respuesta/03-no-lo-se/) |
| 04. Un asistente que responde con citas | [`04-respuesta-con-citas`](05-respuesta/04-respuesta-con-citas/) |
| 05. Opcional: el mismo asistente con un modelo en tu ordenador | [`05-modelo-local`](05-respuesta/05-modelo-local/) |

### Módulo 6. Avanzado

| Lección | Carpeta |
|---|---|
| 01. RAG con agentes: recuperar en varios pasos | [`01-rag-con-agentes`](06-avanzado/01-rag-con-agentes/) |
| 02. Grafos de conocimiento y recuperación | [`02-grafos`](06-avanzado/02-grafos/) |
| 03. Tablas, imágenes y documentos escaneados | [`03-tablas-e-imagenes`](06-avanzado/03-tablas-e-imagenes/) |
| 04. RAG en una conversación con memoria | [`04-conversacion`](06-avanzado/04-conversacion/) |

### Módulo 7. Evaluación

| Lección | Carpeta |
|---|---|
| 01. Qué medir: recuperación, fidelidad y utilidad | [`01-metricas`](07-evaluacion/01-metricas/) |
| 02. Construir un conjunto de preguntas de prueba | [`02-conjunto-de-pruebas`](07-evaluacion/02-conjunto-de-pruebas/) |
| 03. Evaluar con modelos y con personas | [`03-evaluar-con-modelos`](07-evaluacion/03-evaluar-con-modelos/) |
| 04. Evaluar y comparar dos versiones | [`04-evaluar-un-rag`](07-evaluacion/04-evaluar-un-rag/) |

### Módulo 8. Producción

| Lección | Carpeta |
|---|---|
| 01. Que cada persona sólo recupere lo que puede ver | [`01-control-de-acceso`](08-produccion/01-control-de-acceso/) |
| 02. Mantener el índice al día | [`02-actualizacion`](08-produccion/02-actualizacion/) |
| 03. Coste, latencia y caché | [`03-coste-y-latencia`](08-produccion/03-coste-y-latencia/) |
| 04. Instrucciones maliciosas dentro de los documentos | [`04-inyeccion-en-documentos`](08-produccion/04-inyeccion-en-documentos/) |
| 05. Poner en marcha un RAG con permisos | [`05-puesta-en-marcha`](08-produccion/05-puesta-en-marcha/) |
| 06. Servidor de Qdrant: varios procesos, clave y copia | [`06-servidor-qdrant`](08-produccion/06-servidor-qdrant/) |
| 07. Lista de comprobación antes de publicar | [`07-lista-de-comprobacion`](08-produccion/07-lista-de-comprobacion/) |
| 08. Preguntas sin respuesta: lo que el RAG no encontró | [`08-preguntas-sin-respuesta`](08-produccion/08-preguntas-sin-respuesta/) |

## Prácticas y material reutilizable

Cada módulo incluye dos prácticas nuevas en `practicas/`. El enunciado está en el propio fichero, y sus comprobaciones fallan hasta que completes la solución. Las respuestas resueltas están en `soluciones/`. Las chuletas de referencia están junto a cada módulo.

En `plantillas/` tienes un cliente con reintentos y registro, un evaluador que genera un informe y un esqueleto de aplicación. Sus pruebas usan respuestas escritas y no llaman a servicios externos.

## Datos

`datos/descargar.py` descarga el ZIP público de documentación ficticia de Brújula y lo descomprime en `datos/`. No se suben esos ficheros. El archivo `LEEME.txt` descargado describe su contenido.

## Coste de los ejemplos

Los cuadernos que indican `requires_api` en sus metadatos necesitan una clave de Anthropic o de OpenAI y hacen llamadas reales al ejecutarlos. Una consulta breve suele costar una fracción de céntimo; los cuadernos de evaluación que repiten preguntas pueden sumar varios céntimos o más, según el contexto y la respuesta. Consulta la tarifa vigente del proveedor antes de ejecutar lotes. Los embeddings locales no consumen saldo de API, aunque descargan modelos y pueden tardar.

El flujo de GitHub no usa claves ni llama a modelos remotos: comprueba que todos los cuadernos compilan, ejecuta los que usan cálculo local y deja para ejecución manual las comparaciones de varios modelos y la reconstrucción completa del índice. Las pruebas del material reutilizable usan clientes falsos con respuestas escritas.

## Licencia

El código se publica con licencia [MIT](LICENSE), titular CertiDevs.
