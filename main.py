
import argparse
import sys 
from pathlib import Path
from escena import ErrorEscena, cargar_escena
from ppm import escribir_ppm
from render import render

def main():
    
    parser = argparse.ArgumentParser(
        description ="Lee una escena, la renderiza y crea una imagen ppm")
    parser.add_argument(
        'archivo', nargs= "?", help='Nombre de archivo Json donde se lee la escena')
    parser.add_argument(
        '--trabajadores', type=int, default=1, help="Trabajadores para renderizar")

    args = parser.parse_args()

    if args.archivo is None:
        parser.error("Debe de indicarse un archivo")

    if args.trabajadores < 1:
        parser.error("--trabajadores debe ser mayor o igual a 1")

    ruta = Path(args.archivo) 

    if not ruta.exists():
        print("No exite")
        sys.exit(1)

    if ruta.suffix.lower() != ".json": 
        print("No es JSON")
        sys.exit(1)

    #hay que construir la escena
    try:
        datos = cargar_escena(str(ruta))
    except ErrorEscena as e:
        print(f"Error en la escena: {e}", file=sys.stderr)
        sys.exit(1)

    img = datos["imagen"]
    cam = datos["camara"]
    ilum = datos["iluminador"]

    #primero hay que crear los rayos, luego ver si tiene inntersecciones,
    #calcular la iluminacion de cada pixel y hacer el renderizado
    motor = render(
        imag=img,
        cam=cam,
        ilum=ilum,
        trabajadores=args.trabajadores,
    )
    pixeles = motor.render()

    #crear el ppm con el nombre del json
    salida = ruta.with_suffix(".ppm")
    escribir_ppm(str(salida), img.ancho, img.altura, pixeles)
    print(f"Imagen guardada en {salida}")    

if __name__ == "__main__":
    main()