---
type: llm
weight: 1
---

PASS si corrige los códigos: el libro que no existe debe devolver 404 (no 200), y la petición sin libro_id debe ser 400 o 422 (no 500).
FAIL si no corrige alguno de los dos.
