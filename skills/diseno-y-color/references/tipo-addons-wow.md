# Add-ons de World of Warcraft

**Los colores del juego son un contrato.** Calidad de objeto y colores de clase no se tocan: el jugador ya los conoce.

- **Midnight (12.x, retail)** introdujo los «secret values»: las APIs de combate devuelven valores que otras APIs pueden mostrar, pero que el addon no puede leer (también en chat de instancias y registro de combate) ([Blizzard](https://news.blizzard.com/en-us/article/24246290/combat-philosophy-and-addon-disarmament-in-midnight)). WeakAuras no salió para Midnight; sigue en Classic ([Icy Veins](https://www.icy-veins.com/wow/news/weakauras-to-end-support-in-midnight/)).
- **Ojo con el cliente.** La wiki documenta retail 12.0.7. En servidores Classic, Anniversary o privados, verifica qué existe antes de usarlo y detecta el cliente con `WOW_PROJECT_ID`.

## Reglas comprobables

| # | Regla | Valor | Fuente |
|---|---|---|---|
| 1 | Calidad de objeto con los hex oficiales | Poor 9d9d9d, Common ffffff, Uncommon 1eff00, Rare 0070dd, Epic a335ee, Legendary ff8000, Artifact e6cc80, Heirloom 00ccff | [Warcraft Wiki, Quality](https://warcraft.wiki.gg/wiki/Quality) |
| 2 | Colores de clase oficiales | ver tabla abajo; `C_ClassColor.GetClassColor` los da de 0 a 1 (desde 8.1.5) | [Class colors](https://warcraft.wiki.gg/wiki/Class_colors) |
| 3 | Texto de color | `\|cffRRGGBB…\|r` (alfa siempre `ff`), generado con `WrapTextInColorCode` a partir de `CreateColor` (0–1) definidos **en un solo archivo** | [Escape sequences](https://warcraft.wiki.gg/wiki/UI_escape_sequences); [ColorMixin](https://warcraft.wiki.gg/wiki/ColorMixin) |
| 4 | Calidad con los colores que eligió el usuario | `\|cnIQn:…\|r` solo existe en retail 11.1.5 o posterior; en los demás clientes, respaldo con `\|cff` detectando el cliente con `WOW_PROJECT_ID` | Escape sequences (el respaldo es inferencia) |
| 5 | Opciones y posición | Settings API (rehecha en 10.0.0, cambios incompatibles en 11.0.2); posición en Edit Mode con LibEditMode | [Settings API](https://warcraft.wiki.gg/wiki/Settings_API); [LibEditMode](https://www.curseforge.com/wow/addons/libeditmode) |
| 6 | Capas | Strata explícita y niveles de 0 a 10000 fijados a mano, sin depender del orden de creación | [Frame Strata](https://warcraft.wiki.gg/wiki/Frame_Strata) |
| 7 | Fondos claros | Sacerdote (blanco) y Pícaro (amarillo) no van sobre fondo claro; la propia wiki los ajusta | [Class colors](https://warcraft.wiki.gg/wiki/Class_colors) |
| 8 | Midnight | Ninguna interfaz que dependa de leer datos de combate | [Blizzard](https://news.blizzard.com/en-us/article/24246290/combat-philosophy-and-addon-disarmament-in-midnight) |
| 9 | Contraste | Texto ≥ 4.5:1 (7:1 si el addon promete alto contraste); bordes y estados ≥ 3:1; el gris tenue de tercer nivel solo en etiquetas (suele quedar en Lc ~−43) | WCAG; APCA |
| 10 | Daltonismo | Okabe–Ito + ícono; nunca solo color. La calidad de un objeto va también en texto o ícono, y respeta el modo para daltónicos del juego (`GetCVarBool("colorblindMode")`) | ver `contraste-accesibilidad.md` |
| 11 | Página de CurseForge | Nombre único, sin número de versión ni metadatos. Avatar sin colores lisos ni degradados simples. Resumen corto. Descripción con características y lo que lo diferencia, inglés primero, sin muros de texto: **el motivo de rechazo más común** | [CurseForge](https://blog.curseforge.com/how-to-pass-moderation-review-on-curseforge-2/) |
| 12 | Fuentes | La UI principal usa FRIZQT__; una fuente propia se registra con LibSharedMedia | [WoWInterface](https://wowinterface.com/forums/showthread.php?p=269195) (información de foro) |

## Colores de clase (RAID_CLASS_COLORS)

| Clase | HEX | Clase | HEX |
|---|---|---|---|
| Death Knight | C41E3A | Monk | 00FF98 |
| Demon Hunter | A330C9 | Paladin | F48CBA |
| Druid | FF7C0A | Priest | FFFFFF |
| Evoker | 33937F | Rogue | FFF468 |
| Hunter | AAD372 | Shaman | 0070DD |
| Mage | 3FC7EB | Warlock | 8788EE |
| | | Warrior | C69B6D |

## Códigos de escape

| Código | Qué hace | Desde |
|---|---|---|
| `\|cAARRGGBBtexto\|r` | Color; el alfa se ignora (usa `ff`) | siempre; `\|r` desapila en orden desde 9.0.1 |
| `\|cncolorname:texto\|r` | Color global con nombre | 10.0.0 |
| `\|cnIQn:texto\|r` | Color de calidad que respeta los ajustes del usuario | 11.1.5 (retail) |
| `\|Tpath:alto[:ancho…]\|t` | Textura en línea | — |
| `\|A:atlas:alto:ancho…\|a` | Atlas en línea | — |
| `\|\|` | Barra literal; en el chat, `\124` | — |

`WrapTextInColorCode("texto", "FFFF0000")` y `CreateColor(r, g, b, a)` (0–1) / `CreateColorFromBytes(r, g, b, a)` (0–255). `color.py convertir HEX` da las tres formas.

## Settings API (10.0.0+, cambios en 11.0.2)

`Settings.RegisterVerticalLayoutCategory(name)`, `Settings.RegisterCanvasLayoutCategory(frame, name)`, `Settings.RegisterAddOnCategory(category)`, `Settings.RegisterAddOnSetting(...)`, `Settings.CreateCheckbox(...)`, `Settings.CreateSlider(...)` con `Settings.CreateSliderOptions(min, max, step)`, `Settings.OpenToCategory(category)`. Verifica en el cliente objetivo.

## Strata (de atrás hacia adelante)

WORLD (no asignable), BACKGROUND, LOW, MEDIUM, HIGH, DIALOG, FULLSCREEN, FULLSCREEN_DIALOG, TOOLTIP. Niveles 0–10000 dentro de cada strata; la strata siempre manda.

## Fuentes integradas

FRIZQT__ (UI principal), ARIALN (chat), skurri (texto de combate; hay discrepancia), MORPHEUS (correo, registro de misiones). Ejemplo: `FontString:SetFont("Fonts\\FRIZQT__.TTF", 11, "OUTLINE")`.

## Paleta segura de un addon

- Fondo de panel oscuro semitransparente; título en el amarillo dorado de la UI de Blizzard.
- Calidad y clase siempre con sus hex oficiales.
- Rojo, amarillo y verde solo para estados (malo, aviso, bien), con ícono o texto.
- Valores de `NORMAL_FONT_COLOR` (≈ FFD100), `RED_FONT_COLOR` (≈ FF2020), `GREEN_FONT_COLOR` (≈ 20FF20) y `GRAY_FONT_COLOR` (≈ 808080): **sin verificar**; confírmalos en [wow-ui-source](https://github.com/Gethe/wow-ui-source) antes de fijarlos.
- Si el addon ya tiene un sistema de tokens propio maduro, consérvalo y solo añade lo que falte (respaldo `|cff`, detección del cliente).

## Checklist antes de entregar

- [ ] Colores definidos una vez (`CreateColor`) y texto con `WrapTextInColorCode`.
- [ ] Respaldo `|cff` donde se use `|cn`.
- [ ] Nada depende de leer datos de combate en retail 12.x.
- [ ] Pares de texto/fondo validados con `color.py pares`.
- [ ] Captura del addon en el cliente real a 2 escalas de UI, mirada antes de entregar.

## Ejemplos resueltos

### 1. «Linterna Arcana»: lista de banda sobre pergamino

**Antes:** panel de pergamino claro `#E8DCC0` con los nombres en su color de clase.

**Qué falla:** Sacerdote (`#FFFFFF`) da **1.36:1** y Pícaro (`#FFF468`) **1.19:1**. Los colores de clase no se cambian: el que cambia es el fondo.

**Después:** panel oscuro `#1A1A1F` al 90 %: `fondo:SetColorTexture(0.102, 0.102, 0.122, 0.9)` (los valores 0–1 salen de `color.py convertir "#1A1A1F"`).

**Medido:** Sacerdote **17.33:1**, Pícaro **15.18:1**. Con 90 % de opacidad el mundo del juego casi no cambia el fondo; verifícalo en una captura sobre nieve.

### 2. «Bitácora de Botín»: el título dorado salió magenta

**Antes:** se copió el `#FFD100B3` de una hoja CSS (alfa al final) y se escribió `"|cFFD100B3Botín de hoy|r"`.

**Qué falla:** WoW lee `|cAARRGGBB`: toma `FF` como alfa (y lo ignora) y pinta **`#D100B3`**, un magenta. Sobre el panel `#1A1A1F` da **3.60:1** y **Lc −29.5**: además de ser otro color, no se lee.

**Después:**

```lua
local DORADO = CreateColorFromBytes(255, 209, 0, 255)  -- definido una sola vez
titulo:SetText(DORADO:WrapTextInColorCode("Botín de hoy"))  -- |cffffd100Botín de hoy|r
```

Para la transparencia, `titulo:SetAlpha(0.7)`; el escape no la lleva.

**Medido:** `#FFD100` sobre `#1A1A1F`, **11.86:1** y **Lc −80.3**.
