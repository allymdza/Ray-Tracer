import math
import pytest
from vectores import vectores
from rayo import rayo
from hit import hit_lista
from Figuras.esfera import esfera
from Figuras.plano import plano
from camara import camara, imagen
from iluminacion import luz_puntual, iluminador


#Tests para luz_puntual

@pytest.mark.parametrize("posicion_invalida", [(0, 1, 2), None, "origen", 5])
def test_luz_puntual_posicion_invalida(posicion_invalida):
    #Arrange
    intensidad = 1.0
    # Act y Assert
    with pytest.raises(TypeError):
        luz_puntual(posicion_invalida, intensidad)

@pytest.mark.parametrize("intensidad_invalida", [True, False, "1.0", None, [1.0]])
def test_luz_puntual_intensidad_tipo_invalido(intensidad_invalida):
    #Arrange
    posicion = vectores(0, 0, 0)
    #Act y Assert
    with pytest.raises(TypeError):
        luz_puntual(posicion, intensidad_invalida)

@pytest.mark.parametrize("intensidad_invalida", [-0.1, -5, float("inf"), float("-inf"), float("nan")])
def test_luz_puntual_intensidad_valor_invalido(intensidad_invalida):
    #Arrange
    posicion = vectores(0, 0, 0)
    # Act y Assert
    with pytest.raises(ValueError):
        luz_puntual(posicion, intensidad_invalida)


#Tests para calcular_iluminacion

def test_calcular_iluminacion_solo_ambiental():
    #Arrange
    ilum = iluminador(hit_lista(), [], 0.3)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.2)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.3, 0.15, 0.06)

def test_calcular_iluminacion_lambert_incidencia_perpendicular():
    #Arrange
    luz = luz_puntual(vectores(0, 10, 0), 0.7)
    ilum = iluminador(hit_lista(), [luz], 0.2)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.0)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.9, 0.45, 0.0)

def test_calcular_iluminacion_lambert_con_angulo_60_grados():
    #Arrange
    luz = luz_puntual(vectores(math.sqrt(3), 1, 0), 0.8)
    ilum = iluminador(hit_lista(), [luz], 0.2)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.0)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.6, 0.3, 0.0)

def test_calcular_iluminacion_normal_no_unitaria():
    #Arrange
    luz = luz_puntual(vectores(0, 5, 0), 0.5)
    ilum = iluminador(hit_lista(), [luz], 0.2)
    punto = vectores(0, 0, 0)
    normal_no_unitaria = vectores(0, 5, 0)
    color = vectores(1.0, 1.0, 1.0)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal_no_unitaria, color)
    #Assert
    assert resultado == vectores(0.7, 0.7, 0.7)

def test_calcular_iluminacion_luz_detras_o_rasante_no_aporta():
    #Arrange
    luz_detras = luz_puntual(vectores(0, -5, 0), 1.0)
    luz_rasante = luz_puntual(vectores(5, 0, 0), 1.0)  # N · L = 0
    ilum = iluminador(hit_lista(), [luz_detras, luz_rasante], 0.25)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(0.8, 0.4, 0.2)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.2, 0.1, 0.05)

def test_calcular_iluminacion_luz_en_el_mismo_punto_no_falla():
    #Arrange
    punto = vectores(1, 2, 3)
    luz_coincidente = luz_puntual(vectores(1, 2, 3), 1.0)
    ilum = iluminador(hit_lista(), [luz_coincidente], 0.2)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.0)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.2, 0.1, 0.0)

def test_calcular_iluminacion_suma_de_multiples_luces_y_saturacion():
    #Arrange
    luces = [
        luz_puntual(vectores(0, 5, 0), 0.6),
        luz_puntual(vectores(0, 3, 4), 1.0),
        luz_puntual(vectores(0, 5, 0), 0.0),
    ]
    ilum = iluminador(hit_lista(), luces, 0.2)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.2)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(1.0, 0.7, 0.28)


#Tests para esta_en_sombra e interferencias

