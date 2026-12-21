"""Comprueba que cada enunciado falla y su solución pasa."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRACTICAS = sorted(ROOT.glob("[0-9][0-9]-*/practicas/practica_*.py"))


def ejecutar(ruta: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ruta)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def main() -> int:
    if not PRACTICAS:
        print("No se encontraron prácticas.", file=sys.stderr)
        return 1
    for practica in PRACTICAS:
        resultado = ejecutar(practica)
        if resultado.returncode == 0:
            print(f"ERROR: el enunciado debería fallar: {practica.relative_to(ROOT)}")
            return 1
        if "AssertionError" not in resultado.stderr:
            print(f"ERROR: fallo no esperado en {practica.relative_to(ROOT)}")
            print(resultado.stderr)
            return 1
        solucion = practica.parent / "soluciones" / practica.name
        resultado_solucion = ejecutar(solucion)
        if resultado_solucion.returncode != 0:
            print(f"ERROR: no pasa la solución: {solucion.relative_to(ROOT)}")
            print(resultado_solucion.stderr)
            return 1
        if "Práctica superada." not in resultado_solucion.stdout:
            print(f"ERROR: falta confirmación en {solucion.relative_to(ROOT)}")
            return 1
        print(f"OK {practica.relative_to(ROOT)} y solución")
    print(f"Listo: {len(PRACTICAS)} enunciados fallan y sus soluciones pasan.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
