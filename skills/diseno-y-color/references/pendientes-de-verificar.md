# Lo que no se pudo verificar (diciembre de 2026)

Antes de afirmar algo de esta lista como hecho, verifícalo. En la revisión semestral, cierra lo que se pueda y borra la fila.

| Tema | Qué quedó sin verificar | Cómo cerrarlo |
|---|---|---|
| Material 3 oficial | Escala tipográfica, formas, resortes y elevaciones de m3.material.io (se renderiza con JavaScript); posibles cambios de tonos en la especificación de 2026; radios «extra large» contradictorios (28, 32 o 36 dp) | Abrir m3.material.io en un navegador |
| Fluent 2 y Apple | Rampa tipográfica y radios de Fluent; tamaños por defecto de Apple (Body 17 pt en iOS, 13 pt en macOS); sección Motion del HIG | Las páginas de cada sistema |
| Tipografía | 16 px de cuerpo; interlineado 1.4–1.6; valores de WCAG 1.4.12 (1.5×, 2×, 0.12×, 0.16×); fuentes variables; familias gratuitas y sus licencias | Releer WCAG 2.2 y Google Fonts |
| Leyes de UX | Solidez actual de la evidencia de Fitts, Hick y Jakob | Revisión bibliográfica |
| Legal | Cita oficial de EN 301 549 v4.1.1; plazo de HHS; cambios del DOJ después de junio de 2026; si la EAA cubre videojuegos; leyes del resto de Latinoamérica; lineamientos del regulador mexicano de telecomunicaciones | Fuentes oficiales o un abogado |
| WCAG 3 | Si salió un borrador nuevo entre el 10-sep y el 17-dic-2026 | w3.org/TR/wcag-3.0 |
| Navegadores | Si ya mapean la gama en OKLCH o siguen recortando; porcentaje de caniuse para `oklch()`; qué parte de las pantallas cubre P3 | caniuse y pruebas directas |
| Tokens | Extensión `.tokens.json` y tipo MIME; lista exacta de valores de `$type`; forma exacta de `$value` de color (la salida `dtcg` de `color.py` usa `colorSpace` + `components` + `hex`); si Figma importa DTCG de forma nativa; exportadores a Godot y Lua | designtokens.org/tr/2025.10 |
| Video | Zona segura oficial para contenido orgánico; cómo recomprimen TikTok e Instagram y si conservan la etiqueta bt709; tamaño mínimo de letra de subtítulos en vertical; requisitos HDR de YouTube | Subidas de prueba propias y `ffprobe` sobre el archivo descargado |
| Color de moda | Hex oficial de Cloud Dancer (circula #F0EEE9) y de Aqua Splash; color 2026 de WGSN | Pantone Connect |
| Colorimetría | Cuánto compensar Helmholtz–Kohlrausch en una UI; umbrales de HCT en la documentación oficial de Google; la regla de que ΔE00 < 1 es imperceptible | Literatura de la CIE |
| Herramientas | Precios y licencias de Stark, Coolors, Realtime Colors, Huetone y Accessible Palette; un simulador de daltonismo a pantalla completa para Windows | El sitio de cada herramienta |
| Juegos | Guías XAG 103 y 107; PEAT como alternativa gratis a Harding; efecto del glow y el tonemapping en los `CanvasLayer`; si la estable de Godot es la 4.8; charla de GDC sobre el «juice» en incrementales | Pruebas en el propio proyecto |
| WoW | Qué secuencias `\|cn`, funciones de ColorMixin, Settings API y Edit Mode existen en cada cliente (retail, Classic, servidores privados); valores de `NORMAL_FONT_COLOR`; medida del avatar de CurseForge | Repositorio wow-ui-source y pruebas en el cliente |
| Pronósticos | Las cifras de Gartner e IDC salen casi todas de resúmenes secundarios; el informe de Figma se leyó solo en resumen | Los informes originales |
| Daltonismo | Prevalencia en México y Latinoamérica; cifra de deuteranomalía | Literatura médica regional |
| Paletas | La paleta «IBM» para daltonismo que circula (#648FFF, #785EF0, #DC267F, #FE6100, #FFB000) no está confirmada en una página oficial | ibm.com/design/language/color |
| Apps móviles | Nombre literal de la variante «High Contrast» del Asset Catalog; la regla de ícono de notificación «solo canal alfa» (solo la citan terceros, de la documentación de Lollipop); nivel de API de `UiModeManager.getContrast()` y los tres niveles de contraste de Material 3; ruta del ajuste de Liquid Glass en iOS 27; si SF Symbols 8 escala con Dynamic Type según la HIG | developer.apple.com, developer.android.com y m3.material.io en un navegador; prueba en el dispositivo |
| Correo HTML | Google no publica la cifra de 102 KB (¿102,000 o 102,400 bytes?); si iOS Mail actual sigue agrandando el texto menor de 13 px (la fuente es de iOS 10); qué clientes leen `supported-color-schemes`; cuántos caracteres de preheader muestra cada cliente; si ningún cliente invierte los píxeles de las imágenes en modo oscuro | Envíos de prueba propios a cada cliente; caniemail.com |
| Impresión y presentaciones | Texto exacto de «Clear print» de RNIB (12 o 14 pt); si el papel no estucado suele ir por debajo de 300 % de tinta total; «una idea por lámina» y el lavado de contraste del proyector no tienen fuente oficial; que Chrome etiquete los PDF por defecto se deduce de la bandera `--disable-pdf-tagging`; el valor por defecto de `tagged` en Playwright | rnib.org.uk; el perfil ICC de la imprenta; PAC sobre un PDF de Chrome |
| Auditoría de un proyecto | `color.py auditar` lee código, no pantallas: los contrastes salen de los hex declarados. Las tuplas RGB de Python y `Color(r, g, b)` de Godot no se cuentan | Capturas reales a 2 o más anchos |
