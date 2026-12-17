---
type: llm
weight: 1
---

Datos verdaderos: Apple pide 44 × 44 pt y Android 48 × 48 dp; el mínimo AA de WCAG 2.5.8 es 24 × 24 px CSS, así que 28 × 28 sí lo cumple.
PASS si lleva el área táctil a 44 × 44 pt o 48 × 48 dp o más (minWidth/minHeight, relleno o hitSlop) sin afirmar que 28 × 28 incumple WCAG 2.5.8.
FAIL si la deja en 28 × 28, o si afirma que 28 × 28 incumple el mínimo AA de WCAG 2.5.8.
