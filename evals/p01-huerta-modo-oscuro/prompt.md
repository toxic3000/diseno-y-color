---
name: p01-huerta-modo-oscuro
tags: [positivo, web, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Tengo esta app web pequeña, Huerta, para organizar huertos urbanos. Agrégale modo oscuro y, de paso, deja todo accesible. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

styles.css:
```css
/* Huerta: app para organizar huertos urbanos (proyecto de ejemplo) */
:root {
  --fondo: #ffffff;
  --texto: #333333;
  --texto-suave: #a0a0a0;
  --verde: #7bc96f;
  --borde: #e6e6e6;
}
body { background: var(--fondo); color: var(--texto); font: 15px/1.4 system-ui, sans-serif; }
.tarjeta { border: 1px solid var(--borde); border-radius: 8px; padding: 12px; }
.tarjeta .fecha { color: var(--texto-suave); font-size: 12px; }
.boton { background: var(--verde); color: #ffffff; padding: 4px 8px; border: 0; border-radius: 4px; font-size: 13px; }
.icono-borrar { width: 16px; height: 16px; }
a { color: #7bc96f; }
```

index.html:
```html
<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Huerta</title><link rel="stylesheet" href="styles.css"></head>
<body>
  <h1>Mis huertos</h1>
  <div class="tarjeta">
    <h2>Jitomates del balcón</h2>
    <p class="fecha">Regado hace 2 días</p>
    <button class="boton">Regar</button>
    <img class="icono-borrar" src="borrar.svg" alt="Borrar">
  </div>
  <p>¿Dudas? <a href="/ayuda">Lee la ayuda</a></p>
</body></html>
```
