# ESTILO.md — Convenios de dibujo

Este archivo manda. Si un dibujo no cumple algo de aquí, el dibujo está mal.

Cada vez que se corrija un esquema a mano, la corrección se añade aquí como
regla permanente. Así el mismo error no se repite dos veces.

---

## 1. Escala

- Toda la geometría se dibuja **a escala real**. Nada "aproximado".
- Escala por defecto en sección: **1 m = 13,5 px**.
- Declarar la escala como comentario al principio del SVG.
- Antes de cerrar el archivo, **comprobar numéricamente** que la distancia en
  píxeles entre dos puntos acotados dividida por la escala da el valor de la cota.
  Si no cuadra, está mal el dibujo, no la cota.

## 2. Orígenes de medición — la regla más importante

El error más frecuente y más grave es acotar desde el punto equivocado. La cota
parece correcta y el dibujo es falso.

- Todo origen de medición se marca con un **punto rojo** de radio 3,5.
- Todo punto rojo lleva **texto que dice exactamente qué cara es**.
- Nunca acotar a "el forjado". Siempre a una **cara concreta**: superior o inferior.

**Recordatorio de coordenadas SVG:** el eje Y crece hacia abajo. Para un forjado
dibujado como `<rect y="462" height="8">`:
- **cara superior** = `y` = 462
- **cara inferior** = `y + height` = 470

Confundirlas es el error que ya se cometió una vez. No repetirlo.

**Y la regla que lo evita: el punto rojo y la cota tienen que salir de la
MISMA variable.** No de dos números escritos por separado que casualmente
coinciden.

```python
Y_CARA_SUP_PB = 0.0            # la cara superior ES el origen
Y_CARA_INF_ULT = NPL * HPL
dimv(C(0, Y_CARA_SUP_PB)[1], C(0, Y_CARA_INF_ULT)[1], ...)
dot(C(0.6, Y_CARA_SUP_PB)[0], C(0, Y_CARA_SUP_PB)[1], "cara SUPERIOR ...")
assert Y_CARA_INF_ULT - Y_CARA_SUP_PB == H
```

Mientras el forjado se dibuje con un `rect` cuyo origen sea otro número, la
cota puede cuadrar y el punto estar en la cara equivocada: el `assert` de
escala no lo detecta, porque la distancia en píxeles sigue siendo la correcta.
Es un error que ya se ha cometido dos veces.

## 3. Casos que hay que dibujar

Un esquema no enseña un caso: enseña **la frontera**.

- Si la regla tiene una excepción, se dibujan **los dos paneles**: general y excepción.
- Si hay un mínimo absoluto que puede ganar al cálculo, dibujar precisamente el
  caso donde **gana el mínimo**. Es lo que no se entiende leyendo el artículo.
  Ejemplo: H/3 = 4,00 m pero el mínimo son 6,00 m → rige 6,00.
- Si la regla compara dos elementos —«la **mayor** de sus alturas», «el más
  desfavorable»—, dibujarlos **distintos entre sí** y rotular cuál rige. Con los
  dos iguales la comparación no se ve y el esquema oculta la mitad de la regla.
- Debajo de cada panel, una línea con la comprobación numérica explícita.

## 3 bis. Artículos sin magnitudes

Hay apartados que no contienen ningún número. En ellos **no se dibuja ninguna
cota azul**: el azul está reservado a magnitudes que salen del texto, y si no
las hay, una cota azul es una invención con aspecto de dato.

Lo que sí hace falta para poder dibujar —dimensiones de manzana, fondos,
chaflanes— se acota **en rojo y rotulado «hipótesis de dibujo»**, diciendo de
dónde tendría que salir el dato real.

## 3 ter. No tapar la figura de la que habla el artículo

Cuando la regla compara el edificio con una figura de un plano (área de
movimiento, alineación, envolvente), esa figura es el objeto del artículo. Si
el edificio se rellena en plano, la tapa y el esquema deja de explicar la regla.

