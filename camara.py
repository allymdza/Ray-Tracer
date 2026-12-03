import math
from vectores import vectores
from rayo import rayo


class imagen:

    def __init__(self, altura, ancho):
        if isinstance(altura, bool) or isinstance(ancho, bool) or not isinstance(altura, int) or not isinstance(ancho, int):
            raise TypeError("Las dimensiones de la imagen deben ser enteros")
        if altura < 1 or ancho < 1:
            raise ValueError("No se puede generar la imagen")
        self.altura = altura
        self.ancho = ancho


class camara:

    def __init__(self, posicion, mirar_a, fov):
        if not isinstance(posicion, vectores) or not isinstance(mirar_a, vectores):
            raise TypeError("La posición y el punto mirar_a deben ser vectores")
        if isinstance(fov, bool) or not isinstance(fov, (int, float)):
            raise TypeError("El fov debe ser un número")
        if fov <= 0 or fov >= 180:
            raise ValueError("El fov debe estar entre 0 y 180 grados")
        if posicion == mirar_a:
            raise ValueError("La posición de la cámara y mirar_a no pueden ser iguales")

        self.posicion = posicion
        self.mirar_a = mirar_a
        self.fov = fov
        self.vup = vectores(0, 1, 0)

        self.viewport_delta_vertical = None
        self.viewport_delta_horizontal = None
        self.pixel_centro = None  # punto de partida
        self.ancho = None
        self.altura = None

    def calcular_viewport(self, img):
        if not isinstance(img, imagen):
            raise TypeError("Se esperaba un objeto de tipo imagen")

        self.ancho = img.ancho
        self.altura = img.altura

        # convirtiendo camara al origen
        w = self.posicion.resta_vectores(self.mirar_a).normalizar_vector()  # atras, eje z. objeto -> camara
        u = self.vup.producto_cruz(w).normalizar_vector()  # ortogonal con w, derecha, eje x
        v = w.producto_cruz(u)  # arriba, eje y

        # dimensiones del viewport
        distancia = self.posicion.resta_vectores(self.mirar_a).norma_vector()
        rad = math.radians(self.fov)
        t = math.tan(rad / 2)  # solo una mitad para trig
        viewport_ancho = 2.0 * distancia * t  # trigonometria
        viewport_altura = viewport_ancho * (img.altura / img.ancho)

        # construir. de izq a der, de arriba a abajo por ppm
        viewport_vertical = v.producto_escalar(-viewport_altura)  # para empezar arriba
        viewport_horizontal = u.producto_escalar(viewport_ancho)

        # para moverse pixel a pixel, tamaño del pixel
        self.viewport_delta_vertical = viewport_vertical.producto_escalar(1.0 / img.altura)
        self.viewport_delta_horizontal = viewport_horizontal.producto_escalar(1.0 / img.ancho)

        # movernos al primer pixel (esquina izquierda sup pues es ppm)
        viewport_centro = self.posicion.resta_vectores(w.producto_escalar(distancia))
        viewport_mover_izq = viewport_centro.resta_vectores(viewport_horizontal.producto_escalar(1.0 / 2.0))
        viewport_mover_arriba = viewport_mover_izq.resta_vectores(viewport_vertical.producto_escalar(1.0 / 2.0))

        # centro de pixel
        movimiento_deltas = self.viewport_delta_vertical.suma_vectores(self.viewport_delta_horizontal).producto_escalar(0.5)
        self.pixel_centro = viewport_mover_arriba.suma_vectores(movimiento_deltas)  # centro del primer pixel

    def posicion_pixel(self, x, y):
        if self.pixel_centro is None or self.viewport_delta_vertical is None or self.viewport_delta_horizontal is None:
            raise ValueError("Primero hay que obtener las dimensiones del viewport")

        if isinstance(x, bool) or isinstance(y, bool):
            raise TypeError("Las dimensiones del pixel deben ser enteros")

        if not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("Las dimensiones deben ser enteros")

        if x < 0 or y < 0:
            raise ValueError("Las dimensiones del pixel deben ser validas")

        cuadricula_horizontal = self.viewport_delta_horizontal.producto_escalar(x)
        cuadricula_vertical = self.viewport_delta_vertical.producto_escalar(y)

        ubicacion_pixel = self.pixel_centro.suma_vectores(cuadricula_horizontal).suma_vectores(cuadricula_vertical)

        return ubicacion_pixel

    def obtener_rayo(self, x, y, offset_x=0.0, offset_y=0.0):
        if self.pixel_centro is None:
            raise RuntimeError("Debe llamar a calcular_viewport antes de obtener rayos")
        if isinstance(x, bool) or isinstance(y, bool) or not isinstance(x, int) or not isinstance(y, int):
            raise TypeError("Las coordenadas del píxel deben ser enteros")
        if x < 0 or x >= self.ancho or y < 0 or y >= self.altura:
            raise ValueError("Coordenadas de píxel fuera de los límites de la imagen")
        if (
            isinstance(offset_x, bool) or isinstance(offset_y, bool)
            or not isinstance(offset_x, (int, float)) or not isinstance(offset_y, (int, float))
        ):
            raise TypeError("Los desplazamientos sub-píxel deben ser numéricos")

        desplazamiento_x = self.viewport_delta_horizontal.producto_escalar(x + offset_x)
        desplazamiento_y = self.viewport_delta_vertical.producto_escalar(y + offset_y)
        punto_pixel = (
            self.pixel_centro
            .suma_vectores(desplazamiento_x)
            .suma_vectores(desplazamiento_y)
        )

        direccion = punto_pixel.resta_vectores(self.posicion)
        return rayo(self.posicion, direccion)