import pytest
from vectores import vectores
from rayo import rayo
from hit import hit_info, hit_lista
from Figuras.esfera import esfera
from Figuras.plano import plano
from iluminacion import iluminador
from escena import construir_escena, ErrorEscena


def _escena_base():
    return {
        "imagen": {"ancho": 10, "alto": 10},
        "camara": {"posicion": [0, 0, 5], "mira_a": [0, 0, 0], "fov": 60},
        "fondo": [0.1, 0.2, 0.3],
        "luz_ambiental": 0.5,
        "luces": [{"posicion": [0, 5, 5], "intensidad": 0.5}],
        "objetos": [
            {
                "tipo": "esfera",
                "centro": [0, 0, 0],
                "radio": 1.0,
                "color": [1.0, 0.0, 0.0],
            },
            {
                "tipo": "plano",
                "punto": [0, -1, 0],
                "normal": [0, 1, 0],
                "color": [0.5, 0.5, 0.5],
            },
        ],
    }

# 1. Figuras y propagación en hit_info / hit_lista (4 pruebas)

def test_figuras_reflectividad_por_defecto_es_cero():
    # Preparar
    centro = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)

    # EJecutar
    e = esfera(centro, 1.0)
    p = plano(centro, normal)

    # Comprobar
    assert e.reflectividad == 0.0
    assert p.reflectividad == 0.0


def test_figuras_rechazan_reflectividad_invalida():
    # Preparar
    centro = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)

    # Ejecutar y commprobar
    for malo in (True, "0.5"):
        with pytest.raises(TypeError):
            esfera(centro, 1.0, reflectividad=malo)
        with pytest.raises(TypeError):
            plano(centro, normal, reflectividad=malo)

    for fuera in (-0.1, 1.1, float("nan")):
        with pytest.raises(ValueError):
            esfera(centro, 1.0, reflectividad=fuera)
        with pytest.raises(ValueError):
            plano(centro, normal, reflectividad=fuera)


def test_primer_hit_copia_reflectividad_del_objeto_mas_cercano():
    # Preparar
    lejana = esfera(vectores(0, 0, -10), 1.0, color=vectores(1, 0, 0), reflectividad=0.9)
    cercana = esfera(vectores(0, 0, -4), 1.0, color=vectores(0, 1, 0), reflectividad=0.25)
    lista = hit_lista([lejana, cercana])
    r = rayo(vectores(0, 0, 0), vectores(0, 0, -1))
    info = hit_info()

    # Ejecutar
    toco = lista.primer_hit(r, info)

    # Comprobar
    assert toco is True
    assert info.reflectividad == pytest.approx(0.25)


def test_primer_hit_no_contagia_reflectividad_entre_figuras():
    # Preparar
    class FiguraSinReflectividad:
        def intersecciona(self, r, info, tmin=0.001, tmax=float("inf")):
            t = 2.0
            if t < tmin or t > tmax:
                return False
            info.t = t
            info.punto = r.parametrica(t)
            info.normal = vectores(0, 0, 1)
            info.color = vectores(0, 1, 0)
            return True

    espejo_lejano = plano(vectores(0, 0, -5), vectores(0, 0, 1), reflectividad=0.9)
    lista = hit_lista([espejo_lejano, FiguraSinReflectividad()])
    r = rayo(vectores(0, 0, 0), vectores(0, 0, -1))
    info = hit_info()

    # Ejecutar
    toco = lista.primer_hit(r, info)

    # Comprobar
    assert toco is True
    assert info.reflectividad == 0.0

# 2. Validación y comportamiento óptico en iluminador (9 pruebas)

def test_iluminador_rechaza_max_rebotes_y_profundidad_invalidos():
    # Preparar
    objetos = hit_lista()
    ilum = iluminador(objetos, [], 0.2)
    r = rayo(vectores(0, 0, 0), vectores(0, 0, -1))

    # Ejecutar y comprobar
    for malo in (True, 2.5, "3"):
        with pytest.raises(TypeError):
            iluminador(objetos, [], 0.2, max_rebotes=malo)
        with pytest.raises(TypeError):
            ilum.trazar_rayo(r, profundidad=malo)

    with pytest.raises(ValueError):
        iluminador(objetos, [], 0.2, max_rebotes=-1)
    with pytest.raises(ValueError):
        ilum.trazar_rayo(r, profundidad=-1)


def test_objeto_mate_mantiene_color_local_sin_cambios():
    # Preparar
    p = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(0.2, 0.6, 0.8), reflectividad=0.0)
    ilum = iluminador(hit_lista([p]), [], luz_ambiental=0.5, color_fondo=vectores(1, 1, 1))
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))

    # EJecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == vectores(0.1, 0.3, 0.4)


def test_espejo_puro_refleja_fondo_sin_auto_interseccion():
    # Preparar
    fondo = vectores(0.2, 0.4, 0.6)
    espejo = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(1, 1, 1), reflectividad=1.0)
    ilum = iluminador(hit_lista([espejo]), [], luz_ambiental=1.0, color_fondo=fondo)
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))

    # Ejecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == fondo


def test_espejo_puro_refleja_esfera_detras_del_rayo():
    # Preparar
    espejo = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(0, 0, 1), reflectividad=1.0)
    esfera_roja = esfera(vectores(0, 0, 5), 1.0, color=vectores(1, 0, 0), reflectividad=0.0)
    ilum = iluminador(hit_lista([espejo, esfera_roja]), [], luz_ambiental=1.0, color_fondo=vectores(0, 0, 0))
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))

    # Ejecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == vectores(1.0, 0.0, 0.0)


