# Declaración de uso de Inteligencia Artificial

**Actividad:**
Proyecto final - Ray tracer


**Integrantes:**
- Campos Mendoza Alondra
- Correa Merino Fernanda
- Guadalupe Balanzar Ruth Sarai
- Mendoza Aragón Edith Alejandra
- Mondragón Ceballos Evelyn Vianey
- Pérez Hernández Francisco Gadiel 	


**Fecha:**
7 de diciembre de 2026

> Esta declaración es obligatoria en toda tarea, práctica y en el proyecto final.
> **No da ni quita puntos**: es un reporte adicional que se revisa aparte y se
> devuelve con comentarios. **No se evalúa cuánta IA usaron**, sino si pueden
> dar cuenta de lo que entregaron.

---

## 0. ¿Se usó IA en esta actividad?

- [ ] **No.** Firmen la última sección y terminen. Con eso queda completa.
- [*] **Sí.** Contesten los cinco puntos.

---

## 1. Herramienta(s) utilizada(s)

| Herramienta | Versión o modelo, si lo saben |
|---|---|
| Gemini | 4 Hydrogen |
| Gemini | Automático |
| ChatGPT | ChatGPT6 |

> Cuenta también el autocompletado del editor (Copilot y similares). Si sólo
> fue eso, basta con decirlo en un renglón y seguir al punto 4.

---

## 2. Objetivo del uso

| Para qué la usamos | En qué parte del entregable |
|---|---|
| Para entender qué era un Ray Tracer (no tenía idea) | N/A |
| Para entender mejor la idea de viewport | camara.py |
| Le pedí que me ayudara a elegir un margen de tolerancia adecuado de decimales para vectores | vectores.py |
| Para optimizar el código | iluminacion.py, render.py |
| Para entender dónde estaba la diferencia entre el código base y su contraparte con multimuestreo | escena_fin.json |
| Para generar las pruebas de iluminacion.py | test_iluminacion.py |
| Para generar las pruebas de casos frontera del render | test_render.py |
| Para entender la sobreposición de las esferas y cubos para armar un Bob Esponja | escena_bob.json |
| Pedí un formato de tabla para la parte del reporte de rendimiento | README.md |
| Para saber como utlizar mejor Git y evitar crear conflictos innecesarios | flujo de Git e implementación (o intento de) git flow |
| Identificación de errores y sugerencias para mejorar las validaciones | escena.py |
| Para una revisión completa para corregir ortografía y deslices | N/A |
| Para optimizar el código | iluminacion.py, render.py |
| Para generar las pruebas de iluminacion.py | test_iluminacion.py |

> Sean específicos. *"Para la tarea"* no dice nada.
> *"Para generar las pruebas de `minimo_de_llaves`"* sí.

---

  ## 3. Prompts principales

Textuales, tal como los escribieron. No los limpien ni los reescriban.

```
Estoy haciendo un ray tarcer pero no entiendo nada del viewport, podrias caminarme poco a poco hasta que entienda de donde vienen las ideas y como se estas aplicando?? Desde el incio, desde el concepto de viewport
```

```
Tengo esta propuesta para el código correspondiente a la iluminacion de un ray-tracer, dime si hay algún bloque que pueda cambiar o refactorizar para mejorar su diseño
```

```
Genera un archivo de pruebas para iluminacion.py
```

```
Estoy tratando de manejar la comparación de dos vectores para saber si son el mismo vector o no, pero como para los vectores estamos manejando las componentes como decimales en algún momento al hacer operaciones habrán fallos de decimales pero por como la computadora interpreta los decimales. Por ejemplo si tengo el vector (1,1,1) y después se opera y se guarda en otro lugar como (1,00000000001, 1, 1) al compararlos tecnicamente no son iguales, pero en el fondo sigue siendo el mismo y quiero manejar esto, cuál sería un forma adecuada de hacerlo?
```

```
Ya hice estas pruebas para la parte del render (le adjunte el código de las pruebas), quiero que digas que casos frontera debería considerar y generame algunas para incluirlas 
```

``` 
Dame una plantilla base en formato md para hacer el reporte de rendimiento (le adjunte una captura de como lo quería)
```

``` 
Tengo que ejecutar una escena y tomar el tiempo con 1, 2, 4 y 8 trabajadores pero no sé como hacerlo, ayúdame en esta parte
``` 

```
- cada que suba un commit a la rama, se sube automáticamente a gitHub o no? o lo tengo que hacer otra vez?
- para subir cambios, primero es git commit y luego git add y luego git push?
- y si no quiero poner ese archivo como commit inicial?
- cómo puedo subir una rama nueva a gitHub?
- y si la regué e hice un pr a la rama main, pero no era a la main, era a la de develop, hay manera de quitar ese merge sin perder todo lo que ya tenemos?
```

