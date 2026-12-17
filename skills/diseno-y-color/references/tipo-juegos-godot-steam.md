# Videojuegos: Godot 4 y Steam

## Marco: los cuatro tipos de UI

*Beyond the HUD* (Chalmers, 2009) ([Fagerholt y Lorentzon](https://publications.lib.chalmers.se/records/fulltext/111921.pdf)):

| Tipo | Qué es |
|---|---|
| No diegética | El HUD clásico, fuera de la ficción |
| Diegética | Existe dentro del mundo del juego |
| Espacial | En la escena 3D, pero los personajes no la ven |
| Meta | Los personajes la «sienten», pero se dibuja en 2D (sangre en pantalla) |

Evidencia mixta: la salud se lee mejor en el HUD y la munición en el mundo ([Peacocke et al., 2018](https://www.yorku.ca/mack/ec2018.pdf)). En horror, el HUD casi ausente sostiene la tensión ([The Escapist](https://www.escapistmagazine.com/routine-minimal-ui-horror-immersion/)). En los incrementales la UI transmite la gran mayoría de la jugabilidad ([GCAP 2017](https://gcap2017.sched.com/event/2961e59bb5e8bad84ff6c38cb3ed290c)).

**Incremental de horror (inferencia):** enfoque mixto. Recursos, tasas y costos en un HUD no diegético; la tensión en elementos meta o diegéticos (viñeta, latido, desgaste). Jerarquía del HUD:

1. El número que crece: el más grande y con más contraste.
2. La tasa por segundo.
3. La siguiente compra asequible, resaltada.
4. Todo lo demás, atenuado.

Acierto/fallo sin depender de verde y rojo: color de la propia paleta del mundo **+ ✓ / ✕**.

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Resolución base y escalado | 1920×1080, stretch `canvas_items`, aspect `expand`. Pixel art: viewport 640×360 con escala entera | [Godot, multiple resolutions](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html) |
| 2 | Texto mínimo en PC | **18 px** de altura a 1080p (36 px a 4K), del ascendente al descendente. Consola: 26 px a 1080p | [XAG 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) |
| 3 | Steam Deck | Carácter más chico **≥ 9 px** a 1280×800 (meta: 12 px). 18 px a 1080p se ven como ~12 px en el Deck (inferencia): nada baja de **14 px a 1080p**. 30 fps como mínimo jugable | [Steam Deck compat](https://partner.steamgames.com/doc/steamdeck/compat) |
| 4 | Tamaño de UI elegible | De **100 % a 200 %**, con `content_scale_factor` | XAG 101; Godot |
| 5 | Contraste | **4.5:1**; 3:1 en texto grande (≥ 36 px a 1080p) y elementos inactivos; **7:1** en modo de alto contraste. Se mide contra la **zona menos contrastada** del fondo. El contorno cuenta si su contraste es > 2:1. Placeholder 4.5:1 | [XAG 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) |
| 6 | Fuente estilizada (terror, fantasía) | Siempre una opción sans legible | XAG 101 |
| 7 | Bloques de texto | ≤ 80 caracteres por línea, interlineado 1.5, párrafos a 2×, espaciado de letras 0.12 y de palabras 0.16, sin todo mayúsculas, alineado a la izquierda | XAG 101 |
| 8 | Subtítulos | ≤ **40 caracteres por línea** y **2 líneas**; fondo con opacidad ajustable 0–100 %; nombre de quien habla; `<` `>` para voces fuera de cuadro | [XAG 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104) |
| 9 | Destellos | ≤ 3 por segundo y menos de ~**20 % de la pantalla**; el rojo saturado (R/(R+G+B) ≥ 0.8) tiene umbral propio; sin patrones espaciales de rayas repetidas. Pasar el video por Harding FPA | [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118); [Harding](https://www.hardingfpa.com/) |
| 10 | Mando | Funciona sin tocar ajustes; los íconos de botones corresponden a la entrada activa; teclado en pantalla vía Steamworks | [Steam Deck compat](https://partner.steamgames.com/doc/steamdeck/compat) |
| 11 | Theme | **Un solo `Theme` de proyecto** con variaciones de tipo; nada de `add_theme_color_override` sueltos. `LabelSettings` tiene prioridad sobre el Theme: úsalo con cuidado | [Godot, type variations](https://docs.godotengine.org/en/stable/tutorials/ui/gui_theme_type_variations.html) |
| 12 | Fuentes | Antialiasing en **escala de grises** (el LCD deja halos en OLED); hinting Light; MSDF solo para números grandes que cambian de tamaño, con pixel range ≥ 2× el contorno; `FontVariation` para pesos y espaciado | [Godot, fonts](https://docs.godotengine.org/en/stable/tutorials/ui/gui_using_fonts.html) |
| 13 | Prueba en grises | Lo interactivo se sigue viendo en una captura desaturada | [ZURB](https://zurb.com/university/lessons/53) |
| 14 | Números grandes | Cifras tabulares (inferencia); cuidado con la deriva de los floats | [Godot Forum](https://forum.godotengine.org/t/two-lessons-from-building-an-idle-game-framework-in-godot-4-float-drift-and-simulating-balance-free-mit-number-class/145578) |
| 15 | Rachas, recompensas, temporizadores | Honestos: sin presión falsa ni castigo por ausencia (la Digital Fairness Act de la UE es propuesta, pero apunta ahí) | ver `tendencias-2026-2030.md` |

## Color en Godot

- `Color(r, g, b, a)` usa flotantes 0–1 **codificados** (sRGB). `Color.html("RRGGBBAA")`: alfa al final. `Color.hex(0xRRGGBBAA)`: alfa obligatorio al final. `to_argb32()`: alfa al principio.
- `get_luminance()` solo es correcto después de `srgb_to_linear()`.
- Bandas en degradados oscuros: `use_debanding` y HDR 2D (lineal, RGBA16).
- HDR de salida desde Godot 4.7 (Windows con `d3d12`, macOS, iOS, visionOS, Linux con Wayland). Filmic y ACES siempre dan SDR.
- `color.py convertir HEX` da el `Color(...)` y el `Color.html(...)` listos para pegar.

### Esqueleto de Theme de proyecto

Variaciones de tipo sugeridas: `TituloGrande`, `TextoCuerpo`, `NumeroRecurso` (cifras tabulares), `BotonPrimario`, `BotonPeligro`, `PanelTranslucido`. Paleta mínima: `fondo` (HUD al ~85 % de opacidad sobre la escena), `panel`, `texto`, `texto_tenue`, `acento`, `peligro_texto`; el rojo saturado del mundo **solo como relleno grande y nunca parpadea**. Valida cada par con `color.py pares`.

## Tienda de Steam

| Activo | Medida | Reglas |
|---|---|---|
| Header capsule | 920×430 | Arte, nombre y subtítulo oficial |
| Small capsule | 462×174 | **Se lee a 120×45** (y a 184×69) |
| Main capsule | 1232×706 | — |
| Vertical capsule | 748×896 | — |
| Page background | 1438×810 | — |
| Bundle | 707×232 | — |
| Biblioteca: capsule | 600×900 | — |
| Biblioteca: header | 920×430 | — |
| Biblioteca: hero | 3840×1240, **sin texto**, zona segura 860×380 | — |
| Biblioteca: logo | 1280 de ancho o 720 de alto | — |
| Capturas | Al menos **5 de 1920×1080**, solo gameplay; **al menos 4 aptas para todo público** | — |

- Desde el 1-sep-2022, las cápsulas llevan **solo arte, nombre y subtítulo oficial**: nada de «Wishlist now», premios, reseñas ni descuentos ([Steam assets](https://partner.steamgames.com/doc/store/assets/standard); [reglas](https://partner.steamgames.com/doc/store/assets/rules); [library](https://partner.steamgames.com/doc/store/assets/libraryassets)).
- Artwork Override (arte de temporada): máximo 14 días; contenido apto para PG-13.

## Niveles de la Game Accessibility Guidelines

Básico, intermedio y avanzado ([gameaccessibilityguidelines.com](https://gameaccessibilityguidelines.com/)). Como mínimo, el básico: subtítulos, remapeo de controles, texto legible, sin depender del color, opciones de dificultad y de movimiento.

## Checklist antes de entregar

- [ ] Captura del juego a 1920×1080 **y** a 1280×800 (Deck), mirada antes de entregar.
- [ ] Texto ≥ 18 px a 1080p (nada < 14 px).
- [ ] Pares del Theme validados con `color.py pares`.
- [ ] Captura desaturada: lo interactivo se distingue.
- [ ] Sin destellos > 3/s ni rojos saturados que parpadeen.
- [ ] Opción de fuente legible y escala de UI 100–200 %.

## Ejemplos resueltos

### 1. «Cripta de Neón»: la tasa por segundo no se lee

**Antes:** la etiqueta «+3.2/s» usa `Color.html("6B5F7A")` sobre el panel `#1A1423`, con 16 px a 1080p.

**Qué falla:** **3.03:1** y **Lc −21.2**: XAG 102 pide 4.5:1. Además, 16 px es menos que los 18 px de XAG 101.

**Después:** variación de tipo `NumeroRecurso` en el Theme del proyecto, con `font_color = Color.html("C2B9D3")` y 20 px. Mide contra la zona más clara de la escena que se ve a través del panel, no contra el panel solo.

**Medido:** **9.56:1** y **Lc −65.9**. 20 px a 1080p quedan en ~14.8 px en el Deck a 1280×800 (por arriba de la meta de 12 px).

### 2. «Cripta de Neón»: la alarma de cordura

**Antes:** un `AnimationPlayer` alterna cada 0.1 s un `ColorRect` a pantalla completa entre `#FF1A1A` y transparente.

**Qué falla:** son **5 destellos por segundo** (el límite es 3). `color.py convertir "#FF1A1A"` da R/(R+G+B) = **0.831**: rojo saturado, que no puede parpadear. Cubre el **100 %** de la pantalla (límite de XAG 118: ~20 %).

**Después:** una viñeta roja **fija**, de 60 px en los bordes, que sube su opacidad una sola vez en 600 ms, más un latido sonoro y el ícono ✕ junto al medidor.

**Medido:** **0 destellos**; la banda ocupa 345,600 de 2,073,600 px a 1920×1080, el **16.7 %** de la pantalla. El rojo sigue siendo saturado (0.831), pero ya no parpadea.
