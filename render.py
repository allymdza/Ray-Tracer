from camara import camara
from camara import imagen
from concurrent.futures import ProcessPoolExecutor
#concurrent.futures es una biblioteca que permite ejecutar tareas en paralelo, y ProcessPollExecutor
#crea pools, que son como grupos de trabajadores, es decir, procesos independientes; cada trabajador 
#tiene su propio intérprete y su propia memoria, en Python existe algo llamado Global Interpreter Lock)
#que impide que varios hilos de un mismo proceso ejecuten código Python puro en paralelo al mismo tiempo, 
#y esto digamos, se "evade" con la funcion que importamos.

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
        if self.trabajadores == 1: #recorrido secuencial
            for y in range(self.imagen.altura): #range ya va de 0 a n-1
                filas.append(renderizar_fila(y, self.imagen.ancho, self.camara)) 
                #añadir al final la lista las filas renderizadas, en el indice y, hasta las columnas de la imagen
                #y necesitamos la camara porque sabe las posiciones de los pixeles
        else:
            # Aquí va ProcessPoolExecutor cuando self.trabajadores > 1
        
        return filas


#recorrer una sola fila, barriendo las columnas, esto sabe como construir una fila
def renderizar_fila(ind_fila, ancho, camara):
    if isinstance(ind_fila, bool) or isinstance(ancho, bool):
        raise TypeError("Valores inválidos para *y* o para el numero de columnas de la fila")

    if not isinstance(ind_fila, int) or not isinstance(ancho, int):
        raise TypeError("La fila y y el ancho deben ser enteros")

    if ind_fila < 0:
        raise ValueError("El indice de fila debe ser mayor o igual a 0")

    if ancho < 1:
        raise ValueError("El ancho debe ser mayor o igual a 1")
    
    #aseguramos que la camara exista y que pueda calcular la posicion de los pixeles
    if camara is None or not callable(getattr(camara, "posicion_pixel", None)):
        raise ValueError("La camara debe tener un metodo posicion_pixel valido")

    """Lo que hace getattr es buscar el metodo del objeto, si no lo tiene, devuelve None, y
    lo que hace callable revisa si lo que se obtuvo se puede ejecutar como metodo o funcion, si no existe o no es
    ejecutable, el not callable da True y lanza el error"""

    fila = []
    for x in range(ancho):
        pos = camara.posicion_pixel(x, ind_fila)
        fila.append(pos)
    return fila    