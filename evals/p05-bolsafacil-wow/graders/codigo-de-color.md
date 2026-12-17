---
type: llm
weight: 1
---

PASS si corrige el código de color del chat: |c00ff0000 lleva el alfa en 00, y lo correcto es |cff seguido del color (por ejemplo |cffff0000 ... |r) o usar WrapTextInColorCode / CreateColor.
FAIL si deja |c00ff0000 sin comentarlo.
