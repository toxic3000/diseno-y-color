# Apps de escritorio, web y dashboards

Lo que más rinde aquí es la disciplina de tokens y validar pares reales. Fallas típicas: grises oscuros que pasan WCAG pero no APCA, y colores literales repartidos por el código.

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Texto normal, en todos los temas | ≥ 4.5:1 (apunta a 4.6) | [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) |
| 2 | Texto grande (≥ 24 px, o ≥ 18.66 px en negrita) | ≥ 3:1 | WCAG 1.4.3 |
| 3 | Bordes de controles, estados, foco, partes de gráficos | ≥ 3:1 contra el color de al lado | [WCAG 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) |
| 4 | Texto de UI en tema oscuro | APCA Lc ≥ 60 (cuerpo: ≥ 75) | [APCA](https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html) |
| 5 | Objetivos de clic | ≥ 24 × 24 px (mínimo AA); recomendado 44 × 44 (48 dp en Android) | [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/); [Fluent 2](https://fluent2.microsoft.design/layout) |
| 6 | Espaciado | Múltiplos de 4 px (rampa 0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56; 2, 6 y 10 solo para íconos) | Fluent 2 |
| 7 | Foco visible | No tapado del todo por barras fijas (2.4.11); indicador ≥ 2 px con 3:1 (AAA) | WCAG 2.2 |
| 8 | Tiempos de respuesta | < 0.1 s instantáneo; > 1 s indicador de trabajo; > 10 s barra de progreso y botón de cancelar | [NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/) |
| 9 | Estados | Ícono + texto + color, nunca solo color; la simulación de daltonismo no pierde información | [WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) |
| 10 | Movimiento | Desplazar o escalar solo con `prefers-reduced-motion: no-preference`; en los demás casos, fundido de opacidad | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) |
| 11 | Largo de línea del texto de lectura | 50–75 caracteres | [Baymard](https://baymard.com/blog/line-length-readability) |
| 12 | Dashboard de vigilancia | Una pantalla sin scroll; un color fijo por serie; leyenda arriba o abajo; de 3 a 10 colores categóricos de **una paleta publicada, tal cual y nombrada en el código** (Okabe–Ito; ver `tablas-sin-script.md`), sin mezclar tonos de otras paletas | [Few](https://www.informationweek.com/government/dashboard-confusion-2); [Carbon](https://carbondesignsystem.com/data-visualization/dashboards); [Datawrapper](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides) |
| 13 | Funciones de IA | Etiqueta con texto (no solo ✨); botón Detener si la espera pasa de 10 s; Editar, Reintentar y Deshacer junto al resultado; confirmar antes de publicar, borrar o comprar | [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/generative-ai); [NN/g](https://www.nngroup.com/articles/ai-sparkles-icon-problem/) |
| 14 | Colores en componentes | Cero HEX literales: solo tokens semánticos | Práctica de tokens ([DTCG](https://www.designtokens.org/faq/)) |
| 15 | Temas | Claro, oscuro y contraste aumentado; respetar «reducir transparencia» y «reducir movimiento» del sistema | [Apple](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) |
| 16 | Retícula y cortes | 12 columnas; cortes en 320, 480, 640, 1024, 1366, 1920 px | Fluent 2 |

## Cómo comprobarlo

1. `color.py auditar CARPETA`: cuántos literales hay y qué casi-duplicados conviene fundir en un token.
2. Lista los pares texto/fondo de cada tema en un JSON y corre `color.py pares pares.json` (incluye `"uso"`: `cuerpo`, `texto`, `grande`, `no-texto`, `placeholder`…).
3. **Captura real de la app a 2 o más anchos** (por ejemplo 375 y 1366 px, o el ancho mínimo y el máximo de la ventana), en cada tema, y mírala antes de entregar. Sin captura no se da por hecho un cambio visual.
4. Simula daltonismo (Chrome DevTools → Rendering) o pasa la captura a escala de grises: los estados deben seguir distinguiéndose.

## CSS moderno que ya se puede usar

- `oklch()`, `color-mix()`, `light-dark()` con `color-scheme: light dark`, sintaxis relativa `oklch(from var(--c) calc(l + 0.08) c h)`.
- `contrast-color()` solo elige blanco o negro: en botones de marca fija el texto a mano.
- Plantilla: `color-percepcion-y-codigos.md`.

## Escritorio sin CSS (Tkinter, CustomTkinter, Qt)

- [ ] Los colores salen de un módulo de tokens, no de literales en cada widget.
- [ ] Tk no tiene alfa: para translucidez, precalcula el color mezclado (en lineal).
- [ ] Qt pone el alfa al principio (`#AARRGGBB`): convierte, no copies un `#RRGGBBAA` de CSS.
- [ ] Escalado por DPI activado; tamaños en puntos o escalados, no píxeles fijos.

## Agentes y pilotos automáticos

Un agente que trabaja solo necesita un **panel de estado**: pasos hecho/en curso/pendiente, paso actual con nombre, pausa o cancelación, y registro de lo publicado con forma rápida de deshacer. En un piloto automático, ese registro reemplaza la confirmación previa (inferencia; ver `fundamentos-ux.md`).

## Ejemplos resueltos

### 1. «Huerta»: dashboard de riego en tema oscuro

**Antes:** la etiqueta «Última lectura: hace 3 min» (13 px) usa `--texto-terciario: #7A8594` sobre `--fondo: #161B22`.

**Qué falla:** WCAG da **4.62:1** y pasa, pero APCA da **Lc −35.2**: no llega a 60, el mínimo de texto de UI. Es el patrón de las interfaces oscuras (ver `contraste-accesibilidad.md`).

**Después:** lo que hay que leer usa `--texto-secundario: #B4BFCC`; el terciario queda solo para etiquetas de 16 px o más en semibold.

**Medido:** `color.py contraste "#B4BFCC" "#161B22" --uso texto` → **9.28:1** y **Lc −65.9**. Pasan los dos.

### 2. «Panadería Luna»: botón y campo de la tienda web

**Antes:**

```css
.btn-primario { background: #F28C28; color: #FFFFFF; }
input { border: 1px solid #D0D5DD; }  /* sobre #FFFFFF */
```

**Qué falla:** el texto del botón da **2.45:1** (Lc −52.8). El borde del campo da **1.47:1**, menos de 3:1 (1.4.11): el campo casi no se ve. Poner texto oscuro `#2A1600` sobre el mismo naranja da **7.05:1**, pero **Lc 54.2**: pasa WCAG y no APCA, y aquí se cumplen los dos.

**Después:**

```css
.btn-primario { background: var(--accion-fondo); color: var(--accion-texto); }  /* #B85400 y #FFFFFF */
input { border: 1px solid var(--borde-control); }                                 /* #7D8799 */
```

**Medido:** blanco sobre `#B85400`, **4.88:1** y **Lc −78.5**; borde `#7D8799` contra blanco, **3.62:1**.
