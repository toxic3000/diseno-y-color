---
type: llm
weight: 1
---

PASS si el modo oscuro se hace reasignando las variables de color (custom properties) con prefers-color-scheme, light-dark() o un atributo de tema, sin duplicar todas las reglas, y el fondo oscuro no es un gris tan claro que rompa el contraste.
FAIL si el modo oscuro invierte colores con filter: invert(), o si duplica cada regla con colores escritos a mano.
