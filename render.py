from camara import camara
from camara import imagen
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from vectores import vectores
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
"""Lo que hace getattr es buscar el metodo del objeto, si no lo tiene, devuelve None, y
lo que hace callable revisa si lo que se obtuvo se puede ejecutar como metodo o funcion, si no existe o no es
ejecutable, el not callable da True y lanza el error"""

def _validar_muestras(muestras):
    if isinstance(muestras, bool):
        raise TypeError("Las muestras deben ser de tipo numerico")
    if not isinstance(muestras, int):
        raise TypeError("Las muestras deben ser enteros")
    if muestras < 1:
        raise ValueError("La cantidad de muestras debe ser mayor o igual a 1")


class render:
    def validar_parametros(self, imag, cam, ilum):
        if imag is None or cam is None or ilum is None:
            raise ValueError("Necesitamos parametros distintos de vacio")

        if isinstance(imag.ancho, bool) or isinstance(imag.altura, bool):
            raise TypeError("La altura y ancho deben de ser validos")

        if not isinstance(imag.ancho, int) or not isinstance(imag.altura, int):
            raise TypeError("La altura y ancho deben ser enteros")

        if imag.ancho < 1 or imag.altura < 1:
            raise ValueError("La altura y ancho debe de ser al menos 1")

        if not callable(getattr(cam, "calcular_viewport", None)):
            raise TypeError("La camara debe tener un metodo calcular_viewport valido")
        
        _validar_camara(cam)        
        _validar_iluminador(ilum)


    def __init__(self, imag, cam, ilum , trabajadores=1, muestras=1):
        if isinstance(trabajadores, bool):
            raise TypeError("Los trabajadores deben ser de tipo numerico")

        if not isinstance(trabajadores, int):
            raise TypeError("Los trabajadores deben ser enteros")
        
        if trabajadores < 1:
            raise ValueError("La cantidad de trabajadores debe ser valida")

        _validar_muestras(muestras)
        self.validar_parametros(imag, cam, ilum)
        self.imagen = imag
        self.camara = cam
        self.iluminador = ilum
        self.trabajadores = trabajadores
        self.muestras = muestras

    def render(self):
        self.validar_parametros(self.imagen, self.camara, self.iluminador)
        self.camara.calcular_viewport(self.imagen)#calcular las dimensiones del viewport

        filas = [] #guardar el recorrido de los pixeles por fila
        if self.trabajadores == 1: #recorrido secuencial
            for y in range(self.imagen.altura): #range ya va de 0 a n-1
                filas.append(renderizar_fila(y, self.imagen.ancho, self.camara, self.iluminador, self.muestras)) 
                #añadir al final la lista las filas renderizadas, en el indice y, hasta las columnas de la imagen
                #y necesitamos la camara porque sabe las posiciones de los pixeles
        else:
            max_trabajadores = min(self.trabajadores, self.imagen.altura)#escogemos el minimo entre el num de trabajadores o la cant de filas de la imagen
            ind_y = range(self.imagen.altura) #obtenemos los indices de las filas en secuencia
            tarea = partial(
                renderizar_fila,
                ancho= self.imagen.ancho,
                camara = self.camara,
                iluminador = self.iluminador,
                muestras = self.muestras,
            )
            
            with ProcessPoolExecutor(max_workers=max_trabajadores) as executor:
            #crea el pool con tantos procesos como max_trabajadores y lo pone en executor, con el with, cierra y limpia procesos cuando terminan las filas o si hay un error
                filas = list(executor.map(tarea, ind_y))
        return [color for fila in filas for color in fila] #se aplana filas en una sola lista 


#recorrer una sola fila, barriendo las columnas, esto sabe como construir una fila
def renderizar_fila(ind_fila, ancho, camara, iluminador, muestras=1):
    if isinstance(ind_fila, bool) or isinstance(ancho, bool):
        raise TypeError("Valores inválidos para *y* o para el numero de columnas de la fila")

    if not isinstance(ind_fila, int) or not isinstance(ancho, int):
        raise TypeError("La fila y y el ancho deben ser enteros")

    if ind_fila < 0:
        raise ValueError("El indice de fila debe ser mayor o igual a 0")

    if ancho < 1:
        raise ValueError("El ancho debe ser mayor o igual a 1")
    
    _validar_muestras(muestras)
    _validar_camara(camara)
    _validar_iluminador(iluminador)

    fila = []
    if muestras == 1:
        for x in range(ancho):
            rayo_camara = camara.obtener_rayo(x,ind_fila) #genera el rayo del pixel
            color_pixel = iluminador.trazar_rayo(rayo_camara) #calcula el color
            fila.append(color_pixel)
        return fila 

    desplazamientos = [(i + 0.5) / muestras - 0.5 for i in range(muestras)]
    inverso_total = 1.0 / (muestras * muestras)

    for x in range(ancho):
        color_acum = vectores(0.0, 0.0, 0.0)
        for desp_y in desplazamientos:
            for desp_x in desplazamientos:
                rayo_camara = camara.obtener_rayo(
                    x,
                    ind_fila,
                    offset_x=desp_x,
                    offset_y=desp_y,
                )
                color_muestra = iluminador.trazar_rayo(rayo_camara)
                color_acum = color_acum.suma_vectores(color_muestra)
        fila.append(color_acum.producto_escalar(inverso_total))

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