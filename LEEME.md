# Dibujar la normativa con IA
### Guía de instalación paso a paso

Al terminar esta guía tendrás una carpeta en tu ordenador que convierte el texto de un artículo de normativa urbanística en un **esquema acotado a escala**, editable, y que **aprende de tus correcciones**.

No hace falta saber programar. No hace falta ningún dibujo de partida.

**Tiempo:** 30–40 minutos la primera vez. Después, cada artículo son minutos.

---

## Antes de empezar

Necesitas cuatro cosas. Las tres primeras se instalan; la cuarta ya la tienes o no.

| | Qué es | ¿Es gratis? |
|---|---|---|
| **Claude Code** | El agente que trabaja en tu carpeta | Requiere plan de pago |
| **Git** | El "deshacer" ilimitado. Tu red de seguridad | Sí |
| **Inkscape** | Para corregir los dibujos a mano | Sí |
| **Una cuenta Claude** | Pro, Max, Team o Enterprise | — |

> ⚠️ **Importante:** Claude Code requiere una cuenta Pro, Max, Team, Enterprise o Console. **El plan gratuito de Claude.ai no incluye Claude Code.** Compruébalo antes de empezar para no perder la tarde.

**Requisitos del ordenador:** Windows 10 (1809 o superior), macOS 13 o superior, o Linux. 4 GB de RAM y conexión a internet.

---

## PARTE 1 · Instalar Claude Code

### Paso 1.1 — Abre la terminal

**En Windows:**
1. Pulsa la tecla **Windows**
2. Escribe `powershell`
3. Pulsa Enter

Se abre una ventana negra o azul. Verás algo así:
```
PS C:\Users\TuNombre>
```

> El `PS` del principio es importante: significa que estás en PowerShell. Si no aparece, estás en CMD y el comando de instalación es otro.

**En Mac:**
1. Pulsa **Cmd + Espacio**
2. Escribe `terminal`
3. Pulsa Enter

### Paso 1.2 — Instala

**Windows (PowerShell)** — copia esta línea, pégala y pulsa Enter:
```powershell
irm https://claude.ai/install.ps1 | iex
```

**Mac o Linux:**
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Tarda un par de minutos. No cierres la ventana.

> Este instalador **no necesita Node.js**. Si has leído guías antiguas que empiezan con `npm install`, ignóralas: ese método ya no es el recomendado.

### Paso 1.3 — Cierra la terminal y abre otra

**Este paso parece tonto y es el fallo número uno.** El instalador registra el comando para ventanas *nuevas*, no para la que tienes abierta.

Cierra la ventana. Abre otra.

### Paso 1.4 — Comprueba que funciona

```
claude --version
```

✅ **Bien:** aparece un número de versión, tipo `2.1.211 (Claude Code)`
❌ **Mal:** dice `command not found` → vuelve al paso 1.3, seguro que no cerraste la terminal

Para un diagnóstico más completo:
```
claude doctor
```
Te dice si la instalación está sana y qué arreglar si no.

### Paso 1.5 — Inicia sesión

```
claude
```

Se abre el navegador. Entra con tu cuenta. Vuelve a la terminal: ya estás dentro.

Para salir en cualquier momento: escribe `/exit` y Enter.

---

## PARTE 2 · Instalar Git

Git guarda una foto de tu carpeta cada vez que se lo pides. Si algo se rompe, vuelves atrás.

**Sin esto, un error del agente es irreversible.** Con esto, es un susto de diez segundos.