def test_reflexion_oblicua_a_45_grados_cumple_ley_de_reflexion():
    # Prep
    piso_espejo = plano(vectores(0, 0, 0), vectores(0, 1, 0), color=vectores(0, 0, 0), reflectividad=1.0)
    esfera_verde = esfera(vectores(2, 2, 0), 0.5, color=vectores(0, 1, 0), reflectividad=0.0)
    ilum = iluminador(hit_lista([piso_espejo, esfera_verde]), [], luz_ambiental=1.0, color_fondo=vectores(0, 0, 0))
    r = rayo(vectores(-2, 2, 0), vectores(1, -1, 0))

    # Ejecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == vectores(0.0, 1.0, 0.0)


def test_reflectividad_parcial_mezcla_color_local_y_reflejado():
    # Prep
    espejo_parcial = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(0, 0, 1), reflectividad=0.5)
    esfera_roja = esfera(vectores(0, 0, 5), 1.0, color=vectores(1, 0, 0), reflectividad=0.0)
    ilum = iluminador(hit_lista([espejo_parcial, esfera_roja]), [], luz_ambiental=1.0, color_fondo=vectores(0, 0, 0))
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))

    # Ejecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == vectores(0.5, 0.0, 0.5)


def test_max_rebotes_cero_desactiva_reflexion():
    # Prep
    espejo = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(0, 0, 1), reflectividad=1.0)
    esfera_roja = esfera(vectores(0, 0, 5), 1.0, color=vectores(1, 0, 0), reflectividad=0.0)
    ilum = iluminador(
        hit_lista([espejo, esfera_roja]),
        [],
        luz_ambiental=1.0,
        color_fondo=vectores(0, 0, 0),
        max_rebotes=0,
    )
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))

    # Ejecutar
    color = ilum.trazar_rayo(r)

    # Comprobar
    assert color == vectores(0.0, 0.0, 1.0)


def test_doble_rebote_alcanza_esfera_solo_con_profundidad_suficiente():
    # Prep
    espejo_piso = plano(vectores(0, 0, 0), vectores(0, 1, 0), color=vectores(0, 1, 0), reflectividad=1.0)
    espejo_pared = plano(vectores(2, 0, 0), vectores(-1, 0, 0), color=vectores(0, 0, 1), reflectividad=1.0)
    esfera_roja = esfera(vectores(0, 4, 0), 0.5, color=vectores(1, 0, 0), reflectividad=0.0)
    objetos = hit_lista([espejo_piso, espejo_pared, esfera_roja])
    r = rayo(vectores(-2, 2, 0), vectores(1, -1, 0))
    ilum_1 = iluminador(objetos, [], luz_ambiental=1.0, max_rebotes=1)
    ilum_2 = iluminador(objetos, [], luz_ambiental=1.0, max_rebotes=2)

    # Ejecutar
    color_un_rebote = ilum_1.trazar_rayo(r)
    color_dos_rebotes = ilum_2.trazar_rayo(r)

    # Comprobar
    assert color_un_rebote == vectores(0.0, 0.0, 1.0)
    assert color_dos_rebotes == vectores(1.0, 0.0, 0.0)


def test_dos_espejos_enfrentados_terminan_en_max_rebotes():
    # Prep
    espejo_a = plano(vectores(0, 0, 0), vectores(0, 0, 1), color=vectores(0, 0, 1), reflectividad=1.0)
    espejo_b = plano(vectores(0, 0, 4), vectores(0, 0, -1), color=vectores(0, 1, 0), reflectividad=1.0)
    objetos = hit_lista([espejo_a, espejo_b])
    r = rayo(vectores(0, 0, 2), vectores(0, 0, -1))
    ilum_2 = iluminador(objetos, [], luz_ambiental=1.0, max_rebotes=2)
    ilum_3 = iluminador(objetos, [], luz_ambiental=1.0, max_rebotes=3)

    # Ejecutar
    color_2 = ilum_2.trazar_rayo(r)
    color_3 = ilum_3.trazar_rayo(r)

    # Comprobar
    assert color_2 == vectores(0.0, 0.0, 1.0)
    assert color_3 == vectores(0.0, 1.0, 0.0)

# 3. Integración en escena.py (3 pruebas)

def test_construir_escena_usa_valores_por_defecto_si_faltan_campos_de_reflexion():
    # Prep
    datos = _escena_base()

    # Ejecutar
    escena = construir_escena(datos)

    # Comprobar
    assert escena["iluminador"].max_rebotes == 3
    assert escena["objetos"].figuras[0].reflectividad == 0.0
    assert escena["objetos"].figuras[1].reflectividad == 0.0


def test_construir_escena_carga_reflectividad_y_max_rebotes():
    # Prep
    datos = _escena_base()
    datos["max_rebotes"] = 5
    datos["objetos"][0]["reflectividad"] = 0.75
    datos["objetos"][1]["reflectividad"] = 0.3

    # Ejecutar
    escena = construir_escena(datos)

    # Comprobar
    assert escena["iluminador"].max_rebotes == 5
    assert escena["objetos"].figuras[0].reflectividad == pytest.approx(0.75)
    assert escena["objetos"].figuras[1].reflectividad == pytest.approx(0.3)


def test_construir_escena_rechaza_campos_de_reflexion_invalidos():
    # Preparar
    reflectividades_malas = (-0.1, 1.2, True, "0.5", float("nan"))
    rebotes_malos = (-1, 2.5, True, "3")

    # Ejecutar y comprobar
    for valor in reflectividades_malas:
        datos = _escena_base()
        datos["objetos"][0]["reflectividad"] = valor
        with pytest.raises(ErrorEscena):
            construir_escena(datos)

    for valor in rebotes_malos:
        datos = _escena_base()
        datos["max_rebotes"] = valor
        with pytest.raises(ErrorEscena):
            construir_escena(datos)