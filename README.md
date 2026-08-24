# normativa-dibujada

**Convierte el texto de un artículo de normativa urbanística en un esquema acotado a escala, y en la lista de lo que un modelo IFC tendría que contener para poder comprobarlo.**

No hay ni una línea de programa escrita a mano. Son dos archivos de texto que le dicen a [Claude Code](https://code.claude.com) cómo hacer el trabajo.

---

## Qué produce

Por cada artículo, una carpeta en `articulos/` con cuatro archivos:

| Archivo | Qué es |
|---|---|
| `esquema.svg` | El dibujo, a escala real y editable con Inkscape |
| `generar.py` | El script que lo produce y **comprueba numéricamente cada cota** |
| `articulo.md` | El texto de partida |
| `ifc.md` | Qué entidades IFC intervienen y cuáles **no existen** en el esquema |

Y, si lo hubo, el `croquis.png` de partida. No es obligatorio —basta con el texto del
artículo— pero cuando existe ahorra mucho: un croquis resuelve en un segundo de dónde
se mide algo, que es lo que el texto legal tarda tres artículos en decir.

**Regla al usar croquis:** las magnitudes salen siempre del texto. El croquis es
referencia de disposición y de orígenes de medición, nunca fuente de medidas: sobre
una imagen no se mide.

En `articulos/3.2.4-4/` tienes un ejemplo completo con croquis para ver cómo se plantea.

---

## Las tres reglas que lo sostienen

**1 · Las medidas se calculan, no se dibujan a ojo.**
La skill no escribe el SVG directamente: escribe un script que calcula las coordenadas a partir de las magnitudes en metros y verifica que px ÷ escala devuelve la cota antes de guardar. Un error de 20 cm no se ve a simple vista; una comprobación numérica sí lo detecta.

**2 · Lo que no está en el texto no se inventa.**
Si falta un dato para dibujar, se marca en rojo en el propio esquema como hipótesis declarada o como pendiente. Nunca se rellena con un valor plausible. Y no se cita ningún artículo que no conste en el material de partida: una referencia falsa tiene el mismo aspecto que una verdadera y nadie la comprueba.

**3 · Todo esquema lleva un bloque `REQUIERE CRITERIO TÉCNICO`.**
Es lo que impide que un dibujo claro transmita falsa seguridad. Un esquema que oculta una indeterminación es peor que un artículo confuso, porque el técnico actúa sobre él.

---

## El bucle

Es lo único que de verdad importa:

1. Pides el esquema de un artículo
2. Lo abres en Inkscape y **lo corriges a mano**
3. Le dices: *«mira qué he cambiado y añade el principio a `ESTILO.md`»*
4. Esa corrección ya no vuelve a fallar nunca

**El proyecto no crece por los dibujos. Crece por `ESTILO.md`.**

Ejemplo real, del primer esquema: se acotó la altura desde la cara *inferior* del forjado de planta baja cuando la norma dice cara *superior*. La corrección se convirtió en esta regla permanente:

> En SVG el eje Y crece hacia abajo. Para un forjado dibujado como `<rect y="462" height="8">`, la cara superior es `y` = 462 y la cara inferior es `y+height` = 470.

---

## Lo que se descubre por el camino

Un artículo en lenguaje natural tolera la ambigüedad. La geometría no. Al intentar dibujar una norma te obliga a tomar todas las decisiones que el redactor no tomó.

**Parametrizar una norma es el mejor detector de defectos de redacción que existe.** Hallazgos de los dos primeros artículos:

- **art. 3.2.4-3** — la excepción se aplica si hay «paramento ciego» **o** «piezas no habitables». Lo primero se comprueba desde el modelo (ausencia de `IfcWindow` e `IfcDoor`); lo segundo no: *pieza no habitable* es una clasificación normativa que **no existe como propiedad en IFC**.
- **art. 3.2.4-4** — el apartado b) no aclara si el retranqueo de plantas 1ª+ y el soportal son la misma operación. No se puede dibujar sin decidirlo.
- **art. 6.10.7** — remite la altura del soportal a la norma zonal, así que no da ningún número.

Esa acumulación —**los conceptos urbanísticos que no tienen equivalente en IFC**— es el activo real del proyecto. No existe publicada para el planeamiento español.

---

## Instalación

Guía completa paso a paso, desde cero y sin saber programar: [`LEEME.md`](LEEME.md)

Resumen:

```bash
# 1 · Claude Code (Windows, PowerShell)
irm https://claude.ai/install.ps1 | iex

# 2 · clona y entra
git clone https://github.com/daguilarjimenez2009-ops/normativa-dibujada.git
cd normativa-dibujada

# 3 · arranca DENTRO de la carpeta
claude
```

> **Importante:** arranca Claude Code **dentro** de la carpeta. La skill de `.claude/skills/` se detecta según el directorio desde el que arrancas; si lo haces desde fuera no la carga y no avisa.

Necesitas además [Git](https://git-scm.com) e [Inkscape](https://inkscape.org), y una cuenta Claude Pro, Max, Team o Enterprise (el plan gratuito no incluye Claude Code).

---

## Uso

```
Lee ESTILO.md y la skill dibujar-articulo antes de empezar.

Dibuja el esquema del apartado N del Artículo X.

IMPORTANTE:
- Las magnitudes y condiciones salen del TEXTO.
- Si una cota no está en el texto, no la inventes: márcala como pendiente.

TEXTO DEL ARTÍCULO:
[...]

ARTÍCULOS REFERENCIADOS:
[...]

Guárdalo en articulos/X-N/
```

---

## Estructura

```
normativa-dibujada/
├── ESTILO.md                 ← los convenios de dibujo. La pieza importante
├── LEEME.md                  ← guía de instalación paso a paso
├── .claude/skills/
│   └── dibujar-articulo/
│       └── SKILL.md          ← las instrucciones
├── plantilla/
│   └── modelo.svg            ← referencia de estilo
└── articulos/
    └── 3.2.4-4/              ← ejemplo completo
        ├── articulo.md       el texto de partida
        ├── croquis.png       croquis de referencia (opcional)
        ├── generar.py        script generado por la skill
        ├── esquema.svg       el dibujo
        └── ifc.md            requisitos de modelo
```

---

## Alcance honesto

Funciona con artículos de **contenido geométrico y umbral numérico**: alturas, retranqueos, separaciones, ocupación, edificabilidad, patios, fondo edificable.

No funciona con artículos de usos, tramitación o condiciones cualitativas. Declararlo por adelantado es lo que hace creíble el resto.

---

## Aviso

Los esquemas son **lectura técnica personal** de normativa pública y publicada. No son criterio de aplicación de ninguna administración, ni sustituyen a la consulta urbanística ni al informe técnico municipal.

Cada esquema señala explícitamente lo que la norma no resuelve por sí sola. **Esa parte requiere criterio técnico y no la decide una herramienta.**

---

## Contribuir

Se aceptan artículos nuevos y correcciones. Si corriges un esquema, incluye en el *pull request* la regla correspondiente en `ESTILO.md`: una corrección que no queda escrita se vuelve a cometer.

Solo normativa **pública y publicada**. Nada de expedientes, proyectos de terceros ni datos personales.

---

## Licencia

- **Código e instrucciones** (`SKILL.md`, `ESTILO.md`, scripts): [MIT](LICENSE)
- **Esquemas y documentación** (`.svg`, guías): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es)

Los textos normativos citados son de dominio público y pertenecen a sus organismos emisores.
