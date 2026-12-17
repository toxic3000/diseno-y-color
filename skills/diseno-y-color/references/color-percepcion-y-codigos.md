# Color: percepción, medida y códigos

El color es una respuesta del ojo, no una propiedad del HEX. Este archivo junta la colorimetría que hace falta para decidir bien y todas las notaciones con un mismo ejemplo (#2A62A8).

`scripts/color.py convertir HEX` imprime todas las notaciones de esta página para cualquier color. `--alfa 0.8` muestra cómo se escribe el alfa en cada entorno.

## Percepción: reglas que salen de la biología

- Visión normal: tres conos (L, M, S) con picos cerca de **560, 530 y 420 nm**. Espectros distintos pueden verse idénticos (metámeros): 570 nm se iguala con una mezcla de 535 nm y 700 nm ([CIE 1931](https://en.wikipedia.org/wiki/CIE_1931_color_space)).
  - **Regla:** el mismo HEX se ve distinto en otra pantalla, con otra luz o sobre otro fondo. Se prueba en contexto.

| Concepto | Qué es | Dato clave |
|---|---|---|
| **Luminancia** | Medida física y lineal | La que usa WCAG |
| **Claridad** (*lightness*) | Percepción no lineal, juzgada contra el blanco | CIE L* = 116·f(Y/Yn) − 16; un gris de ~18 % de luminancia da L* = 50. La misma muestra se ve más oscura sobre fondo claro |
| **Brillo** (*brightness*) | Percepción absoluta de cuánta luz sale | — |

Fuente: [Lightness, Wikipedia](https://en.wikipedia.org/wiki/Lightness).

- **Helmholtz–Kohlrausch:** un color saturado se ve más brillante que un gris de la misma luminancia. Fuerte en rojos, rosas y azules; débil en verdes y amarillos. En aviación, una lámpara blanca necesitó cerca del doble de luminancia que el LED rojo de pista para verse igual ([Wikipedia](https://en.wikipedia.org/wiki/Helmholtz%E2%80%93Kohlrausch_effect)). Ni CIELAB, ni CIECAM02, ni OKLab lo modelan.
  - **Regla:** igualar la claridad no iguala el peso visual. Los rojos de peligro y los acentos se revisan a ojo.
- **Bezold:** las áreas pequeñas intercaladas toman el color de sus vecinas; las grandes contiguas se separan por contraste ([Wikipedia](https://en.wikipedia.org/wiki/Bezold_effect)).
  - **Regla:** el texto fino y las líneas de 1 px toman el color del fondo. Una paleta se prueba con **texto real sobre fondos reales y en los dos temas**, nunca con muestras sueltas.

## Medida

- **CIE 1931 XYZ** (observador de 2°): Y es la luminancia; (x, y) ubica el color en la «herradura». Toda gama RGB es un triángulo dentro; ninguna cubre toda la visión ([CIE 1931](https://en.wikipedia.org/wiki/CIE_1931_color_space)).
- Blancos de referencia en CSS: **D65** (x 0.3127, y 0.3290, ~6504 K) y **D50** (x 0.3457, y 0.3585, ~5003 K) ([CSS Color 4](https://www.w3.org/TR/css-color-4/)).

### Diferencia de color (ΔE)

| Medida | Qué saber |
|---|---|
| ΔE*76 | Sobrevalora los saturados. JND **≈2.3** |
| CIEDE2000 | La que recomienda la CIE ([Color difference](https://en.wikipedia.org/wiki/Color_difference)) |
| Tolerancias de industria | Automotriz: ΔE*CMC < 0.5. Impresión: normalmente ≤ 2.0 |
| **ΔEOK** (CSS) | **Un JND = 0.02** ([CSS Color 4](https://www.w3.org/TR/css-color-4/)). No se compara con las otras: un «2» de ΔE00 no tiene relación con un «0.02» de ΔEOK |

Escala práctica contra #2A62A8 (cálculo propio):

| Color | ΔEOK | Lectura |
|---|---|---|
| #2B63A9 | 0.003 | Imperceptible: es el mismo color escrito dos veces |
| #2A6AA8 | 0.023 | ≈ 1 JND |
| #457BC5 | 0.085 | Otro azul |

**Regla:** un umbral de **0.02–0.03 ΔEOK** detecta duplicados en una paleta. `color.py auditar CARPETA --umbral 0.03` los agrupa con archivo:línea.

## Por qué OKLCH y no HSL

- **OKLab** (Björn Ottosson, 23-dic-2020) nació porque CIELAB predice mal el tono, sobre todo en azules (se corren a morado). Lo usan Photoshop (degradados), CSS Color 4 y 5, Unity (degradados), el selector de Godot y la librería Python `colour` ([Ottosson](https://bottosson.github.io/posts/oklab/)). **OKLCH** es su forma cilíndrica: L (claridad), C (croma), h (tono).
- **HSL miente sobre la claridad.** Los cuatro tienen el mismo «50 %» de HSL (cálculo propio):

| `hsl(H 100% 50%)` | HEX | L de OKLCH | CIE L* | vs blanco | vs negro |
|---|---|---|---|---|---|
| amarillo | #FFFF00 | 96.8 % | 97.6 | 1.07:1 | 19.56:1 |
| verde | #00FF00 | 86.6 % | 87.8 | 1.37:1 | 15.30:1 |
| rojo | #FF0000 | 62.8 % | 54.3 | 4.00:1 | 5.25:1 |
| azul | #0000FF | 45.2 % | 29.6 | 8.59:1 | 2.44:1 |

- **HCT** (Material): su «tone» es exactamente el L* de CIELAB; tono y croma salen de CAM16 ([Material](https://material.io/blog/science-of-color-design)). El código dice que una diferencia de tono de **40 garantiza 3:1** y de **50 garantiza 4.5:1** ([material-color-utilities](https://github.com/material-foundation/material-color-utilities/)). La segunda es aproximada: tono 50 contra 100 da **4.48:1** en el peor caso (cálculo propio). Deja margen.
- **Mapeo de gama:** si un color no cabe en la pantalla, CSS Color 4 pide reducir el croma en OKLCH manteniendo L y h, con JND 0.02 ([CSS Color 4 §14](https://www.w3.org/TR/css-color-4/)). A sep-2025, Chrome y Safari todavía recortaban, lo que puede correr el tono ([Evil Martians](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)). `color.py` siempre reduce croma, nunca recorta.

## Lineal, codificado, gamas y video

- **Un HEX no es luz:** es un valor codificado con la curva sRGB por tramos. Decodificar: `c/12.92` si c ≤ 0.04045; `((c+0.055)/1.055)^2.4` en el resto. «Gamma 2.2» es solo aproximación ([CSS Color 4](https://www.w3.org/TR/css-color-4/)).
  - #808080 (punto medio codificado) tiene apenas **0.216** de luminancia; el 50 % real de luz es **#BCBCBC** (cálculo propio).
  - **Regla:** mezclar, desenfocar o hacer *alpha blending* con valores codificados deja bordes sucios y oscuros. Los motores trabajan en lineal; CSS interpola en Oklab.

| Espacio | Qué saber |
|---|---|
| Display P3 | Misma curva que sRGB y blanco D65, primarios más amplios |
| BT.2100 (HDR) | Primarios de Rec. 2020, PQ o HLG, 10–12 bits. En 10 bits de rango estrecho, negro = 64 y pico = 940 ([BT.2100](https://en.wikipedia.org/wiki/ITU-R_BT.2100)) |

- **Bandas:** 8 bits = 256 niveles por canal; en video de rango limitado solo 220 (16 a 235). Los degradados largos y oscuros hacen bandas. Godot las reduce con `use_debanding` y con HDR 2D (lineal, RGBA16) ([Godot Viewport](https://docs.godotengine.org/en/stable/classes/class_viewport.html)).
- **HDR en Godot 4.7** ([blog](https://godotengine.org/article/hdr-output-arrives-in-godot-4-7/); [docs](https://docs.godotengine.org/en/stable/tutorials/rendering/hdr_output.html)): Windows, macOS, iOS, visionOS y Linux con Wayland; no Android, X11 ni web. En Windows pide el driver `d3d12`. Los tonemappers Filmic y ACES siempre dan SDR.
- **Video SDR:** YouTube pide BT.709 en primarios, transferencia y matriz, 4:2:0, y convierte rango completo a limitado ([YouTube Help](https://support.google.com/youtube/answer/1722171)).
  - Sin indicación, **ffmpeg usa la matriz BT.601** al pasar de RGB a YUV ([ffmpeg-user](https://lists.ffmpeg.org/pipermail/ffmpeg-user/2021-April/052669.html)).
  - Las banderas `-color_*` **solo etiquetan, no convierten**: lo correcto es `scale=out_color_matrix=bt709` más las etiquetas ([trac #9167](https://trac.ffmpeg.org/ticket/9167)).
  - Si la matriz no coincide, #2A62A8 se ve como **#2461AC** (cálculo propio).
  - Comando completo: `tipo-video-vertical-motion.md`.
- **Submuestreo 4:2:0:** guarda un cuarto del color. Los números rojos se ven borrosos y el texto blanco sigue nítido ([OBS Forum](https://obsproject.com/forum/threads/color-quality-loss-due-to-chroma-subsampling.123738/); [RTINGS](https://www.rtings.com/tv/learn/chroma-subsampling)). En 1080×1920 el color vive a **540×960**. TikTok no publica cómo trata el color ([Shotcut forum](https://forum.shotcut.org/t/tiktok-platform-over-compresses-my-exports/50942)).

## Impresión

- La impresión es sustractiva (CMYK). **No hay fórmula universal RGB → CMYK**: hacen falta perfiles ICC de la prensa y del papel ([CMYK](https://en.wikipedia.org/wiki/CMYK_color_model)).
- Pantone es un sistema de nombres de tintas, no un espacio de color (inferencia).
- **Regla:** para PDFs e impresos de marca, toma el Pantone y el CMYK del manual de marca; nunca los derives del HEX.

## Un color en todas las notaciones: #2A62A8

Solo `oklch()` y `color(display-p3 …)` pueden salir de sRGB a P3 (valores con [CSS Color 4](https://www.w3.org/TR/css-color-4/), [Ottosson](https://bottosson.github.io/posts/oklab/) y [WCAG 2.2](https://www.w3.org/TR/WCAG22/); verificados con `color.py autoprueba`):

| Notación | #2A62A8 |
|---|---|
| HEX | `#2A62A8`; con alfa 80 %: CSS `#2A62A8CC`, Qt `#CC2A62A8` |
| RGB 8 bits | `rgb(42 98 168)` |
| RGB flotante codificado (0–1) | `0.1647, 0.3843, 0.6588`. Godot `Color(0.1647, 0.3843, 0.6588)` o `Color.html("2A62A8")`; WoW `CreateColor(0.165, 0.384, 0.659)` |
| **RGB lineal** (shaders, luz, luminancia) | `0.02315, 0.12214, 0.39157` (Godot: `srgb_to_linear()`) |
| HSL / HWB | `hsl(213.3 60.0% 41.2%)` / `hwb(213.3 16.5% 34.1%)` |
| XYZ-D65 | `0.12389, 0.12054, 0.38721` (Y = luminancia relativa = 0.1205) |
| CIELAB (D50) / LCh | `lab(40.65 0.63 -43.77)` / `lch(40.65 43.77 270.83)` |
| OKLab | `oklab(0.4956 -0.0315 -0.1225)` |
| **OKLCH** | `oklch(49.56% 0.1265 255.56)` |
| **Display P3** (mismo color) | `color(display-p3 0.2230 0.3794 0.6388)` |
| P3 con croma al máximo (misma L y h) | `oklch(49.56% 0.2127 255.56)`; fuera de sRGB |
| WoW | `\|cff2a62a8texto\|r` |
| Discord (embed) | `2777768` (= `0x2A62A8`) |
| Video BT.709, rango limitado | 8 bits: Y'=94, Cb=164, Cr=101. 10 bits: Y'=377, Cb=658, Cr=402 |
| Contraste WCAG | Con blanco **6.16:1** (AA sí, AAA no); con negro 3.41:1 (solo texto grande o no texto) |

## Cuándo usar cada notación

| Notación | Úsala para | No la uses para |
|---|---|---|
| HEX `#RRGGBB` / `#RRGGBBAA` | Intercambio, código de marca, Tk, Pillow, WoW (`\|cff`) | Ajustar claridad o generar escalas |
| RGB 0–255 o flotante 0–1 | APIs de bytes (Pillow, entero de Discord, `CreateColorFromBytes`) o flotantes (Godot, `CreateColor` de WoW, `setRgbF` de Qt) | Mezclar luz sin linealizar |
| RGB lineal | Shaders, iluminación, desenfoque, luminancia | Guardar colores de marca |
| HSL / HSV / HWB | Selectores pensados para personas | Escalas: miente sobre la claridad |
| CIELAB / LCh | Medir ΔE e impresión (D50) | Escalas de azul: el tono se corre a morado |
| **OKLab / OKLCH** | Escalas, temas, estados (hover = L + 0.08), interpolación | Suponer que la L da el contraste WCAG exacto |
| HCT | Contraste garantizado por distancia de tono (Material) | CSS directo: no existe ahí |
| `color(display-p3 …)` | Acentos más vivos en pantallas P3, con respaldo sRGB | Colores que deben verse idénticos en todas partes (marca corporativa) |

## El alfa cambia de lugar según el entorno

Causa número uno de errores al llevar una paleta de un proyecto a otro.

| Entorno | Forma | Dónde va el alfa | Escala |
|---|---|---|---|
| CSS | `#RRGGBBAA`, `rgb(r g b / a)` | **al final** | hex o % ([CSS Color 4](https://www.w3.org/TR/css-color-4/)) |
| Pillow (`ImageColor`) | `#rgba`, `#rrggbbaa`, `rgb()`, `rgba()`, `hsl()`, `hsv()` | **al final** | 0–255; no acepta `oklch` ([Pillow](https://pillow.readthedocs.io/en/stable/reference/ImageColor.html)) |
| Qt (`QColor`) | `#AARRGGBB` (desde Qt 5.2) | **al principio** | hex, o 0–1 con `setRgbF` ([Qt 6](https://doc.qt.io/qt-6/qcolor.html)) |
| Tk / Tkinter | `#RGB`, `#RRGGBB`, `#RRRGGGBBB`, `#RRRRGGGGBBBB` | **sin alfa** | hex hasta 16 bits; `#3a7` = `#3333aaaa7777` ([Tk_GetColor](https://www.tcl-lang.org/man/tcl8.6/TkLib/GetColor.htm)) |
| Godot `Color.html()` / `to_html()` | `RRGGBBAA`, `#` opcional | **al final** | hex; `Color(r,g,b,a)` de 0 a 1 ([Godot Color](https://docs.godotengine.org/en/stable/classes/class_color.html)) |
| Godot `Color.hex()` | `0xRRGGBBAA` (un `0xRRGGBB` se lee como `0x00RRGGBB`) | **al final, obligatorio** | entero |
| Godot `to_argb32()` | ARGB | **al principio** | 8 bits |
| WoW, código de escape | `\|cAARRGGBB…\|r` | **al principio, pero se ignora**: siempre `ff` | hex ([Warcraft Wiki](https://warcraft.wiki.gg/wiki/UI_escape_sequences)) |
| WoW `CreateColor` / `SetTextColor` | r, g, b, a | — | 0–1; `CreateColorFromBytes` usa 0–255 ([ColorMixin](https://warcraft.wiki.gg/wiki/ColorMixin)) |
| Discord (embed) | entero `0xRRGGBB` | sin alfa | `int("2A62A8", 16)` = 2777768 ([Discord Docs](https://docs.discord.com/developers/resources/message)) |

**Trampa:** un `#2A62A8CC` de CSS pegado en Qt se lee como alfa `2A` y color `62A8CC`: otro color. Al portar, convierte con `color.py convertir HEX --alfa A`.

## Soporte en navegadores (diciembre de 2026)

Se puede usar sin polyfill:

| Función | Estado | Detalle |
|---|---|---|
| `color()` | 95.43 % de uso global ([caniuse](https://caniuse.com/css-color-function)) | — |
| Sintaxis relativa (`oklch(from var(--c) …)`) | 93.96 %; completa desde Chrome 131, Firefox 133, Safari 18 ([caniuse](https://caniuse.com/css-relative-colors)) | Los canales son números: `calc(l + 20%)` es inválido; se escribe `calc(l + 0.2)` ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Using_relative_colors)) |
| `color-mix()` | Todos los navegadores desde mayo de 2023 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix)) | — |
| `light-dark()` | Desde mayo de 2024 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark)) | Necesita `color-scheme: light dark` |
| `contrast-color()` | Recién disponible, desde abril de 2026 (Chrome 147, Firefox 146, Safari 26) ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/contrast-color)) | Solo devuelve blanco o negro. Sobre #2277D3 elige negro (4.65:1 contra 4.52:1), poco legible en texto chico. **En botones de marca, fija el color del texto a mano** |

Las apps de escritorio con WebView2 (Chromium, p. ej. pywebview en Windows) pueden usar todo esto (inferencia, no verificada en la documentación de pywebview).

### Plantilla CSS

```css
:root{
  color-scheme: light dark;
  --marca: oklch(49.56% 0.1265 255.56);                       /* = #2A62A8 */
  --marca-hover: oklch(from var(--marca) calc(l + 0.08) c h);
  --marca-suave: color-mix(in oklch, var(--marca) 15%, white);
  --fondo: light-dark(oklch(98% 0.005 256), oklch(18% 0.02 256));
}
@media (color-gamut: p3){ :root{ --marca: oklch(49.56% 0.21 255.56); } }
.btn{ background: var(--marca); color: #fff; }  /* texto fijado a mano */
```

## Fuera de la web

- **Python:** ColorAide maneja OKLCH, P3, HCT, CAM16, contraste y mapeo de gama ([ColorAide](https://facelessuser.github.io/coloraide/)). Para algo rápido sin dependencias, `scripts/color.py` (solo biblioteca estándar).
- **Godot:** `get_luminance()` solo es correcto si antes pasas el color por `srgb_to_linear()` ([Godot Color](https://docs.godotengine.org/en/stable/classes/class_color.html)).
- **WoW:** define cada color una sola vez con `CreateColor` y genera el texto con `WrapTextInColorCode`, para que HEX y flotantes no se desincronicen ([ColorMixin](https://warcraft.wiki.gg/wiki/ColorMixin)).
