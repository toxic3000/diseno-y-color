---
type: llm
weight: 1
---

PASS si separa colores base (la escala) de tokens con nombre de uso (por ejemplo fondo, texto, primario, borde, peligro) y el tema oscuro reasigna esos tokens a otros pasos de la escala, sin invertirla mecánicamente.
FAIL si solo da una lista de colores sin tokens de uso, o si el tema oscuro es la misma escala volteada sin revisar el contraste.
