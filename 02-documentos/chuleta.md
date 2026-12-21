# Chuleta de documentos

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Recorrer una carpeta | `Path("datos").rglob("*")` | Ficheros en subcarpetas |
| Leer texto | `ruta.read_text(encoding="utf-8")` | Texto Unicode |
| Leer PDF | `PdfReader(ruta).pages` | Páginas para extraer texto |
| Leer Word | `docx.Document(ruta).iter_inner_content()` | Párrafos y tablas en orden |
| Leer HTML | `BeautifulSoup(html, "html.parser")` | Árbol para seleccionar elementos |
| Separar secciones | `re.split(r"(?m)^(?=## )", texto)` | Fragmentos que conservan el título |
| Guardar metadatos | `{"fuente": ruta, "tipo": tipo, "texto": trozo}` | Un registro por fragmento |
| Escribir JSONL | `json.dumps(registro, ensure_ascii=False) + "\n"` | Un objeto JSON por línea |
