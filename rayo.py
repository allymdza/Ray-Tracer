from vectores import vectores

class rayo: 

    def __init__(self, origen, direccion):
        if not isinstance(origen, vectores) or not isinstance(direccion, vectores):
            raise TypeError("El rayo debe componerse por vectores")
        
        self.origen = origen
        self.direccion = direccion.normalizar_vector() 

    def parametrica(self, t):
        if isinstance(t, bool) or not isinstance(t, (float, int)):
            raise TypeError("Necesitamos un escalar")
        return self.origen.suma_vectores(self.direccion.producto_escalar(t))