"""Asistente de Brújula por terminal: busca, decide, cita y registra cada pregunta.

- cargar_publico(): los fragmentos que puede ver un cliente.
- atender(indice, pregunta): devuelve lo que lee el cliente y lo apunta en el registro.
- main(): bucle de preguntas. Una línea vacía termina.
"""

import json
import re
import warnings
from datetime import datetime
from pathlib import Path

from citas import citas_validas
from decision import decidir
from indice import Indice, cargar_corpus
from preparar import preparar

warnings.filterwarnings("ignore")

UMBRAL = 0.40
REGISTRO = Path("registro.jsonl")
MENSAJE_NO = "No tengo esa información. Te paso con una persona de la tienda."


def cargar_publico() -> list[dict]:
    return [f for f in cargar_corpus() if f["acceso"] == "publico"]


def lista_de_fuentes(texto: str, encontrados: list[dict]) -> str:
    """Traduce los números citados al título y la ruta de cada documento."""
    documentos = {}
    for n in sorted({int(n) for n in re.findall(r"\[(\d+)\]", texto)}):
        fragmento = encontrados[n - 1]
        titulo = fragmento["texto"].split("\n", 1)[0]
        nombre = f"{titulo} (datos/{fragmento['fuente']})"
        documentos[nombre] = documentos.get(nombre, "") + f"[{n}]"
    return "\n".join(f"  {numeros} {nombre}" for nombre, numeros in documentos.items())


def atender(indice: Indice, pregunta: str) -> str:
    encontrados = indice.buscar(pregunta, k=3)
    puntuacion = indice.buscar(pregunta, k=1, modo="significado")[0]["puntuacion"]
    respuesta, motivo = MENSAJE_NO, "bajo el umbral"
    if puntuacion >= UMBRAL:
        decision = decidir(pregunta, encontrados)
        valida, _ = citas_validas(decision["respuesta"], len(encontrados))
        if not decision["encontrada"]:
            motivo = "sin material"
        elif not valida:
            motivo = "sin cita válida"
        else:
            motivo = "respondida"
            texto = decision["respuesta"]
            respuesta = f"{texto}\n{lista_de_fuentes(texto, encontrados)}"
    apunte = {
        "hora": datetime.now().isoformat(timespec="seconds"),
        "pregunta": pregunta,
        "puntuacion": round(puntuacion, 3),
        "motivo": motivo,
        "respuesta": respuesta,
        "fragmentos": [{"fuente": f["fuente"], "texto": f["texto"]} for f in encontrados],
    }
    with REGISTRO.open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(apunte, ensure_ascii=False) + "\n")
    return respuesta


def main():
    preparar()
    indice = Indice(cargar_publico())
    print("Asistente de Brújula. Escribe una pregunta. Una línea vacía termina.")
    while pregunta := input("Cliente: ").strip():
        print(atender(indice, pregunta), "\n")


if __name__ == "__main__":
    main()
