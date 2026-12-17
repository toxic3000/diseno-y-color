---
name: diseno-y-color
license: MIT
description: Reglas medibles de diseño, color y accesibilidad (diciembre de 2026). Úsala SIEMPRE que diseñes o cambies UI, tema (theme), CSS, colores, paleta, contraste, modo oscuro (dark mode), design tokens, tipografía, gráficas, paneles o dashboards (matplotlib, Plotly, Chart.js); apps móviles (iOS, Android, SwiftUI, Compose, React Native, Flutter); correo HTML (email, newsletter); documentos, PDF, impresión o presentaciones (slides); subtítulos, overlays, miniaturas o portadas de video vertical (Shorts, TikTok, Reels); tiempos de animación o motion; UI o HUD de videojuegos (Godot, arte de tienda de Steam); UI de addons de World of Warcraft; embeds de Discord; diseño de errores o paginación de una API; o la salida de un CLI. Trae umbrales WCAG 2.2 y APCA, escalas OKLCH, tokens DTCG, notaciones de color por entorno (CSS, Pillow, Qt, Tk, Godot, WoW, Discord, BT.709) y un script (scripts/color.py) para medir contraste, convertir, generar escalas y auditar colores literales.
---

# Diseño y color

Reglas que se pueden comprobar con un número. Lo estándar gana y lo expresivo se dosifica. Vigente a diciembre de 2026; próxima revisión: junio de 2027 (ver `CHANGELOG.md`).

## Flujo de trabajo

1. **Identifica el tipo de proyecto y lee su referencia** (tabla «Dónde está cada cosa»): escritorio, web o dashboard; app móvil; correo HTML; documento, PDF o presentación; juego; video o motion; API, CLI o bot; addon de WoW. Cada una termina con dos ejemplos resueltos (antes, qué falla, después, medido). Si toca color, lee también `references/contraste-accesibilidad.md`.
2. **Si existe `references/mis-proyectos.local.md`, lee la sección del proyecto que vas a tocar y obedece sus decisiones.** Lo que diga ahí manda sobre estas reglas cuando chocan (paletas aprobadas, colores congelados, pisos de claridad, marcas blancas).
3. **Aplica las reglas no negociables** (abajo).
4. **Verifica antes de entregar:**
   - Pares reales texto/fondo con `scripts/color.py pares` (o `contraste`), en todos los temas.
   - Literales nuevos con `scripts/color.py auditar` si tocaste muchos archivos.
   - **Captura real a 2 o más anchos** (p. ej. el mínimo y el máximo de la ventana; 1920×1080 y 1280×800 en juegos; el video en 1080×1920), **mirada** antes de decir que quedó. Obligatorio en cualquier cambio visual. El código no es la pantalla.
   - **Sin terminal** (claude.ai, sesión sin permiso de ejecutar): no te detengas ni mandes al usuario a correr el script. Entrega el resultado completo con `references/tablas-sin-script.md` (escalas, grises y paletas ya medidas, receta CSS sin convertir nada) o la fórmula, y da las cifras con dos decimales como medidas: nunca «~», «aprox.» ni «calculado a mano, verifícalo». Lo que no pudiste comprobar (capturas, pares raros) va en una sola línea al final.
5. **Reporta cada par de color que cambiaste, con su cifra antes y después**, en una tabla corta: `#6B6B6B` sobre `#2B2B2B` 2.66:1 → `#B0B0B0` sobre `#2B2B2B` 6.53:1. Incluye los dos temas si hay modo oscuro.
6. **Declara en una línea qué reglas aplicaste**, p. ej.: «Diseño: WCAG AA + APCA (14 pares con color.py), tokens sin literales, escala OKLCH, reduced-motion, capturas a 375 y 1366 px».

## Reglas no negociables

