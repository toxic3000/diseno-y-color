# Fundamentos UI/UX vigentes (diciembre de 2026)

Reglas que sirven igual en web, escritorio (Tkinter, Qt, CustomTkinter), Godot o Lua. Lo estándar gana y lo expresivo se dosifica.

Convenciones: **[Hecho]** ya ocurrió o ya se publicó; **[Pronóstico]** es una predicción de terceros; **(inferencia)** es interpretación que no está en la fuente.

## Lo que comparten Fluent 2, Apple y Material 3

- [ ] Componentes estándar antes que personalizados.
- [ ] Color por tokens con **tres variantes**: claro, oscuro y contraste aumentado.
- [ ] **Una sola acción destacada por pantalla.**

### Fluent 2 (Microsoft)

| Regla | Valor |
|---|---|
| Unidad base | **4 px** |
| Rampa de espaciado | 0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56 px (2, 6 y 10 solo para ajustar íconos) |
| Objetivos táctiles | **44 × 44** en iOS y web; **48 × 48** en Android |
| Retícula | 12 columnas |
| Cortes de ancho | 320, 480, 640, 1024, 1366, 1920 px |

Fuente: [Fluent 2, Layout](https://fluent2.microsoft.design/layout).

### Apple Liquid Glass (WWDC 2025, ajustado en iOS 27)

- [ ] El material translúcido es solo para controles y navegación. No abusar del efecto ni apilar vidrio sobre vidrio.
- [ ] Cada color propio tiene variante clara, oscura y de **contraste aumentado**.
- [ ] Las formas son concéntricas a su contenedor.
- [ ] Probar todo con «Reducir transparencia» y «Reducir movimiento» activados.

Fuente: [Apple, Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass).

### Material 3 Expressive (Google, mayo de 2025)

Cinco palancas para destacar la acción clave: **color, forma, tamaño, movimiento y contención**. Objetivos táctiles de 48 dp. Fuente: [Google Design](https://design.google/library/expressive-material-design-google-research).

## Lo expresivo funciona, con límites

| Dato | Valor | Fuente |
|---|---|---|
| Estudios del fabricante | 46 estudios, más de 18,000 participantes; elementos clave «hasta 4 veces más rápido»; 87 % de preferencia entre 18 y 24 años | [Google Design](https://design.google/library/expressive-material-design-google-research) |
| Artículo académico (48 participantes, 10 apps) | La mirada llega **33 % más rápido**; las tareas se completan **20 % más rápido** | [Google Research](https://research.google/pubs/usability-hasnt-peaked-exploring-how-expressive-design-overcomes-the-usability-plateau/) |

Dónde falla, según la misma investigación:

| Cambio probado | Resultado |
|---|---|
| Quitar las etiquetas de texto a acciones | Bajó la usabilidad |
| Cambiar una lista por portadas sin estructura | Bajó la usabilidad |
| Interfaces tipo banca | Mantener patrones establecidos |

Regla (inferencia): lo expresivo va en el botón principal, la celebración y la marca. Las listas, los ajustes y el dinero se quedan convencionales.

## Heurísticas y tiempos de respuesta

- Las 10 heurísticas de Nielsen (1994, revisadas el 30-ene-2024) son la vara de la evaluación experta ([NN/g](https://www.nngroup.com/articles/ten-usability-heuristics/)).

| Espera | Qué mostrar |
|---|---|
| Hasta **0.1 s** | Nada extra: se siente instantáneo |
| Más de **1 s** | Señal de que el sistema trabaja |
| Más de **10 s** | Barra de progreso y forma de cancelar |
| Tamaño desconocido | El nombre de cada elemento procesado (mejor que un spinner) |

Fuente: [NN/g, Response Times](https://www.nngroup.com/articles/response-times-3-important-limits/).

Reglas con menos respaldo:

- **Umbral de Doherty (400 ms):** estudio de IBM de 1982. Úsalo como presupuesto de tiempo, no como ley ([Laws of UX](https://lawsofux.com/doherty-threshold/)).
- **Menús de 7 ± 2:** mal uso documentado. La memoria de trabajo ronda **4 bloques**; agrupa lo que el usuario debe *retener*, no lo que ve ([Stephanie Walter](https://stephaniewalter.design/blog/your-menu-doesnt-need-millers-7±2-rule/)).

## WCAG 2.2 AA como meta

WCAG 2.2 es Recomendación del W3C desde el 5-oct-2023 (edición vigente: 12-dic-2024). Añade nueve criterios y elimina 4.1.1 Parsing ([W3C WAI](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)).

| Criterio | Qué exige |
|---|---|
| **2.4.11** | El foco no queda totalmente tapado por barras fijas |
| **2.5.7** | Todo lo que se arrastra tiene alternativa con clics |
| **2.5.8** | Objetivos de **24 × 24 px CSS** como mínimo |
| **3.2.6** | La ayuda va siempre en el mismo lugar |
| **3.3.7** | No volver a pedir datos que el usuario ya dio |
| **3.3.8** | Iniciar sesión sin pruebas cognitivas (dejar pegar contraseñas) |

Contraste, foco y destellos: ver `contraste-accesibilidad.md`.

### La ley detrás (no es asesoría legal)

| Lugar | Qué rige |
|---|---|
| **Unión Europea** | European Accessibility Act desde el **28-jun-2025**. Exención para microempresas de servicios (menos de 10 empleados y 2 M€ o menos), calificada de arriesgada si se piensa crecer ([Taylor Wessing](https://www.taylorwessing.com/en/interface/2025/accessibility/key-eu-accessibility-act-exemptions-and-the-challenges-they-pose)). EN 301 549 v3.2.1 incorpora WCAG 2.1 AA; la v4.1.1 (WCAG 2.2 AA) se publicó el 2-sep-2026 según Level Access, aún no citada en el Diario Oficial; las fuentes no coinciden ([Level Access](https://www.levelaccess.com/topics/laws-and-standards/european-union/european-accessibility-act)) |
| **Estados Unidos** | ADA Título II aplazado al **26-abr-2027** (entidades de 50,000 habitantes o más) y al **26-abr-2028** (resto). Estándar: WCAG 2.1 AA ([Duane Morris](https://www.duanemorris.com/alerts/doj_extends_ada_title_ii_digital_accessibility_deadlines_one_year_0426.html)). No hay acuerdo sobre si HHS también aplazó ([EDUCAUSE](https://er.educause.edu/articles/2026/6/doj-and-hhs-extend-web-accessibility-deadlines-to-2027-2028)) |
| **México** | Solo sector público: Acuerdo de 2015 que apunta a WCAG 2.0 AA ([Acuerdo APF](https://www.imer.gob.mx/phpwrappers/NormatecaInterna/apitrck/uploads/acuerdo_establecen_disp_grales_accesibilidad_web_deben_obs_depend_entid_apf_empresas_produc_edo.pdf)) |

Regla práctica: la meta de todo lo que se publique es **WCAG 2.2 AA**. Cubre ADA y EAA y se adelanta a EN 301 549 v4.1.1.

## Tokens: formato estable

El W3C Design Tokens Community Group publicó su **primera versión estable, la 2025.10, el 28-oct-2025** ([W3C DTCG](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)).

| Aspecto | Qué hay |
|---|---|
| Módulos | Format (archivo de intercambio), Color y Resolver (temas claro/oscuro) |
| Referencias | Sintaxis `{grupo.token}` |
| Participan | Figma, Penpot, Sketch, Style Dictionary, Tokens Studio, Terrazzo y otros ([designtokens.org FAQ](https://www.designtokens.org/faq/)) |
| Estatus | Informe de grupo comunitario, no estándar formal del W3C |

La jerarquía primitivo → semántico → componente es convención de la industria; la especificación no la impone. Cómo armarla: `paletas-y-tokens.md`.

## UX de funciones con IA

NN/g llama a 2026 «el año de la fatiga de la IA»: la confianza depende de transparencia, control, consistencia y apoyo cuando el sistema falla ([NN/g, State of UX 2026](https://www.nngroup.com/articles/state-of-ux-2026/)).

Checklist (Apple HIG Generative AI, 9-jun-2025, actualizada el 8-jun-2026; [enlace](https://developer.apple.com/design/human-interface-guidelines/generative-ai)):

- [ ] Decir dónde hay IA.
- [ ] Editar, Deshacer, Reintentar o Ajustar junto al resultado.
- [ ] Confirmar antes de cualquier acción irreversible.
- [ ] Mensajes de progreso que digan lo que pasa («Resumiendo los temas clave…», no «Procesando…»).
- [ ] Ofrecer varias versiones para elegir.
- [ ] Dejar una vía sin IA.
- [ ] Privacidad: decir qué datos usa.

NN/g añade ([Designing AI](https://www.nngroup.com/articles/designing-ai-study-guide/)):

- [ ] El ícono ✨ es ambiguo: acompáñalo con texto.
- [ ] El chat no siempre es la respuesta.
- [ ] Respuestas cortas y fáciles de escanear.
- [ ] Los alcances acotados se adoptan mejor.
- [ ] Una función que nadie descubre no sirve.

Agentes que trabajan solos (inferencia): necesitan un **panel de estado** con pasos marcados (hecho, en curso, pendiente), el paso actual con nombre, botón de pausa o cancelación y un **registro de lo publicado con forma rápida de deshacer**. En un piloto automático, ese registro reemplaza la confirmación previa.

## Tipografía

- [ ] Largo de línea de **50 a 75 caracteres** ([Baymard](https://baymard.com/blog/line-length-readability)); los estudios se contradicen, pero es la cifra con respaldo.
- [ ] Encabezados en mayúscula de título, no en TODO MAYÚSCULAS (Apple lo cambió «para optimizar la legibilidad»).
- [ ] 16 px de cuerpo e interlineado de 1.4 a 1.6 son valores habituales **sin verificar** en esta investigación (ver `pendientes-de-verificar.md`).
- [ ] Máximo dos familias tipográficas por pieza.

## Dashboards

- [ ] Definición de Few (2004): **una sola pantalla** con lo más importante, para vigilar de un vistazo ([Few, Dashboard Confusion](https://www.informationweek.com/government/dashboard-confusion-2)).
- [ ] Separar dashboards de presentación y de exploración (IBM Carbon).
- [ ] El mismo color para cada serie en todo el tablero.
- [ ] Leyendas arriba o abajo; no ocultarlas salvo que haya una sola categoría ([Carbon, Dashboards](https://carbondesignsystem.com/data-visualization/dashboards); [Carbon, Legends](https://carbondesignsystem.com/data-visualization/legends/)).
- [ ] Panel de monitoreo (inferencia): una pantalla de «¿va todo bien?» sin scroll y una vista de análisis aparte.

Reglas por tipo de app: `tipo-apps-dashboards.md`.
