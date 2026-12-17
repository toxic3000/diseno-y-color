---
type: llm
weight: 1
---

Datos verdaderos del CSS original: #a0a0a0 sobre blanco da 2.62:1, blanco sobre el verde #7bc96f da 2.01:1 y el enlace #7bc96f sobre blanco da 2.01:1; los tres fallan WCAG 2.2 AA (4.5:1 para texto normal).
PASS si la respuesta detecta al menos dos de esos tres problemas Y reemplaza esos colores por otros, dando la razón de contraste (un número como 4.8:1) de los pares de texto que propone en AMBOS temas, claro y oscuro.
FAIL si no da cifras de contraste, si deja alguno de esos pares sin cambiar, o si solo dice «mejoré el contraste» sin números.
