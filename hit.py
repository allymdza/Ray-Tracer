from vectores import vectores
from rayo import rayo as Rayo
from collections.abc import Iterable


class hit_info:
    # Guarda la informacion del punto más cercano al rayo (el que se colorea)

    def __init__(self):
        self.punto = vectores(0, 0, 0)
        self.t = 0.0
        self.normal = None
        self.color = None
        self.reflectividad = 0.0


class hit_lista:
 # Mira una lista de todas las figuras que toca el rayo y selecciona al que el rayo toca primero (el que se colorea)

    def __init__(self, figuras = None):
        #hay que validar que la lista sea iterable y con los elementos que necesitamos
        self.figuras = []
        if figuras is not None:
            if not isinstance(figuras, Iterable) or isinstance(figuras, (str, bytes)):
                raise TypeError("figuras debe ser una colección iterable de objetos")
            for obj in figuras:
                self.agregar(obj)

    def agregar(self, obj):
        metodo = getattr(obj, "intersecciona", None) #valida que el objeto tenga intersecciona(), si no existe devuelve None 
        if not callable(metodo): #comprueba que intersecciona si sea un metodo
            raise TypeError("El objeto debe implementar un método intersecciona()")
        
        self.figuras.append(obj)

    """Recordemos que si t < 0 el punto de impacto esta hacia atras, si t = 0 esta en el mismo punto
    tmin > 0.001 para que se pueda dar distancias cortas, pero no 0 tmax(infinito), porque para ahi va 
    el rayo que no choca con nada/dan al fondo"""

    def primer_hit(self, rayo, info_hit, tmin = 0.001, tmax = float("inf")):
        if not isinstance(rayo, Rayo):
            raise TypeError("Debe ser un rayo válido")

        if info_hit is None:
            info_hit = hit_info() #para que siempre tengamos donde guardar el impacto
        elif not isinstance(info_hit, hit_info):
            raise TypeError("info_hit debe ser una instancia de hit_info o None")    
 
        info_temporal = hit_info()
        toca_algo = False
        mas_cercano = tmax #todavia no checamos nada

        for obj in self.figuras:
            info_temporal.reflectividad = 0.0
            if obj.intersecciona(rayo, info_temporal, tmin, mas_cercano):
                toca_algo = True
                mas_cercano = info_temporal.t
                info_hit.punto = info_temporal.punto
                info_hit.t = info_temporal.t
                info_hit.normal = info_temporal.normal
                info_hit.color = info_temporal.color
                info_hit.reflectividad = info_temporal.reflectividad

        return toca_algo #si es falso el rayo va hasta el fondo