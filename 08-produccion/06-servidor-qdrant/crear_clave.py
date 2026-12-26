"""Genera la clave del servidor y la guarda donde la leen Docker y tu programa."""

import secrets
from pathlib import Path

clave = secrets.token_hex(32)
Path("qdrant.env").write_text(f"QDRANT__SERVICE__API_KEY={clave}\n", encoding="utf-8")
with Path(".env").open("a", encoding="utf-8") as fichero:
    fichero.write(f"\nQDRANT_API_KEY={clave}\n")
print("Clave guardada en qdrant.env y en .env")
