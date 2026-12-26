"""Convierte la carpeta de documentos en corpus.jsonl, con un registro por fragmento.

- preparar(carpeta, salida): extrae, trocea, añade metadatos, escribe el corpus y
  devuelve cuántos fragmentos tiene.
"""

import csv
import json
from collections import Counter
from pathlib import Path

from documentos import cargar, en_fragmentos, trocear_secciones_max


def preparar(carpeta: Path = Path("datos"), salida: Path = Path("corpus.jsonl")) -> int:
    documentos = cargar(carpeta)
    fragmentos = en_fragmentos(documentos, lambda t: trocear_secciones_max(t, 600, 100))
    with open(carpeta / "documentos.csv", encoding="utf-8") as fichero:
        inventario = {fila["documento"]: fila for fila in csv.DictReader(fichero)}
    numero = Counter()
    with salida.open("w", encoding="utf-8") as destino:
        for f in fragmentos:
            numero[f["fuente"]] += 1
            datos = inventario[f["fuente"]]
            registro = {
                "id": f"{f['fuente']}#{numero[f['fuente']]}",
                "fuente": f["fuente"],
                "titulo": datos["titulo"],
                "tipo": datos["tipo"],
                "acceso": datos["acceso"],
                "vigente_desde": datos["vigente_desde"],
                "sustituido_por": datos["sustituido_por"],
                "texto": datos["titulo"] + "\n\n" + f["texto"],
            }
            destino.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return len(fragmentos)


if __name__ == "__main__":
    print(f"{preparar()} fragmentos guardados en corpus.jsonl")
