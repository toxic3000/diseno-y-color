# Las 5 lecturas de referencia

Cinco lecturas que cubren áreas distintas. Dos son de color.

## 1. Técnica de color

Andrey Sitnik y Travis Turner, Evil Martians, **«OKLCH in CSS: why we quit RGB and HSL»**. Anterior a 2024, actualizado el 17-sep-2025 (la página muestra fechas inconsistentes). [evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

- **Qué enseña:** por qué HSL miente sobre la claridad; derivar estados y temas cambiando solo la L; color P3 con respaldo sRGB; mapeo de gama; colores relativos; las herramientas oklch.com y Huetone. Honesto sobre las limitaciones.
- **Para qué sirve:** pasar hojas de estilo y temas existentes a escalas OKLCH sin romper nada.

## 2. Método de paleta

Daryl Koopersmith y Wilson Miner, Stripe, **«Designing accessible color systems»**, 15-oct-2019. [stripe.com/blog/accessible-color-systems](https://stripe.com/blog/accessible-color-systems)

- **Qué enseña:** construir escalas en un espacio perceptual y garantizar el contraste por distancia: **cinco niveles para texto pequeño y cuatro para íconos y texto grande** (con su curva; con otra, mide con `color.py escala`).
- **Para qué sirve:** el razonamiento completo para crear o unificar la paleta de una marca, no solo los valores.

## 3. UX con IA

Apple, Human Interface Guidelines, **«Generative AI»**. Sin autor firmado; del 9-jun-2025, actualizada el 8-jun-2026. [developer.apple.com/design/human-interface-guidelines/generative-ai](https://developer.apple.com/design/human-interface-guidelines/generative-ai)

- **Qué enseña:** el checklist oficial más concreto para funciones de IA: decir dónde hay IA; Editar, Deshacer y Reintentar junto al resultado; confirmar antes de lo irreversible; mensajes de progreso que dicen lo que pasa; alternativas y vía sin IA; privacidad.
- **Para qué sirve:** productos de agentes que actúan solos: cómo lograr que el usuario confíe sin vigilarlos.

## 4. Videojuegos

Microsoft, **Xbox Accessibility Guidelines (XAG 101, 102, 104 y 118)**. Páginas archivadas actualizadas el 2-dic-2026; la versión viva está en docs.xbox.com. [learn.microsoft.com XAG 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) y [docs.xbox.com XAG 101](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-101-text-display)

- **Qué enseña:** los números de la industria: texto de 18 px a 1080p en PC; contraste 4.5:1, 3:1 y 7:1; subtítulos de 40 caracteres y 2 líneas; 3 destellos por segundo y 20 % de la pantalla; el umbral del rojo saturado.
- **Para qué sirve:** lista de aceptación de la UI de un juego antes de Steam.

## 5. Herramientas de desarrollador

Aanand Prasad, Ben Firshman, Carl Tashian y Eva Parish (diseño de Mark Hurrell), **Command Line Interface Guidelines**. Documento vivo, sin fecha visible. [clig.dev](https://clig.dev/)

- **Qué enseña:** ayuda con ejemplos; stdout para datos y stderr para logs; `--json`; color que respeta `NO_COLOR` y TTY; respuesta en < 100 ms; códigos de salida; `--dry-run`; secretos fuera de los flags.
- **Para qué sirve:** herramientas que corren desatendidas o que otro programa (o un agente) usa sin adivinar.

## Quedaron fuera, con razón

- El resumen de WCAG 2.2 del W3C: su contenido está condensado en `fundamentos-ux.md` y `contraste-accesibilidad.md`.
- *State of UX 2026* de NN/g: diagnóstico de la disciplina más que reglas aplicables.

## Reservas

- Radix, «Understanding the scale» (roles por paso y garantías APCA): [radix-ui.com](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale).
- Lisa Charlotte Muth, Datawrapper, «A detailed guide to colors in data vis style guides» (30-mar-2022): [datawrapper.de](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides).
- Zalando RESTful API Guidelines (reglas numeradas, útiles como checklist): [opensource.zalando.com](https://opensource.zalando.com/restful-api-guidelines/).
