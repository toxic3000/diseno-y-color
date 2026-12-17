# Paletas y tokens

Once pasos de claridad fija, tres capas de tokens y modo oscuro remapeado. El problema típico de un portafolio no es de gusto sino de **duplicación**: colores definidos en el mismo archivo donde se usan. La salida es **un archivo de tokens por familia de marca**.

Herramienta: `scripts/color.py escala HEX` genera la escala; `--anclas 400=#...,300=#...` fija pasos que ya existen (logo, color aprobado); `--formato css|json|dtcg` la exporta.

## El método de 11 pasos

| # | Qué haces | Cómo sabes que quedó bien |
|---|---|---|
| 1 | Conviertes el color de marca a OKLCH (`color.py convertir`, oklch.com o ColorAide) | Tienes anotados L, C y h |
| 2 | Fijas una **curva de claridad igual para todos los tonos**. Tailwind, de 50 a 950: **97, 93.2, 88.2, 80.9, 70.7, 62.3, 54.6, 48.8, 42.4, 37.9 y 28.2 %** ([Tailwind](https://tailwindcss.com/docs/colors)) | Cualquier `-600` contrasta casi igual que los demás |
| 3 | **Adelgazas el croma en los extremos** (el azul de Tailwind va de 0.014 en 50 a 0.214 en 500 y a 0.091 en 950) | El 50 y el 950 se ven limpios, no sucios |
| 4 | **Desplazas el tono hacia los oscuros** (el azul de Tailwind sube de 254.6° a 267.9°). Amarillos y verde-lima se ensucian al oscurecer: cada tono tiene su propio límite oscuro ([Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides)) | El paso más oscuro no se ve lodoso |
| 5 | **Ajustas a sRGB bajando el croma** (no recortando); defines aparte la variante P3 si quieres | Ningún canal fuera de 0–255 |
| 6 | Validas **pares reales**, no colores sueltos, en los dos temas: WCAG ≥ 4.6:1 (con margen) y APCA ≥ 60 en UI y ≥ 75 en cuerpo | Tienes una tabla de pares (`color.py pares`) |
| 7 | Aplicas la **regla de distancia**: Stripe usa 5 niveles para texto pequeño y 4 para íconos y texto grande ([Stripe](https://stripe.com/blog/accessible-color-systems)); con la curva de Tailwind hacen falta **6 y 5** (ver abajo) | `color.py escala` imprime la distancia mínima real |
| 8 | Creas **tokens semánticos** que apuntan a los primitivos; los componentes solo consumen semánticos | No queda ni un HEX en los componentes (`color.py auditar`) |
| 9 | El modo oscuro **reasigna** los semánticos; no invierte colores | Revalidas con APCA |
| 10 | Exportas a **DTCG 2025.10** y de ahí a CSS, Python, Lua, C# y GDScript | Un solo archivo fuente por marca |
| 11 | Simulas daltonismo (Chrome DevTools, Color Oracle) | Los estados se distinguen sin color |

- **Pasos recomendados: 11 a 12 por tono.** Con menos se pierden hover y activo; con más, los vecinos se vuelven indistinguibles.
- La misma curva para todos los tonos permite intercambiar `accent` por `danger` sin revalidar todo, **salvo amarillos y verde-lima**, que llevan texto oscuro (como en Radix).

## Ejemplo resuelto: escala desde #2A62A8

`color.py escala "#2A62A8"` reproduce exactamente esta tabla (cálculo propio):

| Paso | OKLCH | HEX | vs blanco | vs negro |
|---|---|---|---|---|
| 50 | 97.0% 0.014 253.6 | #EFF6FE | 1.09 | 19.28 |
| 100 | 93.2% 0.032 253.6 | #DAEAFE | 1.22 | 17.18 |
| 200 | 88.2% 0.058 254.6 | #BFDBFF | 1.42 | 14.79 |
| 300 | 80.9% 0.095 254.6 | #97C4FD | 1.81 | 11.63 |
| 400 | 70.7% 0.131 255.6 | #67A3F1 | 2.60 | 8.09 |
| 500 | 62.3% 0.146 255.6 | #4588DD | 3.61 | 5.82 |
| 600 | 54.6% 0.146 255.6 | #2D70C3 | **4.98** | 4.22 |
| 700 (≈ marca) | 48.8% 0.146 255.6 | #195FB0 | 6.35 | 3.31 |
| 800 | 42.4% 0.131 258.6 | #1A4B94 | 8.47 | 2.48 |
| 900 | 37.9% 0.109 260.6 | #1D407B | 10.14 | 2.07 |
| 950 | 28.2% 0.080 263.6 | #142750 | 14.63 | 1.44 |

- **600 es el primer paso que pasa 4.5:1 con blanco.**
- Distancia entre pasos (peor par, cálculo propio): a 4 pasos el mínimo es 2.38:1 (50/400); a 5 pasos, 3.31:1 (50/500); a 6 pasos, **4.57:1** (50/600). El par 100/600 da 4.07:1, no 4.5:1.
- **Regla con esta curva:** 5 pasos de distancia para íconos y texto grande (3:1); **6 pasos para texto pequeño** (4.5:1), **7 en lima, verdes, turquesa, cian y gris** (medido en 16 tonos; ver `tablas-sin-script.md`). La regla de Stripe (5/4) vale para la curva de Stripe, no para cualquiera: mide siempre con `color.py escala`.
- Plan de croma de `color.py`: croma pico = croma de la base × 1.15, multiplicado por 0.10, 0.22, 0.40, 0.65, 0.90, 1, 1, 1, 0.90, 0.75 y 0.55; giro de tono −2, −2, −1, −1, 0, 0, 0, 0, +3, +5, +8 grados; ajuste de gama por croma.

### Escala anclada (colores que ya existen)

Si el logo o un color aprobado no deben cambiar, se fijan como anclas y el resto se interpola:

```
color.py escala "#0F766E" --anclas 700=#0F766E,300=#5EEAD4 --formato css --prefijo marca
```

El precio de respetar el logo exacto es que los saltos de claridad entre anclas no son parejos. Revisa la tabla y, si hace falta, pasa una curva propia de 11 claridades OKLCH, de claro a oscuro, con `--curva 98,95,91,85,75,66,57,49,41,33,24`.

## Tres sistemas de referencia

| Sistema | Cómo organiza la escala |
|---|---|
| **Radix** | 12 pasos con rol fijo: 1 fondo de app; 2 fondo sutil (tarjetas, sidebars); 3 fondo de componente; 4 hover; 5 activo/seleccionado; 6 bordes sutiles no interactivos; 7 bordes de componentes interactivos; 8 bordes fuertes y anillos de foco; **9 sólido de marca** (máximo croma); 10 hover del sólido; **11 texto de bajo contraste**; **12 texto de alto contraste**. Garantía: 11 llega a **Lc 60** y 12 a **Lc 90** sobre el paso 2. El 9 lleva texto blanco salvo **Sky, Mint, Lime, Yellow y Amber**, que llevan texto oscuro en 9 y 10 ([Radix](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)) |
| **Material 3** (especificación de 2021) | Tonos por rol en claro / oscuro: primary 40/80, onPrimary 100/20, primaryContainer 90/30, surface 98/6, outline 50/60 ([color_spec_2021.ts](https://raw.githubusercontent.com/material-foundation/material-color-utilities/main/typescript/dynamiccolor/color_spec_2021.ts)). El código actual ya usa una especificación 2026: estos tonos pueden haber cambiado ([material_dynamic_colors.ts](https://raw.githubusercontent.com/material-foundation/material-color-utilities/main/typescript/dynamiccolor/material_dynamic_colors.ts)) |
| **Adobe Leonardo** | Genera colores a partir de razones de contraste objetivo (3, 4.5, 7) contra un fondo; temas adaptativos; exporta tokens en formato W3C; open source (`@adobe/leonardo-contrast-colors`) ([Leonardo](https://leonardocolor.io/)) |

**Stripe:** al amarillo se le dio el mismo rango de contraste que al azul. En el Badge, fondo y texto suben un nivel juntos para mantener el contraste en todos los colores ([Stripe](https://stripe.com/blog/accessible-color-systems)).

## Tokens en tres capas

| Capa | Qué guarda | Ejemplo |
|---|---|---|
| **Primitivos** | La escala cruda | `blue.700 = #0162A8` |
| **Semánticos** | El rol del color | `color.text`, `color.accent`, `color.danger` |
| **Componente** | Solo cuando hace falta | `button.primary.bg = {color.accent}` |

- Nomenclatura: `{categoría}.{rol}.{variante}.{estado}`, p. ej. `color.accent.solid.hover`.
- Formato: DTCG 2025.10, referencias `{grupo.token}` (ver `fundamentos-ux.md`). La jerarquía de tres capas es convención, no la impone la especificación.
- [ ] Un archivo de tokens por **familia de marca** (no uno global que amarre productos distintos).
- [ ] Desde ese archivo se generan las salidas de cada entorno (CSS, constantes de Python/PIL, Lua, GDScript, enteros de Discord).
- [ ] Una prueba automática que falla si aparece un color literal fuera del módulo de tokens.
- [ ] Al migrar productos que ya están en uso, conserva los **nombres** de los temas y cambia solo los valores; migra versión por versión, no todo de golpe.

### Semánticos con valores (cálculo propio)

| Token | Claro | Oscuro | Verificación |
|---|---|---|---|
| `color.bg` | #FAFAFB | #0F1115 | — |
| `color.surface` | #FFFFFF | #171A21 | — |
| `color.text` | #1A1D23 | #E6E8EC | Claro 16.18:1 (Lc 100.9). Oscuro 15.40:1 (Lc −92.3) |
| `color.text-muted` | #5B6472 | #9AA3B2 | Claro 5.73:1. Oscuro 6.84:1 pero **Lc −50.8**: súbele la claridad |
| `color.accent` (fondo de botón) | brand-700 #0162A8, texto blanco | brand-400 #5AA6EE, texto #0F1115 | Claro 6.34:1. Oscuro 7.31:1 |
| `color.danger` | #B3261E con texto blanco (6.54:1) | #F2B8B5 sobre oscuro (≈ 10.9:1) | — |

## Modo oscuro

- **Fondos:** gris muy oscuro en áreas grandes, no negro puro. La guía de Material 2 (#121212 con capas blancas por elevación) quedó **reemplazada** en marzo de 2023 por superficies por tono de Material 3: en oscuro, tonos 4, 6, 10, 12, 17, 22 y 24 ([Material](https://material.io/blog/tone-based-surface-color-m3)).
- **Elevación:** a más elevación, superficie más clara. **Acentos:** se aclaran y pierden saturación (tono 80 en lugar de 40).
- **Texto:** el texto largo va en gris claro, no en blanco puro. Sobre negro puro, texto cercano a **#CCCCCC** por el halo del blanco ([APCA #111](https://www.github.com/Myndex/SAPC-APCA/discussions/111)). Lc 90 es el máximo sugerido para titulares enormes.
- **Negro puro:** solo ahorra batería en OLED y produce barrido (*smearing*) al hacer scroll ([Lookup](https://medium.com/lookup-design/designing-a-dark-theme-for-oled-iphones-e13cdfea7ffe)). Hay estudios sin diferencias significativas de fatiga entre claro y oscuro ([NN/g](https://nngroup.com/articles/dark-mode-users-issues)).

### Receta (inferencia)

| Elemento | Valor |
|---|---|
| Fondo | L de OKLCH de **15 a 20 %** (#0F1115–#141218) |
| Cada nivel de elevación | **+3 a 5** puntos de L |
| Texto | L de **90 a 93 %** (#E6E8EC) |
| Acento | Paso **300–400** de la escala |
| Excepciones válidas al negro puro | Video, lectores nocturnos en OLED y HUD de juego, con texto en #CCCCCC–#E0E0E0 |

**Cuidado de segundo orden:** en video, un fondo muy oscuro puede hacer que un detector automático de pantalla negra (p. ej. `blackdetect` de ffmpeg) cuente la escena como negra. Si el pipeline usa uno, fija un piso de claridad para los fondos de video y respétalo.

## Gráficas

([Datawrapper, Muth 2022](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides))

- [ ] **De 3 a 10 colores categóricos**, cada uno con luminosidad distinta para que sobrevivan en grises.
- [ ] Gris para el contexto, «Otros» y los ejes.
- [ ] El color de marca solo en la categoría principal.
- [ ] Escalas divergentes = dos secuenciales unidas en su color más claro.
- [ ] Positivo/negativo: **azul y rojo** mejor que verde y rojo.
- [ ] Categórica para daltonismo: Okabe–Ito; continua: cividis (ver `contraste-accesibilidad.md`).
- Paleta «IBM» que circula (#648FFF, #785EF0, #DC267F, #FE6100, #FFB000): no confirmada en una página oficial de IBM ([UNC](https://ainslielab.web.unc.edu/wp-content/uploads/sites/12416/2024/01/Color-palettes-that-can-be-seen-by-the-color-blind.pdf)).

## Folclore: no lo uses como regla

- **60-30-10:** viene de la decoración de interiores, sin origen documentado ni estudios ([UI/UX Jobs Board](https://uiuxjobsboard.com/terms/ui-design/60-30-10-rule); [Livingetc](https://www.livingetc.com/us/advice/is-the-60-30-10-rule-outdated)). Punto de partida de jerarquía, no regla; en dashboards y juegos el acento suele quedar muy por debajo del 10 %.
- **Psicología del color:** el color influye, pero el campo es demasiado joven para recomendaciones aplicadas ([Elliot y Maier 2014](https://pubmed.ncbi.nlm.nih.gov/23808916/)). Las tablas de «significados» son marketing. No prometas que un color «convierta».
- **Significados culturales que sí están documentados (México):** el **rosa mexicano** (Ramón Valdiosera; [La Nación/BBC](https://www.lanacion.com.ar/sociedad/3-colores-que-mexico-le-dio-al-mundo-voluntaria-o-involuntariamente-nid24122024)) y el **naranja del cempasúchil**, ligado al Día de Muertos ([Expansión](https://expansion.mx/tendencias/2025/10/17/camino-de-petalos-de-cempasuchil-que-significa)). No uses ese naranja como color de error (inferencia).
- **Armonías** (complementarios, triádicas): teoría estándar no verificada con fuentes. En OKLCH se aplican rotando el tono y manteniendo la L.

## Herramientas, gratis primero

| Herramienta | Para qué | Costo | Enlace |
|---|---|---|---|
| `scripts/color.py` | Contraste, conversiones, escalas, auditoría | Gratis, incluido | — |
| oklch.com | Selector OKLCH | Gratis | [oklch.com](https://oklch.com) |
| Huetone | Escalas accesibles en Oklab con APCA | Gratis, open source* | [huetone.ardov.me](https://huetone.ardov.me) |
| Adobe Leonardo | Escalas por contraste objetivo; exporta tokens W3C | Open source | [leonardocolor.io](https://leonardocolor.io/) |
| Radix custom palette | 12 pasos con roles y garantías APCA | Gratis, MIT* | [radix-ui.com/colors/custom](https://www.radix-ui.com/colors/custom) |
| Realtime Colors | Ver la paleta aplicada en una página | Gratis* | [realtimecolors.com](https://www.realtimecolors.com) |
| Accessible Palette | Escalas con luminosidad consistente (CIELAB) | Gratis* | [accessiblepalette.com](https://accessiblepalette.com) |
| WebAIM Contrast Checker | WCAG 2 | Gratis* | [webaim.org](https://webaim.org/resources/contrastchecker/) |
| Calculadora APCA | Lc | Gratis* | [apcacontrast.com](https://www.apcacontrast.com) |
| Chrome DevTools | Emulación de daltonismo | Gratis | — |
| Color Oracle | Simulador de daltonismo (lo citan las guías de Xbox) | Gratis | [XAG 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) |
| Sim Daltonism | Simulador en pantalla (solo macOS/iOS) | Gratis* | [michelf.ca](https://michelf.ca/projects/sim-daltonism/) |
| ColorBrewer | Esquemas para mapas y gráficas | Gratis* | [colorbrewer2.org](https://colorbrewer2.org) |
| Coolors, Stark | Inspiración / plugin de accesibilidad | Freemium* | [coolors.co](https://coolors.co), [getstark.co](https://www.getstark.co) |

\* Precio o licencia no verificados en diciembre de 2026. Falta confirmar un simulador de daltonismo de pantalla completa para Windows.

Flujo mínimo gratis: marca → `color.py convertir` → `color.py escala` (o Huetone/Leonardo) → probar en Realtime Colors o en la app real → `color.py pares` → simular daltonismo → exportar a DTCG.