La huella se dibuja **rayada a 45°** sobre la figura, y los límites de la figura
se **redibujan encima** del edificio. Así se ve a la vez qué permite el plano y
qué ocupa el edificio, que es justo la comparación que pide la norma.

## 3 quinquies. Dibujar el límite contra el que se mide

Cuando una regla permite mover un elemento —retranquear una fachada, prolongar
un fondo, volar un cuerpo—, el esquema tiene que llevar **la línea que lo
limita**, aunque el artículo que se dibuja no la mencione y esté en otro.

Sin esa línea el movimiento parece libre, y el lector se queda con la mitad de
la regla: la que le deja hacer, no la que le para.

En Berrocales esa línea es casi siempre el **área de movimiento**, y aparece
ya en los arts. 3.2.4.1, 3.2.4.4 y 3.2.4.6. Se dibuja en ocre, y se rotula
diciendo qué impide, no solo qué es.

## 3 quater. Pendiente y fuera de alcance no son lo mismo

Dos cosas que un esquema puede no resolver, y que **no se dibujan igual**:

- **PENDIENTE** — falta un dato, una definición o un plano. Va en **rojo**, y
  se dice cuál falta. Es una deuda: alguien tiene que traerlo.
- **FUERA DE ALCANCE** — se ha decidido no comprobarlo. Va en **gris**
  (`#8a8a82`), rotulado «FUERA DE ALCANCE», con el motivo en una línea. No es
  una deuda: es una frontera del proyecto.

Confundirlos tiene coste en las dos direcciones. Pintar de rojo lo que se
descartó llena el esquema de alarmas que nadie va a atender. Pintar de gris lo
que falta lo hace desaparecer.

Lo que queda fuera de alcance **se sigue registrando** con su texto y sus
magnitudes: si mañana el alcance se amplía, el dato ya está.

## 4. Colores

| Uso | Color |
|---|---|
| Líneas de construcción, contornos | `#1a1a1a` |
| Relleno de edificio | `#f2f2f0` |
| Forjados | `#c8c8c4` |
| **Cotas y textos de cota** | `#1a6ba8` (azul) |
| **Orígenes de medición y planos de referencia** | `#b03030` (rojo) |
| **Elemento condicionante** (paramento ciego, etc.) | `#d9b44a` (ocre) |
| Resultado que cumple | `#2c7a3f` (verde) |
| Terreno rayado | `#999` |
| **Fuera de alcance** | `#8a8a82` (gris) |

Los planos de fachada enfrentados van en rojo discontinuo `5,4`.

## 5. Bloque obligatorio al pie

Todo esquema termina con un bloque **REQUIERE CRITERIO TÉCNICO** en rojo, con lo
que la norma no resuelve por sí sola o lo que no es verificable desde el modelo.

Si de verdad no hay nada, escribir "Nada relevante en este caso." **Nunca omitirlo.**

Este bloque es lo que impide que un dibujo claro transmita una falsa seguridad.

## 6. Reglas técnicas del archivo

- SVG plano, sin CSS externo, sin `<style>`. Atributos directos para que Inkscape
  lo abra y lo edite sin sorpresas.
- Fuente: `Helvetica, Arial, sans-serif`.
- Fondo blanco explícito (`<rect>` a `#ffffff`), no transparente.
- Agrupar cada panel en un `<g id="panel-A">`, `<g id="panel-B">`.
- Acentos y símbolos como entidades (`&#243;`, `&#8805;`) para evitar problemas
  de codificación.
- Lienzo por defecto 1020 × 620.

## 7. Prohibido

- Inventar cotas que no estén en el artículo o en la ficha.
- Citar un artículo sin haberlo leído en el texto de partida.
- Dibujar "algo parecido" cuando falta un dato: si falta, se deja marcado en rojo
  como pendiente y se dice cuál falta.
