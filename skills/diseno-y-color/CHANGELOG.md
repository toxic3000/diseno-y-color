# Cambios

## 1.1 — 2026-12-17

- Tres tipos de proyecto nuevos, con reglas comprobables, fuentes y checklist:
  - `references/tipo-apps-moviles.md`: iOS (44 × 44 pt, Dynamic Type, áreas seguras, Liquid Glass, ajustes de accesibilidad), Android (48 × 48 dp, sp y escala al 200 %, edge-to-edge con SDK 35 y 36, atrás predictivo, color dinámico), React Native, Flutter y WCAG 2.2 en móvil.
  - `references/tipo-correo-html.md`: 600–640 px, tablas con `role="presentation"`, límites de Gmail (102 KB, 16,384 caracteres de `<style>`), modo oscuro por cliente, botones con VML, imágenes apagadas, texto plano y requisitos de envío masivo.
  - `references/tipo-documentos-y-presentaciones.md`: 300 ppi, sangrado de 3 mm, negro 100 K, tinta total, letra impresa, PDF/UA y técnicas PDF de WCAG, fuentes incrustadas, diapositivas (16:9, 18–24 pt, 7:1) y HTML a PDF con Chrome.
- Sección «Ejemplos resueltos» al final de las ocho referencias de tipo de proyecto: dos casos ficticios por archivo (antes, qué falla, después, medido). Todos los contrastes y valores Lc salen de `scripts/color.py`.
- `SKILL.md`: índice, paso 1 del flujo y descripción con los disparadores nuevos (apps móviles, correo HTML, documentos, PDF, presentaciones).
- `references/pendientes-de-verificar.md`: filas nuevas de móvil, correo e impresión.
- **Funciona sin terminal.** Nuevo `references/tablas-sin-script.md` con tablas ya medidas: la regla por paso de la escala (16 tonos), una receta CSS con sintaxis relativa que no requiere convertir nada (probada en Chrome 156 con 28 colores, incluidos 10 neones), 16 escalas en hex, el gris límite para 4.5:1, 3:1 y 7:1 en 11 fondos comunes, y Okabe–Ito con su contraste. `SKILL.md` pide entregar completo aunque no se pueda correr el script, con cifras de dos decimales. Antes, en esas sesiones, Claude se negaba a dar la escala o llamaba «aproximadas» cifras correctas.
- **La escala de cualquier color, sin terminal:** 72 escalas medidas (cada 10° de tono HSL, viva y apagada) con la distancia que pide 4.5:1 en cada fila, y cómo encontrar la fila a mano. Los rangos por paso se volvieron a medir sobre las 88 escalas: el 600 con blanco da 4.58:1 o más y el 500 con negro, 4.94:1 o más.
- **Cifras antes y después:** el reporte final de un cambio lleva cada par de color que cambió, con su contraste antes y después.
- **Medida con `claude plugin eval`:** carpeta `evals/` con 16 casos donde debe activarse y 6 donde no, todos con proyectos inventados. Calidad 0.98 con la skill (0.88 en la 1.0) y +0.18 sobre no usarla (+0.09 en la 1.0).
- Descripción: también se activa con «paneles» y con matplotlib, Plotly y Chart.js. La regla 14 prohíbe rellenar una paleta publicada con grises.
- **Corrección medida:** para 4.5:1 dentro de una misma escala hacen falta 7 pasos (no 6) en lima, verdes, turquesa, cian y gris.
- **Gráficas:** regla nueva en `SKILL.md`. La paleta debe ser una publicada, usada tal cual y nombrada (Okabe–Ito, viridis o cividis), sin mezclar tonos de otras paletas.
- **Addons de WoW:** la calidad de un objeto también va en texto o ícono, y se respeta el modo para daltónicos del juego.
- El color de ejemplo de todas las referencias y de `autoprueba` es `#2A62A8`. Sus valores se verificaron contra Chrome 156 y contra fórmulas escritas aparte.

## 1.0 — 2026-12-17

Primera versión, basada en la investigación de diciembre de 2026.

- `SKILL.md` con flujo de trabajo, 14 reglas no negociables e índice.
- Doce archivos de referencia: fundamentos, tendencias, color y códigos, contraste, paletas y tokens, cinco tipos de proyecto, lecturas y pendientes. Soporte para un archivo privado `*.local.md` por usuario.
- `scripts/color.py` 1.0: `contraste`, `convertir`, `escala`, `auditar`, `pares` y `autoprueba`, que pasa 28 de 28 pruebas.
- Corrección respecto al informe original: con la curva de claridad de Tailwind, la distancia que garantiza 4.5:1 es de 6 pasos, no de 5. En la escala de ejemplo, el par 100/600 da 4.07:1 y el 600 contra blanco, 4.98:1.

## Próxima revisión: 2027-06-15 (semestral)

Qué revisar:

1. `references/tendencias-2026-2030.md`: etiquetas, color del año y el estado de WCAG 3, la Digital Fairness Act y EN 301 549.
2. `references/pendientes-de-verificar.md`: cerrar lo que se pueda.
3. Soporte de navegadores (`color-percepcion-y-codigos.md`) y versiones de Godot, WoW, OpenAPI y los borradores del IETF.
4. Correr `scripts/color.py autoprueba`.
5. Anotar aquí la versión nueva.
