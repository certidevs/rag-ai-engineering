"""Registro de las preguntas, con las señales de una búsqueda floja.

- senales(indice, pregunta, perfil): mejor coseno y fragmentos comunes a las dos búsquedas.
- registrar(indice, pregunta, perfil, momento): añade una línea, sin correos ni teléfonos.
- caducar(hoy, dias): borra las líneas antiguas y devuelve cuántas.
"""

import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path

RUTA = Path("registro.jsonl")
PERSONAL = re.compile(r"[\w.+-]+@[\w-]+\.\w+|\b\d(?:[ .-]?\d){8}\b|\b\d{5,}\b")


def senales(indice, pregunta: str, perfil: str) -> dict:
    significado = indice.buscar(pregunta, k=10, modo="significado", perfil=perfil)
    palabras = indice.buscar(pregunta, k=10, modo="palabras", perfil=perfil)
    comunes = {f["texto"] for f in significado} & {f["texto"] for f in palabras}
    primeros = indice.buscar(pregunta, k=3, perfil=perfil)
    return {
        "coseno": round(significado[0]["puntuacion"], 2),
        "coinciden": len(comunes),
        "documentos": [f["fuente"] for f in primeros],
    }


def registrar(indice, pregunta: str, perfil: str, momento: str | None = None) -> None:
    linea = {
        "momento": momento or datetime.now().isoformat(timespec="minutes"),
        "perfil": perfil,
        "pregunta": PERSONAL.sub("[oculto]", pregunta),
    } | senales(indice, pregunta, perfil)
    with RUTA.open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(linea, ensure_ascii=False) + "\n")
    RUTA.chmod(0o600)


def leer() -> list[dict]:
    return [json.loads(x) for x in RUTA.read_text(encoding="utf-8").splitlines()]


def caducar(hoy: date, dias: int = 30) -> int:
    limite = (hoy - timedelta(days=dias)).isoformat()
    lineas = leer()
    quedan = [x for x in lineas if x["momento"] >= limite]
    texto = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in quedan)
    RUTA.write_text(texto, encoding="utf-8")
    return len(lineas) - len(quedan)
