# Requisitos IFC — Art. 3.2.4 apdo. 4 (Berrocales)

Qué tendría que contener un modelo para poder comprobar esta regla
automáticamente.

Tipo de comprobación:

- **IDS** — verificable por IDS: existencia, propiedades, clasificación.
- **GEO** — requiere cálculo geométrico. IDS no calcula geometría.
- **CRIT** — requiere criterio técnico: no se decide desde el modelo.

## Tabla

| Concepto normativo | ¿Existe en IFC? | Cómo se representa | Qué hay que convenir | Tipo |
|---|---|---|---|---|
| Alineación oficial (línea de calle) | **No** | `IfcAnnotation` con `IfcPolyline` en el contexto del emplazamiento, o `IfcReferent` sobre `IfcSite` | Que sea **una polilínea continua por frente**, con Pset propio que la identifique como alineación oficial. Sin esto no hay origen de medición | IDS (existencia) + GEO (uso) |
| Área de movimiento (línea de movimiento) | **No** | `IfcAnnotation` / `IfcSpace` de tipo envolvente urbanística sobre `IfcSite` | Pset propio que la distinga de la alineación cuando no coinciden. En manzana completa suelen coincidir y hay que declararlo | IDS (existencia) + GEO (uso) |
| Lindero o frente | **No** | Segmentos de la polilínea de alineación / linde de parcela | **Cómo se trocea el perímetro en frentes**: dónde empieza y acaba cada uno. Es la decisión de la que cuelga todo el 30% | CRIT |
| L, longitud total del frente | **No** (no es un dato, es un resultado) | Longitud de la polilínea del frente, descontados los chaflanes | Tolerancia de medición y qué tramos se descuentan | GEO |
| Chaflán | **No** | Tramo de la polilínea de alineación | **Marcar el tramo como chaflán** en el propio dato de alineación, para poder descontarlo de L. Sin esa marca, L sale mal y nadie lo nota | IDS (si se convenía la marca) + GEO |
| Simetría del chaflán retraído respecto a la bisectriz | **No** | — | Tolerancia angular y de posición admisible | GEO + CRIT |
| Fachada exterior | **Sí, parcialmente** | `IfcWall` / `IfcWallStandardCase` con `Pset_WallCommon.IsExternal = TRUE` | Qué capa o cara del muro es «el plano de fachada»: acabado exterior o cara estructural | IDS (IsExternal) + CRIT (qué cara) |
| «Sobre y a lo largo de» la alineación | **No** | — | Tolerancia de coincidencia entre la traza del muro exterior y la alineación (¿cm?, ¿0?) | GEO + CRIT |
| «En toda su altura» | **No** | Recorrido de los muros exteriores por todos los `IfcBuildingStorey` | Que el plano de fachada se comprueba planta a planta, no solo el contorno de planta baja | GEO |
| Mínimo del 30% | **No** | — | Cómo se acumulan tramos discontinuos y si computan los retranqueos menores | GEO |
| Actuación por manzana completa (apdos. a **y b**) | **No** | Dato del expediente, no del modelo | Pset propio sobre `IfcSite`/`IfcBuilding` con el tipo de actuación. Es lo que activa **las dos** excepciones: sin él rige el 30% general | IDS (si se convenía el Pset) + CRIT |
| Planta baja / planta primera | **Sí, parcialmente** | `IfcBuildingStorey` con `Elevation` | **Cuál es normativamente la planta baja.** `Pset_BuildingStoreyCommon` no lo dice y `Elevation = 0` no basta en parcela en pendiente | IDS (si se convenía la propiedad) + CRIT |
| Soportal | **No** | `IfcSpace` con clasificación propia, delimitado por los pilares y el cerramiento de planta baja | Que el soportal sea un espacio explícito. Si no se modela, no hay nada que medir | IDS (existencia y clasificación) |
| Pilar del soportal | **Sí** | `IfcColumn` | Nada relevante: existencia y clasificación son directas | IDS |
| Ancho interior libre del soportal ≥ 300 cm | **No** | — | Que se mide de **cara interior del pilar** a **cara exterior del paramento de planta baja**, y qué pasa si los pilares no están alineados | GEO + CRIT |
| Altura del soportal ≥ 310 cm | **No** (es un resultado) | Distancia del pavimento terminado a la cara inferior del forjado de planta primera | El valor ya está: lo fija el **art. 3.2.10.a**. Se mide como la altura libre de piso, con las mismas exigencias de modelado (solado y falso techo) | GEO |

## Lo que hay que retener

La columna «¿Existe en IFC?» dice **No** en casi todo. Los únicos conceptos con
equivalente directo son la fachada exterior (`IfcWall` + `IsExternal`) y el
pilar (`IfcColumn`). Todo el aparato urbanístico —alineación oficial, área de
movimiento, frente, chaflán, soportal, manzana completa— hay que convenirlo
con Psets propios antes de que ninguna comprobación sea posible.

Y aun convenido todo, **IDS no cierra la regla**: el 30%, la coincidencia con
la alineación, «en toda su altura» y los 3,00 m del soportal son cálculo
geométrico. IDS solo puede garantizar que los datos necesarios están en el
modelo.
