# Sin el script: tablas ya medidas

Úsala cuando no puedas correr `scripts/color.py` (claude.ai, una sesión sin terminal o sin permiso para ejecutar). **No te detengas ni mandes al usuario a correr un comando: entrega el resultado completo** (la escala, los tokens, la paleta o el código corregido) con estas tablas y la fórmula del final. Todas las cifras de aquí se midieron con `color.py` 1.0 y la curva de claridad de la skill (la de Tailwind v4).

Cómo reportar las cifras: con dos decimales y como lo que son, «medido en la tabla» o «calculado con la fórmula de WCAG 2.2». No las llames «aproximadas»: la fórmula es exacta. Al final, una sola línea opcional: «Si quieres, verifícalo con `color.py pares` o con el selector de color de Chrome DevTools, que muestra la razón de contraste».

## 1. La regla por paso: vale para cualquier tono

Medido en las 88 escalas de este archivo: los 16 tonos de la sección 3 (rojo, naranja, ámbar, amarillo, lima, verde, esmeralda, turquesa, cian, azul, índigo, violeta, púrpura, rosa, rosado y gris neutro) y las 72 de la sección 3b. Los rangos son el peor y el mejor caso.

| Paso | L (OKLCH) | Croma relativo (mediana) | Con texto blanco | Con texto negro | Uso seguro en cualquier tono |
|---|---|---|---|---|---|
| 50 | 97.0 % | ×0.07 | 1.08–1.10 | 19.04–19.50 | Fondo de página o tarjeta con texto oscuro |
| 100 | 93.2 % | ×0.18 | 1.19–1.25 | 16.83–17.58 | Fondo suave, filas alternas |
| 200 | 88.2 % | ×0.34 | 1.37–1.49 | 14.12–15.31 | Fondo de estado, borde suave |
| 300 | 80.9 % | ×0.59 | 1.70–1.97 | 10.69–12.35 | Borde, divisor, ícono decorativo |
| 400 | 70.7 % | ×0.98 | 2.39–3.02 | 6.95–8.78 | Relleno con texto negro; ícono sobre fondo oscuro |
| 500 | 62.3 % | ×0.99 | 3.32–4.25 | 4.94–6.32 | Relleno con texto negro, o con blanco solo en texto grande (≥ 3:1) |
| 600 | 54.6 % | ×0.88 | 4.58–5.84 | 3.59–4.58 | Botón con texto blanco; texto de color sobre fondo claro |
| 700 | 48.8 % | ×0.78 | 5.89–7.44 | 2.82–3.56 | Texto de color, enlace, hover del botón |
| 800 | 42.4 % | ×0.68 | 7.84–9.59 | 2.19–2.68 | Texto sobre fondos 50–100 del mismo tono |
| 900 | 37.9 % | ×0.61 | 9.51–11.29 | 1.86–2.21 | Texto principal de color; fondo de tema oscuro con texto claro |
| 950 | 28.2 % | ×0.45 | 14.01–15.49 | 1.36–1.50 | Fondo de tema oscuro |

Lo que se concluye sin medir nada:

- **600 y más oscuros llevan texto blanco** con 4.5:1 o más en cualquier tono (el peor caso da 4.58:1).
- **500 y más claros llevan texto negro** con 4.5:1 o más (el peor caso da 4.94:1).
- **El 500 nunca lleva texto blanco normal** (el mejor caso da 4.25:1). Con blanco solo sirve para texto grande, de 24 px o 18.66 px en negritas (el peor caso da 3.32:1).
- **Distancia entre pasos de la misma escala:** 5 pasos garantizan 3:1 en cualquier tono. Para 4.5:1 hacen falta 6 en tonos cálidos, azules y violetas, y 7 en lima, verdes, turquesa, cian y gris (en HSL, de 50° a 200°). La sección 3b lo dice fila por fila. Si no sabes, usa 7.

## 2. La escala de una marca en CSS, sin convertir nada

La sintaxis de color relativo deja que el navegador calcule cada paso a partir del hex de la marca: tú solo fijas la claridad del paso (L) y multiplicas el croma (c) por el factor de la tabla. Así la clase de contraste de cada paso queda garantizada por la sección 1.

