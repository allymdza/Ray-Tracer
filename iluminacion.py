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
        if not isinstance(posicion, vectores):
            raise TypeError("La posición de la luz debe ser un vector")
        intensidad_val = validar_numero(intensidad, "La intensidad de la luz")
        if intensidad_val < 0:
            raise ValueError("La intensidad de la luz no puede ser negativa")
        self.posicion = posicion
        self.intensidad = intensidad_val


class iluminador:
    EPSILON = 0.001
    TOLERANCIA_CERO = 1e-8

    def __init__(self, objetos, luces, luz_ambiental, color_fondo=None, max_rebotes=3):
        if objetos is None or not callable(getattr(objetos, "primer_hit", None)):
            raise TypeError("objetos debe implementar un método primer_hit()")
        self.luces = []
        if luces is not None:
            if not isinstance(luces, Iterable) or isinstance(luces, (str, bytes)):
                raise TypeError("luces debe ser una colección iterable de luces puntuales")
            for luz in luces:
                self.agregar_luz(luz)
        luz_amb_val = validar_numero(luz_ambiental, "La luz ambiental")
        if luz_amb_val < 0:
            raise ValueError("La luz ambiental no puede ser negativa")
        if isinstance(max_rebotes, bool) or not isinstance(max_rebotes, int):
            raise TypeError("max_rebotes debe ser un entero")
        if max_rebotes < 0:
            raise ValueError("max_rebotes no puede ser negativo")
        self.objetos = objetos
        self.luz_ambiental = luz_amb_val
        self.color_fondo = (
            vectores(0.0, 0.0, 0.0)
            if color_fondo is None
            else self.limitar_color(color_fondo)
        )
        self.max_rebotes = max_rebotes

    def agregar_luz(self, luz):
        if not isinstance(luz, luz_puntual):
            raise TypeError("Cada luz debe ser una instancia de luz_puntual")
        self.luces.append(luz)

    @staticmethod
    def limitar_color(color):
        if not isinstance(color, vectores):
            raise TypeError("El color debe ser un vector")
        r = validar_numero(color.x, "La componente roja del color")
        g = validar_numero(color.y, "La componente verde del color")
        b = validar_numero(color.z, "La componente azul del color")
        return vectores(
            min(1.0, max(0.0, r)),
            min(1.0, max(0.0, g)),
            min(1.0, max(0.0, b)),
        )

    def esta_en_sombra(self, punto, direccion_luz, distancia_luz):
        if not isinstance(punto, vectores) or not isinstance(direccion_luz, vectores):
            raise TypeError("El punto y la dirección de la luz deben ser vectores")
        distancia_val = validar_numero(distancia_luz, "La distancia a la luz")
        if distancia_val < 0:
            raise ValueError("La distancia a la luz no puede ser negativa")
        tmax = distancia_val - self.EPSILON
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
        if (
            not isinstance(punto, vectores)
            or not isinstance(normal, vectores)
            or not isinstance(color, vectores)
        ):
            raise TypeError("punto, normal y color deben ser vectores")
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

    def trazar_rayo(self, rayo_primario, profundidad=None):
        if not isinstance(rayo_primario, rayo):
            raise TypeError("Debe ser un rayo válido")
        if profundidad is None:
            profundidad = self.max_rebotes
        elif isinstance(profundidad, bool) or not isinstance(profundidad, int):
            raise TypeError("La profundidad debe ser un entero")
        elif profundidad < 0:
            raise ValueError("La profundidad no puede ser negativa")

        info = hit_info()
        if not self.objetos.primer_hit(rayo_primario, info, tmin=self.EPSILON):
            return self.color_fondo

        normal = info.normal
        if rayo_primario.direccion.producto_punto(normal) > 0.0:
            normal = normal.producto_escalar(-1.0)
        color = info.color if info.color is not None else vectores(1.0, 1.0, 1.0)
        color_local = self.calcular_iluminacion(info.punto, normal, color)

        reflectividad = info.reflectividad
        if reflectividad <= 0.0 or profundidad == 0:
            return color_local

        d_unit = rayo_primario.direccion.normalizar_vector()
        n_unit = normal.normalizar_vector()
        d_punto_n = d_unit.producto_punto(n_unit)
        dir_reflejada = d_unit.resta_vectores(n_unit.producto_escalar(2.0 * d_punto_n))
        origen_reflejado = info.punto.suma_vectores(n_unit.producto_escalar(self.EPSILON))

        rayo_reflejado = rayo(origen_reflejado, dir_reflejada)
        color_reflejado = self.trazar_rayo(rayo_reflejado, profundidad - 1)

        color_final = (
            color_local.producto_escalar(1.0 - reflectividad)
            .suma_vectores(color_reflejado.producto_escalar(reflectividad))
        )
        return self.limitar_color(color_final)