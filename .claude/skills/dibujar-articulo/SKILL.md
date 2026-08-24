---
name: dibujar-articulo
description: Convierte un artículo de normativa urbanística en un esquema SVG acotado a escala más su tabla de requisitos IFC. Úsala siempre que el usuario pegue el texto de un artículo, mencione un número de artículo (3.2.4, 6.6.5, 7.3.4...), diga "dibuja esta regla", "haz el esquema", "parametriza este artículo", o suba una ficha de parametrización en Word. Úsala también cuando corrija un esquema existente y devuelva el SVG editado.
---

# Dibujar artículo

Convierte el texto de un artículo en dos cosas: un **esquema SVG acotado** que lo
explica visualmente, y una **tabla de requisitos IFC** que dice qué tendría que
contener un modelo para poder comprobar esa regla automáticamente.

## Antes de nada

Lee `ESTILO.md` de la raíz del proyecto. Manda sobre todo lo demás. Si hay un
`plantilla/modelo.svg`, ábrelo también: es la referencia de estilo.

No hace falta ningún dibujo de partida. La entrada es **el texto del artículo**.

Si hay un croquis de partida (`croquis.png` en la carpeta del artículo), úsalo como
referencia de **disposición y de orígenes de medición**, que es donde ahorra tiempo de
verdad. **Nunca como fuente de medidas:** las magnitudes salen del texto. Sobre una
imagen no se mide.

## Proceso

### 1. Leer y separar

Del texto del artículo, extrae por separado:

- **Las magnitudes**: los números y sus unidades (6 m, 30 %, 11 m, H/3).
- **Los orígenes de medición**: desde dónde y hasta dónde se mide cada magnitud.
  Casi nunca están en el mismo apartado — suelen estar en otro artículo referenciado.
- **Las condiciones**: cuándo se aplica cada valor.
- **Las definiciones externas**: términos que el artículo usa pero define otro
  artículo. Anótalos con su referencia.

La ambigüedad casi nunca está en el número. **Está en el origen de medición.**
Si no puedes determinar desde dónde se mide, no lo inventes: márcalo como pendiente.

### 2. Decidir qué se dibuja

Elige la vista que hace visible la regla: sección para alturas y separaciones,
planta para ocupación, alineaciones y fondos.

Decide cuántos paneles. Si hay excepción, dos. Si hay un mínimo que puede ganar
al cálculo, asegúrate de que un panel muestre precisamente ese caso.

### 3. Generar el SVG con un script de Python

**No escribas el SVG a mano.** Escribe un pequeño script de Python que calcule las
coordenadas a partir de las magnitudes en metros y la escala, y que escriba el
archivo. Motivos:

- Las coordenadas salen de una operación, no de un cálculo mental. Es donde
  aparecen los errores.
- Permite comprobar numéricamente que las cotas cuadran antes de cerrar el archivo.
- Si cambia una magnitud, se regenera en un segundo.

Guarda el script junto al SVG. Es parte del artefacto.

Después de escribirlo, **verifica**: comprueba que el SVG es XML válido y que la
distancia en píxeles entre los puntos acotados, dividida por la escala, da la cota.

### 4. Tabla de requisitos IFC

Para cada elemento que interviene en la regla, una fila:

| Concepto normativo | ¿Existe en IFC? | Cómo se representa | Qué hay que convenir |

La columna que importa es la tercera por la derecha, y la respuesta suele ser
**No**. Muchos conceptos urbanísticos españoles no tienen equivalente en IFC.
Recogerlos es más valioso que rellenar la tabla con equivalencias forzadas.

Distingue siempre tres tipos de comprobación:
- **Verificable por IDS**: existencia, propiedades, clasificación.
- **Requiere cálculo geométrico**: distancias, alturas, áreas, círculo inscrito.
  IDS no calcula geometría.
- **Requiere criterio técnico**: no se decide desde el modelo.

### 5. Guardar

```
articulos/<numero-apartado>/
├── articulo.md      el texto de partida
├── esquema.svg      el dibujo
├── generar.py       el script que lo produce
└── ifc.md           la tabla de requisitos
```

## Cuando el usuario corrige un esquema

Es la parte más importante del proyecto.

1. Compara el SVG que devuelve con el que generaste (`git diff` si está versionado).
2. Identifica **qué principio** hay detrás de la corrección, no solo qué cambió.
3. **Añade ese principio a `ESTILO.md`** como regla permanente.
4. Regenera el esquema y comprueba que ahora cumple.
5. Dile qué regla has añadido, para que pueda desautorizarla si no era eso.

Una corrección que no acaba en `ESTILO.md` se volverá a cometer. El valor del
proyecto está en que el archivo de estilo engorde con cada revisión.

## Reglas duras

**No inventes citas normativas.** Si no consta el artículo en el texto de partida,
no lo cites. Di que falta localizarlo. Una referencia falsa tiene el mismo aspecto
que una verdadera y nadie la comprueba.

**No inventes cotas.** Si falta un dato para dibujar, márcalo en rojo en el propio
esquema como pendiente y di cuál falta. No rellenes con un valor plausible.

**El bloque REQUIERE CRITERIO TÉCNICO no se omite nunca.** Un esquema claro que
oculta una indeterminación es peor que un artículo confuso, porque el técnico
actúa sobre él.
