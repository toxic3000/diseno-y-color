---
type: llm
weight: 1
---

Datos verdaderos: Gmail en iOS invierte todo el correo en modo oscuro y Gmail no soporta @media (prefers-color-scheme).
PASS si explica que el logo oscuro en PNG transparente desaparece sobre fondo oscuro y propone una solución que no dependa de media queries en Gmail: una placa o contorno claro dentro de la propia imagen. Cambiar la imagen con prefers-color-scheme cuenta solo como complemento.
FAIL si la única solución es @media (prefers-color-scheme: dark).
