import sys
from pathlib import Path

import numpy as np
from anthropic import Anthropic
from dotenv import load_dotenv
from fastembed import TextEmbedding

MODELO_EMBEDDINGS = "jinaai/jina-embeddings-v2-base-es"
MODELO_RESPUESTA = "claude-haiku-5-5"
K = 3
INSTRUCCIONES = (
    "Responde solo con la información de los fragmentos. "
    "Cita entre corchetes el fichero de cada dato. "
    "Si los fragmentos no contienen la respuesta, dilo."
)

load_dotenv()
modelo = TextEmbedding(model_name=MODELO_EMBEDDINGS)
claude = Anthropic()


def trocear(texto):
    """Un fragmento por párrafo, sin los títulos sueltos."""
    parrafos = [p.strip() for p in texto.split("\n\n")]
    return [p for p in parrafos if p and not p.startswith("#")]


def construir_indice(carpeta=Path("datos/politicas")):
    fragmentos = []
    for ruta in sorted(carpeta.glob("*.md")):
        for texto in trocear(ruta.read_text(encoding="utf-8")):
            fragmentos.append({"fuente": f"politicas/{ruta.name}", "texto": texto})
    vectores = np.array(list(modelo.embed([f["texto"] for f in fragmentos])))
    return fragmentos, vectores / np.linalg.norm(vectores, axis=1, keepdims=True)


def buscar(pregunta, fragmentos, vectores, k=K):
    consulta = next(modelo.embed([pregunta]))
    consulta = consulta / np.linalg.norm(consulta)
    similitudes = vectores @ consulta
    orden = np.argsort(-similitudes)[:k]
    return [(fragmentos[i], float(similitudes[i])) for i in orden]


def responder(pregunta, encontrados):
    contexto = "\n\n".join(f"[{f['fuente']}] {f['texto']}" for f, _ in encontrados)
    mensaje = f"Fragmentos:\n\n{contexto}\n\nPregunta: {pregunta}"
    respuesta = claude.messages.create(
        model=MODELO_RESPUESTA,
        max_tokens=2000,
        system=INSTRUCCIONES,
        messages=[{"role": "user", "content": mensaje}],
    )
    return "".join(bloque.text for bloque in respuesta.content if bloque.type == "text")


if __name__ == "__main__":
    pregunta = " ".join(sys.argv[1:])
    fragmentos, vectores = construir_indice()
    encontrados = buscar(pregunta, fragmentos, vectores)
    print("Fragmentos recuperados:")
    for fragmento, puntuacion in encontrados:
        print(f"  {puntuacion:.2f} [{fragmento['fuente']}] {fragmento['texto'][:70]}")
    print("\nRespuesta:")
    print(responder(pregunta, encontrados))
