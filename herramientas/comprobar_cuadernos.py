"""Compila todos los cuadernos y ejecuta los que no requieren una API."""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
CUADERNOS = sorted(ROOT.glob("[0-9][0-9]-*/*/*.ipynb"))


def comprobar(ruta: Path) -> None:
    cuaderno = nbformat.read(ruta, as_version=4)
    for numero, celda in enumerate(cuaderno.cells, start=1):
        if celda.cell_type == "code":
            compile(celda.source, f"{ruta}:{numero}", "exec")
    claves = cuaderno.metadata.get("requires_api", [])
    if claves:
        print(f"OK compila, sin ejecutar API: {ruta.relative_to(ROOT)}", flush=True)
        return
    if cuaderno.metadata.get("requires_extended_local_run"):
        print(
            f"OK compila, ejecución local extensa manual: {ruta.relative_to(ROOT)}",
            flush=True,
        )
        return
    cliente = NotebookClient(
        cuaderno,
        timeout=1800,
        kernel_name="python3",
        resources={"metadata": {"path": str(ruta.parent)}},
        allow_errors=False,
    )
    print(f"Ejecutando cuaderno local: {ruta.relative_to(ROOT)}", flush=True)
    cliente.execute()
    print(f"OK ejecutado: {ruta.relative_to(ROOT)}", flush=True)


def main() -> int:
    if not CUADERNOS:
        print("No se encontraron cuadernos.", file=sys.stderr)
        return 1
    for ruta in CUADERNOS:
        print(f"Comprobando {ruta.relative_to(ROOT)}", flush=True)
        try:
            comprobar(ruta)
        except Exception as error:
            print(f"ERROR en {ruta.relative_to(ROOT)}: {type(error).__name__}: {error}")
            return 1
    print(f"Listo: {len(CUADERNOS)} cuadernos comprobados.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
