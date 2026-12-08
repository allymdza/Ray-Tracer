# Declaración de uso de Inteligencia Artificial

**Actividad:**
Proyecto final - Ray tracer


**Integrantes:**
- Guadalupe Balanzar Ruth Sarai
- Campos Mendoza Alondra
- Mendoza Aragón Edith Alejandra
- Correa Merino Fernanda
- Pérez Hernández Francisco Gadiel 	
- Mondragón Ceballos Evelyn Vianey


**Fecha:**
7 de diciembre de 2026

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
| Chat GPT | GPT-6 |

> Cuenta también el autocompletado del editor (Copilot y similares). Si sólo
> fue eso, basta con decirlo en un renglón y seguir al punto 4.

---

## 2. Objetivo del uso

| Para qué la usamos | En qué parte del entregable |
|---|---|
| Para entender mejor la idea de viewport | camara.py |
| Para optimizar el código | iluminacion.py, render.py |
| Para generar las pruebas de iluminacion.py | test_iluminacion.py |
| Le pedí que me ayudara a elegir un margen de tolerancia adecuado de decimales para vectores | vectores.py |
| Pedí un formato de tabla para la parte del reporte de rendimiento | README.md |
| Para generar las pruebas de casos frontera del render | test_render.py |
| Para saber como utlizar mejor Git y evitar crear conflictos innecesarios | flujo de Git e implementación (o intento de) git flow |
| Identificación de errores y sugerencias para mejorar las validaciones | escena.py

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
>>>>>>> dd15090 (docs; se llena declaracion de ia)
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

### 4.1 Si la usaron para el análisis: el contraste

Se les pidió intentarlo primero por su cuenta. Si lo hicieron así:

| | |
|---|---|
| ¿Qué encontró la herramienta que ustedes **no** habían notado? | Que hacía falta modificar algunos archivos que utilizaban iluminacion, y que habiamos olvidado modificar|
| ¿Qué **no** encontró, que en este curso sí consideramos un problema? | |

> La segunda es la que más nos interesa. Una herramienta suele no señalar la
> duplicación de código, porque el programa funciona igual. Ustedes ya saben
> por qué eso sí importa.
>
> Si no usaron IA para el análisis, escriban *"no aplica"*.
>>>>>>> dd15090 (docs; se llena declaracion de ia)

### 4.2 ¿Cómo verificaron que lo que incorporaron era correcto?

Se investigo aparte en el internet, usando videos, foros y paginas donde explicaban el concepto con el contexto de Ray Tracer. Se usó también como fuente el libro "The Ray Tracer Challenge: A Test-Driven Guide to Your First 3D Renderer" de Jamis Buck.

Corriendo las pruebas y verificando que ahora si los test funcionan, y justo lo que vimos en el curso, de que si una prueba no pasa, no hay solo que modificar las pruebas, sino ver realmente por qué esta fallando.

Al hacerse las pruebas se vio que si eran necesario considerar casos que no vimos por nosotros mismo. 

> Una prueba que escribieron, una ejecución, un contraste contra las notas de
> clase o contra el enunciado. *"Lo revisamos"* no es una verificación.

---

## 5. Reflexión

### 5.1 ¿Qué limitación concreta observaron **en esta actividad**?

Ninguno para explicacion de viewport. En cuanto a conceptos y aplicaciones en general fue algo confuso en un inicio ya que solo se explicó cómo estructurar un Ray-Tracer una vez en clase y aún así hubo un par de dudas de cómo se relacionaban las partes del proyecto entre sí; por ejemplo, para la parte de la iluminación del Ray-Tracer me fue un poco difícil dicernir a qué se refería la luz puntual o un iluminador porque solo por el nombre suenan similares y se puede confundir la función que cumple cada uno en una escena, se requirió una labor de investigación adicional para definir bien cada punto del proyecto y más considerando que la Inteligencia Artificial en estos casos por lo general se limita a explicar conceptos de manera algo superficial pero al momento de hacer implementaciones parece que inventa cosas o no es capaz de explicar bien de dónde provienen sus propuestas.

Para el caso en donde pedí generar algunas pruebas para el render, me dió una plantilla para pruebas un poco genérica pero al pedirle la idea las logré incorporar a nuestro proyecto.

> Concreta. No *"a veces se equivoca"*, sino *"propuso pruebas sólo para
> m = 4 y nunca para órdenes impares, porque no conocía la definición del
> laboratorio"*.

### 5.2 ¿Qué harían distinto la próxima vez?

Investigar más afondo para resolver dudas con la IA en vez de pedir que explique el concepto desde cero.

Revisar bien los archivos y tener en cuenta que si modifique algun archivo, puede que otro archivo tambien se deba de modificar.

---

## Firma

> Declaramos que entendemos y podemos explicar todo lo que entregamos,
> independientemente de las herramientas que hayamos utilizado.

| Nombre | Número de cuenta |
|---|---|
| Mendoza Aragón Edith Alejandra | 323238702 |
| Correa Merino Fernanda | 323145673 |
| Pérez Hernández Francisco Gadiel | 323183839 |
| Campos Mendoza Alondra | 323143363 |
| Guadalupe Balanzar Ruth Sarai | 426008031
