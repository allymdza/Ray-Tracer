import math
import pytest

from camara import camara, imagen
from vectores import vectores


@pytest.fixture
def camara_estandar():
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)
    return cam


def test_imagen_calcula_aspect_ratio():
    img = imagen(200, 400)
    assert img.altura == 200
    assert img.ancho == 400
    assert img.ratio == pytest.approx(2.0)


def test_rayo_central_apunta_al_frente(camara_estandar):
    r = camara_estandar.obtener_rayo(1, 1)

    assert r.origen == vectores(0, 0, 0)
    assert r.direccion.x == pytest.approx(0.0)
    assert r.direccion.y == pytest.approx(0.0)
    assert r.direccion.z == pytest.approx(-1.0)


def test_direccion_del_rayo_esta_normalizada(camara_estandar):
    for y in range(3):
        for x in range(3):
            r = camara_estandar.obtener_rayo(x, y)
            norma = math.sqrt(
                r.direccion.x ** 2
                + r.direccion.y ** 2
                + r.direccion.z ** 2
            )
            assert norma == pytest.approx(1.0)


def test_simetria_horizontal_de_rayos(camara_estandar):
    r_izq = camara_estandar.obtener_rayo(0, 1)
    r_der = camara_estandar.obtener_rayo(2, 1)

    assert r_izq.direccion.x < 0
    assert r_der.direccion.x > 0
    assert r_izq.direccion.x == pytest.approx(-r_der.direccion.x)
    assert r_izq.direccion.y == pytest.approx(0.0)
    assert r_der.direccion.y == pytest.approx(0.0)
    assert r_izq.direccion.z == pytest.approx(r_der.direccion.z)


def test_orientacion_vertical_para_ppm(camara_estandar):
    r_arriba = camara_estandar.obtener_rayo(1, 0)
    r_abajo = camara_estandar.obtener_rayo(1, 2)

    assert r_arriba.direccion.y > 0
    assert r_abajo.direccion.y < 0
    assert r_arriba.direccion.y == pytest.approx(-r_abajo.direccion.y)
    assert r_arriba.direccion.z == pytest.approx(r_abajo.direccion.z)


def test_offset_subpixel_desplaza_el_rayo(camara_estandar):
    r_centro = camara_estandar.obtener_rayo(1, 1)
    r_desplazado = camara_estandar.obtener_rayo(1, 1, offset_x=0.25, offset_y=-0.25)

    assert r_desplazado.direccion.x > r_centro.direccion.x
    assert r_desplazado.direccion.y > r_centro.direccion.y