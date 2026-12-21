"""Esqueleto pequeño de aplicación con filtro de acceso antes de generar."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

Fragmento = dict[str, Any]


@dataclass(frozen=True)
class Principal:
    """Identidad y permisos obtenidos de una sesión validada."""

    organizacion: str
    grupos: frozenset[str]


def responder_con_permisos(
    pregunta: str,
    principal: Principal,
    recuperar: Callable[..., list[Fragmento]],
    generar: Callable[[str, list[Fragmento]], str],
) -> str:
    """Recupera con filtros y vuelve a comprobarlos antes de llamar al generador."""
    candidatos = recuperar(
        pregunta,
        organizacion=principal.organizacion,
        grupos=principal.grupos,
    )
    autorizados = [
        fragmento
        for fragmento in candidatos
        if fragmento.get("organizacion") == principal.organizacion
        and bool(set(fragmento.get("grupos", ())) & principal.grupos)
    ]
    if not autorizados:
        return "No hay documentación autorizada para responder."
    return generar(pregunta, autorizados)
