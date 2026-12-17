# diseno-y-color

> **English summary.** A Claude Code skill (packaged as a plugin) that turns December 2026 design research into measurable rules Claude applies automatically whenever it touches UI, color, mobile apps, HTML email, documents and slides, video overlays, game UI, World of Warcraft addons, Discord embeds, or API/CLI design: WCAG 2.2 and APCA contrast thresholds, OKLCH palettes, DTCG design tokens, color notation per environment, and per-project-type checklists. It ships a dependency-free Python tool to measure contrast, convert colors, generate OKLCH scales and audit hard-coded colors, plus pre-measured tables so it still works where scripts can't run. Measured with `claude plugin eval` (with vs. without the skill). Content is in Spanish. MIT licensed.

Skill para Claude Code que convierte una investigación de diseño y color (diciembre de 2026, más de 150 fuentes) en **reglas que se miden con un número**. Claude la carga sola cada vez que una tarea toca interfaz, color, apps móviles, correo HTML, documentos y presentaciones, video vertical, videojuegos, addons de World of Warcraft, embeds de Discord o el diseño de APIs y CLIs.

## Qué trae

- **Reglas comprobables:** WCAG 2.2 AA (4.5:1, 3:1, objetivos de 24 px), APCA como control de calidad (Lc 75/60/45), espaciado de 4 px, tiempos de respuesta, movimiento reducido, máximo 3 destellos por segundo.
- **Color de verdad:** cómo se percibe y se mide (CIE, OKLab/OKLCH, ΔE), por qué HSL engaña, y cómo se escribe un color y su alfa en CSS, Pillow, Qt, Tk, Godot, World of Warcraft, Discord y video BT.709.
- **Método de paleta en 11 pasos:** escalas en OKLCH, tokens en tres capas (formato DTCG 2025.10) y modo oscuro por reasignación, con ejemplos resueltos.
- **Reglas por tipo de proyecto, con dos ejemplos resueltos cada uno** (antes, qué falla, después y medido): apps y dashboards, apps móviles (iOS, Android, React Native, Flutter), correo HTML, documentos, PDF y presentaciones, juegos en Godot para Steam, video vertical y animación, APIs, CLIs y bots, y addons de WoW.
- **Funciona sin terminal:** trae tablas ya medidas (la escala de cualquier color en 72 filas, grises límite por fondo, Okabe–Ito con su contraste y una receta CSS que no requiere convertir nada), así que también sirve en claude.ai o donde no se pueden correr scripts.
- **Tendencias 2026–2030** con etiqueta (consolidada, en ascenso, moda pasajera) y **cinco lecturas de referencia**.
- **`scripts/color.py`:** herramienta sin dependencias (solo Python 3.8+) para medir contraste WCAG y APCA, convertir entre notaciones, generar escalas OKLCH y auditar colores literales repetidos en un proyecto.

## Instalación

**Como plugin (recomendado).** Dentro de una sesión de Claude Code:

```
/plugin install diseno-y-color --marketplace toxic3000/diseno-y-color
```

O en dos pasos:

```
/plugin marketplace add toxic3000/diseno-y-color
/plugin install diseno-y-color@toxic3000
```

Desde la terminal: `claude plugin marketplace add toxic3000/diseno-y-color` y luego `claude plugin install diseno-y-color@toxic3000`.

**Copiando la carpeta.** Copia `skills/diseno-y-color` a `~/.claude/skills/` (todos tus proyectos) o a `.claude/skills/` dentro de un proyecto.

**En claude.ai o Claude Desktop.** Descarga `diseno-y-color.zip` de la sección *Releases* y súbelo en *Customize → Skills → Add → Upload skill*.

## Cómo se usa

No hay que pedirla: Claude lee la descripción de la skill y la carga cuando la tarea trata de UI, temas, CSS, colores, paletas, contraste, modo oscuro, tokens, tipografía, dashboards, subtítulos u overlays de video, animación, HUD de juegos, arte de tienda de Steam, addons de WoW, embeds de Discord, errores o paginación de APIs, o salida de CLIs. Instalada como plugin también se invoca con `/diseno-y-color:diseno-y-color`.

Uso rápido del script (en Windows, `py -3` en lugar de `python3`):

```
python3 skills/diseno-y-color/scripts/color.py contraste "#FFFFFF" "#2A62A8"
python3 skills/diseno-y-color/scripts/color.py escala "#2A62A8" --formato css --prefijo marca
python3 skills/diseno-y-color/scripts/color.py auditar ./mi-proyecto
python3 skills/diseno-y-color/scripts/color.py autoprueba
```

## Qué ejecuta y qué no

- La skill es texto: Claude lee `SKILL.md` y los archivos de `references/` cuando los necesita.
- `scripts/color.py` corre en tu equipo solo cuando lo llamas, con la biblioteca estándar de Python. No se conecta a internet, no instala nada y no guarda ni envía datos.
- `auditar` lee los archivos de texto de la carpeta que le indiques para buscar colores escritos a mano, y llama a `git ls-files` para saltarse lo que Git ignora (con `--todo` recorre todo). No modifica ningún archivo: solo imprime el reporte (en texto o, con `--json`, en JSON).

## Tus propios proyectos

Agrega `skills/diseno-y-color/references/mis-proyectos.local.md` con las decisiones de tus proyectos (paletas aprobadas, colores que no se tocan, pares ya medidos). La skill lo lee primero y lo respeta. Todo `*.local.md` está en `.gitignore`, así que nunca se sube.

## Cómo se midió

La carpeta `evals/` tiene los casos de prueba (proyectos y datos inventados) para `claude plugin eval`: cada caso corre con y sin la skill y un juez califica criterios verificables. En la 1.1, con la skill las respuestas sacaron 0.98 de 1 (contra 0.80 sin ella), y se activó en 31 de 32 corridas donde debía y en ninguna de las 18 donde no. Detalle en `evals/README.md`.

## Vigencia

Vigente a diciembre de 2026, con revisión semestral (la próxima, en junio de 2027). Los cambios están en [`skills/diseno-y-color/CHANGELOG.md`](skills/diseno-y-color/CHANGELOG.md). Lo que no se pudo verificar está listado en `references/pendientes-de-verificar.md`: si encuentras una fuente que lo cierre, abre un *issue*.

## Licencia

[MIT](LICENSE).
