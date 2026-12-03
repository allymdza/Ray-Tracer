import math
from collections.abc import Iterable
from vectores import vectores
from rayo import rayo
from hit import hit_info


def validar_numero(valor, nombre):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise TypeError(f"{nombre} debe ser un número (int o float), no bool")
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número finito")
    return float(valor)


class luz_puntual:

    def __init__(self, posicion, intensidad):
        if intensidad < 0:
            raise ValueError("La intensidad de la luz no puede ser negativa")
        self.posicion = posicion
        self.intensidad = float(intensidad)


class iluminador:
    EPSILON = 0.001
    TOLERANCIA_CERO = 1e-8

    def __init__(self, objetos, luces, luz_ambiental):
        if luz_ambiental < 0:
            raise ValueError("La luz ambiental no puede ser negativa")
        self.objetos = objetos
        self.luces = luces
        self.luz_ambiental = float(luz_ambiental)

    @staticmethod
    def limitar_color(color):
        return vectores(
            min(1.0, max(0.0, color.x)),
            min(1.0, max(0.0, color.y)),
            min(1.0, max(0.0, color.z)),
        )

    def esta_en_sombra(self, punto, direccion_luz, distancia_luz):
        tmax = distancia_luz - self.EPSILON
        if tmax <= self.EPSILON:
            return False
        rayo_sombra = rayo(punto, direccion_luz)
        return self.objetos.primer_hit(
            rayo_sombra,
            hit_info(),
            tmin=self.EPSILON,
            tmax=tmax,
        )

    def calcular_iluminacion(self, punto, normal, color):
        norma_normal = normal.norma_vector()
        if norma_normal < self.TOLERANCIA_CERO:
            raise ValueError("La normal de la superficie no puede ser el vector nulo")
        normal_unitaria = normal.producto_escalar(1.0 / norma_normal)
        factor_luz = self.luz_ambiental
        for luz in self.luces:
            if luz.intensidad == 0.0:
                continue
            vector_hacia_luz = luz.posicion.resta_vectores(punto)
            distancia_luz = vector_hacia_luz.norma_vector()
            if distancia_luz < self.TOLERANCIA_CERO:
                continue
            direccion_luz = vector_hacia_luz.producto_escalar(1.0 / distancia_luz)
            n_punto_l = normal_unitaria.producto_punto(direccion_luz)
            if n_punto_l <= 0.0:
                continue
            if not self.esta_en_sombra(punto, direccion_luz, distancia_luz):
                factor_luz += luz.intensidad * n_punto_l
        color_resultado = color.producto_escalar(factor_luz)
        return self.limitar_color(color_resultado)