```
holi, mira, ya llevamos este avance, ¿puedes decirme qué es lo que hace falta por fi?"
```

```
O puedooo, solo copiar el de los test, bueno hacerlo en el archivo correspondiente yyyy después borrarlo?
```

```
(imágenes adjuntadas). Dónde se ve la diferencia entre la imagen antes, y el después del multimuestreo? Lo hice bien, o la resolución no permite ver correctamente el cambio?
```

```
Cómo convierto de ppm a png?
```

```
Por qué este método quedó sin utilizarse? He revisado el código completo y presumo que render.py no la utiliza, y camara.py puede prescindir de ella
```

```
Las verificaciones isinstance que había añadido creo que retrasan la ejecución, y comparado al nuevo render.py, la comprobación es distinta.
```

```
Dame una revisada a los archivos para encontrar errores notorios de ortografía
```

---

## 4. Cómo se incorporó o se descartó lo obtenido

**Éste es el punto que más pesa.**

| Qué produjo la herramienta | ¿Aceptado, modificado o descartado? | Por qué | Dónde quedó (archivo / commit) |
|---|---|---|---|
| Un texto explicando de donde viene la idea, porque no usamos directamente los pixeles y la matematica para encontrar el rayo de los pixeles | Modificado | Me ayudo a entender la idea, más no hizo la implementacion  | camara.py en feat: clase camara. imagen y calculo del viewport |
| Un texto con varios puntos para mejorar el diseño del código, incluyendo el uso de _slots_, la eliminación de condicionales explosivos y cambiar métodos provenientes de la biblioteca Math por operaciones sencillas | Aceptado parcialmente | Consideré que algunas modificaciones eran algo laboriosas o invasivas para los archivos que mis compañeros habían creado ya, acepté usar un método para sustituir condicionales explosivos pero no fue una muy buena idea igualmente ya que eso provocó un gasto exagerado de memoria que afecta en los tiempos de ejecución del código | ba1b07e y 03e0f12 |
| Un archivo fuente que incluía pruebas para el funcionamiento definido en el archivo iluminacion.py | Descartado | La Inteligencia Artificial generó un archivo con más de 60 pruebas y la mayoría ponían a prueba la misma parte del código una y otra vez, entonces se decidió hacer un archivo distinto al que la IA propuso y mucho menos extenso con una mejor cobertura del código | No aplica |
| Me explicó el uso de margenes de error que es muy común en el Ray tracer y por qué son necesarios, además de darme una sugerencia de tolerancia de error | Aceptado | Consideré que el margen que me proponía era bastante bueno ya que no era ni muy pequeño como para descartar decimales significativos pero tampoco tan pequeño para considerar información innecesarias | vectores.py / refactor: agregar tolerancia EPSILON y isintance en __eq__ de clase vectores |
| Desglosó una explicación de casos frontera que deberían ser considerados para ver que el render funcionaba al 100  y además código para alguno de estos casos que pedi explicación detallada de como funcionaba | Modificado | Hubo casos que no había considerado/ocurrido y los incorporé para probar el render lo máximo posible | render.py / test: ampliar cobertura de casos borde y sombras en render |
| Solo me dió el formato de la tabla para el readme | Aceptado | Fue el formato de tabla que quería añadir | README.md / docs: estructura de reporte de rendimiento |
| Generó un script para poder tomar el tiempo con cada uno de los distintso trabajadores | Modificado | lo probé y funcionó bien, también porque encontré en internet una manera similiar de crear el script | No quedó registrado porque solo utilicé para ver el tiempo y usarlo en el reporte |  
|git fetch origin, git switch develop, git pull --ff-only origin develop, git fetch origin, git switch --track origin/feat/iluminacion| Aceptado | investigue en algunos foros si es realidad esos comandos eran validos, y varios coincidian en que si, y despues de ocuparlos por un rato, me fui acostumbrando a utilizarlos | No aplica |
|En el escena.py que aparece actualmente en develop, el iluminador se construye así ilum = iluminador(objetos, luces, luz_ambiental) Pero en la versión que me compartiste anteriormente ya habías corregido esto: ilum = iluminador(    objetos,    luces,    luz_ambiental,    color_fondo=fondo)¡Esa segunda versión es la que necesitamos! Si no pasamos el fondo, el iluminador utiliza negro por defecto cuando un rayo no encuentra ningún objeto.| Aceptado | despues de realizar esas correciones y pedirle que me explicara el por que, funcionan los los test, ya que se pedia informacion de más, o estaba mal especificado en pedir el color del fondo | 671ba66 |
| Explicación de dónde estaba la diferencia (como lo entendí, bordes más "suaves"), y me sugirió hacer otro JSON para ver la diferencia con los bordes en una reflexión | Modificado y descartado | Noté la diferencia de los bordes suaves entre la presencia y ausencia del multimuestreo. No obstante, para no revolver mucho el repositorio, las fui eliminando. Véase, vi el cambio, y borré los ppms y JSONs para limpiar | Estuvo a lo largo de unos commits, pero fue eliminado. No presente actualmente |
| Explicación de un método obsoleto en camara.py que efectivamente no llama render.py | Aceptado, modificado y descartado | Véase pues, acepté tras un chequeo que ese método no tenía uso alguno en funcionalidad o tests, modifiqué el archivo, y descarté ese método. 3 en 1. | Eliminado (`camara.py`) |

