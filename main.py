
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

    ruta = Path(args.archivo) 

    if not ruta.exists():
        print("No exite")
        sys.exit(1)

    if ruta.suffix.lower() != ".json": 
        print("No es JSON")
        sys.exit(1)


if __name__ == "__main__":
    main()