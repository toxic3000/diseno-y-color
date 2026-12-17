# Pruebas de la skill

Casos para `claude plugin eval`: 16 donde la skill debe activarse y mejorar la respuesta (`positivo`) y 6 donde no debe activarse (`negativo`). Todos los proyectos y datos son inventados.

Correr desde la raíz del repo:

```
claude plugin eval . --tag positivo --no-publish
claude plugin eval . --tag negativo --ablation none --no-publish
```

Cada caso positivo corre con y sin la skill; el reporte muestra la diferencia («Plugin effect»). Las cifras de contraste que usa el juez se midieron con `scripts/color.py`.


## Resultados (17-dic-2026)

Medido con Claude Sonnet como modelo y como juez, 2 corridas por caso y por brazo, con las herramientas Read, Glob, Grep y Skill (sin terminal: en Windows no hay sandbox para dársela a los casos, así que la skill trabajó con `references/tablas-sin-script.md` en vez del script).

| | 1.0 | 1.1 |
|---|---|---|
| Calidad con la skill (0 a 1) | 0.88 | 0.98 |
| Diferencia contra sin la skill | +0.09 | +0.18 |
| Se activa donde debe | 26 de 26 | 31 de 32 |
| No se activa donde no debe | 12 de 12 | 18 de 18 |

- La 1.0 se midió con 13 casos positivos y 4 negativos; la 1.1, con 16 y 6.
- Donde más ayuda la 1.1: correo HTML (+0.38), WoW, tokens DTCG y Discord (+0.33 a +0.50), y subtítulos con BT.709 (+0.25).
- La única vez que no se activó fue en el dashboard para daltónicos. Después se añadieron «paneles» y las librerías de gráficas a la descripción, y en una segunda medición de ese caso se activó 3 de 3.
- Lo que la primera medición encontró y se corrigió en la 1.1: sin terminal, la 1.0 se negaba a dar la escala o llamaba «aproximadas» cifras exactas. Además, la distancia de 6 pasos para 4.5:1 no alcanza en verdes, cian y gris (hacen falta 7).

Los reportes (`results/`) no se suben al repo: se generan al correr los comandos de arriba.
