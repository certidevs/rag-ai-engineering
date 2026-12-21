"""Servicio HTTP del asistente de Brújula.

- GET /salud: dice que el servicio está en marcha y qué versión del índice sirve.
- POST /preguntar: responde con los documentos que el perfil de la sesión puede ver.
- POST /actualizar: reindexa lo que cambió en la carpeta de documentos. Solo dirección.
El perfil sale del token de la cabecera Authorization, nunca de lo que envía el cliente.
"""

import hashlib
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from actualizacion import actualizar, huellas
from indice import Indice, cargar_corpus
from preparar import preparar
from prompt import SISTEMA
from redactor import redactar

load_dotenv()
DATOS = Path("datos_servicio")
CORPUS = Path("corpus_servicio.jsonl")
SESIONES = {
    os.environ["TOKEN_CLIENTE"]: "cliente",
    os.environ["TOKEN_EMPLEADO"]: "empleado",
    os.environ["TOKEN_DIRECCION"]: "direccion",
}

preparar(DATOS, CORPUS)
indice = Indice(cargar_corpus(CORPUS), carpeta=Path("indice_servicio"))
estado = {"huellas": huellas(DATOS)}
cache = {}


def version() -> str:
    resumen = json.dumps(estado["huellas"], sort_keys=True)
    return hashlib.sha256(resumen.encode()).hexdigest()[:8]


def responder(perfil: str, pregunta: str) -> dict:
    clave = (" ".join(pregunta.lower().split()), perfil, version())
    if clave in cache:
        return {"origen": "caché", **cache[clave]}
    fragmentos = indice.buscar(pregunta, k=5, perfil=perfil)
    texto, _ = redactar(SISTEMA, pregunta, fragmentos)
    cache[clave] = {
        "respuesta": texto,
        "fuentes": {f["fuente"]: f["acceso"] for f in fragmentos},
    }
    return {"origen": "modelo", **cache[clave]}


app = FastAPI()


class Consulta(BaseModel):
    pregunta: str = Field(min_length=3, max_length=500)


def perfil_de_la_sesion(authorization: str | None = Header(default=None)) -> str:
    token = (authorization or "").removeprefix("Bearer ")
    if token not in SESIONES:
        raise HTTPException(
            401, "Sesión no válida", headers={"WWW-Authenticate": "Bearer"}
        )
    return SESIONES[token]


@app.get("/salud")
def salud():
    return {"estado": "ok", "version": version()}


@app.post("/preguntar")
def preguntar(consulta: Consulta, perfil: str = Depends(perfil_de_la_sesion)):
    return responder(perfil, consulta.pregunta)


@app.post("/actualizar")
def actualizar_indice(perfil: str = Depends(perfil_de_la_sesion)):
    if perfil != "direccion":
        raise HTTPException(403, "Solo dirección actualiza el índice")
    estado["huellas"], difs, n = actualizar(indice, estado["huellas"], DATOS, CORPUS)
    return {
        "fragmentos": n,
        "cambios": {tipo: sorted(docs) for tipo, docs in difs.items()},
        "version": version(),
    }
