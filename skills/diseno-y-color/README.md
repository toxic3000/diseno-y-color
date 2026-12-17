# diseno-y-color

Skill para Claude Code que convierte una investigación de diseño y color (diciembre de 2026) en reglas que se aplican solas cada vez que una sesión toca interfaz, color, video, juegos, addons o diseño de APIs y CLIs.

**Está en español.** Los términos técnicos se dejan en inglés cuando así se buscan (dark mode, design tokens, HUD, overlay).

## Qué trae

- Reglas comprobables con número: WCAG 2.2 AA, APCA, objetivos de clic, espaciado, movimiento, destellos, zonas seguras de video, límites de Discord y más.
- Un método para crear paletas en OKLCH y organizarlas en tokens DTCG 2025.10, con modo oscuro por reasignación.
- Cómo se escribe un color (y su alfa) en CSS, Pillow, Qt, Tk, Godot, World of Warcraft, Discord y video BT.709.
- Listas de verificación por tipo de proyecto, cada una con dos ejemplos resueltos (antes y después, medidos con el script).
- `scripts/color.py`, una herramienta sin dependencias (solo biblioteca estándar de Python) para medir contraste WCAG y APCA, convertir entre notaciones, generar escalas OKLCH y auditar colores literales en un proyecto.

## Instalación

Copia la carpeta `diseno-y-color` en una de estas rutas:

- `~/.claude/skills/` para usarla en todos tus proyectos.
- `.claude/skills/` dentro de un proyecto para usarla solo ahí.

No hace falta instalar nada más. Para el script basta Python 3.8 o posterior.

## Cómo se activa

Claude Code lee la descripción del `SKILL.md` y carga la skill cuando la tarea trata de UI, temas, CSS, colores, paletas, contraste, modo oscuro, tokens, tipografía, dashboards, apps móviles, correo HTML, documentos, PDF, presentaciones, subtítulos u overlays de video vertical, animación, HUD de juegos, arte de tienda de Steam, addons de WoW, embeds de Discord, errores o paginación de APIs, o salida de CLIs. También puedes pedirla por nombre.

## Mapa de archivos

| Archivo | Contenido |
|---|---|
| `SKILL.md` | Flujo de trabajo, 15 reglas no negociables e índice |
| `references/fundamentos-ux.md` | Fluent 2, Apple, Material 3, tiempos de respuesta, WCAG 2.2 y la ley, tokens, UX de IA, tipografía, dashboards |
| `references/tendencias-2026-2030.md` | Tendencias con etiqueta (consolidada, en ascenso, moda) y colores del año. Es el archivo que más envejece |
| `references/color-percepcion-y-codigos.md` | Percepción, ΔE, OKLCH frente a HSL, lineal y codificado, video, impresión, todas las notaciones, el alfa por entorno, soporte en navegadores, plantilla CSS |
| `references/contraste-accesibilidad.md` | Fórmulas y umbrales WCAG y APCA, casos donde WCAG falla, daltonismo, Okabe–Ito, destellos |
| `references/paletas-y-tokens.md` | Método de 11 pasos, escala de ejemplo, Radix, Material, Leonardo, tokens en tres capas, modo oscuro, gráficas, folclore, herramientas gratuitas |
| `references/tipo-apps-dashboards.md` | Apps de escritorio, web y dashboards |
| `references/tipo-apps-moviles.md` | iOS (HIG, Dynamic Type, Liquid Glass), Android (Material 3, edge-to-edge, atrás predictivo), React Native y Flutter |
| `references/tipo-correo-html.md` | Correo HTML: ancho, tablas, Gmail y Outlook, modo oscuro por cliente, botones con VML, imágenes apagadas |
| `references/tipo-documentos-y-presentaciones.md` | Impresión (ppi, sangrado, negro, tinta total), PDF accesible (PDF/UA), diapositivas y HTML a PDF |
| `references/tipo-juegos-godot-steam.md` | Godot 4, Xbox Accessibility Guidelines, Steam Deck, activos de la tienda de Steam |
| `references/tipo-video-vertical-motion.md` | Zonas seguras, subtítulos, codificación, tokens de movimiento, reducir movimiento |
| `references/tipo-apis-cli-bots.md` | RFC 9457, AIP-158, Zalando, Azure, OpenAPI 3.2, clig.dev, límites de Discord |
| `references/tipo-addons-wow.md` | Colores del juego, códigos de escape, Settings API, strata, CurseForge |
| `references/tablas-sin-script.md` | Para trabajar sin terminal: la escala de cualquier color (72 filas medidas), la regla por paso, receta CSS, grises límite por fondo, Okabe–Ito con su contraste y la fórmula |
| `references/lecturas.md` | Cinco lecturas de referencia |
| `references/pendientes-de-verificar.md` | Lo que no se pudo verificar y cómo cerrarlo |
| `scripts/color.py` | Herramienta de línea de comandos (`--help` para ver ejemplos) |
| `CHANGELOG.md` | Versiones y fecha de la próxima revisión |

## Tu archivo privado de proyectos

Puedes añadir `references/mis-proyectos.local.md` con las decisiones de tus propios proyectos: paletas aprobadas, colores que no se tocan, rutas, pares ya medidos. La skill lo lee primero y respeta lo que diga.

Todo archivo `*.local.md` está en `.gitignore`, así que nunca se sube si publicas la skill en un repositorio. Una sección por proyecto funciona bien, por ejemplo:

```markdown
## Mi app
- Paleta aprobada: …
- No tocar: …
- Pares ya validados: …
```

## Uso rápido del script

```
python3 scripts/color.py contraste "#FFFFFF" "#2A62A8"
python3 scripts/color.py convertir "#2A62A8" --alfa 0.8
python3 scripts/color.py escala "#2A62A8" --formato css --prefijo marca
python3 scripts/color.py auditar ./mi-proyecto
python3 scripts/color.py pares pares.json
python3 scripts/color.py autoprueba
```

En Windows usa `py -3` en lugar de `python3`.

## Vigencia

Vigente a diciembre de 2026. La revisión es semestral: la próxima es en junio de 2027. Ver `CHANGELOG.md`.

## Licencia

MIT. Ver `LICENSE` en la raíz del repositorio.
