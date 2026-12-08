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

> Cuenta también el autocompletado del editor (Copilot y similares). Si sólo
> fue eso, basta con decirlo en un renglón y seguir al punto 4.

---

## 2. Objetivo del uso

| Para qué la usamos | En qué parte del entregable |
|---|---|
| Para entender mejor la idea de viewport | camara.py |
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

---

## 4. Cómo se incorporó o se descartó lo obtenido

**Éste es el punto que más pesa.**

| Qué produjo la herramienta | ¿Aceptado, modificado o descartado? | Por qué | Dónde quedó (archivo / commit) |
|---|---|---|---|
| Un texto explicando de donde viene la idea, porque no usamos directamente los pixeles y la matematica para encontrar el rayo de los pixeles | Modificado | Me ayudo a entender la idea, más no hizo la implementacion  | camara.py en feat: clase camara. imagen y calculo del viewport |
| Un texto con varios puntos para mejorar el diseño del código, incluyendo el uso de _slots_, la eliminación de condicionales explosivos y cambiar métodos provenientes de la biblioteca Math por operaciones sencillas | Aceptado parcialmente | Consideré que algunas modificaciones eran algo laboriosas o invasivas para los archivos que mis compañeros habían creado ya, acepté usar un método para sustituir condicionales explosivos pero no fue una muy buena idea igualmente ya que eso provocó un gasto exagerado de memoria que afecta en los tiempos de ejecución del código | ba1b07e y 03e0f12 |
| Un archivo fuente que incluía pruebas para el funcionamiento definido en el archivo iluminacion.py | Descartado | La Inteligencia Artificial generó un archivo con más de 60 pruebas y la mayoría ponían a prueba la misma parte del código una y otra vez, entonces se decidió hacer un archivo distinto al que la IA propuso y mucho menos extenso con una mejor cobertura del código | No aplica |

> **"Lo descartamos" es una respuesta excelente**, si dicen por qué.
> Una declaración donde todo se aceptó sin cambios es una declaración que
> no muestra criterio.

### 4.1 Si la usaron para el análisis: el contraste

Se les pidió intentarlo primero por su cuenta. Si lo hicieron así:

| | |
|---|---|
| ¿Qué encontró la herramienta que ustedes **no** habían notado? | |
| ¿Qué **no** encontró, que en este curso sí consideramos un problema? | |

> La segunda es la que más nos interesa. Una herramienta suele no señalar la
> duplicación de código, porque el programa funciona igual. Ustedes ya saben
> por qué eso sí importa.
>
> Si no usaron IA para el análisis, escriban *"no aplica"*.

### 4.2 ¿Cómo verificaron que lo que incorporaron era correcto?

Se investigo aparte en el internet, usando videos, foros y paginas donde explicaban el concepto con el contexto de Ray Tracer. Se usó también como fuente el libro "The Ray Tracer Challenge: A Test-Driven Guide to Your First 3D Renderer" de Jamis Buck

> Una prueba que escribieron, una ejecución, un contraste contra las notas de
> clase o contra el enunciado. *"Lo revisamos"* no es una verificación.

---

## 5. Reflexión

### 5.1 ¿Qué limitación concreta observaron **en esta actividad**?

Ninguno para explicacion de viewport. En cuanto a conceptos y aplicaciones en general fue algo confuso en un inicio ya que solo se explicó cómo estructurar un Ray-Tracer una vez en clase y aún así hubo un par de dudas de cómo se relacionaban las partes del proyecto entre sí; por ejemplo, para la parte de la iluminación del Ray-Tracer me fue un poco difícil dicernir a qué se refería la luz puntual o un iluminador porque solo por el nombre suenan similares y se puede confundir la función que cumple cada uno en una escena, se requirió una labor de investigación adicional para definir bien cada punto del proyecto y más considerando que la Inteligencia Artificial en estos casos por lo general se limita a explicar conceptos de manera algo superficial pero al momento de hacer implementaciones parece que inventa cosas o no es capaz de explicar bien de dónde provienen sus propuestas.

> Concreta. No *"a veces se equivoca"*, sino *"propuso pruebas sólo para
> m = 4 y nunca para órdenes impares, porque no conocía la definición del
> laboratorio"*.

### 5.2 ¿Qué harían distinto la próxima vez?

Investigar más afondo para resolver dudas con la IA en vez de pedir que explique el concepto desde cero

---

## Firma

> Declaramos que entendemos y podemos explicar todo lo que entregamos,
> independientemente de las herramientas que hayamos utilizado.

| Nombre | Número de cuenta |
| Mendoza Aragón Edith Alejandra | 323238702 |
| Correa Merino Fernanda | 323145673 |
| Pérez Hernández Francisco Gadiel | 323183839 |