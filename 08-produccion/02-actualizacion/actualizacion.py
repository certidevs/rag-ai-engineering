"""Mantiene el índice al día: compara cada documento con su huella y reindexa los cambios.

- huellas(carpeta): {documento: huella}. La huella mezcla el contenido del fichero con su
  fila de documentos.csv: si cambia cualquiera de los dos, el documento cambió.
- cambios(actuales, guardadas): altas, cambios y bajas desde la última actualización.
- actualizar(indice, guardadas, carpeta, corpus): rehace en el índice solo los documentos
  afectados y devuelve las huellas nuevas, para guardarlas en estado.json.
"""

import csv
import hashlib
import json
from pathlib import Path

from indice import cargar_corpus
from preparar import preparar


def inventario(carpeta: Path = Path("datos")) -> dict[str, dict]:
    with open(carpeta / "documentos.csv", encoding="utf-8") as fichero:
        return {fila["documento"]: fila for fila in csv.DictReader(fichero)}


def huellas(carpeta: Path = Path("datos")) -> dict[str, str]:
    resultado = {}
    for documento, fila in inventario(carpeta).items():
        ruta = carpeta / documento
        if ruta.exists():
            firma = ruta.read_bytes() + json.dumps(fila, sort_keys=True).encode("utf-8")
            resultado[documento] = hashlib.sha256(firma).hexdigest()
    return resultado


def cambios(actuales: dict, guardadas: dict) -> dict[str, set]:
    distintos = {d for d, h in actuales.items() if guardadas.get(d) != h}
    altas = {d for d in distintos if d not in guardadas}
    return {
        "altas": altas,
        "cambios": distintos - altas,
        "bajas": set(guardadas) - set(actuales),
    }


def actualizar(indice, guardadas, carpeta=Path("datos"), corpus=Path("corpus.jsonl")):
    actuales = huellas(carpeta)
    difs = cambios(actuales, guardadas)
    preparar(carpeta, corpus)
    nuevos = [
        f for f in cargar_corpus(corpus) if f["fuente"] in difs["altas"] | difs["cambios"]
    ]
    retirados = difs["cambios"] | difs["bajas"]
    if retirados:
        indice.quitar(retirados)
    if nuevos:
        indice.agregar(nuevos)
    return actuales, difs, len(nuevos)