```css
:root {
  --marca: #E4572E;           /* el color de la marca, tal cual */
  --marca-50:  oklch(from var(--marca) 97%   calc(c * 0.07) h);
  --marca-100: oklch(from var(--marca) 93.2% calc(c * 0.18) h);
  --marca-200: oklch(from var(--marca) 88.2% calc(c * 0.34) h);
  --marca-300: oklch(from var(--marca) 80.9% calc(c * 0.59) h);
  --marca-400: oklch(from var(--marca) 70.7% calc(c * 0.98) h);
  --marca-500: oklch(from var(--marca) 62.3% calc(c * 0.99) h);
  --marca-600: oklch(from var(--marca) 53%   calc(c * 0.88) h);  /* 53 %, no 54.6 %: margen para colores neón */
  --marca-700: oklch(from var(--marca) 48.8% calc(c * 0.78) h);
  --marca-800: oklch(from var(--marca) 42.4% calc(c * 0.68) calc(h + 3));
  --marca-900: oklch(from var(--marca) 37.9% calc(c * 0.61) calc(h + 5));
  --marca-950: oklch(from var(--marca) 28.2% calc(c * 0.45) calc(h + 8));
}
```

- Soporte completo desde Chrome 131, Firefox 133 y Safari 18 (ver `color-percepcion-y-codigos.md`). Para navegadores viejos, pon antes de cada línea un respaldo en hex tomado de su fila de la sección 3b.
- Probado en Chrome 156 con 28 colores base (los 16 tonos, 10 neones como `#00FFFF`, `#39FF14` o `#FF00FF`, y 2 de marca), ya con el ajuste de gama del navegador: el 600 da 4.53–5.93:1 con blanco, el 500 da 5.10–6.83:1 con negro (y 3.08–4.12:1 con blanco) y el 700 da 5.55–7.07:1 con blanco. Con 54.6 % en el 600, los neones caían hasta 4.25:1: por eso la receta usa 53 %.
- **Entrega siempre los valores concretos:** la fila de la sección 3b que le toca a su color, con los 11 hex, y la cifra de contraste de cada paso con blanco y con negro (los rangos de la sección 1). Primero va la tabla y después la receta CSS. Sin valores concretos, la escala no se puede revisar, ni pasar a Figma o a código que no es CSS.
- El color exacto de la marca no tiene por qué caer en un paso. Úsalo tal cual en el logo; para texto o botones usa el paso que la sección 1 garantiza.

## 3. Escalas ya calculadas (Tk, Qt, Godot, Pillow, Lua: donde no hay CSS)

Son los 16 tonos de referencia con nombre. Para el color de una marca, usa la sección 3b, que tiene su fila exacta. Cada columna cumple la regla de la sección 1.

