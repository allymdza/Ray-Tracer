from camara import camara
from camara import imagen
from concurrent.futures import ProcessPoolExecutor
from functools import partial 
from iluminacion import iluminador
#concurrent.futures es una biblioteca que permite ejecutar tareas en paralelo, y ProcessPollExecutor
#crea pools, que son como grupos de trabajadores, es decir, procesos independientes; cada trabajador 
#tiene su propio intérprete y su propia memoria, en Python existe algo llamado Global Interpreter Lock)
#que impide que varios hilos de un mismo proceso ejecuten código Python puro en paralelo al mismo tiempo, 
#y esto digamos, se "evade" con la funcion que importamos.
''' 
la biblioteca functools nos proporciona la función functools.partial que crea una nueva función a 
partir de otra dejando fijados ciertos argumentos posicionales o con nombre, lo cual nos permite pasar 
dichos argumentos fijos de forma limpia y explícita a executor.map cuando se renderiza en paralelo con varios
trabajadores.
'''

def _validar_camara(cam):
    if cam is None or not callable(getattr(cam, "obtener_rayo", None)):
        raise TypeError("La cámara debe tener un método obtener_rayo válido")

def _validar_iluminador(ilum):
    if ilum is None or not callable(getattr(ilum, "trazar_rayo", None)):
        raise TypeError("El iluminador debe tener un método trazar_rayo válido")

class render:
    def validar_parametros(self, imag, cam):
        if imag is None or cam is None:
            raise ValueError("Necesitamos parametros distintos de vacio")

        if isinstance(imag.ancho, bool) or isinstance(imag.altura, bool):
            raise TypeError("La altura y ancho deben de ser validos")

        if not isinstance(imag.ancho, int) or not isinstance(imag.altura, int):
            raise TypeError("La altura y ancho deben ser enteros")

        if imag.ancho < 1 or imag.altura < 1:
            raise ValueError("La altura y ancho debe de ser al menos 1")

        if not callable(getattr(cam, "calcular_viewport", None)):
            raise TypeError("La camara debe tener un metodo calcular_viewport valido")
        
        if not callable(getattr(cam, "posicion_pixel", None)):
            raise TypeError("La camara debe tener un metodo posicion_pixel valido")



    def __init__(self, imag, cam, trabajadores=1):
        if isinstance(trabajadores, bool):
            raise TypeError("Los trabajadores deben ser de tipo numerico")

        if not isinstance(trabajadores, int):
            raise TypeError("Los trabajadores deben ser enteros")
        
        if trabajadores < 1:
            raise ValueError("La cantidad de trabajadores debe ser valida")

        self.validar_parametros(imag, cam)
        self.imagen = imag
        self.camara = cam
        self.trabajadores = trabajadores

    def render(self):
        self.validar_parametros(self.imagen, self.camara)
        self.camara.calcular_viewport(self.imagen)#calcular las dimensiones del viewport

        filas = [] #guardar el recorrido de los pixeles por fila
        if self.trabajadores == 1: #recorrido secuencial
            for y in range(self.imagen.altura): #range ya va de 0 a n-1
                filas.append(renderizar_fila(y, self.imagen.ancho, self.camara)) 
                #añadir al final la lista las filas renderizadas, en el indice y, hasta las columnas de la imagen
                #y necesitamos la camara porque sabe las posiciones de los pixeles
        else:
            max_trabajadores = min(self.trabajadores, self.imagen.altura)#escogemos el minimo entre el num de trabajadores o la cant de filas de la imagen
            ind_y = range(self.imagen.altura) #obtenemos los indices de las filas en secuencia
            anchos = [self.imagen.ancho] * self.imagen.altura #crea la lista del ancho de cada fila, repite el ancho de la imagen tantas filas tenga
            camaras = [self.camara] * self.imagen.altura #pone una ref a la camara ya configurada en cada posicion de la lista y asi cada tarea tiene su argumento camara

            with ProcessPoolExecutor(max_workers=max_trabajadores) as executor:
            #crea el pool con tantos procesos como max_trabajadores y lo pone en executor, con el with, cierra y limpia procesos cuando terminan las filas o si hay un error
                filas = list(executor.map(renderizar_fila, ind_y, anchos, camaras))
                #manda cada tripleta de ind_y, ancho y camara a un proceso disponible para que ejecute renderizar_fila, empareja elemento por elemento los iterables y 
                #reparte las tareas entre los procesos del pool, dvuelve un iterador y list espera a que terminen todas las filas y construye la lista final en orden.    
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
        raise TypeError("La camara debe tener un metodo posicion_pixel valido")

    """Lo que hace getattr es buscar el metodo del objeto, si no lo tiene, devuelve None, y
    lo que hace callable revisa si lo que se obtuvo se puede ejecutar como metodo o funcion, si no existe o no es
    ejecutable, el not callable da True y lanza el error"""

    fila = []
    for x in range(ancho):
        pos = camara.posicion_pixel(x, ind_fila)
        fila.append(pos)
    return fila  

"""
if __name__ == "__main__":
    este bloque solo se ejecuta si corremos este archivo directamente, es importante al usar ProcessPoolExecutor, 
    pues cuando python crea los procesos trabajadores,vuelve a importar este archivo, y sin esta condición cada 
    trabajador intentaría ejecutar este bloque y crear nuevos pools de procesos en cascada.
    from vectores import vectores

    img = imagen(10, 10)
    cam = camara(vectores(0, 0, 5), vectores(0, 0, 0), 90)

    r_secuencial = render(img, cam, trabajadores=1)
    r_paralelo = render(img, cam, trabajadores=2)

    filas_1 = r_secuencial.render()
    filas_2 = r_paralelo.render()

    print("¿Resultados idénticos?:", filas_1 == filas_2)
"""  