**Windows:** descarga de [git-scm.com/downloads/win](https://git-scm.com/downloads/win) y ejecuta el instalador. Siguiente, siguiente, siguiente. No cambies nada.

> En Windows, instalar Git también mejora Claude Code: le permite usar Git Bash en lugar de PowerShell para ejecutar comandos.

**Mac:** ya lo tienes. Compruébalo con `git --version`.

**Comprueba:**
```
git --version
```
✅ Aparece un número de versión.

---

## PARTE 3 · Instalar Inkscape

Es el editor de dibujos. Libre, gratis, sin asteriscos y sin límite de uso comercial.

Descarga de [inkscape.org](https://inkscape.org) e instala.

---

## PARTE 4 · Dónde guardar la carpeta

**Esta decisión importa más de lo que parece.** Léela entera.

### ❌ NO la pongas en OneDrive, Dropbox o Google Drive

Tres motivos:

1. **Git y la sincronización en la nube se pelean.** Git crea una carpeta oculta `.git` con miles de archivos diminutos que cambian constantemente. OneDrive intenta sincronizarlos, se generan conflictos y acabas con archivos duplicados tipo `ESTILO-CopiaEnConflicto.md`.
2. **Es lento.** Cada operación espera a que la nube responda.
3. **Si es un OneDrive corporativo, no es el sitio.** Un proyecto personal no debe vivir en la infraestructura de tu organización.

### ✅ Ponla aquí

**Windows:**
```
C:\Users\TuNombre\proyectos\normativa-dibujada
```

**Mac:**
```
/Users/TuNombre/proyectos/normativa-dibujada
```

### Tres reglas para la ruta

1. **Sin espacios.** `normativa-dibujada`, no `normativa dibujada`.
2. **Sin acentos ni ñ.** Los guiones bajos y medios sí valen.
3. **Corta.** Cuanto más se acerque a la raíz, menos problemas.

Si quieres copia de seguridad en la nube, súbela a **GitHub** cuando esté funcionando. Es lo correcto para código, y OneDrive no lo es. La Parte 10 explica cómo.

---

## PARTE 5 · Descargar el proyecto desde GitHub

El proyecto vive aquí: **https://github.com/daguilarjimenez2009-ops/normativa-dibujada**

### Paso 5.1 — Ve a tu carpeta de usuario

**Windows (PowerShell):**
```powershell
cd $env:USERPROFILE
mkdir proyectos
cd proyectos
```

**Mac:**
```bash
cd ~
mkdir proyectos
cd proyectos
```

> Si `mkdir proyectos` dice que ya existe, perfecto. Salta a `cd proyectos`.

### Paso 5.2 — Clónalo

```
git clone https://github.com/daguilarjimenez2009-ops/normativa-dibujada.git
```

Eso crea la carpeta `normativa-dibujada` ya completa **y con Git funcionando dentro**. No hay que descomprimir nada ni ejecutar `git init`: viene hecho.

> **¿Sin Git, o la descarga te la da tu organización?** En la página del proyecto, botón verde **Code** → **Download ZIP**, y lo descomprimes dentro de `proyectos`. Funciona igual, pero **te quedas sin marcha atrás**: tendrás que hacer `git init` tú (ver Parte 7). Clonar es mejor.

Debe quedarte así:

```
proyectos/
└── normativa-dibujada/
    ├── LEEME.md          ← esta guía
    ├── README.md
    ├── ESTILO.md
    ├── articulos/
    │   └── 3.2.4-4/      ← un artículo dibujado, de ejemplo
    ├── plantilla/
    │   └── modelo.svg
    └── .claude/
        └── skills/
            └── dibujar-articulo/
                └── SKILL.md
```

> La carpeta `.claude` empieza por punto, así que está **oculta**.
> **Windows:** en el Explorador, pestaña *Vista* → marca *Elementos ocultos*.
> **Mac:** en Finder, pulsa **Cmd + Shift + .**

### Paso 5.3 — Entra en la carpeta

```
cd normativa-dibujada
```

✅ Comprueba dónde estás: escribe `dir` (Windows) o `ls` (Mac). Debes ver `ESTILO.md`.

---

## PARTE 6 · Qué hay dentro (léelo, es corto)

| Archivo | Para qué sirve |
|---|---|
| **`ESTILO.md`** | Las reglas de dibujo: escala, colores, dónde van las cotas. **Es la pieza importante.** |
| **`.claude/skills/dibujar-articulo/SKILL.md`** | Le explica a Claude cómo hacer el trabajo |
| **`plantilla/modelo.svg`** | Un dibujo de ejemplo, como referencia de estilo |
| **`articulos/`** | Un artículo dibujado, de ejemplo. Se irá llenando con un subdirectorio por artículo |

Ábre `articulos/3.2.4-4/` para ver cómo queda un artículo terminado: el texto de partida (`articulo.md`), el dibujo (`esquema.svg`), el script que lo produce y comprueba las cotas (`generar.py`) y la tabla de requisitos IFC (`ifc.md`).

Lleva además un `croquis.png`: el croquis de partida. Es opcional —basta con el texto del artículo— pero cuando lo tienes ahorra mucho, porque resuelve de un vistazo desde dónde se mide cada cosa. Ojo con la regla: **las magnitudes salen del texto, nunca del croquis. Sobre una imagen no se mide.**

**Ábre `ESTILO.md` con el Bloc de notas y léelo.** Son dos páginas. Todo lo que pone ahí es lo que el dibujo va a cumplir. Si algo no te encaja, cámbialo ahora: es un archivo de texto normal.

---

## PARTE 7 · Git ya está arrancado (léelo igual, son 30 segundos)

Si clonaste desde GitHub, **Git ya funciona dentro de la carpeta**. No hay nada que arrancar. Compruébalo:

```
git status
```

✅ **Bien:** responde algo como `On branch main` / `nothing to commit, working tree clean`
❌ **Mal:** dice `not a git repository` → bajaste el ZIP en vez de clonar. Arréglalo con:
```
git init
git add .
git commit -m "punto de partida"
```

> Si te pide que te identifiques, escribe estas dos líneas y repite el `commit`:
> ```
> git config --global user.email "tu@correo.com"
> git config --global user.name "Tu Nombre"
> ```

**Tienes marcha atrás.** Cada vez que algo esté bien, guarda un punto:
```
git add .
git commit -m "lo que sea que has hecho"
```

Y si algo se estropea, vuelves al último punto bueno:
```
git restore .
```

---

## PARTE 8 · Tu primer dibujo

### Paso 8.1 — Arranca Claude Code dentro de la carpeta

```
claude
```

### Paso 8.2 — Pídeselo

Escribe esto, pegando el texto del artículo donde dice `[pega aquí]`:

```
Lee ESTILO.md y la skill dibujar-articulo.

Dibuja el esquema de este artículo:

[pega aquí el texto del artículo]
```

### Paso 8.3 — Aprueba lo que te pida

Claude Code te va pidiendo permiso antes de crear o cambiar archivos. **Lee lo que te pide antes de aceptar.**

Es una virtud, no una molestia. No desactives las confirmaciones hasta que sepas qué está haciendo.

### Paso 8.4 — Abre el resultado

El dibujo estará en `articulos/<numero>/esquema.svg`.

Ábrelo con Inkscape. O con el navegador, para verlo rápido.

---

## PARTE 9 · El bucle que lo hace funcionar

**Aquí está todo el valor del método.** Los pasos anteriores son fontanería; este es el proyecto.

### Paso 9.1 — Corrige el dibujo a mano

En Inkscape, arregla lo que veas mal. Guarda con **Cmd/Ctrl + S**.

### Paso 9.2 — Cuéntaselo

Vuelve a la terminal y escribe:

```
He corregido el esquema a mano. Mira qué he cambiado, entiende
el principio que hay detrás, y añádelo a ESTILO.md como regla
permanente. Luego regenera el dibujo.
```

### Paso 9.3 — Comprueba que la regla se ha escrito

Abre `ESTILO.md`. Debe haber una línea nueva.

**Si no está escrita, no ha aprendido nada.** Insiste.

### Paso 9.4 — Guarda el punto

```
git add .
git commit -m "regla nueva: [lo que sea]"
```

---

### Por qué esto es lo importante

Una corrección que se queda en la conversación se pierde. Mañana el mismo error.

Una corrección que acaba en `ESTILO.md` **no vuelve a ocurrir nunca**.

Ejemplo real de este proyecto: la primera versión acotó la altura desde la **cara inferior** del forjado de planta baja, cuando la norma dice **cara superior**. Un error de 20 cm que invalida el dibujo entero.

La corrección se convirtió en esta regla dentro de `ESTILO.md`:

> En SVG el eje Y crece hacia abajo. Para un forjado dibujado como `<rect y="462" height="8">`, la **cara superior** es `y` = 462 y la **cara inferior** es `y + height` = 470.

Ya no puede repetirse.

**El proyecto no crece por los dibujos. Crece por ese archivo.**

---

## PARTE 10 · GitHub: traerte las novedades y subir lo tuyo

### Traerte lo que haya cambiado en el proyecto

Dentro de la carpeta:

```
git pull
```

Trae los artículos y las reglas nuevas. Si tienes cambios propios sin guardar, Git te avisará antes de pisar nada: haz `git add .` y `git commit` primero.

### Subir tu copia a GitHub

Solo si quieres copia de seguridad en la nube o compartir tus artículos. **No es obligatorio**: el proyecto funciona entero sin esto.

**Paso 1.** Crea una cuenta en [github.com](https://github.com) si no la tienes.

**Paso 2.** En [github.com/new](https://github.com/new), crea un repositorio:

- Nombre: `normativa-dibujada`
- **Público** o **Privado**, tú decides
- **NO marques** "Add a README", ni licencia, ni .gitignore — tiene que salir vacío

**Paso 3.** En la terminal, dentro de tu carpeta:

```
git remote set-url origin https://github.com/TU-USUARIO/normativa-dibujada.git
git push -u origin main
```

> `set-url` en vez de `add` porque, al clonar, `origin` ya apunta al proyecto original. Con esto lo rediriges al tuyo.

Te pedirá identificarte: se abre el navegador, entras en GitHub y listo. A partir de ahí, cada vez que quieras subir lo nuevo:

```
git add .
git commit -m "lo que sea"
git push
```

### Antes de subir nada a un repositorio público

Míralo dos veces. Va a ser público y permanente, y el historial de Git guarda también lo que borres después.

- **Solo normativa pública y publicada.** Nada de expedientes, proyectos de terceros, fichas internas ni datos personales.
- **Tu correo queda escrito en cada commit.** Si no lo quieres público, actívalo en GitHub: *Settings → Emails → Keep my email addresses private*, y usa la dirección `...@users.noreply.github.com` que te dan ahí.
- Lo que no deba subirse, a una carpeta `privado/`: ya está en el `.gitignore` y Git no la mira.

---

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| `claude: command not found` | No cerraste la terminal tras instalar | Cierra y abre una nueva |
| `git: command not found` al clonar | Git no instalado | Vuelve a la Parte 2 |
| `fatal: repository not found` | La dirección está mal escrita | Cópiala del botón verde **Code** de la página del proyecto |
| `Updates were rejected` al hacer `push` | Creaste el repositorio en GitHub con README o licencia | Bórralo y créalo vacío, o haz `git pull --rebase` antes |
| `The token '&&' is not a valid statement separator` | Estás en PowerShell usando el comando de CMD | Usa `irm https://claude.ai/install.ps1 \| iex` |
| `'irm' is not recognized` | Estás en CMD, no en PowerShell | Abre PowerShell |
| No veo la carpeta `.claude` | Está oculta | Activa "elementos ocultos" (ver paso 5.2) |
| Archivos duplicados "en conflicto" | La carpeta está en OneDrive | Muévela fuera (ver Parte 4) |
| Claude no sigue el estilo | No leyó `ESTILO.md` | Empieza el mensaje con "Lee ESTILO.md" |
| El dibujo tiene cotas inventadas | Faltaba un dato y lo rellenó | Recuérdale la regla: si falta un dato, se marca, no se inventa |

---

## Qué NO hacer

1. **No saltarte Git.** Es el único paso irreversible si lo omites.
2. **No desactivar las confirmaciones** ("bypass permissions") hasta entender qué hace el agente. Un desarrollador puede permitírselo porque su código es recuperable. Tu carpeta de proyecto, no.
3. **No dar acceso a carpetas con expedientes o datos personales.** Trabaja solo con normativa pública y publicada.
4. **No dejar que invente citas normativas.** Si no consta el artículo, que diga que falta localizarlo. Una referencia falsa tiene el mismo aspecto que una verdadera y nadie la comprueba.
5. **No publicar un esquema sin el bloque de "requiere criterio técnico".** Un dibujo claro que oculta una indeterminación es peor que un artículo confuso, porque el técnico actúa sobre él.

---

## Y ahora qué

Los tres primeros artículos van a salir regular. Es normal: `ESTILO.md` todavía no sabe casi nada.

A partir del cuarto o quinto, el archivo de estilo ya tiene dentro tu criterio y los dibujos salen bien a la primera.

**Esa es la inversión: no son los dibujos, es el archivo.**

---

## Un momento: ¿esto es una aplicación?

**No. Es una skill.** Conviene tenerlo claro antes de seguir.

Abre la carpeta y cuenta lo que hay: dos archivos de texto —`ESTILO.md` y `SKILL.md`—, un dibujo de referencia y los artículos ya hechos. **No hay ni una línea de programa escrita a mano.** Los `generar.py` de cada artículo los escribe Claude sobre la marcha, y son parte del resultado, no de la herramienta.

El trabajo lo hace Claude Code, que ya estaba instalado. Lo que has montado es el manual de instrucciones que sigue.

| | Skill | Aplicación |
|---|---|---|
| Qué es | Instrucciones en texto | Un programa |
| Se ejecuta sola | No, necesita a Claude | Sí |
| ¿Sabes lo que hace? | Sí, lo lees | Depende |
| ¿Puedes cambiarla? | Sí, es texto | Hay que programar |

Que sea una skill y no una aplicación es **una ventaja**, no una carencia: puedes leer entero lo que hace y cambiarlo sin saber programar.

---

## Próximos pasos recomendados

Esto tiene tres niveles. Ahora estás en el primero, y está bien estar ahí.

### 🟢 Nivel 1 — Skill *(donde estás)*

Claude lee el artículo y dibuja. Cada vez.

**Sirve para:** entender el artículo, producir material didáctico, detectar dónde la norma es ambigua.

**Limitación:** cada dibujo consume una conversación, y dos ejecuciones sobre el mismo artículo pueden dar resultados ligeramente distintos.

**Cuándo dar el salto:** cuando lleves **cinco artículos dibujados** y estés repitiendo las mismas formas.

---

### 🟡 Nivel 2 — Skill + generador

Aquí aparece el programa. Se parte el trabajo en dos:

```
Artículo (texto)
      ↓  Claude lo lee UNA vez
   ficha.json          ← los datos: magnitudes, orígenes, condiciones
      ↓  generar.py lo dibuja SIEMPRE igual
  esquema.svg
```

**Qué añades:** un archivo `scripts/generar.py` que lee un JSON y escribe el SVG. Unas 150 líneas.

**Qué ganas:**

- **Reproducibilidad.** Mismo JSON, mismo dibujo, siempre. Sin variaciones.
- **Exactitud comprobable.** El script calcula las coordenadas desde los metros y verifica que las cotas cuadran. A ojo no se detecta un error de 20 cm.
- **Regeneración en masa.** Cambias un color en `ESTILO.md` y rehaces los 40 esquemas con un bucle.
- **Coste cero por dibujo.** Ejecutar el script no consume nada.

**Cómo pedirlo, cuando llegue el momento:**

```
Tengo cinco artículos dibujados en articulos/. Analiza qué se repite
en todos y escribe scripts/generar.py: que lea un ficha.json con las
magnitudes en metros y produzca el SVG cumpliendo ESTILO.md.

Que verifique numéricamente las cotas antes de guardar.
Regenera los cinco esquemas existentes con él y comprueba que salen
iguales o mejores.
```

> ⚠️ **No te saltes el nivel 1.** El JSON solo se puede diseñar bien cuando ya has hecho varios artículos a mano y sabes qué campos hacen falta de verdad. Empezar por aquí es el error que mata estos proyectos: se construye la máquina antes de saber qué tiene que fabricar.

---

### 🔵 Nivel 3 — Comprobación sobre modelo

El dibujo explica la regla. El siguiente paso es **aplicarla a un edificio real**.

```
ficha.json  +  modelo.ifc  →  ¿cumple / no cumple / requiere criterio?
```

**Qué añades:**

- Un **IDS** para lo que se comprueba por existencia y propiedades
- Un **script con IfcOpenShell** para lo que exige geometría: distancias, alturas, áreas, círculo inscrito

> **Un aviso técnico que ahorra semanas:** IDS **no calcula geometría**. Verifica existencia, propiedades y clasificación. Todo lo que sea medir necesita código. Separar bien qué va en cada sitio es la mitad del trabajo.

**Y el resultado nunca es binario.** Tres estados:

| Estado | Significado |
|---|---|
| `CUMPLE` | La regla se satisface |
| `NO CUMPLE` | La regla se incumple |
| `REQUIERE CRITERIO` | **La norma no lo decide** |

El tercero no es un fallo del sistema: es información. Un motor que solo sabe decir sí o no producirá respuestas seguras y equivocadas sobre cuestiones que están genuinamente abiertas.

---

### El activo que se va acumulando

Con cada artículo crecen tres cosas, y la última es la más valiosa:

1. La biblioteca de esquemas
2. Las reglas de `ESTILO.md`
3. **La lista de conceptos urbanísticos que no tienen equivalente en IFC**

Ese tercer punto aparece solo. En el primer artículo de prueba ya salió: «pieza no habitable» es una clasificación normativa, no una propiedad del modelo. No existe en IFC. Hay que convenirla.

Nadie ha publicado esa lista para el planeamiento español. Se construye artículo a artículo, y es lo que queda cuando las herramientas cambien.

---

*Documentación oficial de Claude Code: https://code.claude.com/docs/en/setup*
