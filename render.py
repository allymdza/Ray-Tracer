from camara import camara
from camara import imagen
import ppm

class render:

    def __init__(self, imag, cam, trabajadores=1):
        if isinstance(trabajadores, bool):
            raise TypeError("Los trabajadores deben ser de tipo numerico")

        if not isinstance(trabajadores, int):
            raise TypeError("Los trabajadores deben ser enteros")
        
        if trabajadores < 1:
            raise ValueError("La cantidad de trabajadores debe ser valida")

        self.imagen = imag
        self.camara = cam
        self.trabajadores = trabajadores

    def render(self):
        self.camara.calcular_viewport(self.imagen)#calcular las dimensiones del viewport

        filas = [] #guardar el recorrido de los pixeles por fila
        for y in range(0, self.imagen.altura): #range ya va de 0  a n-1
            columnas = [] #guardar las columnas conforme avanzamos en las filas
            for x in range(0, self.imagen.ancho):
                posicion = self.camara.posicion_pixel(x, y)
                columnas.append(posicion) #añadir al final la columna
            filas.append(columnas) #añadir al final la fila

        return filas    

