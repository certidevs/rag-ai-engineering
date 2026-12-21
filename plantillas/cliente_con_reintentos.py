"""Cliente genérico con reintentos limitados y registro seguro.

Pasa una llamada sin argumentos, por ejemplo una función que invoque tu proveedor.
Esta pieza no crea clientes remotos ni envía peticiones por sí sola.
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def llamar_con_reintentos(
    llamada: Callable[[], T],
    *,
    intentos: int = 3,
    espera_base: float = 0.25,
    errores_transitorios: tuple[type[Exception], ...] = (TimeoutError, ConnectionError),
    esperar: Callable[[float], None] = time.sleep,
    registro: logging.Logger | None = None,
) -> T:
    """Ejecuta la llamada y reintenta solo los errores configurados."""
    if intentos < 1:
        raise ValueError("intentos debe ser al menos uno")
    if espera_base < 0:
        raise ValueError("espera_base no puede ser negativa")

    logger = registro or logging.getLogger(__name__)
    for intento in range(1, intentos + 1):
        try:
            return llamada()
        except errores_transitorios as error:
            logger.warning(
                "Fallo transitorio %s en intento %d de %d",
                type(error).__name__,
                intento,
                intentos,
            )
            if intento == intentos:
                raise
            esperar(espera_base * (2 ** (intento - 1)))

    raise RuntimeError("La llamada terminó sin resultado")
