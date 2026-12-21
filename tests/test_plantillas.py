import logging

import pytest

from plantillas.aplicacion_rag import Principal, responder_con_permisos
from plantillas.cliente_con_reintentos import llamar_con_reintentos
from plantillas.evaluador import evaluar, informe_texto


def test_cliente_reintenta_fallos_transitorios_y_registra(caplog):
    llamadas = 0
    esperas = []

    def llamada_falsa():
        nonlocal llamadas
        llamadas += 1
        if llamadas < 3:
            raise TimeoutError("respuesta escrita de prueba")
        return {"texto": "respuesta fija"}

    resultado = llamar_con_reintentos(
        llamada_falsa,
        intentos=3,
        espera_base=0.1,
        esperar=esperas.append,
        registro=logging.getLogger("prueba_cliente"),
    )

    assert resultado == {"texto": "respuesta fija"}
    assert llamadas == 3
    assert esperas == [0.1, 0.2]
    assert "TimeoutError" in caplog.text
    assert "respuesta escrita" not in caplog.text


def test_cliente_no_reintenta_errores_no_configurados():
    llamadas = 0

    def llamada_falsa():
        nonlocal llamadas
        llamadas += 1
        raise ValueError("dato incorrecto")

    with pytest.raises(ValueError, match="dato incorrecto"):
        llamar_con_reintentos(llamada_falsa, esperar=lambda _: None)
    assert llamadas == 1


def test_cliente_valida_intentos_y_espera():
    with pytest.raises(ValueError, match="al menos uno"):
        llamar_con_reintentos(lambda: "ok", intentos=0)
    with pytest.raises(ValueError, match="no puede ser negativa"):
        llamar_con_reintentos(lambda: "ok", espera_base=-0.1)


def test_evaluador_genera_metricas_e_informe_con_respuestas_fijas():
    casos = [
        {"id": "caso-a", "pregunta": "¿Cómo se guarda?", "documentos": ["a.md"]},
        {"id": "caso-b", "pregunta": "¿Cómo se limpia?", "documentos": ["b.md"]},
    ]
    recuperados = {
        "¿Cómo se guarda?": [{"fuente": "a.md", "texto": "Guárdalo en seco."}],
        "¿Cómo se limpia?": [{"fuente": "otro.md", "texto": "Usa un paño."}],
    }
    respuestas = {
        "¿Cómo se guarda?": "Guárdalo en seco.",
        "¿Cómo se limpia?": "Respuesta sin evidencia.",
    }

    informe = evaluar(
        casos,
        recuperar=lambda pregunta: recuperados[pregunta],
        responder=lambda pregunta, _: respuestas[pregunta],
        juez=lambda pregunta, respuesta, fragmentos: (
            bool(fragmentos) and respuesta == fragmentos[0]["texto"]
        ),
    )

    assert informe["total"] == 2
    assert informe["recuperacion_completa"] == 1
    assert informe["respuestas_fieles"] == 1
    assert informe["detalle"][1]["recuperacion_completa"] is False
    assert informe_texto(informe) == (
        "Casos: 2\nRecuperación completa: 1/2\nRespuestas fieles: 1/2"
    )
    assert informe_texto({"total": 0, "recuperacion_completa": 0, "respuestas_fieles": 0}) == (
        "No hay casos para evaluar."
    )


def test_aplicacion_filtra_antes_de_generar():
    principal = Principal(organizacion="norte", grupos=frozenset({"almacen"}))
    vistos_por_generador = []
    filtros_recibidos = []

    def recuperar_falso(pregunta, *, organizacion, grupos):
        filtros_recibidos.append((organizacion, grupos))
        return [
            {
                "id": "permitido",
                "organizacion": "norte",
                "grupos": ["almacen"],
                "texto": "Respuesta local.",
            },
            {
                "id": "otra-organizacion",
                "organizacion": "sur",
                "grupos": ["almacen"],
                "texto": "Texto que no debe salir.",
            },
            {
                "id": "otro-grupo",
                "organizacion": "norte",
                "grupos": ["direccion"],
                "texto": "Dato restringido.",
            },
        ]

    def generar_falso(pregunta, fragmentos):
        vistos_por_generador.extend(fragmentos)
        return fragmentos[0]["texto"]

    respuesta = responder_con_permisos(
        "¿Cómo se guarda?", principal, recuperar_falso, generar_falso
    )

    assert respuesta == "Respuesta local."
    assert filtros_recibidos == [("norte", frozenset({"almacen"}))]
    assert [fragmento["id"] for fragmento in vistos_por_generador] == ["permitido"]


def test_aplicacion_no_llama_al_generador_si_no_hay_permisos():
    principal = Principal(organizacion="norte", grupos=frozenset({"almacen"}))
    llamadas = []

    respuesta = responder_con_permisos(
        "¿Qué hay?",
        principal,
        lambda pregunta, **filtros: [],
        lambda pregunta, fragmentos: llamadas.append(True),
    )

    assert respuesta == "No hay documentación autorizada para responder."
    assert llamadas == []
