from vectores import vectores
from math import isfinite


class cubo:

    def __init__(self, centro, lado, color=None, reflectividad=0.0):
        if not isinstance(centro, vectores) or not isinstance(lado, (float, int)) or isinstance(lado, bool):
            raise TypeError("El cubo se compone de un vector centro y un lado numerico")

        if not isfinite(lado) or lado <= 0:
            raise ValueError("El lado debe ser un numero finito positivo")

        if color is not None and not isinstance(color, vectores):
            raise TypeError("El color debe ser un vector")

        if isinstance(reflectividad, bool) or not isinstance(reflectividad, (int, float)):
            raise TypeError("La reflectividad debe ser un numero")

        if not isfinite(reflectividad) or reflectividad < 0 or reflectividad > 1:
            raise ValueError("La reflectividad debe estar entre 0 y 1")

        self.centro = centro
        self.lado = float(lado)
        self.color = color if color is not None else vectores(1.0, 1.0, 1.0)
        self.reflectividad = float(reflectividad)

        mitad = self.lado / 2.0
        self.min_x = centro.x - mitad
        self.max_x = centro.x + mitad
        self.min_y = centro.y - mitad
        self.max_y = centro.y + mitad
        self.min_z = centro.z - mitad
        self.max_z = centro.z + mitad

    def intersecciona(self, rayo, hit_info, tmin=0.001, tmax=float("inf")):
        t_entrada = float("-inf")
        t_salida = float("inf")
        normal_entrada = None
        normal_salida = None

        ejes = (
            (rayo.origen.x, rayo.direccion.x, self.min_x, self.max_x, 0),
            (rayo.origen.y, rayo.direccion.y, self.min_y, self.max_y, 1),
            (rayo.origen.z, rayo.direccion.z, self.min_z, self.max_z, 2),
        )

        for origen, direccion, minimo, maximo, eje in ejes:
            if abs(direccion) < 1e-12:
                if origen < minimo or origen > maximo:
                    return False
                continue

            inv_d = 1.0 / direccion
            t1 = (minimo - origen) * inv_d
            t2 = (maximo - origen) * inv_d

            if t1 <= t2:
                t_cerca, t_lejos = t1, t2
                signo_cerca, signo_lejos = -1.0, 1.0
            else:
                t_cerca, t_lejos = t2, t1
                signo_cerca, signo_lejos = 1.0, -1.0

            if t_cerca > t_entrada:
                t_entrada = t_cerca
                normal_entrada = (eje, signo_cerca)

            if t_lejos < t_salida:
                t_salida = t_lejos
                normal_salida = (eje, signo_lejos)

            if t_entrada > t_salida:
                return False

        if normal_entrada is None:
            return False

        if tmin <= t_entrada <= tmax:
            t = t_entrada
            eje, signo = normal_entrada
        elif tmin <= t_salida <= tmax:
            t = t_salida
            eje, signo = normal_salida
        else:
            return False

        if eje == 0:
            normal = vectores(signo, 0.0, 0.0)
        elif eje == 1:
            normal = vectores(0.0, signo, 0.0)
        else:
            normal = vectores(0.0, 0.0, signo)

        hit_info.t = t
        hit_info.punto = rayo.parametrica(t)
        hit_info.normal = normal
        hit_info.color = self.color
        hit_info.reflectividad = self.reflectividad

        return True