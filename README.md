# Ray Tracer en Python

Proyecto final de Ray Tracer desarrollado en Python utilizando la biblioteca estándar y `pytest`.

## Integrantes
- Guadalupe Balanzar Ruth Sarai
- Campos Mendoza Alondra
- Mendoza Aragón Edith Alejandra
- Correa Merino Fernanda
- Pérez Hernández Francisco Gadiel 	
- Mondragón Ceballos Evelyn Vianey

## Lenguaje y requisitos
- **Lenguaje:** Python 3.x 
- **Pruebas:** `pytest`.

## Ejecución
Python es un lenguaje interpretado, por lo que no requiere compilación previa.

```bash
# Crear y activar entorno virtual 
python3 -m venv .venv
source .venv/bin/activate

# Ejecutar el programa 
python3 main.py escena.json salida.ppm -- trabajadores n
    con n el número de trabajadores
```

## Pruebas
```bash
#Ejecutar la suite de pruebas unitarias
python3 -m pytest Tests
```

## Escenas
| Escena | Imagen |
|---|---|
| escena_rendimiento.json | ![](escena1.png) |
| escena_rendimiento2.json | ![](escena2.png) |
| escena_rendimiento3.json | ![](escena3.png) |
| escena_fin.json | ![](demo_4.png) |
| escena_bob.json | ![](escena_bob.png) |


## Reporte de rendimiento (sin extras)

- **Equipo / CPU:** AMD Ryzen 5 7535HS with Radeon Graphics, 12 núcleos lógicos
- **Escena:** `escena_rendimiento.json`, 6 objetos: 4 esferas y 2 planos, resolución `400x225`

| Trabajadores ($N$) | Ejecución 1 (s) | Ejecución 2 (s) | Ejecución 3 (s) | Promedio $T_N$ (s) | *Speedup* ($T_1 / T_N$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | 3.064 | 3.071 | 3.011 | 3.049 | 1.00x |
| 2 | 2.029 | 1.991 | 1.990 | 2.003 | 1.52x |
| 4 | 1.164 | 1.159 | 1.156 | 1.160 | 2.63x |
| 8 | 0.846 | 0.840 | 0.854 | 0.847 | 3.60x |

### Análisis con la ley de Amdahl
La ley de Amdahl establece que el *speedup* teórico máximo al paralelizar una fracción $p$ de un programa con $N$ trabajadores está acotado por:

$$S(N) = \frac{1}{(1 - p) + \frac{p}{N}}$$

**¿Por qué el speedup no es igual al número de trabajadores?**

En nuestro caso, la parte del programa que es paralelizable es el cálculo de las filas de píxeles en la función `renderizar_fila` con `ProcessPoolExecutor`. Lo demás como cargar y validar el JSON de la escena, construir la cámara-luces-objetos, aplanar las filas y escribir el archivo `.ppm` es secuencial.
La herramienta `ProcessPoolExecutor` hace que python cree procesos separados en donde cada uno de estos se importa módulos solo para ese proceso, permite enviar y recibir datos entre los mismos y coordina tareas.  Esto se ve reflejado en el tiempo total de reloj (el tiempo desde que empieza el comando/script hasta que termina), pues, al tomar este tiempo obtuvimos que con `8` trabajadores baja a `0.847s`. Pero, la suma de tiempo de CPU (tiempo de cómputo en el código Python y librerías, si hay n procesos trabajando se suman los segundos que estuvo cada uno en CPU), pasa de `3.01s` con `1` trabajador a `5.42s` con `8` trabajadores. El tiempo total disminuye porque las filas de píxeles se calculan en paralelo en varios núcleos al mismo tiempo, en lugar de calcularse una tras otra en un único núcleo, mientras que, el tiempo de CPU (user) aumenta, pues, suma el tiempo que le tomó a cada proceso terminar en la CPU (el proceso principal + los procesos de los trabajadores) y el tener varios trabajadores implica trabajo extra como importar los módulos, enviar datos entre procesos y coordinación. Varios núcleos trabajando en paralelo acortan el tiempo total y el costo de usar multiproceso es que la suma del trabajo de todos los procesos sea mayor.

Aunque aumentáramos el número de trabajadores, el *speedup* deja de crecer linealmente y se acerca a un límite (cuello de botella), ya que la parte secuencial $(1 - p)$ y el costo de coordinación impiden alcanzar un *speedup* igual a $N$.