def test_esta_en_sombra_sin_obstaculos():
    #Arrange
    ilum = iluminador(hit_lista(), [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = 10.0
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is False

def test_esta_en_sombra_con_objeto_intermedio():
    #Arrange
    escena = hit_lista([esfera(vectores(0, 5, 0), 1.0)])
    ilum = iluminador(escena, [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = 10.0
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is True

def test_esta_en_sombra_objeto_detras_de_la_luz_no_bloquea():
    #Arrange
    escena = hit_lista([esfera(vectores(0, 15, 0), 1.0)])
    ilum = iluminador(escena, [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = 10.0
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is False

def test_esta_en_sombra_objeto_detras_del_punto_no_bloquea():
    #Arrange
    escena = hit_lista([esfera(vectores(0, -5, 0), 1.0)])
    ilum = iluminador(escena, [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = 10.0
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is False

def test_esta_en_sombra_evita_auto_sombra_en_superficie():
    #Arrange
    escena = hit_lista([
        plano(vectores(0, 0, 0), vectores(0, 1, 0)),
        esfera(vectores(0, -1, 0), 1.0),
    ])
    ilum = iluminador(escena, [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = 10.0
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is False

def test_esta_en_sombra_distancia_menor_al_margen_epsilon():
    #Arrange
    escena = hit_lista([esfera(vectores(0, 0.001, 0), 0.5)])
    ilum = iluminador(escena, [], 0.1)
    punto = vectores(0, 0, 0)
    direccion_luz = vectores(0, 1, 0)
    distancia_luz = iluminador.EPSILON
    #Act
    en_sombra = ilum.esta_en_sombra(punto, direccion_luz, distancia_luz)
    #Assert
    assert en_sombra is False

def test_calcular_iluminacion_con_sombra_parcial_entre_dos_luces():
    #Arrange
    escena = hit_lista([esfera(vectores(0, 4, 0), 1.0)])
    luz_bloqueada = luz_puntual(vectores(0, 10, 0), 0.8)
    luz_visible = luz_puntual(vectores(math.sqrt(3) * 5, 5, 0), 0.6)
    ilum = iluminador(escena, [luz_bloqueada, luz_visible], 0.2)
    punto = vectores(0, 0, 0)
    normal = vectores(0, 1, 0)
    color = vectores(1.0, 0.5, 0.0)
    #Act
    resultado = ilum.calcular_iluminacion(punto, normal, color)
    #Assert
    assert resultado == vectores(0.5, 0.25, 0.0)


#Tests para trazar_rayo

def test_trazar_rayo_sin_impacto_devuelve_color_fondo():
    #Arrange
    fondo = vectores(0.1, 0.2, 0.3)
    ilum = iluminador(hit_lista(), [], 0.2, color_fondo=fondo)
    rayo_primario = rayo(vectores(0, 0, 0), vectores(0, 0, -1))
    #Act
    color = ilum.trazar_rayo(rayo_primario)
    #Assert
    assert color == fondo

def test_trazar_rayo_impacta_esfera_iluminada():
    #Arrange
    esf = esfera(vectores(0, 0, -5), 1.0, color=vectores(1.0, 0.0, 0.0))
    luz = luz_puntual(vectores(0, 0, 0), 0.8)
    ilum = iluminador(hit_lista([esf]), [luz], 0.1)
    rayo_primario = rayo(vectores(0, 0, 0), vectores(0, 0, -1))
    #Act
    color = ilum.trazar_rayo(rayo_primario)
    #Assert
    assert color == vectores(0.9, 0.0, 0.0)

def test_trazar_rayo_invalido():
    #Arrange
    ilum = iluminador(hit_lista(), [], 0.1)
    rayo_invalido = "no_es_un_rayo"
    #Act y Assert
    with pytest.raises(TypeError):
        ilum.trazar_rayo(rayo_invalido)


#Tests para camara.obtener_rayo y sombras en escena

def test_integracion_camara_plano_iluminado():
    #Arrange
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)
    pared = plano(vectores(0, 0, -5), vectores(0, 0, 1), color=vectores(0.5, 0.5, 1.0))
    luz = luz_puntual(vectores(0, 3, -1), 1.0)
    ilum = iluminador(hit_lista([pared]), [luz], 0.2)
    #Act
    rayo_central = cam.obtener_rayo(1, 1)
    color = ilum.trazar_rayo(rayo_central)
    #Assert
    assert color == vectores(0.5, 0.5, 1.0)

def test_integracion_camara_plano_en_sombra():
    #Arrange
    img = imagen(3, 3)
    cam = camara(vectores(0, 0, 0), vectores(0, 0, -1), 90)
    cam.calcular_viewport(img)
    pared = plano(vectores(0, 0, -5), vectores(0, 0, 1), color=vectores(0.5, 0.5, 1.0))
    obstaculo = esfera(vectores(0, 1.5, -3), 0.5, color=vectores(1.0, 0.0, 0.0))
    luz = luz_puntual(vectores(0, 3, -1), 1.0)
    ilum = iluminador(hit_lista([pared, obstaculo]), [luz], 0.2)
    # Act
    rayo_central = cam.obtener_rayo(1, 1)
    color = ilum.trazar_rayo(rayo_central)
    # Assert
    assert color == vectores(0.1, 0.1, 0.2)