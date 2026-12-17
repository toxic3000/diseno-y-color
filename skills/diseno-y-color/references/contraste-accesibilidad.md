# Contraste y accesibilidad

WCAG 2.2 manda por ley; APCA avisa donde WCAG se equivoca. **Cuando los dos no coinciden, se cumplen los dos.**

Herramienta: `scripts/color.py contraste FG BG` (un par) y `scripts/color.py pares pares.json` (todos los pares reales de un tema; sale con 1 si alguno falla).

## WCAG 2.2: fórmula

1. Linealizar cada canal (0–1): `c/12.92` si c ≤ 0.04045; si no, `((c+0.055)/1.055)^2.4`.
2. Luminancia: L = 0.2126·R + 0.7152·G + 0.0722·B.
3. Contraste = (L1 + 0.05) / (L2 + 0.05), con L1 el más claro.

Fuente: [Understanding SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

- [ ] **No se redondea:** 4.499:1 no cumple 4.5:1. (#777777 sobre blanco da 4.48:1 y falla.)
- El umbral de linealización era 0.03928 antes de mayo de 2021; sin efecto práctico.
- Las letras muy finas pierden contraste real por el antialiasing: no uses pesos < 400 en texto chico.

## Umbrales

| Criterio | Qué mide | Umbral |
|---|---|---|
| 1.4.3 AA | Texto normal | **4.5:1** |
| 1.4.3 AA | Texto grande (≥ 24 px, o ≥ 18.66 px en negrita) | **3:1** |
| 1.4.6 AAA | Texto normal / grande | **7:1** / 4.5:1 |
| 1.4.11 AA | Bordes de controles, estados, foco y partes de gráficos, contra el color de al lado | **3:1** |
| 2.4.13 AAA | Indicador de foco | Perímetro de **2 px** o más y **3:1** entre con foco y sin foco |
| 2.5.8 AA | Objetivo de puntero | **24 × 24 px CSS** |
| 2.3.1 A | Destellos | **3 por segundo** como máximo |

### Detalles de 1.4.11 ([Understanding SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html))

- [ ] Los estados (seleccionado, con foco) también llegan a 3:1.
- El hover propio del autor no lo necesita.
- Los componentes deshabilitados están exentos.
- [ ] En un input, el color que cuenta es el fondo de **afuera** del campo.
- [ ] Una diferencia solo de tono (estrellas amarillas contra blancas) falla 1.4.1 ([Understanding SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)).

## Ejemplo trabajado: texto blanco sobre #2A62A8

| Paso | R | G | B |
|---|---|---|---|
| 8 bits | 42 | 98 | 168 |
| ÷ 255 | 0.16471 | 0.38431 | 0.65882 |
| Lineal | 0.02315 | 0.12214 | 0.39157 |
| × coeficiente | ×0.2126 = 0.00492 | ×0.7152 = 0.08736 | ×0.0722 = 0.02827 |

L = **0.1205**. Con blanco: 1.05 / 0.1705 = **6.16:1** (AA sí, AAA no). Con texto negro: 3.41:1 (solo texto grande). APCA, blanco sobre el azul: **Lc −85.6**, buen texto de cuerpo.

## Dos casos donde WCAG 2 se equivoca

| Color | WCAG | APCA | Lectura |
|---|---|---|---|
| Gris **#767676** sobre blanco | 4.54:1 (el gris más claro que pasa AA) | Lc 71.6 | Bien |
| #767676 sobre **negro** | **4.62:1**: «pasa» | **Lc −30.1** | Solo sirve para placeholder |
| Texto blanco sobre naranja **#FF6600** | 2.94:1: falla | Lc −60.1 | APCA lo prefiere |
| Texto negro sobre #FF6600 | 7.15:1: pasa | Lc 49.3 | APCA invierte el orden |

WCAG 2 sobrestima el contraste de los colores oscuros y **no sirve para diseñar modo oscuro** ([APCA in a Nutshell](https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html)).

## APCA (0.0.98G-4g) como control de calidad

Signo: Lc positivo = texto oscuro sobre fondo claro; negativo = texto claro sobre fondo oscuro. Se compara el valor absoluto.

| Lc | Para qué alcanza | Tamaño y peso mínimos de referencia |
|---|---|---|
| **90** | Ideal para cuerpo; también máximo sugerido para texto enorme y áreas grandes de color | Cuerpo: 18 px/300 o 14 px/400 |
| **75** | Mínimo para columnas de texto de cuerpo | 18 px/400, 16 px/500 o 14 px/700 |
| **60** | Mínimo para texto de UI que hay que leer | 24 px/400, 18 px/600 o 16 px/700 |
| **45** | Titulares grandes y pesados, íconos de contorno | 36 px/400 o 24 px en negrita |
| **30** | Placeholder, texto deshabilitado, íconos sólidos grandes | — |
| **15** | Divisores y contornos de foco gruesos; por debajo, cuenta como invisible | 5 px sólidos o más |

Fuente: [APCA in a Nutshell](https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html). Para AAA, APCA suma Lc 15 a cada nivel.

- **Estado en WCAG 3:** el borrador del **10-sep-2026** dice literalmente «contrast measure to be determined» ([W3C, WCAG 3.0](https://www.w3.org/TR/wcag-3.0/)). Las fuentes no coinciden en cuándo salió APCA del borrador (julio de 2023 según la mayoría, abril de 2026 según otra; [accessibility.build](https://accessibility.build/blog/wcag-3-september-2026-working-draft-changes)).
- Radix Colors ya lo usa como garantía: sus pasos 11 y 12 llegan a Lc 60 y Lc 90 sobre el paso 2 ([Radix](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)).

### Política

| Papel | Norma | Umbrales |
|---|---|---|
| Cumplimiento (obligatorio) | WCAG 2.2 AA | Tabla de umbrales de arriba |
| Calidad | APCA | Lc ≥ 75 en cuerpo, ≥ 60 en texto de UI, ≥ 45 en titulares grandes |

Usos que entiende `color.py` (`--uso` o campo `uso`):

| uso | WCAG mínimo | APCA \|Lc\| mínimo |
|---|---|---|
| `cuerpo` | 4.5 | 75 |
| `texto` (por defecto) | 4.5 | 60 |
| `grande` | 3 | 45 |
| `icono` | 3 | 45 |
| `no-texto` / `borde` / `foco` | 3 | 15 |
| `placeholder` | 4.5 | 30 |
| `deshabilitado` | exento | 30 |
| `decorativo` | exento | 0 |

## El patrón de las interfaces oscuras

En interfaces oscuras típicas, el **texto de tercer nivel pasa WCAG con holgura pero queda por debajo de Lc 60** en APCA. Pares medidos en apps reales (cálculo propio):

| Par (texto sobre fondo) | WCAG | APCA |
|---|---|---|
| #8E9AA8 sobre #161C24 | 5.99:1 | Lc −45.5 |
| #A6B2BF sobre #11161C | 8.43:1 | Lc −59.0 |
| #8A998B sobre #18201B | 5.56:1 | Lc −43.3 |
| #8A90A2 sobre #12151C | 5.73:1 | Lc −41.9 |
| #97A390 sobre #121910 | 6.79:1 | Lc −49.4 |
| #7F939D sobre #0A0F14 | 6.01:1 | Lc −42.2 |

**Regla:** el gris de tercer nivel se usa solo en etiquetas de **16 px o más en semibold**, o en texto no esencial. El texto chico que hay que leer usa el segundo nivel. Verifícalo con `color.py pares` con `"uso": "texto"`.

## Daltonismo

- **Rojo-verde:** ~**8 % de los hombres y 0.4 % de las mujeres** de ascendencia norte-europea ([Birch 2012](https://pubmed.ncbi.nlm.nih.gov/22472762/)): 1 de cada 12 hombres, 1 de cada 200 mujeres ([News-Medical](https://www.news-medical.net/health/Color-Blindness-Prevalence.aspx)).
- Protanopia ~1.3 % y deuteranopia ~1.2 % de los hombres. Tritanopia: muy rara; las cifras no coinciden ([WebExhibits](https://webexhibits.org/causesofcolor/2C.html)).
- **Simular gratis:** Chrome DevTools → Rendering emula protanopia, deuteranopia, tritanopia y acromatopsia ([Chrome DevTools](https://developer.chrome.com/docs/devtools/rendering/apply-effects)).

### Regla de oro (WCAG 1.4.1): nunca comunicar solo con color

- Rojo #D32F2F y verde #2E7D32 tienen casi la misma luminancia (4.98:1 y 5.13:1 contra blanco): con deuteranopia se ven casi iguales.
- [ ] Los estados se separan con **ícono y texto**: ✓ éxito, ✕ error, ! aviso, i información.
- [ ] Prueba de escala de grises: si la pantalla en gris no se entiende, falta una señal que no sea color.

### Okabe–Ito: paleta categórica probada para daltonismo

([ggokabeito](https://cran.r-project.org/web/packages/ggokabeito/readme/README.html)); contraste sobre blanco (cálculo propio):

| Color | vs blanco | Uso sobre blanco |
|---|---|---|
| #0072B2 | 5.19:1 | Texto, líneas |
| #D55E00 | 3.87:1 | Líneas, íconos |
| #009E73 | 3.42:1 | Líneas, íconos |
| #CC79A7 | 3.06:1 | Líneas, íconos |
| #56B4E9 | 2.31:1 | Solo rellenos |
| #E69F00 | 2.25:1 | Solo rellenos |
| #F0E442 | 1.32:1 | Nunca sobre blanco sin borde |

- **Escalas continuas** (mapas de calor): **cividis**, perceptualmente uniforme y apta para daltonismo ([Nuñez et al., PLOS ONE 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6070163)).

## Destellos (WCAG 2.3.1)

No más de **3 destellos en cualquier segundo**, salvo que estén por debajo de los umbrales ([Understanding SC 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)):

- **Destello general:** cambio de luminancia ≥ 10 % con el estado oscuro por debajo de 0.80.
- **Destello rojo:** cualquier transición con rojo saturado, **R/(R+G+B) ≥ 0.8** (`color.py convertir` lo calcula).
- **Área:** 25 % de un campo visual de 10°, unos **341 × 256 px** en 1024 × 768. Con HDR, el umbral de luminancia oscura es 20 cd/m².

Otras referencias:

- Xbox (XAG 118): área límite ~**20 % de la pantalla**; ~1 de cada 4,000 personas puede tener una crisis por estímulos visuales ([XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)).
- ITU: una secuencia de destellos de **más de 5 s** puede ser riesgo aunque cumpla los límites ([ITU-R BT.1702-3](https://www.itu.int/rec/R-REC-BT.1702-3-202311-I)).

Ejemplos de rojos saturados (cálculo propio): #E61A1F da **0.801** y #FF3C00 da **0.81**: ninguno puede parpadear rápido. Un rojo de alarma, de ojos de enemigo o un subtítulo «fuego» entra aquí.

## Checklist de accesibilidad antes de entregar

- [ ] Todos los pares texto/fondo reales pasan `color.py pares` (WCAG AA y APCA según uso), en **todos** los temas.
- [ ] Bordes de inputs, estados y foco ≥ 3:1 contra lo de al lado.
- [ ] Foco visible: 2 px o más, 3:1, no tapado por barras fijas (2.4.11).
- [ ] Objetivos ≥ 24 × 24 px (44 recomendado).
- [ ] Nada se comunica solo con color.
- [ ] Sin más de 3 destellos por segundo; ningún rojo saturado parpadea.
- [ ] Movimiento: respeta «reducir movimiento» (ver `tipo-video-vertical-motion.md`).
- [ ] Captura real a 2 o más anchos, mirada antes de entregar.
