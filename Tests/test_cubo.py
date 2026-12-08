import pytest
from vectores import vectores
from rayo import rayo
from hit import hit_info
from Figuras.cubo import cubo
from escena import construir_escena, ErrorEscena


@pytest.mark.parametrize(
    "origen, direccion, t_esperado, normal_esperada",
    [
        (vectores(0, 0, 5), vectores(0, 0, -1), 4.0, (0.0, 0.0, 1.0)),
        (vectores(0, 0, -5), vectores(0, 0, 1), 4.0, (0.0, 0.0, -1.0)),
        (vectores(5, 0, 0), vectores(-1, 0, 0), 4.0, (1.0, 0.0, 0.0)),
        (vectores(-5, 0, 0), vectores(1, 0, 0), 4.0, (-1.0, 0.0, 0.0)),
        (vectores(0, 5, 0), vectores(0, -1, 0), 4.0, (0.0, 1.0, 0.0)),
        (vectores(0, -5, 0), vectores(0, 1, 0), 4.0, (0.0, -1.0, 0.0)),
    ],
)
def test_interseccion_seis_caras(origen, direccion, t_esperado, normal_esperada):
    
    c = cubo(vectores(0, 0, 0), lado=2.0, color=vectores(0.8, 0.2, 0.1), reflectividad=0.4)
    r = rayo(origen, direccion)
    info = hit_info()

    toca = c.intersecciona(r, info)

    assert toca is True
    assert info.t == pytest.approx(t_esperado)
    assert (info.normal.x, info.normal.y, info.normal.z) == pytest.approx(normal_esperada)
    assert info.reflectividad == pytest.approx(0.4)
    assert (info.color.x, info.color.y, info.color.z) == pytest.approx((0.8, 0.2, 0.1))


def test_rayo_no_intersecciona_cubo():
    
    c = cubo(vectores(0, 0, 0), lado=2.0)
    r = rayo(vectores(0, 2.5, 5), vectores(0, 0, -1))
    info = hit_info()

    toca = c.intersecciona(r, info)

    assert toca is False


def test_cubo_detras_del_origen_no_intersecciona():

    c = cubo(vectores(0, 0, 0), lado=2.0)
    r = rayo(vectores(0, 0, 5), vectores(0, 0, 1))
    info = hit_info()

    toca = c.intersecciona(r, info)

    assert toca is False


def test_rayo_desde_interior_choca_cara_salida():
    
    c = cubo(vectores(0, 0, 0), lado=2.0)
    r = rayo(vectores(0, 0, 0), vectores(1, 0, 0))
    info = hit_info()

    toca = c.intersecciona(r, info)

    assert toca is True
    assert info.t == pytest.approx(1.0)
    assert (info.normal.x, info.normal.y, info.normal.z) == pytest.approx((1.0, 0.0, 0.0))


def test_respeta_rango_tmin_tmax():
    
    c = cubo(vectores(0, 0, 0), lado=2.0)
    r = rayo(vectores(0, 0, 5), vectores(0, 0, -1))
    info = hit_info()

    toca = c.intersecciona(r, info, tmin=0.001, tmax=3.5)

    assert toca is False


def test_validacion_constructor_cubo():
    
    with pytest.raises(TypeError):
        cubo([0, 0, 0], 2.0)
    with pytest.raises(TypeError):
        cubo(vectores(0, 0, 0), True)
    with pytest.raises(ValueError):
        cubo(vectores(0, 0, 0), 0)
    with pytest.raises(ValueError):
        cubo(vectores(0, 0, 0), -1.5)
    with pytest.raises(ValueError):
        cubo(vectores(0, 0, 0), 2.0, reflectividad=1.5)


def test_escena_construye_cubo_desde_json():

    datos = {
        "imagen": {"ancho": 10, "alto": 10},
        "camara": {"posicion": [0, 0, 5], "mira_a": [0, 0, 0], "fov": 60},
        "fondo": [0.1, 0.1, 0.2],
        "luz_ambiental": 0.2,
        "luces": [{"posicion": [2, 4, 5], "intensidad": 0.8}],
        "objetos": [
            {
                "tipo": "cubo",
                "centro": [0, 0, 0],
                "lado": 2.0,
                "color": [0.9, 0.3, 0.1],
                "reflectividad": 0.3,
            }
        ],
    }

    escena = construir_escena(datos)

    assert len(escena["objetos"].figuras) == 1
    obj = escena["objetos"].figuras[0]
    assert isinstance(obj, cubo)
    assert obj.lado == pytest.approx(2.0)
    assert obj.reflectividad == pytest.approx(0.3)


def test_escena_rechaza_no_cubo():
    
    datos = {
        "imagen": {"ancho": 10, "alto": 10},
        "camara": {"posicion": [0, 0, 5], "mira_a": [0, 0, 0], "fov": 60},
        "fondo": [0.1, 0.1, 0.2],
        "luz_ambiental": 0.2,
        "luces": [{"posicion": [2, 4, 5], "intensidad": 0.8}],
        "objetos": [
            {"tipo": "cubo", "centro": [0, 0, 0], "lado": -2, "color": [1, 0, 0]}
        ],
    }

    with pytest.raises(ErrorEscena):
        construir_escena(datos)