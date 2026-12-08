import json
from vectores import vectores
from Figuras.plano import plano
from Figuras.esfera import esfera
from Figuras.cubo import cubo
from camara import imagen
from camara import camara
from iluminacion import luz_puntual
from iluminacion import iluminador
from hit import hit_lista
import math

class ErrorEscena(Exception):
    pass

def leer_escena(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError as e:
        raise ErrorEscena("el archivo no existe") from e
    except json.JSONDecodeError as e:
        raise ErrorEscena("el JSON esta mal escrito") from e
    except IsADirectoryError as e:
        raise ErrorEscena("la ruta es una carpeta") from e
    except PermissionError as e:
        raise ErrorEscena("el archivo no cuenta con permisos suficientes") from e
    except UnicodeDecodeError as e:
        raise ErrorEscena("no se puede leer este archivo") from e
    except OSError as e:
        raise ErrorEscena("ocurrio un error al leer el archivo") from e
    return datos

def estructura_valida(datos):
    obligatorios = ["imagen", "camara", "fondo", "luz_ambiental", "luces", "objetos"]
    validar_campos(datos, obligatorios)
    
def numero_positivo(num):
    if not isinstance(num, (int, float)) or isinstance(num, bool):
        raise ErrorEscena("no es un numero")
    if not math.isfinite(num):
        raise ErrorEscena("el numero no es finito")
    if num <= 0:
        raise ErrorEscena("el numero no puede ser negativo ni 0")

def numero_no_negativo(num):
    if not isinstance(num, (int, float)) or isinstance(num, bool):
        raise ErrorEscena("no es un numero")
    if not math.isfinite(num):
        raise ErrorEscena("el numero no es finito")
    if num < 0:
        raise ErrorEscena("el numero debe ser positivo o igual a 0")

def validar_tripleta(valores):
    if not isinstance(valores, list):
        raise ErrorEscena("debe ser una lista")
    if len(valores) != 3:
        raise ErrorEscena("no contiene los tres valores necesarios")
    for valor in valores:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise ErrorEscena("no es un numero")
        if not math.isfinite(valor):
            raise ErrorEscena("un numero no es finito")

def validar_color(c):
    validar_tripleta(c)
    for valor in c:
        if valor < 0 or valor > 1:
            raise ErrorEscena("se encuentra fuera de los valores")

def validar_campos(diccionario, obligatorios):
    if not isinstance(diccionario, dict):
        raise ErrorEscena("no es diccionario")    
    for campo in obligatorios:
        if campo not in diccionario:
             raise ErrorEscena("no cuenta con los campos obligatorios")

def validar_imagen(seccion):
    oblig = ["ancho", "alto"]
    validar_campos(seccion, oblig)
    ancho = seccion["ancho"]
    alto = seccion["alto"]
    numero_positivo(ancho)
    numero_positivo(alto)
    if not isinstance(ancho, int) or not isinstance(alto, int):
        raise ErrorEscena("no es un numero entero")

def validar_camara(seccion):
    oblig = ["posicion", "mira_a", "fov"]
    validar_campos(seccion, oblig)
    posicion = seccion["posicion"]
    mira_a = seccion["mira_a"]
    fov = seccion["fov"]
    validar_tripleta(posicion)
    validar_tripleta(mira_a)
    if posicion == mira_a:
        raise ErrorEscena("la distancia es 0")
    numero_positivo(fov)
    if fov >= 180:
        raise ErrorEscena("fov debe ser menor a 180")

def validar_fondo(fondo):
    validar_color(fondo)

def validar_luz_ambiental(seccion):
    numero_no_negativo(seccion["luz_ambiental"])

def validar_max_rebotes(datos):
    if "max_rebotes" in datos:
        valor = datos["max_rebotes"]
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ErrorEscena("max_rebotes debe ser un numero entero")
        if valor < 0:
            raise ErrorEscena("max_rebotes no puede ser negativo")

def validar_reflectividad(objeto):
    if "reflectividad" in objeto:
        r = objeto["reflectividad"]
        if isinstance(r, bool) or not isinstance(r, (int, float)):
            raise ErrorEscena("la reflectividad no es un numero")
        if not math.isfinite(r) or r < 0 or r > 1:
            raise ErrorEscena("la reflectividad debe estar entre 0 y 1")

def validar_luces(luces):
    if not isinstance(luces, list):
        raise ErrorEscena("debe ser una lista")
    if len(luces) == 0:
        raise ErrorEscena("la lista es vacia")
    oblig = ["posicion", "intensidad"]
    for luz in luces:
        validar_campos(luz, oblig)
        validar_tripleta(luz["posicion"])
        numero_no_negativo(luz["intensidad"])

def validar_esfera(objeto):
    oblig = ["centro", "radio", "color"]
    validar_campos(objeto, oblig)
    centro = objeto["centro"]
    radio = objeto["radio"]
    color = objeto["color"]
    validar_tripleta(centro)
    numero_positivo(radio)
    validar_color(color)
    validar_reflectividad(objeto)

def validar_plano(objeto):
    oblig = ["punto", "normal", "color"]
    validar_campos(objeto, oblig)
    punto = objeto["punto"]
    normal = objeto["normal"]
    color = objeto["color"]
    validar_tripleta(punto)
    validar_tripleta(normal)
    if normal == [0,0,0]:
        raise ErrorEscena("la normal son 0")
    validar_color(color)
    validar_reflectividad(objeto)

def validar_cubo(objeto):
    oblig = ["centro", "lado", "color"]
    validar_campos(objeto, oblig)
    centro = objeto["centro"]
    lado = objeto["lado"]
    color = objeto["color"]
    validar_tripleta(centro)
    numero_positivo(lado)
    validar_color(color)
    validar_reflectividad(objeto)

def validar_objetos(objetos):
    if not isinstance(objetos, list):
        raise ErrorEscena("debe ser una lista")
    if len(objetos) == 0:
        raise ErrorEscena("la lista es vacia")
    oblig = ["tipo"]
    for objeto in objetos:
        validar_campos(objeto, oblig)
        tipo = objeto["tipo"]
        if tipo == "esfera":
            validar_esfera(objeto)
        elif tipo == "plano":
            validar_plano(objeto)
        elif tipo == "cubo":
            validar_cubo(objeto)
        else:
            raise ErrorEscena("no es un objeto valido")

def validar_escena(datos):
    estructura_valida(datos)
    validar_imagen(datos["imagen"])
    validar_camara(datos["camara"])
    validar_fondo(datos["fondo"])
    validar_luz_ambiental(datos)
    validar_max_rebotes(datos)
    validar_luces(datos["luces"])
    validar_objetos(datos["objetos"])

def a_vector(lista):
    return vectores(lista[0], lista[1], lista[2])

def construir_imagen(seccion):
    return imagen(altura = seccion["alto"], ancho = seccion["ancho"])

def construir_camara(seccion, img):
    cam = camara(a_vector(seccion["posicion"]), mirar_a = a_vector(seccion["mira_a"]), fov = seccion["fov"])
    cam.calcular_viewport(img)
    return cam

def construir_luces(luces): 
    lista_luces = []
    for luz in luces:
        lista_luces.append(luz_puntual(a_vector(luz["posicion"]), intensidad=luz["intensidad"]))
    return lista_luces

def construir_objetos(objetos):
    validar_objetos(objetos)
    escena_objetos = hit_lista()
    for objeto in objetos:
        tipo = objeto["tipo"]
        refl = objeto.get("reflectividad", 0.0)
        if tipo == "esfera":
            obj = esfera(a_vector(objeto["centro"]), radio=objeto["radio"], reflectividad=refl)
            obj.color = a_vector(objeto["color"])
        elif tipo == "plano":
            obj = plano(a_vector(objeto["punto"]), a_vector(objeto["normal"]), reflectividad=refl)
            obj.color = a_vector(objeto["color"])
        elif tipo == "cubo":
            obj = cubo(a_vector(objeto["centro"]), lado=objeto["lado"], reflectividad=refl)
            obj.color = a_vector(objeto["color"])
        escena_objetos.agregar(obj)
    return escena_objetos

def construir_escena(datos):
    validar_escena(datos)
    img = construir_imagen(datos["imagen"])
    cam = construir_camara(datos["camara"], img)
    fondo = a_vector(datos["fondo"])
    luz_ambiental = datos["luz_ambiental"]
    luces = construir_luces(datos["luces"])
    objetos = construir_objetos(datos["objetos"])
    max_rebotes = datos.get("max_rebotes", 3)
    ilum = iluminador(objetos, luces, luz_ambiental, color_fondo = fondo, max_rebotes = max_rebotes)
    return {
        "imagen": img,
        "camara": cam,
        "fondo": fondo,
        "luz_ambiental": luz_ambiental,
        "luces": luces,
        "objetos": objetos,
        "iluminador": ilum,
    }

def cargar_escena(ruta):
    datos = leer_escena(ruta)
    return construir_escena(datos)