| Tono (base) | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rojo (#DC2626) | `#FEF2F0` | `#FEE1DD` | `#FFC9C3` | `#FFA59C` | `#FF695D` | `#F91520` | `#D30114` | `#B60110` | `#950A00` | `#7C1200` | `#4F0F00` |
| naranja (#EA580C) | `#FEF2EE` | `#FFE1D8` | `#FFCBB9` | `#FFA789` | `#FF6E30` | `#E05202` | `#BC4300` | `#A23901` | `#823100` | `#6E2B00` | `#461B00` |
| ambar (#D97706) | `#FFF3EA` | `#FEE2D0` | `#FECDAA` | `#FAAD72` | `#E98217` | `#C76C02` | `#A75A01` | `#8F4C01` | `#733F00` | `#613601` | `#3E2200` |
| amarillo (#CA8A04) | `#FCF4E9` | `#F8E6CF` | `#F2D3A9` | `#E9B770` | `#D49107` | `#B47A01` | `#966500` | `#815600` | `#684700` | `#573D01` | `#372600` |
| lima (#65A30D) | `#F1F8EA` | `#DFEFD0` | `#C6E4AC` | `#A3D275` | `#75B625` | `#5F9B01` | `#4E8100` | `#426E00` | `#2E5C01` | `#204F00` | `#0A3300` |
| verde (#16A34A) | `#EDF9EE` | `#D6F1D8` | `#B6E7BC` | `#84D792` | `#37BD60` | `#02A247` | `#03873A` | `#027430` | `#005F2E` | `#01502A` | `#00331C` |
| esmeralda (#059669) | `#EDF8F2` | `#D7F0E2` | `#B6E5CD` | `#86D4AE` | `#3CBA89` | `#049F70` | `#00855D` | `#02724F` | `#025D43` | `#014F3A` | `#013226` |
| turquesa (#0D9488) | `#EDF8F6` | `#D6EFEA` | `#B6E3DB` | `#85D1C6` | `#3DB6A9` | `#049C8F` | `#008277` | `#036F66` | `#015B55` | `#004D4A` | `#013130` |
| cian (#0891B2) | `#ECF7FB` | `#D5EDF6` | `#B4E1F0` | `#81CDE6` | `#37B0D3` | `#0296B8` | `#007D9A` | `#026B84` | `#01576F` | `#014960` | `#002E40` |
| azul (#2563EB) | `#F0F5FF` | `#DCE9FF` | `#C4D9FF` | `#9FC1FE` | `#6D9EFF` | `#417EFF` | `#145CFD` | `#0049E6` | `#1634C5` | `#1B2EA2` | `#151A6B` |
| indigo (#4F46E5) | `#F2F5FF` | `#E2E7FF` | `#CDD6FE` | `#AFBCFF` | `#8995FF` | `#6D72FF` | `#574AFF` | `#4A2DF0` | `#441ACA` | `#3C1CA5` | `#280E6C` |
| violeta (#7C3AED) | `#F5F4FE` | `#E8E5FF` | `#D8D1FF` | `#C2B4FF` | `#A689FF` | `#9160FF` | `#8127FF` | `#7001E6` | `#6000BA` | `#54009D` | `#380065` |
| purpura (#9333EA) | `#F7F3FF` | `#ECE3FF` | `#E0CEFF` | `#CDAFFF` | `#B77FFF` | `#A64FFF` | `#9501F6` | `#7F02D3` | `#6C01AA` | `#5E018F` | `#3F005C` |
| rosa (#DB2777) | `#FEF1F5` | `#FFDFE8` | `#FFC6D7` | `#FFA0BE` | `#FF5E9A` | `#F2057F` | `#CB016A` | `#AF005A` | `#910044` | `#7D0036` | `#53001E` |
| rosado (#E11D48) | `#FFF1F2` | `#FFE0E1` | `#FFC8CA` | `#FFA3A8` | `#FF6675` | `#F9014B` | `#D1013E` | `#B40034` | `#950122` | `#800017` | `#550006` |
| gris (#6B7280) | `#F4F5F7` | `#E6E9ED` | `#D4D8DF` | `#BBC1CC` | `#99A1B0` | `#7F8798` | `#697181` | `#586070` | `#484E5C` | `#3E424D` | `#272931` |

## 3b. La escala de tu color: 72 escalas por tono HSL

Esta es la que entregas cuando piden «la escala de mi marca» y no hay terminal: es la fila medida más cercana a **su** color (±5° de tono), no la de un tono parecido. Cada fila salió de `color.py escala` y cumple la regla de la sección 1. El tono HSL solo sirve para encontrar la fila a mano: la escala misma está en OKLCH, como pide la regla 5.

**Cómo encontrar la fila, a mano** (R, G y B de 0 a 255; máx y mín, el mayor y el menor de los tres):

- **Tono HSL.** Si R es el máximo: 60 × (G − B) ÷ (máx − mín), y si sale negativo, súmale 360. Si G es el máximo: 60 × (2 + (B − R) ÷ (máx − mín)). Si B es el máximo: 60 × (4 + (R − G) ÷ (máx − mín)). Redondea a la decena.
- **Saturación HSL.** L = (máx + mín) ÷ 510 y S = (máx − mín) ÷ 255 ÷ (1 − |2L − 1|). Con S de 55 % o más usa la tabla **viva**. Entre 12 % y 55 %, la **apagada**. Con menos de 12 %, la fila gris de la sección 3.
- **Ejemplo:** `#2A62A8` es R 42, G 98, B 168. El máximo es B, así que el tono es 60 × (4 + (42 − 98) ÷ 126) = 213.3°, y se redondea a 210°. L = 210 ÷ 510 = 0.412 y S = 126 ÷ 255 ÷ 0.824 = 60 %, así que va en la **viva**. Le toca la fila 210° viva.

**Cómo entregarla:**

- Preséntala como la escala de su color, con la fila que usaste: «escala medida para tono HSL 210°, viva».
- **Una tabla con columnas Paso | Hex | Con blanco | Con negro | Uso.** Las cifras de contraste son el peor caso de la sección 1, por ejemplo «600: blanco ≥ 4.58:1» o «500: negro ≥ 4.94:1». Sin esa columna no se sabe qué paso sirve para texto.
- El hex exacto de la marca va aparte, para el logo y los rellenos de marca, con su propio contraste contra blanco y negro, calculado con la fórmula de la sección 6.
- La columna «4.5:1 a» dice cuántos pasos de distancia necesitan dos tonos de esa fila para texto normal. Para 3:1 bastan 5 pasos en todas.

**Viva** (base S 80 %, L 55 %)

| Tono HSL | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 | 4.5:1 a |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0° | `#FFF2F0` | `#FFE0DD` | `#FFC9C3` | `#FFA59C` | `#FF695F` | `#FB0821` | `#D30219` | `#B60113` | `#960500` | `#7D1000` | `#4F0E00` | 6 pasos |
| 10° | `#FFF2EF` | `#FFE1DB` | `#FFCABE` | `#FFA694` | `#FF6B4D` | `#EF380A` | `#CA2B00` | `#AE2300` | `#8B2400` | `#752100` | `#4A1600` | 6 pasos |
| 20° | `#FFF2ED` | `#FEE2D6` | `#FFCBB5` | `#FFA883` | `#F67636` | `#DA5900` | `#B74A02` | `#9D3E00` | `#7F3500` | `#6B2E00` | `#441D00` | 6 pasos |
| 30° | `#FFF3EA` | `#FDE3D0` | `#FBCEAB` | `#F6AF74` | `#E58620` | `#C46E02` | `#A45B02` | `#8D4E00` | `#724101` | `#603700` | `#3D2300` | 6 pasos |
| 40° | `#FCF4E9` | `#F7E6CD` | `#F1D4A6` | `#E7B86A` | `#D09405` | `#AF7D02` | `#926802` | `#7D5801` | `#654901` | `#553E01` | `#352700` | 6 pasos |
| 50° | `#F9F5E8` | `#F1E9CB` | `#E7D9A1` | `#D8C05F` | `#BB9F01` | `#9D8602` | `#837002` | `#705F02` | `#5A4F01` | `#4B4301` | `#2E2B00` | 7 pasos |
| 60° | `#F6F6E6` | `#EBEBC8` | `#DCDD9B` | `#C8C752` | `#A8A804` | `#8D8D01` | `#767501` | `#646402` | `#4F5300` | `#414701` | `#272D00` | 7 pasos |
| 70° | `#F4F7E7` | `#E5EEC9` | `#D2E19D` | `#B8CD57` | `#95AE00` | `#7E9303` | `#687A02` | `#596800` | `#455601` | `#374A00` | `#1F3000` | 7 pasos |
| 80° | `#F1F8E7` | `#E0EFC9` | `#C8E49F` | `#A7D25A` | `#81B402` | `#6C9703` | `#5A7E00` | `#4C6C00` | `#385A00` | `#2B4D00` | `#153200` | 7 pasos |
| 90° | `#EFF9E7` | `#DBF1CA` | `#BFE7A0` | `#96D75E` | `#6AB903` | `#589C01` | `#498201` | `#3D6F00` | `#285D00` | `#1B5001` | `#043400` | 7 pasos |
| 100° | `#EDFAE8` | `#D7F2CB` | `#B6E9A2` | `#87DA60` | `#50BD00` | `#42A002` | `#368500` | `#2D7200` | `#135F00` | `#005202` | `#00340A` | 7 pasos |
| 110° | `#ECFAE8` | `#D4F3CB` | `#B0EBA2` | `#79DD62` | `#30C103` | `#27A202` | `#1F8801` | `#197401` | `#00600E` | `#005115` | `#003311` | 7 pasos |
| 120° | `#EBFBE8` | `#D2F4CB` | `#ABECA3` | `#6FDE63` | `#04C20E` | `#03A40B` | `#008905` | `#017504` | `#015F1A` | `#00511B` | `#003314` | 7 pasos |
| 130° | `#EBFAE9` | `#D2F4CF` | `#ABECAA` | `#6EDE71` | `#04C236` | `#03A32C` | `#028823` | `#01751D` | `#015F23` | `#015122` | `#003317` | 7 pasos |
| 140° | `#EBFAEC` | `#D1F3D4` | `#ABEBB3` | `#6EDD82` | `#02C154` | `#03A246` | `#008839` | `#027430` | `#015F2D` | `#005029` | `#01331B` | 7 pasos |
| 150° | `#EBFAEE` | `#D1F3DA` | `#AAEABE` | `#6CDB96` | `#01BF6E` | `#02A15C` | `#01864C` | `#007340` | `#025E39` | `#014F32` | `#013221` | 7 pasos |
| 160° | `#EAF9F1` | `#D1F2E0` | `#AAE9CA` | `#6ADAAA` | `#00BD88` | `#019F72` | `#04855F` | `#027251` | `#025D45` | `#014F3C` | `#013227` | 7 pasos |
| 170° | `#EAF9F4` | `#D0F1E7` | `#A9E7D7` | `#68D8BF` | `#01BAA0` | `#069D87` | `#038370` | `#007060` | `#015B50` | `#014D45` | `#00312D` | 7 pasos |
| 180° | `#EAF9F8` | `#CFF0EF` | `#A7E6E4` | `#65D5D4` | `#08B7B7` | `#069A9B` | `#048181` | `#036E6E` | `#015A5C` | `#014C4F` | `#013034` | 7 pasos |
| 190° | `#EBF8FB` | `#D1EFF6` | `#ACE3F0` | `#71D1E6` | `#03B3D1` | `#0697B0` | `#017E94` | `#006C7F` | `#02586A` | `#014A5B` | `#002F3C` | 7 pasos |
| 200° | `#EBF7FE` | `#D3EDFC` | `#B0E0FC` | `#7BCBF9` | `#29ADEC` | `#0592CC` | `#0279AB` | `#006893` | `#00547C` | `#01476C` | `#002C49` | 7 pasos |
| 210° | `#EEF6FF` | `#D9EBFE` | `#BCDCFE` | `#91C5FE` | `#4EA4FF` | `#0188F2` | `#0071CB` | `#0260AF` | `#004C98` | `#003F88` | `#05265B` | 6 pasos |
| 220° | `#F0F5FF` | `#DCE9FF` | `#C3D9FF` | `#9EC2FF` | `#6B9EFE` | `#3D7FFF` | `#1962F0` | `#004EDC` | `#153BBA` | `#1B339A` | `#141E65` | 6 pasos |
| 230° | `#F1F5FF` | `#DEE9FF` | `#C7D8FF` | `#A5BFFF` | `#779BFF` | `#537AFF` | `#3556FF` | `#273AF3` | `#2A27CE` | `#2925A9` | `#1D146F` | 6 pasos |
| 240° | `#F1F5FF` | `#DFE8FF` | `#C9D7FF` | `#A8BEFF` | `#7D99FF` | `#5B78FF` | `#4053FF` | `#3429FF` | `#3400DD` | `#3011B5` | `#210677` | 6 pasos |
| 250° | `#F2F4FF` | `#E3E7FF` | `#CFD5FF` | `#B1BBFF` | `#8D94FE` | `#7170FF` | `#5D48FF` | `#520EFD` | `#4901D0` | `#4106AE` | `#2C0272` | 6 pasos |
| 260° | `#F4F4FF` | `#E7E6FF` | `#D6D2FF` | `#BEB6FF` | `#A08CFF` | `#8A64FF` | `#7932FF` | `#6A00EC` | `#5B00BF` | `#5001A1` | `#360068` | 6 pasos |
| 270° | `#F6F3FF` | `#EBE4FF` | `#DECFFF` | `#CBB0FE` | `#B481FF` | `#A253FF` | `#9102FA` | `#7D00D8` | `#6A00AD` | `#5C0092` | `#3D005D` | 6 pasos |
| 280° | `#F9F2FF` | `#F1E1FF` | `#E8CBFF` | `#DAA9FF` | `#CA72FF` | `#BC32FF` | `#A200E1` | `#8B00C2` | `#75009B` | `#660182` | `#440052` | 6 pasos |
| 290° | `#FCF1FF` | `#F7DFFF` | `#F3C5FF` | `#EB9FFF` | `#E25BFF` | `#CF02F2` | `#AE01CB` | `#9501AF` | `#7D018B` | `#6C0074` | `#480048` | 6 pasos |
| 300° | `#FFEFFF` | `#FFDBFF` | `#FFBFFD` | `#FF90FF` | `#F83AF8` | `#DA01DA` | `#B600B7` | `#9D019D` | `#83007C` | `#710067` | `#4B0040` | 6 pasos |
| 310° | `#FFF0FB` | `#FFDDF7` | `#FFC2F0` | `#FF97E8` | `#FF41DD` | `#E202C3` | `#BD02A3` | `#A3008C` | `#88006E` | `#75005B` | `#4E0037` | 6 pasos |
| 320° | `#FEF1F8` | `#FFDEF0` | `#FFC4E4` | `#FF9BD6` | `#FF51C0` | `#E900A9` | `#C4018D` | `#A80079` | `#8C015E` | `#79004D` | `#50002E` | 6 pasos |
| 330° | `#FFF1F6` | `#FFDEEA` | `#FFC6DA` | `#FF9FC4` | `#FF5BA4` | `#F0018C` | `#C90274` | `#AD0063` | `#90014C` | `#7C003D` | `#520023` | 6 pasos |
| 340° | `#FFF1F4` | `#FFDFE5` | `#FFC7D1` | `#FFA1B5` | `#FF618B` | `#F5036D` | `#CE005A` | `#B1024C` | `#930038` | `#7E012C` | `#530016` | 6 pasos |
| 350° | `#FEF2F2` | `#FFE0E1` | `#FFC8C9` | `#FFA3A7` | `#FF6673` | `#F90249` | `#D1023C` | `#B40132` | `#950121` | `#800016` | `#550005` | 6 pasos |

**Apagada** (base S 35 %, L 50 %)

| Tono HSL | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 | 4.5:1 a |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0° | `#FEF2F1` | `#FCE1E0` | `#FACBC9` | `#F4AAA9` | `#E2807F` | `#CB6262` | `#B14B4C` | `#9E393C` | `#842C2B` | `#6E2823` | `#471812` | 6 pasos |
| 10° | `#FDF2F1` | `#F9E3DF` | `#F5CEC6` | `#EDAFA3` | `#D98877` | `#C26B5A` | `#A85444` | `#954334` | `#7C3624` | `#682F1E` | `#431D0F` | 6 pasos |
| 20° | `#FBF3F0` | `#F6E4DD` | `#F0D1C2` | `#E5B49E` | `#CF8F6F` | `#B87450` | `#9F5D3A` | `#8D4C29` | `#743E1B` | `#613618` | `#3E210C` | 6 pasos |
| 30° | `#FAF4EF` | `#F3E6DB` | `#EAD4BF` | `#DDB998` | `#C59667` | `#AE7B46` | `#95642E` | `#83541C` | `#6C440F` | `#593B11` | `#382507` | 6 pasos |
| 40° | `#F8F5EE` | `#F0E7D9` | `#E5D6BC` | `#D5BD92` | `#BB9C5E` | `#A4813B` | `#8C6A21` | `#7B5A05` | `#634A01` | `#523F06` | `#332803` | 6 pasos |
| 50° | `#F7F5ED` | `#EDE9D7` | `#E0D9B8` | `#CDC18C` | `#B1A154` | `#99872C` | `#827006` | `#6F6002` | `#594F01` | `#4A4301` | `#2D2B00` | 6 pasos |
| 60° | `#F6F6EC` | `#EAEAD5` | `#DBDBB4` | `#C5C585` | `#A6A649` | `#8E8C15` | `#777501` | `#656402` | `#505301` | `#424700` | `#272D00` | 7 pasos |
| 70° | `#F4F6EC` | `#E7EBD5` | `#D6DDB6` | `#BDC887` | `#9BAA4D` | `#81911F` | `#6B7900` | `#5B6702` | `#475600` | `#3A4901` | `#212F00` | 7 pasos |
| 80° | `#F3F7ED` | `#E4ECD6` | `#D0DFB7` | `#B4CB89` | `#8FAE51` | `#749526` | `#5F7D01` | `#506B02` | `#3C5900` | `#304C00` | `#193102` | 7 pasos |
| 90° | `#F2F7ED` | `#E2EDD6` | `#CCE1B8` | `#ACCD8B` | `#83B154` | `#67982B` | `#518004` | `#446E01` | `#305B01` | `#244E02` | `#113205` | 7 pasos |
| 100° | `#F1F8ED` | `#DFEED7` | `#C7E2B9` | `#A4D08D` | `#77B457` | `#589B30` | `#41830E` | `#347102` | `#1E5E00` | `#135008` | `#043308` | 7 pasos |
| 110° | `#F0F8ED` | `#DDEFD7` | `#C2E3BA` | `#9CD28E` | `#69B75A` | `#479E34` | `#2D8615` | `#1E7400` | `#006009` | `#015113` | `#003410` | 7 pasos |
| 120° | `#EFF8ED` | `#DBF0D8` | `#BEE5BA` | `#95D490` | `#5CB95C` | `#32A037` | `#0B881A` | `#007511` | `#015F1E` | `#01511E` | `#003315` | 7 pasos |
| 130° | `#EFF8EF` | `#DBEFDB` | `#BEE4C0` | `#94D399` | `#5BB86B` | `#31A04A` | `#068833` | `#02742A` | `#005F2A` | `#005026` | `#00331A` | 7 pasos |
| 140° | `#EFF8F0` | `#DAEFDE` | `#BEE3C6` | `#94D2A3` | `#5AB779` | `#2F9F5C` | `#008746` | `#00733B` | `#005E35` | `#00502F` | `#00331F` | 7 pasos |
| 150° | `#EFF8F2` | `#DAEEE2` | `#BDE3CC` | `#93D1AE` | `#59B688` | `#2D9E6C` | `#028657` | `#017249` | `#005D3F` | `#024F37` | `#003224` | 7 pasos |
| 160° | `#EEF8F3` | `#DAEEE5` | `#BDE2D2` | `#92D0B7` | `#58B596` | `#2A9C7B` | `#018465` | `#027156` | `#015C49` | `#004E3F` | `#013129` | 7 pasos |
| 170° | `#EEF7F5` | `#D9EEE9` | `#BCE1D9` | `#91CFC2` | `#57B3A4` | `#279B8B` | `#018374` | `#037063` | `#005B53` | `#024D47` | `#01312E` | 7 pasos |
| 180° | `#EEF7F7` | `#D9EDEC` | `#BBE1E0` | `#90CECD` | `#55B2B2` | `#24999A` | `#018181` | `#016E6F` | `#005A5D` | `#004C50` | `#003034` | 7 pasos |
| 190° | `#EFF7F8` | `#DBECF0` | `#BFDFE6` | `#96CBD6` | `#61AEBE` | `#3A95A6` | `#1B7E8F` | `#036C7C` | `#025868` | `#044A59` | `#042F3A` | 7 pasos |
| 200° | `#EFF6FA` | `#DCEBF3` | `#C2DDEB` | `#9CC8DF` | `#6CAACA` | `#4A90B3` | `#31799B` | `#1D6889` | `#165473` | `#194761` | `#102C3F` | 7 pasos |
| 210° | `#F0F6FC` | `#DEEAF7` | `#C5DBF1` | `#A1C5E9` | `#76A5D6` | `#578BC0` | `#4174A7` | `#306395` | `#28507D` | `#264368` | `#182A44` | 6 pasos |
| 220° | `#F1F5FD` | `#DFE9FA` | `#C8D9F7` | `#A7C1F1` | `#7FA0E1` | `#6286CC` | `#4C6EB2` | `#3D5DA0` | `#344B86` | `#2F3F6F` | `#1E2748` | 6 pasos |
| 230° | `#F2F5FF` | `#E1E8FD` | `#CBD7FD` | `#ACBEFA` | `#889BED` | `#6D7FD8` | `#5768BE` | `#4857AB` | `#3E458F` | `#373A77` | `#24234D` | 6 pasos |
| 240° | `#F3F4FF` | `#E3E7FF` | `#CFD5FF` | `#B3BAFF` | `#9095F8` | `#7678E4` | `#6160CA` | `#524FB7` | `#473D98` | `#3E347E` | `#291F51` | 6 pasos |
| 250° | `#F4F4FF` | `#E6E6FF` | `#D5D3FF` | `#BCB7FE` | `#9D90F3` | `#8574DF` | `#6F5CC5` | `#5F4BB2` | `#513A94` | `#46327A` | `#2E1D4E` | 6 pasos |
| 260° | `#F5F3FE` | `#EAE4FE` | `#DBD0FE` | `#C6B3FC` | `#AA8CEE` | `#926FDA` | `#7C57C0` | `#6B46AD` | `#5B358F` | `#4E2E75` | `#331B4B` | 6 pasos |
| 270° | `#F7F3FE` | `#EDE3FD` | `#E1CEFC` | `#CFB0F8` | `#B687E9` | `#9E6AD4` | `#8752BA` | `#7640A7` | `#64318A` | `#562B71` | `#381948` | 6 pasos |
| 280° | `#F9F2FE` | `#F1E2FB` | `#E7CCF9` | `#D8ACF4` | `#C182E3` | `#AA64CD` | `#924CB4` | `#803AA1` | `#6D2B84` | `#5D266C` | `#3D1644` | 6 pasos |
| 290° | `#FAF2FD` | `#F4E1FA` | `#EDCAF6` | `#E1A8EF` | `#CC7DDC` | `#B55DC7` | `#9C45AD` | `#8A339B` | `#75247E` | `#632167` | `#411240` | 6 pasos |
| 300° | `#FCF1FC` | `#F7E0F8` | `#F3C8F3` | `#EAA5EA` | `#D677D6` | `#BF56BF` | `#A63DA7` | `#932A94` | `#7D1B78` | `#6A1B62` | `#460E3C` | 6 pasos |
| 310° | `#FCF1FA` | `#F8E0F4` | `#F4C8EC` | `#ECA6DF` | `#D979C8` | `#C259B1` | `#A84198` | `#952E86` | `#7E206C` | `#6B1E58` | `#461136` | 6 pasos |
| 320° | `#FDF1F8` | `#F9E0F0` | `#F6C9E5` | `#EEA7D4` | `#DB7BB9` | `#C45BA1` | `#AA448A` | `#973178` | `#802460` | `#6C214E` | `#47132F` | 6 pasos |
| 330° | `#FDF1F7` | `#FAE0EC` | `#F7C9DE` | `#F0A7CA` | `#DD7CAC` | `#C65D93` | `#AC467C` | `#99346B` | `#812754` | `#6C2345` | `#471429` | 6 pasos |
| 340° | `#FEF1F5` | `#FBE1E8` | `#F8CAD7` | `#F2A8BF` | `#DF7E9D` | `#C85F83` | `#AE486C` | `#9B365C` | `#822947` | `#6D253A` | `#471622` | 6 pasos |
| 350° | `#FEF2F3` | `#FCE1E4` | `#F9CAD0` | `#F3A9B4` | `#E17F8E` | `#CA6173` | `#B0495D` | `#9C384D` | `#832B39` | `#6E272F` | `#47171A` | 6 pasos |

## 4. Grises: el límite exacto en cada fondo

El gris más cercano al fondo que todavía pasa. Cualquier gris más alejado del fondo también pasa.

| Fondo | Gris para 7:1 | Gris para 4.5:1 | Gris para 3:1 |
|---|---|---|---|
| `#FFFFFF` | `#595959` (7.00:1) o más oscuro | `#767676` (4.54:1) o más oscuro | `#949494` (3.03:1) o más oscuro |
| `#F8FAFC` | `#565656` (7.02:1) o más oscuro | `#737373` (4.53:1) o más oscuro | `#919191` (3.01:1) o más oscuro |
| `#F5F5F5` | `#535353` (7.06:1) o más oscuro | `#707070` (4.54:1) o más oscuro | `#8E8E8E` (3.01:1) o más oscuro |
| `#EEEEEE` | `#4F4F4F` (7.06:1) o más oscuro | `#6C6C6C` (4.53:1) o más oscuro | `#898989` (3.02:1) o más oscuro |
| `#000000` | `#959595` (7.01:1) o más claro | `#757575` (4.56:1) o más claro | `#5A5A5A` (3.04:1) o más claro |
| `#0B0E12` | `#9C9C9C` (7.04:1) o más claro | `#7A7A7A` (4.51:1) o más claro | `#5F5F5F` (3.03:1) o más claro |
| `#0D1117` | `#9E9E9E` (7.06:1) o más claro | `#7C7C7C` (4.53:1) o más claro | `#606060` (3.01:1) o más claro |
| `#121212` | `#9F9F9F` (7.08:1) o más claro | `#7D7D7D` (4.55:1) o más claro | `#616161` (3.02:1) o más claro |
| `#18181B` | `#A3A3A3` (7.02:1) o más claro | `#818181` (4.55:1) o más claro | `#656565` (3.04:1) o más claro |
| `#1E1E1E` | `#A8A8A8` (7.01:1) o más claro | `#858585` (4.52:1) o más claro | `#696969` (3.04:1) o más claro |
| `#2B2B2B` | `#B7B7B7` (7.06:1) o más claro | `#929292` (4.55:1) o más claro | `#747474` (3.03:1) o más claro |

## 5. Gráficas: Okabe–Ito con su contraste

Para series categóricas, usa Okabe–Ito **tal cual, en este orden, y nómbrala en el código** (`# paleta Okabe–Ito`). No la mezcles con tonos inventados: la seguridad para daltonismo es del conjunto, no de cada color. Con más de 8 series, agrupa o usa pequeños múltiplos.

| Color Okabe–Ito | HEX | Contra blanco | Contra #121212 | Línea o barra sobre blanco (≥ 3:1) | Sobre #121212 (≥ 3:1) |
|---|---|---|---|---|---|
| negro | `#000000` | 21.00:1 | 1.12:1 | sí | no: pon borde o etiqueta |
| naranja | `#E69F00` | 2.25:1 | 8.32:1 | no: pon borde o etiqueta | sí |
| azul cielo | `#56B4E9` | 2.31:1 | 8.12:1 | no: pon borde o etiqueta | sí |
| verde azulado | `#009E73` | 3.42:1 | 5.48:1 | sí | sí |
| amarillo | `#F0E442` | 1.32:1 | 14.17:1 | no: pon borde o etiqueta | sí |
| azul | `#0072B2` | 5.19:1 | 3.61:1 | sí | sí |
| bermellón | `#D55E00` | 3.87:1 | 4.84:1 | sí | sí |
| púrpura rojizo | `#CC79A7` | 3.06:1 | 6.12:1 | sí | sí |

En fondo blanco, el naranja, el azul cielo y el amarillo no llegan a 3:1. Para líneas o barras delgadas, ponles borde oscuro o etiqueta directa, o empieza por los que sí pasan (azul, bermellón, verde azulado, púrpura rojizo). En texto, ninguno llega a 4.5:1 sobre blanco salvo el negro y el azul (5.19:1).

## 6. La fórmula, para un par que no esté aquí

1. Pasa cada canal de 0–255 a 0–1: `c = v / 255`.
2. Linealiza: si `c ≤ 0.04045`, `c / 12.92`; si no, `((c + 0.055) / 1.055) ^ 2.4`.
3. Luminancia: `Y = 0.2126 R + 0.7152 G + 0.0722 B`.
4. Razón: `(Y_claro + 0.05) / (Y_oscuro + 0.05)`. Se compara sin redondear.

Ejemplo: `#767676` → canal 118/255 = 0.4627 → lineal 0.1812 → Y = 0.1812. Contra blanco (Y = 1): (1.05) / (0.2312) = **4.54:1**, pasa AA por poco.