1. **WCAG 2.2 AA es el piso legal.** Texto normal ≥ **4.5:1** (apunta a 4.6); texto grande (≥ 24 px, o ≥ 18.66 px en negrita) ≥ **3:1**; bordes de controles, estados, foco y partes de gráficas ≥ **3:1** contra lo de al lado. **No se redondea**: 4.499 falla.
2. **APCA es el control de calidad**, sobre todo en modo oscuro: |Lc| ≥ **75** en cuerpo, ≥ **60** en texto de UI, ≥ **45** en titulares grandes e íconos, ≥ 30 placeholder, ≥ 15 divisores. Si WCAG y APCA no coinciden, se cumplen los dos. El gris de tercer nivel en oscuro suele pasar WCAG y quedar en Lc ~−45: solo en etiquetas ≥ 16 px semibold.
3. **Nunca comunicar solo con color.** Estado = ícono + texto + color (✓ ✕ ! i). La captura en escala de grises debe seguir entendiéndose.
4. **Tokens, no literales.** Primitivos → semánticos → componente; los componentes solo consumen semánticos. Un archivo de tokens por familia de marca (formato DTCG 2025.10), nunca uno global que amarre productos distintos. Al migrar: conserva nombres, cambia valores, versión por versión.
5. **Escalas en OKLCH, no en HSL.** Curva de claridad fija para todos los tonos (Tailwind: 97, 93.2, 88.2, 80.9, 70.7, 62.3, 54.6, 48.8, 42.4, 37.9, 28.2 %), croma que se adelgaza en los extremos, ajuste a sRGB bajando croma. Con esa curva, **5 pasos** de distancia garantizan 3:1 y **6 pasos** 4.5:1 (**7** en lima, verdes, turquesa, cian y gris); el **600 y más oscuros** llevan texto blanco y el **500 y más claros**, texto negro, en cualquier tono. Duplicados: ΔEOK < 0.02–0.03.
6. **El alfa cambia de lugar según el entorno.** CSS, Pillow y `Color.html()` de Godot: al final (`#RRGGBBAA`). Qt: al principio (`#AARRGGBB`). WoW `|cAARRGGBB`: al principio y se ignora (usa `ff`). Tk y Discord: sin alfa (Discord usa entero). Convierte con `color.py convertir HEX --alfa A`; nunca copies tal cual.
7. **Mezclas y luminancia en lineal**, no con valores codificados (#808080 tiene 0.216 de luz; el 50 % real es #BCBCBC). En Godot, `get_luminance()` solo tras `srgb_to_linear()`.
8. **Objetivos de clic ≥ 24 × 24 px** (mínimo AA), **44 × 44** recomendado (48 dp en Android). Foco visible, ≥ 2 px y 3:1, nunca tapado por barras fijas.
9. **Espaciado en múltiplos de 4 px.** Una sola acción destacada por pantalla; lo expresivo solo en el momento clave (botón principal, celebración, marca). Listas, ajustes y dinero se quedan convencionales.
10. **Movimiento con freno.** Desplazar o escalar solo con `prefers-reduced-motion: no-preference`; si no, fundido. Entradas 200–300 ms con decelerate `(0,0,0,1)`, salidas 150–250 ms con accelerate `(0.3,0,1,1)`; nunca menos de 3 fotogramas.
11. **Destellos: máximo 3 por segundo.** Un rojo saturado (R/(R+G+B) ≥ 0.8; `color.py convertir` lo calcula) nunca parpadea. Área de destello < 20–25 % de la pantalla.
12. **Modo oscuro = reasignar, no invertir.** Fondo con L de OKLCH 15–20 %, +3 a 5 puntos por elevación, texto L 90–93 % (no blanco puro en texto largo), acentos del paso 300–400. Negro puro solo en video, lectores OLED o HUD.
13. **Video vertical:** legibilidad por **luminancia** (el 4:2:0 borra el color fino): texto claro con contorno oscuro de 4–6 px, sin trazos finos de color. Texto esencial en x 108–888, y 288–1248 de 1080×1920. Conversión explícita a **BT.709** (ffmpeg usa BT.601 por defecto; `-color_*` solo etiqueta).
14. **Gráficas: una paleta publicada, tal cual y nombrada** (Okabe–Ito para categorías; viridis o cividis para secuencias). No mezcles tonos de varias paletas ni inventados (tampoco grises de relleno): la seguridad para daltonismo es del conjunto. Si quitas uno por poco contraste (el amarillo sobre blanco), dilo y usa otro de la misma paleta. Además del color, marcadores, estilos de línea o etiquetas directas.
15. **Expectativas de tiempo:** < 0.1 s instantáneo; > 1 s indicador; > 10 s barra de progreso y cancelar. En funciones de IA: decir dónde hay IA, Editar/Deshacer/Reintentar junto al resultado, confirmar lo irreversible.

## Herramienta: `scripts/color.py`

Solo biblioteca estándar de Python 3.8+. Ejecútala con la ruta de esta skill (en Windows: `py -3.11 <skill>/scripts/color.py …`; en macOS/Linux: `python3 …`). Datos a stdout, errores a stderr, `--json` en todo, código 1 si una verificación no pasa.

| Comando | Para qué |
|---|---|
| `contraste FG BG [--uso texto]` | WCAG 2.2 (sin redondear), AA/AAA y APCA Lc |
| `convertir HEX [--alfa 0.8]` | RGB, lineal, HSL, Lab, OKLCH, P3, Godot, WoW, Discord, BT.709, rojo saturado |
| `escala HEX [--anclas 400=#...] [--formato css\|json\|dtcg]` | Escala OKLCH 50…950 con contraste por paso y distancia mínima |
| `auditar CARPETA [--umbral 0.03]` | Cuenta HEX literales y agrupa casi-duplicados con archivo:línea (respeta .gitignore en repos git) |
| `pares pares.json [--aaa]` | Valida una lista `{fg, bg, uso}` contra WCAG y APCA |
| `autoprueba` | Comprueba las fórmulas contra valores de referencia |

Usos de `pares`: `cuerpo`, `texto`, `grande`, `icono`, `no-texto` (`borde`, `foco`), `placeholder`, `deshabilitado`, `decorativo`.

## Dónde está cada cosa

| Si vas a… | Lee |
|---|---|
| Diseñar o revisar cualquier UI | `references/fundamentos-ux.md` |
| Medir contraste, daltonismo, foco, destellos | `references/contraste-accesibilidad.md` |
| Elegir notación, portar colores entre entornos, CSS moderno, video y color | `references/color-percepcion-y-codigos.md` |
| Crear o unificar una paleta, tokens, modo oscuro, gráficas | `references/paletas-y-tokens.md` |
| Trabajar sin poder correr el script (la escala de cualquier color en 72 filas, grises y Okabe–Ito ya medidos) | `references/tablas-sin-script.md` |
| App de escritorio, web o dashboard | `references/tipo-apps-dashboards.md` |
| App móvil (iOS, Android, SwiftUI, Compose, React Native, Flutter) | `references/tipo-apps-moviles.md` |
| Correo HTML, newsletter o aviso por email | `references/tipo-correo-html.md` |
| Documento impreso, PDF o presentación (slides) | `references/tipo-documentos-y-presentaciones.md` |
| Juego en Godot o tienda de Steam | `references/tipo-juegos-godot-steam.md` |
| Short, Reel, TikTok, animación, motion | `references/tipo-video-vertical-motion.md` |
| API HTTP, CLI o bot de Discord | `references/tipo-apis-cli-bots.md` |
| Addon de World of Warcraft | `references/tipo-addons-wow.md` |
| Decidir si algo es tendencia o moda | `references/tendencias-2026-2030.md` (el que más envejece) |
| Citar algo dudoso | `references/pendientes-de-verificar.md` |
| Recomendar una lectura | `references/lecturas.md` |
| Proyectos propios (si existe; privado) | `references/mis-proyectos.local.md` |

## Herramientas opcionales de terceros

Proyectos públicos de GitHub que complementan esta skill. Revísalos antes de instalarlos; no son necesarios para usarla.

- Impeccable: github.com/pbakaus/impeccable
- UI/UX Pro Max: github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Skill UI: github.com/amaancoderx/npxskillui
- Playwright CLI (capturas reales a varios anchos): github.com/microsoft/playwright-cli

## Lo que no hay que hacer

- Prometer que un color «convierte» (la psicología del color tiene evidencia débil) o usar 60-30-10 como regla.
- Construir una marca sobre el color del año.
- Usar `contrast-color()` en botones de marca (solo elige blanco o negro).
- Imitar Liquid Glass a mano en web o escritorio fuera de barras flotantes con respaldo opaco.
- Dar por hecho un cambio visual sin haber mirado la captura.

Vigente a diciembre de 2026; próxima revisión: junio de 2027. Historial en `CHANGELOG.md`.
