"""Se conecta al índice del servidor y busca. Se pueden lanzar varios a la vez."""

import os
import sys
import time
import warnings

from dotenv import load_dotenv
from qdrant_client import QdrantClient

from indice import Indice

warnings.filterwarnings("ignore", message="Api key is used with an insecure connection")
load_dotenv()
perfil = sys.argv[1]
clave = os.environ["QDRANT_API_KEY"]
cliente = QdrantClient(url="http://127.0.0.1:6333", api_key=clave, timeout=60)
indice = Indice(cliente=cliente)
print(f"{perfil:<10}conectado, proceso {os.getpid()}", flush=True)
time.sleep(3 if perfil == "cliente" else 5)
pregunta = "¿Qué margen nos deja cada proveedor?"
print(f"{perfil:<10}{indice.buscar(pregunta, k=1, perfil=perfil)[0]['fuente']}")
