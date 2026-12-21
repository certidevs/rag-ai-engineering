import json
from pathlib import Path

from buscador import buscar, construir_indice

lineas = Path("datos/preguntas.jsonl").read_text(encoding="utf-8").splitlines()
preguntas = [
    p
    for p in map(json.loads, lineas)
    if p["documentos"] and all(d.startswith("politicas/") for d in p["documentos"])
]
fragmentos, vectores = construir_indice()

primero = cinco = 0
for p in preguntas:
    encontrados = buscar(p["pregunta"], fragmentos, vectores, k=5)
    documentos = list(dict.fromkeys(f["fuente"] for f, _ in encontrados))
    primero += documentos[0] in p["documentos"]
    cinco += any(d in p["documentos"] for d in documentos)
    print(f"{p['id']} {p['tipo']:<9} primero: {documentos[0]}")
print(f"Documento correcto en el primero: {primero} de {len(preguntas)}")
print(f"Documento correcto en los cinco primeros: {cinco} de {len(preguntas)}")

for k in (1, 2, 3):
    total = encontrada = 0
    for p in preguntas:
        textos = [f["texto"] for f, _ in buscar(p["pregunta"], fragmentos, vectores, k=k)]
        for evidencia in p["evidencia"]:
            total += 1
            encontrada += any(evidencia in t for t in textos)
    print(f"Con K={k}, evidencia en los fragmentos: {encontrada} de {total}")
