from vectores import vectores
from math import sqrt, isfinite


class esfera:

    def __init__(self, centro, radio, color=None, reflectividad=0.0):
        if not isinstance(centro, vectores) or not isinstance(radio, (float, int)) or isinstance(radio, bool):
            raise TypeError("La esfera se compone de un vector y un radio numerico")

        if radio < 0:
            raise ValueError("El radio debe de ser positivo")

        if isinstance(reflectividad, bool) or not isinstance(reflectividad, (int, float)):
            raise TypeError("La reflectividad debe ser un numero")

        if not isfinite(reflectividad) or reflectividad < 0 or reflectividad > 1:
            raise ValueError("La reflectividad debe estar entre 0 y 1")

        self.centro = centro
        self.radio = radio
        self.color = color if color is not None else vectores(1.0, 1.0, 1.0)
        self.reflectividad = float(reflectividad)

    def intersecciona(self, rayo, hit_info, tmin = 0.001, tmax= float("inf")):
        oc = self.centro.resta_vectores(rayo.origen) #vector distancia desde el origen del rayo al centro de la esfera

        """a,b,c con base a la formual general para t con t^2d•d - 2td•(C-Q)+(C-Q)•(C-Q)-r^2 = 0
        La formula sale de (C-P)•(C-P)=r^2 (la formula para ver si un vector pasa por la esfera) 
        usando P(T) = Q + td (el rayo) como nuestro vector de interes"""
        
        a = rayo.direccion.producto_punto(rayo.direccion)
        b = rayo.direccion.producto_punto(oc) * -2.00
        c = oc.producto_punto(oc) - (self.radio * self.radio) 
        discriminante = (b * b) - (4*a*c)

        if discriminante < 0:  #si esto pasa el rayo nunca toca la esfera
            return False

        raiz = sqrt(discriminante)

        t = (-b - raiz) / (2.00 * a)  #primera solucion: la entrada 
        if t < tmin or tmax < t: #si se pasa del limite
            t = (-b + raiz) / (2.00 * a) #vemos la segunda solucion: la salida. (puede pasar que el rayo solo salga y no entre a la esfera. cuando raiz = 0 sirve como doble comprobacion) 
            if t < tmin or tmax < t: #si se pasa del limite
                return False

        punto = rayo.parametrica(t)
        normal = punto.resta_vectores(self.centro).normalizar_vector()

        hit_info.t = t
        hit_info.punto = punto
        hit_info.normal = normal
        hit_info.color = self.color
        hit_info.reflectividad = self.reflectividad

        return True