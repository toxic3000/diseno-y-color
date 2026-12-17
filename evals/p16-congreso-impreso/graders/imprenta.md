---
type: llm
weight: 1
---

Datos verdaderos: 1200 px a lo ancho de 210 mm dan unos 145 ppi; a 300 ppi hacen falta unos 2480 px (unos 2551 px con 3 mm de sangrado por lado); una foto a la orilla necesita sangrado de 3 mm.
PASS si señala que la resolución no alcanza 300 ppi (con cifra o pidiendo unos 2480 px o más) y pide sangrado de 3 mm (o 0.125 in).
FAIL si no menciona la resolución o no menciona el sangrado.
