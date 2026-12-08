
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
        'archivo',
        help = 'Archivo JSON que contiene la escena')
    parser.add_argument(
        'salida',
        help = 'Nombre del archivo PPM que se generará'
    )
    parser.add_argument(
        '--trabajadores', type=int, default=1, help="Trabajadores para renderizar")
    parser.add_argument(
        '--muestras', type=int, default=1, help="Subdivisiones por lado para multimuestreo en cuadrícula regular (N x N rayos por píxel)",)

    args = parser.parse_args()

    if args.archivo is None:
        parser.error("Debe de indicarse un archivo")

    if args.trabajadores < 1:
        parser.error("--trabajadores debe ser mayor o igual a 1")

    if args.muestras < 1:
        parser.error("--muestras debe ser mayor o igual a 1")

    ruta = Path(args.archivo) 

    if not ruta.exists():
        print("No existe")
        sys.exit(1)

    if ruta.suffix.lower() != ".json": 
        print("No es JSON")
        sys.exit(1)

    salida = Path(args.salida)

    if salida.suffix.lower() != ".ppm":
        parser.error("El archivo de salida debe tener extensión .ppm")

    if not ruta.is_file():
        parser.error("La ruta indicada no corresponde a un archivo")        

    #hay que construir la escena
    try:
        datos = cargar_escena(str(ruta))
    except ErrorEscena as e:
        print(f"Error en la escena: {e}", file=sys.stderr)
        sys.exit(1)

    img = datos["imagen"]
    cam = datos["camara"]
    ilum = datos["iluminador"]

    #crear el renderizador y generar los pixeles
    motor = render(
        imag=img,
        cam=cam,
        ilum=ilum,
        trabajadores=args.trabajadores,
        muestras=args.muestras,
    )
    pixeles = motor.render()

    #crear el ppm 
    salida = Path(args.salida)
    escribir_ppm(str(salida), img.ancho, img.altura, pixeles)
    print(f"Imagen guardada en {salida}")    

if __name__ == "__main__":
    main()