> **"Lo descartamos" es una respuesta excelente**, si dicen por qué.
> Una declaración donde todo se aceptó sin cambios es una declaración que
> no muestra criterio.


### 4.2 ¿Cómo verificaron que lo que incorporaron era correcto?

Se investigó aparte en el internet, usando videos, foros y páginas donde explicaban el concepto con el contexto de Ray Tracer. Se usó también como fuente el libro "The Ray Tracer Challenge: A Test-Driven Guide to Your First 3D Renderer" de Jamis Buck; así como breves consultas a la obra "Ray Tracing in One Weekend" (afortunadamente, se notará que este no fue nuestro caso y dimos buen tiempo; que la declaración de IA esté hoy a última hora es ajeno al Ray Tracing per se).

Corriendo las pruebas y verificando que ahora si los test funcionan, y justo lo que vimos en el curso, de que si una prueba no pasa, no hay solo que modificar las pruebas, sino ver realmente por qué esta fallando.

Al hacerse las pruebas se vio que si eran necesario considerar casos que no vimos por nosotros mismo, y corregir los pequeños errores señalados fueran en código, o textuales. 
Se investigo aparte en el internet, usando videos, foros y paginas donde explicaban el concepto con el contexto de Ray Tracer. Se usó también como fuente el libro "The Ray Tracer Challenge: A Test-Driven Guide to Your First 3D Renderer" de Jamis Buck

> Una prueba que escribieron, una ejecución, un contraste contra las notas de
> clase o contra el enunciado. *"Lo revisamos"* no es una verificación.

---

## 5. Reflexión

### 5.1 ¿Qué limitación concreta observaron **en esta actividad**?

Ninguno para explicación de viewport. En cuanto a conceptos y aplicaciones en general, fue algo confuso en un inicio ya que solo se explicó cómo estructurar un Ray-Tracer una vez en clase y aún así hubo un par de dudas de cómo se relacionaban las partes del proyecto entre sí (un asunto del paro, no de los docentes). Por ejemplo, para la parte de la iluminación del Ray-Tracer me fue un poco difícil discernir a qué se refería la luz puntual o un iluminador, porque solo por el nombre suenan similares y se puede confundir la función que cumple cada uno en una escena. Se requirió una labor de investigación adicional para definir bien cada punto del proyecto y más considerando que la Inteligencia Artificial en estos casos por lo general se limita a explicar conceptos de manera algo superficial pero al momento de hacer implementaciones parece que inventa cosas o no es capaz de explicar bien de dónde provienen sus propuestas; así como su naturaleza cambiante de dictar un juicio, y retractarse uno o dos prompts más adelante. 

> Concreta. No *"a veces se equivoca"*, sino *"propuso pruebas sólo para
> m = 4 y nunca para órdenes impares, porque no conocía la definición del
> laboratorio"*.

### 5.2 ¿Qué harían distinto la próxima vez?

Investigar más afondo para resolver dudas con la IA en vez de pedir que explique el concepto desde cero. Personalmente, no terminar la declaración media hora antes.

Revisar bien los archivos y tener en cuenta que si modifique algun archivo, puede que otro archivo tambien se deba de modificar.
Investigar más afondo para resolver dudas con la IA en vez de pedir que explique el concepto desde cero

---

## Firma

> Declaramos que entendemos y podemos explicar todo lo que entregamos,
> independientemente de las herramientas que hayamos utilizado.

| Nombre | Número de cuenta |
| Mendoza Aragón Edith Alejandra | 323238702 |  
| Correa Merino Fernanda | 323145673 |  
| Pérez Hernández Francisco Gadiel | 323183839 |  
| Guadalupe Balanzar Ruth Sarai | 426008031 |
| Campos Mendoza Alondra | 323143363 |
