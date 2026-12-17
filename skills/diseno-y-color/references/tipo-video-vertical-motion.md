# Video vertical (Shorts, TikTok, Reels), animación y movimiento

## Zona segura en 1080×1920

**No hay especificación oficial en píxeles** para Shorts ni para TikTok orgánico, y los proveedores no coinciden ([adaptlypost](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide); [Reap](https://reap.video/blog/short-form-video-safe-zones)). Cifras que circulan (no verificadas):

| Plataforma | Área útil | Márgenes |
|---|---|---|
| Shorts (la más repetida) | 984×1500 | arriba 120, abajo 300, derecha 96, izquierda 0 |
| Shorts (la estricta) | 840×960 | arriba 288, abajo 672, derecha 192, izquierda 48 |
| TikTok | ~900×1492 | una línea de descripción bloquea ~80 px más abajo |
| Reels | ~996×1400 | — |
| «Caja universal» | ~900×1400 centrada | conviene subirla, no centrarla |
| Reap (editorial) | — | ~288 arriba, 480–672 abajo, 108–162 a los lados |

**Regla (la más estricta):** texto esencial dentro de **x 108–888, y 288–1248**. Deja 780 px de ancho, corrido a la izquierda porque los botones están a la derecha. Verifica en el celular después de subir.

## Portada

YouTube no deja subir una miniatura aparte para un Short: se elige un fotograma del video ([YouTube Help](https://support.google.com/youtube/answer/72431?hl=en)). La portada se diseña **dentro del video**: un fotograma estable de al menos 1 s, título grande, sin subtítulo encima.

## Subtítulos

| Fuente | Velocidad | Otros datos |
|---|---|---|
| BBC (vía Clevercast) | 160–180 palabras por minuto (~0.3 s por palabra) | 2 líneas; línea máxima = 68 % del ancho en 16:9; huecos < 1.5 s se ven entrecortados (extiende el anterior); corta en puntos lógicos ([Clevercast](https://clevercast.com/bbc-subtitling-guidelines)) |
| DCMP | 130, 140 o 160 ppm como máximo según el nivel | Se puede adelantar o atrasar hasta 15 fotogramas ([DCMP](https://dcmp.org/learn/601-captioning-key---presentation-rate)) |
| Netflix | 17 caracteres por segundo (adultos) | ([subtitle-toolset](https://subtitle-toolset.pages.dev/guides/subtitle-reading-speed/)) |

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Caja del texto esencial | x 108–888, y 288–1248; verificar en el celular | [Reap](https://reap.video/blog/short-form-video-safe-zones) (inferencia aritmética) |
| 2 | Banda de subtítulos | y ≈ 1000–1250; 2 líneas como máximo; frases de 2 a 5 palabras con la palabra activa resaltada | [Clevercast](https://clevercast.com/bbc-subtitling-guidelines) (inferencia para vertical) |
| 3 | Ritmo | ≤ 160–180 ppm; si el TTS va más rápido, condensar el subtítulo | [DCMP](https://dcmp.org/learn/601-captioning-key---presentation-rate) |
| 4 | Legibilidad | El texto se separa del fondo **por luminancia**: blanco o un acento muy claro sobre oscuro, con **contorno oscuro de 4–6 px** o más. Nada de rojo ni azul puros en trazo fino; nada de contornos finos de color | [RTINGS](https://www.rtings.com/tv/learn/chroma-subsampling) (inferencia por 4:2:0) |
| 5 | Texto de portada | ≥ 4.5:1, con caja o contorno sobre video en movimiento | [TechSmith](https://www.techsmith.com/?p=120512) |
| 6 | Codificación | H.264 High, `yuv420p`, **BT.709 en los tres campos**, rango tv, `+faststart`; 8 Mbps a 1080p 30 fps, 12 Mbps a 60 fps | [YouTube](https://support.google.com/youtube/answer/1722171) |
| 7 | Verificación | `ffprobe -show_streams` debe decir bt709 y tv | [ffmpeg trac #9167](https://trac.ffmpeg.org/ticket/9167) (inferencia) |
| 8 | Destellos | ≤ 3 por segundo; nada de flashes blancos, estroboscopio ni secuencias de destellos de más de 5 s | [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html); [BT.1702-3](https://www.itu.int/rec/R-REC-BT.1702-3-202311-I) |
| 9 | Duraciones a 30 fps | Entrada 200–300 ms (6–9 fotogramas) con decelerate; salida 150–250 ms con accelerate; cambio de escena 400–600 ms; **nunca menos de 3 fotogramas** | [Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md) (inferencia) |
| 10 | Resortes | Posición con amortiguamiento 0.9; opacidad y color con 1 | Motion.md |
| 11 | Fotograma para portada | Estable ≥ 1 s, título grande, sin subtítulo encima | [YouTube Help](https://support.google.com/youtube/answer/72431?hl=en) (inferencia) |
| 12 | Hablantes | Mismo color por voz en todos los videos, más una segunda señal (posición o etiqueta) | [DCMP](https://dcmp.org/learn/captioningkey); XAG 104 |
| 13 | Tipografía | **Una sola familia de titulares por video**; dos familias como máximo en total | — |
| 14 | Promos de un producto | Usan la paleta **del producto**; la marca del canal solo como firma | (inferencia) |
| 15 | Fondo oscuro | Si el pipeline tiene un detector de pantalla negra (p. ej. `blackdetect`), fija un piso de claridad para los fondos y no lo bajes | (inferencia de segundo orden) |

## Color en video

- **4:2:0** guarda un cuarto del color: en 1080×1920 el color vive a **540×960**. Los números rojos se ven borrosos y el texto blanco sigue nítido. Por eso el color va en **rellenos y tipografía grande**, y la legibilidad sale de la luminancia.
- ffmpeg usa **BT.601** por defecto al pasar de RGB a YUV. Las banderas `-color_*` solo etiquetan. Si no coinciden, #2A62A8 se ve como #2461AC.
- Comando de referencia (1080×1920, SDR):

```
ffmpeg -i entrada -vf "scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -profile:v high -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -movflags +faststart salida.mp4
```

- Ajustes de subida de YouTube: MP4 con moov al inicio, H.264 High progresivo, **2 B-frames** consecutivos, **GOP cerrado** de la mitad del frame rate, CABAC, bitrate variable, mismo frame rate de la grabación. HDR 1080p: 10 Mbps (30 fps) y 15 Mbps (60 fps). Audio AAC-LC u Opus, 48 kHz, estéreo 384 kbps ([YouTube Help](https://support.google.com/youtube/answer/1722171)).
- TikTok no publica cómo trata el color; mide con tus propias subidas y `ffprobe` sobre el archivo descargado.
- Valores BT.709 de un color: `color.py convertir HEX` (Y'CbCr 8 y 10 bits).

## Movimiento: tokens de Material 3

Fuente: [Motion.md](https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md).

**Duraciones (ms):**

| short1–4 | medium1–4 | long1–4 | extraLong1–4 |
|---|---|---|---|
| 50, 100, 150, 200 | 250, 300, 350, 400 | 450, 500, 550, 600 | 700, 800, 900, 1000 |

El mismo documento da duraciones heredadas que no cuadran (container transform «300 ms» para Long1, que vale 450). **Manda la tabla.** Más área o más recorrido = más duración.

**Curvas:**

| Token | Valor | Uso |
|---|---|---|
| standard | `cubic-bezier(0.2, 0, 0, 1)` | Movimiento utilitario que empieza y termina en pantalla |
| standardDecelerate | `(0, 0, 0, 1)` | Lo que **entra** |
| standardAccelerate | `(0.3, 0, 1, 1)` | Lo que **sale** |
| emphasized | trazo de dos segmentos (no es una sola bézier); en web se aproxima con `(0.2, 0, 0, 1)` | Movimiento expresivo |
| emphasizedDecelerate | `(0.05, 0.7, 0.1, 1)` | Entrada expresiva |
| emphasizedAccelerate | `(0.3, 0, 0.8, 0.15)` | Salida expresiva |
| linear | `(0, 0, 1, 1)` | Sin estilo |

**Resortes (amortiguamiento / rigidez):**

| | Spatial (posición, puede rebotar) | Effects (color, opacidad: sin rebote) |
|---|---|---|
| fast (componentes chicos) | 0.9 / 1400 | 1 / 3800 |
| default (parte de la pantalla) | 0.9 / 700 | 1 / 1600 |
| slow (pantalla completa) | 0.9 / 300 | 1 / 800 |

Fluent 2 coincide en lo esencial: el movimiento comunica, no decora; entradas que desaceleran, salidas que aceleran y más rápidas que las entradas.

## Reducir movimiento

- [ ] Web/escritorio: animaciones de desplazamiento o escala **solo** dentro de `@media (prefers-reduced-motion: no-preference)`; fundido de opacidad como alternativa ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)).
- [ ] Dónde lo activa el usuario: Windows 11 → Accesibilidad → Efectos visuales → Efectos de animación; macOS 26 → Accesibilidad → Movimiento → Reducir movimiento; iOS → Accesibilidad → Movimiento; Android 9+ → Accesibilidad → Quitar animaciones. Las apps nativas deben leer ese ajuste como valor inicial de su opción de movimiento.
- [ ] Animaciones de escala tipo «pulso» son posible disparador vestibular: sustitúyelas por opacidad.

## Destellos (resumen)

≤ 3 por segundo en cualquier segundo; destello general = cambio ≥ 10 % de luminancia con estado oscuro < 0.80 (HDR: ≥ 20 cd/m² con oscuro < 160 cd/m²); rojo saturado R/(R+G+B) ≥ 0.8; área ≤ 0.006 sr (25 % de 10°, ~341×256 px en 1024×768). Analiza a pantalla completa y los bucles mientras se repiten. Herramientas: PEAT, Harding FPA. Detalle en `contraste-accesibilidad.md`.

## Checklist antes de entregar un video

- [ ] Un video real por formato, revisado cuadro por cuadro en los momentos clave (gancho, texto, cierre).
- [ ] Texto esencial dentro de x 108–888, y 288–1248.
- [ ] Subtítulos ≤ 2 líneas, ritmo ≤ 180 ppm.
- [ ] `ffprobe` dice bt709 y tv.
- [ ] Sin destellos > 3/s; ningún rojo saturado parpadea.
- [ ] Revisado en el celular después de subir.

## Ejemplos resueltos

### 1. «Museo del Maíz»: subtítulos de un Short

**Antes:** subtítulo amarillo `#FFD400` sin contorno, en y = 1500, sobre un cielo `#CFE3F5`.

**Qué falla:** **1.09:1** y **Lc 0.0**: no se lee. Además, y = 1500 queda fuera de la caja segura (y 288–1248), debajo de la descripción y los botones.

**Después:** texto blanco con contorno `#111111` de 5 px, en la banda y 1000–1250, dos líneas como máximo. En ASS (colores en `&HAABBGGRR`, donde `00` es opaco):

```
Style: Sub,Inter,64,&H00FFFFFF,&H000000FF,&H00111111,&H00000000,-1,0,0,0,100,100,0,0,1,5,0,2,108,192,670,1
```

**Medido:** texto contra contorno, **18.88:1** (Lc −107.4); contorno contra el cielo, **14.35:1** (más de 2:1, así que el contorno cuenta según XAG 102). Márgenes: izquierda 108, derecha 1080 − 888 = 192, abajo 1920 − 1250 = 670.

### 2. «Taller Bici Norte»: la tarjeta de precio en la web

**Antes:** entrada de 80 ms con `linear`, más un «pulso» de escala que se repite; no consulta `prefers-reduced-motion`.

**Qué falla:** a 30 fps, 80 ms son **2.4 fotogramas** (el mínimo es 3). Lo que entra debe desacelerar. El pulso de escala es un posible disparador vestibular y no respeta «reducir movimiento».

**Después:**

```css
.tarjeta { opacity: 0; animation: aparecer 250ms cubic-bezier(0, 0, 0, 1) forwards; }
@keyframes aparecer { to { opacity: 1; } }
@media (prefers-reduced-motion: no-preference) {
  .tarjeta { animation-name: entrar; }
  @keyframes entrar { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
}
```

**Medido:** 250 ms = **7.5 fotogramas** a 30 fps, con decelerate; **0 pulsos**; con «reducir movimiento» queda solo el fundido.
