from math import isfinite
from vectores import vectores


class plano:

    def __init__(self, punto, normal, color=None, reflectividad=0.0):
        if not isinstance(punto, vectores) or not isinstance(normal, vectores):
            raise TypeError("El plano debe componerse por vectores")

        if isinstance(reflectividad, bool) or not isinstance(reflectividad, (int, float)):
            raise TypeError("La reflectividad debe ser un numero")

        if not isfinite(reflectividad) or reflectividad < 0 or reflectividad > 1:
            raise ValueError("La reflectividad debe estar entre 0 y 1")

        self.punto = punto
        self.normal = normal.normalizar_vector()
        self.color = color if color is not None else vectores(1.0, 1.0, 1.0)
        self.reflectividad = float(reflectividad)

    def intersecciona(self, rayo, hit_info, tmin = 0.001, tmax= float("inf")):
        denom = rayo.direccion.producto_punto(self.normal) #si el rayo toca la normal (el producto punto es 0), es perpendicular al plano. no se tocan el rayo y plano
        
        if abs(denom) < (1e-8): #usamos abs para que no importe la direccion y un numero muy pequeño en vez de cero para prevenir los probelmas con el 0 y los decimales
            return False 

        """Dado la normal(A,B,C) y un vector en el plano (x,y,x) la formula de un plano Ax + By + Cz + D = 0 
        la podemos ver como n•v = D (nace de n•v = 0 pues son perpendiculares, D sigue siendo una const)
        Como el vector que nos interesa es el rayo sustituimos (con la parametrica) tal que n•(Q + td) = D.
        Despejamos para encontrar t y quedamos con t = D-n•Q/n•d"""

        """veamos que nos falta D. Tomamos el punto que sabemos esta en el plano tal que D = punto • normal"""

        D = self.punto.producto_punto(self.normal)
        t = (D - self.normal.producto_punto(rayo.origen)) / denom

        if t < tmin or tmax < t:
            return False

        hit_info.t = t
        hit_info.punto = rayo.parametrica(t)
        hit_info.normal = self.normal
        hit_info.color = self.color
        hit_info.reflectividad = self.reflectividad

        return True