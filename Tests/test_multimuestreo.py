import math
import sys
import pytest
import main
from Figuras.esfera import esfera
from camara import camara, imagen
from hit import hit_lista
from iluminacion import iluminador, luz_puntual
from render import render, renderizar_fila
from vectores import vectores


class CamaraFalsa:
    def __init__(self):
        self.llamadas = []

    def calcular_viewport(self, img):
        pass

    def obtener_rayo(self, x, y, offset_x=0.0, offset_y=0.0):
        self.llamadas.append((x, y, offset_x, offset_y))
        return (offset_x, offset_y)


class IluminadorFalso:
    def trazar_rayo(self, rayo_falso):
        offset_x, _ = rayo_falso
        if offset_x < 0:
            return vectores(1.0, 0.0, 0.0)
        return vectores(0.0, 0.0, 1.0)

def _crear_escena_simple(ancho=16, alto=16):
    img = imagen(altura=alto, ancho=ancho)
    cam = camara(vectores(0, 0, 3), vectores(0, 0, 0), 60)
    cam.calcular_viewport(img)
    objetos = hit_lista([esfera(vectores(0, 0, 0), 1.0, color=vectores(0.9, 0.2, 0.2))])
    luces = [luz_puntual(vectores(2, 3, 4), 0.85)]
    ilum = iluminador(objetos, luces, 0.15, color_fondo=vectores(0.05, 0.05, 0.2))
    return img, cam, ilum

def test_una_muestra_traza_un_solo_rayo_central():
    cam = CamaraFalsa()
    ilum = IluminadorFalso()
    fila = renderizar_fila(0, 2, cam, ilum, muestras=1)
    assert cam.llamadas == [
        (0, 0, 0.0, 0.0),
        (1, 0, 0.0, 0.0),
    ]
    assert len(fila) == 2

def test_multimuestreo_2x2_genera_offsets_exactos_y_promedia_color():
    cam = CamaraFalsa()
    ilum = IluminadorFalso()
    fila = renderizar_fila(0, 1, cam, ilum, muestras=2)
    assert cam.llamadas == [
        (0, 0, -0.25, -0.25),
        (0, 0, 0.25, -0.25),
        (0, 0, -0.25, 0.25),
        (0, 0, 0.25, 0.25),
    ]
    assert fila == [vectores(0.5, 0.0, 0.5)]

def test_multimuestreo_3x3_lanza_nueve_rayos_dentro_del_pixel():
    cam = CamaraFalsa()
    ilum = IluminadorFalso()
    renderizar_fila(0, 1, cam, ilum, muestras=3)
    assert len(cam.llamadas) == 9
    esperados = [-1.0 / 3.0, 0.0, 1.0 / 3.0]
    pares_esperados = [(dx, dy) for dy in esperados for dx in esperados]
    for (_, _, ox, oy), (ex, ey) in zip(cam.llamadas, pares_esperados):
        assert math.isclose(ox, ex, abs_tol=1e-9)
        assert math.isclose(oy, ey, abs_tol=1e-9)
        assert -0.5 < ox < 0.5
        assert -0.5 < oy < 0.5

def test_multimuestreo_cambia_bordes_y_mantiene_colores_en_rango():
    img, cam, ilum = _crear_escena_simple(ancho=16, alto=16)
    pixeles_m1 = render(img, cam, ilum, trabajadores=1, muestras=1).render()
    pixeles_m2 = render(img, cam, ilum, trabajadores=1, muestras=2).render()
    assert len(pixeles_m1) == 16 * 16
    assert len(pixeles_m2) == 16 * 16
    assert pixeles_m1 != pixeles_m2
    for color in pixeles_m2:
        assert 0.0 <= color.x <= 1.0
        assert 0.0 <= color.y <= 1.0
        assert 0.0 <= color.z <= 1.0

def test_multimuestreo_secuencial_y_paralelo_son_identicos():
    img, cam, ilum = _crear_escena_simple(ancho=10, alto=10)
    pixeles_seq = render(img, cam, ilum, trabajadores=1, muestras=2).render()
    pixeles_par = render(img, cam, ilum, trabajadores=2, muestras=2).render()
    assert pixeles_seq == pixeles_par


def test_camara_obtener_rayo_aplica_offsets_y_valida_tipos():
    _, cam, _ = _crear_escena_simple(ancho=10, alto=10)
    rayo_centro = cam.obtener_rayo(5, 5)
    rayo_izq = cam.obtener_rayo(5, 5, offset_x=-0.25, offset_y=-0.25)
    rayo_der = cam.obtener_rayo(5, 5, offset_x=0.25, offset_y=0.25)
    assert rayo_izq.direccion != rayo_centro.direccion
    assert rayo_der.direccion != rayo_centro.direccion
    assert rayo_izq.direccion != rayo_der.direccion
    with pytest.raises(TypeError):
        cam.obtener_rayo(5, 5, offset_x=True)
    with pytest.raises(TypeError):
        cam.obtener_rayo(5, 5, offset_y="0.25")

@pytest.mark.parametrize(
    "muestras_invalido, excepcion",
    [
        (0, ValueError),
        (-2, ValueError),
        (True, TypeError),
        (False, TypeError),
        (2.5, TypeError),
        ("2", TypeError),
    ],
)
def test_multimuestreo_rechaza_parametros_invalidos(muestras_invalido, excepcion):
    img, cam, ilum = _crear_escena_simple(ancho=4, alto=4)
    with pytest.raises(excepcion):
        render(img, cam, ilum, trabajadores=1, muestras=muestras_invalido)
    with pytest.raises(excepcion):
        renderizar_fila(0, 4, cam, ilum, muestras=muestras_invalido)

@pytest.mark.parametrize("valor_cli", ["0", "-3", "1.5"])
def test_cli_rechaza_muestras_invalidas(monkeypatch, valor_cli):
    monkeypatch.setattr(
        sys,
        "argv",
        ["main.py", "escena.json", "salida.ppm", "--muestras", valor_cli],
    )
    with pytest.raises(SystemExit) as exc_info:
        main.main()
    assert exc_info.value.code != 0