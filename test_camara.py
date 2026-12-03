import math
import pytest

from camara import camara, imagen
from vectores import vectores

def test_imagen_calcula_aspect_ratio():
    # Preparar (Para quien lea, hice este cambio para esquematizar la triple A que se comentaba en 
    # la tarea 1: Preparar, Ejecutar y Comprobar; así se notaba el formato esperado para las pruebas
    # en aquella ocasión. Para la revisión, este formato debería ser más sencillo de revisar e identificar
    # cada paso. Salu2)
    altura, ancho = 200, 400

    # Ejecutar
    img = imagen(altura, ancho)

    # Comprobar
    assert img.altura == 200
    assert img.ancho == 400
    assert img.ratio == pytest.approx(2.0)


def test_rayo_central_apunta_al_frente():
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar
    r = cam.obtener_rayo(1, 1)

    # Comprobar
    assert r.origen == vectores(0, 0, 0)
    assert r.direccion.x == pytest.approx(0.0)
    assert r.direccion.y == pytest.approx(0.0)
    assert r.direccion.z == pytest.approx(-1.0)


def test_direccion_del_rayo_esta_normalizada():
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar
    rayos = [cam.obtener_rayo(x, y) for y in range(3) for x in range(3)]
    normas = [
        math.sqrt(r.direccion.x ** 2 + r.direccion.y ** 2 + r.direccion.z ** 2)
        for r in rayos
    ]

    # Comprobar
    assert all(norma == pytest.approx(1.0) for norma in normas)


def test_simetria_horizontal_de_rayos():
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar
    r_izq = cam.obtener_rayo(0, 1)
    r_der = cam.obtener_rayo(2, 1)

    # Comprobar
    assert r_izq.direccion.x < 0
    assert r_der.direccion.x > 0
    assert r_izq.direccion.x == pytest.approx(-r_der.direccion.x)
    assert r_izq.direccion.y == pytest.approx(0.0)
    assert r_der.direccion.y == pytest.approx(0.0)
    assert r_izq.direccion.z == pytest.approx(r_der.direccion.z)


def test_orientacion_vertical_para_ppm():
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar
    r_arriba = cam.obtener_rayo(1, 0)
    r_abajo = cam.obtener_rayo(1, 2)

    # Comprobar
    assert r_arriba.direccion.y > 0
    assert r_abajo.direccion.y < 0
    assert r_arriba.direccion.y == pytest.approx(-r_abajo.direccion.y)
    assert r_arriba.direccion.z == pytest.approx(r_abajo.direccion.z)


def test_offset_subpixel_desplaza_el_rayo():
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar
    r_centro = cam.obtener_rayo(1, 1)
    r_desplazado = cam.obtener_rayo(1, 1, offset_x=0.25, offset_y=-0.25)

    # Comprobar
    assert r_desplazado.direccion.x > r_centro.direccion.x
    assert r_desplazado.direccion.y > r_centro.direccion.y


@pytest.mark.parametrize("altura, ancho", [(0, 10), (-5, 10), (10, 0), (10, -1)])
def test_imagen_dimensiones_fuera_de_rango(altura, ancho):
    # Ejecutar y comprobar
    with pytest.raises(ValueError):
        imagen(altura, ancho)


@pytest.mark.parametrize("altura, ancho", [(10.5, 10), ("10", 10), (True, 10), (10, False)])
def test_imagen_dimensiones_tipo_invalido(altura, ancho):
    # Ejecutar y comprobar
    with pytest.raises(TypeError):
        imagen(altura, ancho)


@pytest.mark.parametrize("fov", [0, -45, 180, 200])
def test_camara_fov_fuera_de_rango(fov):
    # Preparar
    origen = vectores(0, 0, 0)
    destino = vectores(0, 0, -1)

    # Ejecutar y comprobar
    with pytest.raises(ValueError):
        camara(origen, destino, fov)


def test_camara_posicion_igual_a_mirar_a():
    # Preparar
    punto = vectores(1, 2, 3)

    # Ejecutar y comprobar
    with pytest.raises(ValueError):
        camara(punto, punto, 90)


@pytest.mark.parametrize(
    "posicion, mirar_a, fov",
    [
        ((0, 0, 0), vectores(0, 0, -1), 90),
        (vectores(0, 0, 0), "centro", 90),
        (vectores(0, 0, 0), vectores(0, 0, -1), "90"),
        (vectores(0, 0, 0), vectores(0, 0, -1), True),
    ],
)
def test_camara_parametros_tipo_invalido(posicion, mirar_a, fov):
    # Ejecutar y comprobar
    with pytest.raises(TypeError):
        camara(posicion, mirar_a, fov)


def test_calcular_viewport_rechaza_objeto_no_imagen():
    # Preparar
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    entrada_invalida = (3, 3)

    # Ejecutar y comprobar
    with pytest.raises(TypeError):
        cam.calcular_viewport(entrada_invalida)


def test_obtener_rayo_sin_viewport_lanza_error():
    # Preparar
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)

    # Ejecutar y comprobar
    with pytest.raises(RuntimeError):
        cam.obtener_rayo(0, 0)


@pytest.mark.parametrize("x, y", [(-1, 0), (0, -1), (3, 0), (0, 3)])
def test_obtener_rayo_coordenadas_fuera_de_limites(x, y):
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar y comprobar
    with pytest.raises(ValueError):
        cam.obtener_rayo(x, y)

@pytest.mark.parametrize("x, y", [(1.5, 0), ("1", 0), (True, 0), (0, False)])
def test_obtener_rayo_coordenadas_tipo_invalido(x, y):
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar y comprobar
    with pytest.raises(TypeError):
        cam.obtener_rayo(x, y)


@pytest.mark.parametrize("ox, oy", [("0.5", 0.0), (0.0, None), (True, 0.0), (0.0, False)])
def test_obtener_rayo_offsets_tipo_invalido(ox, oy):
    # Preparar
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)

    # Ejecutar y comprobar
    with pytest.raises(TypeError):
        cam.obtener_rayo(1, 1, offset_x=ox, offset_y=oy)