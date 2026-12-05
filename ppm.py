from vectores import vectores
import math
from collections.abc import Sequence
from pathlib import Path

def validar_color(valor):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise TypeError("Cada componente de color debe ser un número (int o float), no bool")
    if not math.isfinite(valor):
        raise ValueError("Cada componente de color debe ser un número finito")
    return float(valor)

def colores_int(color):
    if not isinstance(color, vectores):
        raise TypeError("El color debe de ser válido")

    rojo = validar_color(color.x)
    verde = validar_color(color.y)
    azul = validar_color(color.z)

    rojo = min(1.0, max(0.0, rojo))
    verde = min(1.0, max(0.0, verde))
    azul = min(1.0, max(0.0, azul))

    rojo = round(rojo * 255)
    verde = round(verde * 255)
    azul = round(azul * 255)

    return rojo, verde, azul

def escribir_ppm(nombre_archivo, ancho, alto, pixeles):
    if not isinstance(nombre_archivo, (str, Path)) or not str(nombre_archivo).strip(): #para que sea una cadena valida y no vacia
        raise TypeError("El nombre del archivo debe de ser válido")
    
    if isinstance(ancho, bool) or isinstance(alto, bool):
        raise TypeError("Necesitamos valores validos para el ancho y alto")

    if not isinstance(ancho, int) or not isinstance(alto, int):
        raise TypeError("Necesitamos valores validos para el ancho y alto")

    if ancho <= 0 or alto <= 0:
        raise ValueError("Necesitamos medidas válidas para ancho y alto")

    if not isinstance(pixeles, Sequence) or isinstance(pixeles, (str, bytes)):#para asegurarnos de que los pixeles sean una secuencia valida de pixeles
        raise TypeError("Secuencia inválida de pixeles")

    tamanio = ancho * alto 

    if len(pixeles) != tamanio:
        raise ValueError("No coinciden los valores")
    with open(nombre_archivo, "w", encoding="utf-8") as f: #codificacion para evitar fallas, pues asi ya no depende del sistema
        """Lo que hace este with open, es abrir (o crear) el archivo de destino con permiso de escritura ("w"), y lo codifica en 
        utf-8, pues asi no dependera de la configuracion del sistema operativo y mantener la misma codificacion de caracteres
        """
        f.write("P3\n")
        f.write(f"{ancho} {alto}\n")
        f.write("255\n")
        for color in pixeles:
            r, g ,b = colores_int(color)
            f.write(f"{r} {g} {b}\n")

