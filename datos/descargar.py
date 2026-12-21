"""Descarga y descomprime los documentos de práctica de Brújula."""

from __future__ import annotations

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/1e981fd6eef221b5/brujula-documentacion.zip"
AQUI = Path(__file__).resolve().parent


def extraer_seguro(archivo: zipfile.ZipFile, destino: Path) -> None:
    raiz = destino.resolve()
    for miembro in archivo.infolist():
        ruta = (destino / miembro.filename).resolve()
        if raiz not in ruta.parents and ruta != raiz:
            raise ValueError(f"Ruta no válida dentro del ZIP: {miembro.filename}")
    archivo.extractall(destino)


def carpeta_documentacion(raiz: Path) -> Path:
    candidatas = [raiz / "documentacion"]
    candidatas.extend(raiz.glob("*/documentacion"))
    candidatas.extend(raiz.glob("**/documentacion"))
    for candidata in candidatas:
        if (candidata / "documentos.csv").is_file() and (candidata / "preguntas.jsonl").is_file():
            return candidata
    raise FileNotFoundError("El ZIP no contiene la carpeta documentacion esperada.")


def descargar() -> None:
    if (AQUI / "documentos.csv").is_file() and (AQUI / "preguntas.jsonl").is_file():
        print("Los datos ya están descargados en datos/.")
        return
    with tempfile.TemporaryDirectory(prefix="rag-datos-") as temporal:
        temporal = Path(temporal)
        zip_path = temporal / "documentacion.zip"
        extraido = temporal / "extraido"
        extraido.mkdir()
        print("Descargando los datos públicos del curso...")
        with urllib.request.urlopen(URL, timeout=60) as respuesta, zip_path.open("wb") as fichero:
            shutil.copyfileobj(respuesta, fichero)
        with zipfile.ZipFile(zip_path) as archivo:
            extraer_seguro(archivo, extraido)
        origen = carpeta_documentacion(extraido)
        for elemento in origen.iterdir():
            destino = AQUI / elemento.name
            if elemento.is_dir():
                shutil.copytree(elemento, destino, dirs_exist_ok=True)
            else:
                shutil.copy2(elemento, destino)
    print("Datos descargados y descomprimidos en datos/.")


def comprobar() -> None:
    requeridos = ["LEEME.txt", "documentos.csv", "preguntas.jsonl"]
    faltan = [nombre for nombre in requeridos if not (AQUI / nombre).is_file()]
    if faltan:
        sys.exit("Faltan datos: " + ", ".join(faltan))
    print("Los datos de práctica están listos.")


if __name__ == "__main__":
    descargar()
    comprobar()
