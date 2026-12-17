# Correo HTML: newsletters, avisos y transaccionales

El correo se pinta con motores muy distintos y varios clientes cambian tus colores en modo oscuro. Fallas típicas: botones que en Outlook clásico pierden el relleno, logos oscuros en PNG transparente que desaparecen en modo oscuro, texto de 11 o 12 px, tablas de maquetación sin `role="presentation"` y un HTML tan pesado que Gmail lo corta.

Informe 2026 del [Email Markup Consortium](https://emailmarkup.org/en/reports/accessibility/2026/) (376,348 correos): solo 8 pasaron todas las pruebas. Al 83.78 % le falta `role="presentation"` en las tablas de maquetación, al 62.16 % el `lang` en `<html>`, y el 58.48 % tiene contraste insuficiente.

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Ancho | **600–640 px** centrado; guía útil, no ley | [Campaign Monitor](https://www.campaignmonitor.com/resources/guides/email-width-and-sizes) |
| 2 | Maquetación y CSS | Tablas con `role="presentation"` y estilos en línea. Gmail solo lee `<style>` del `<head>`, hasta **16,384 caracteres**, y lo quita en cuentas que no son de Google dentro de su app | [Gmail, CSS](https://developers.google.com/workspace/gmail/design/css) |
| 3 | Peso | Gmail corta el mensaje a los **102 KB** de código (las imágenes no cuentan); quédate debajo de 80 KB | [Litmus](https://www.litmus.com/blog/how-to-keep-gmail-from-clipping-your-emails); [Email on Acid](https://www.emailonacid.com/blog/article/email-development/gmail-email-clipping/) |
| 4 | Soporte | Consulta cada propiedad por cliente antes de usarla | [caniemail.com](https://www.caniemail.com/) |
| 5 | Botones | El relleno va en la **celda**: Outlook para Windows solo aplica `padding` en celdas de tabla. Esquinas y fondos para Outlook clásico, con VML (`v:roundrect`) | [caniemail, padding](https://www.caniemail.com/features/css-padding/); [buttons.cm](https://www.buttons.cm/) |
| 6 | Área táctil | **≥ 44 × 44 px** en botones y enlaces sueltos | [NSW, correo accesible](https://email.digital.nsw.gov.au/design/accessibility-for-email-designers); [WCAG 2.5.5](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html) |
| 7 | Tamaño de letra | Cuerpo **14–16 px** (16 en móvil). Nada menor de 13 px: iOS Mail lo agranda solo; `-webkit-text-size-adjust:100%` lo evita (dato de iOS 10) | [Litmus](https://www.litmus.com/blog/ultimate-guide-accessible-emails); [Campaign Monitor](https://www.campaignmonitor.com/css/email-client/ios-10-mail/) |
| 8 | Contraste | 4.5:1 en texto y 3:1 en botones y bordes, **en claro y en oscuro** | WCAG 1.4.3 y 1.4.11 |
| 9 | Modo oscuro declarado | `<meta name="color-scheme" content="light dark">`, `<meta name="supported-color-schemes" content="light dark">`, `:root { color-scheme: light dark; }` y los colores oscuros en `@media (prefers-color-scheme: dark)` | [Litmus, dark mode](https://www.litmus.com/blog/the-ultimate-guide-to-dark-mode-for-email-marketers); [caniemail](https://www.caniemail.com/features/html-meta-color-scheme/) |
| 10 | Logos | Nada de logo oscuro sobre PNG transparente: placa clara o contorno claro **dentro de la imagen** (los clientes que invierten cambian los colores del HTML, no los píxeles) | Litmus, dark mode |
| 11 | Imágenes apagadas | Outlook clásico bloquea las imágenes por defecto. Todo `<img>` con `alt` (vacío si es decorativo); el mensaje se entiende sin imágenes; el texto principal nunca va dentro de una imagen | [Microsoft](https://support.microsoft.com/en-us/outlook/block-or-unblock-automatic-picture-downloads-in-classic-outlook-email-messages); WCAG 1.1.1 |
| 12 | Estructura | `lang` y `dir` en `<html>`, `<title>`, un `<h1>`, enlaces que digan a dónde van (no «clic aquí») | [EMC 2026](https://emailmarkup.org/en/reports/accessibility/2026/); [plantilla](https://www.goodemailcode.com/email-code/template) |
| 13 | Texto plano | Parte `text/plain` primero y la HTML al final en `multipart/alternative` (la más fiel va al final) | [RFC 2046 §5.1.4](https://www.rfc-editor.org/rfc/rfc2046#section-5.1.4) |
| 14 | Envío masivo (> 5,000 al día a Gmail) | SPF, DKIM, DMARC y baja en un clic; spam < 0.10 % y nunca 0.30 % | [Google](https://support.google.com/a/answer/81126) |

## Modo oscuro por cliente (Litmus, febrero de 2025)

| Cliente | Qué hace | Cómo controlarlo |
|---|---|---|
| Apple Mail (iOS y macOS) | Sin las metas no cambia nada; con ellas, invierte los fondos blancos puros | `@media (prefers-color-scheme: dark)` |
| Gmail web | No cambia nada | — |
| Gmail app Android / iOS | Inversión parcial / total | Sin media query. Solo respeta `color-scheme: light only` (soporte parcial, caniemail 2026) |
| Outlook.com y apps de Outlook (iOS, Android) | Inversión parcial; añade `data-ogsc` y `data-ogsb` | `[data-ogsc] .clase { … }` y `prefers-color-scheme` |
| Outlook para Windows (2021, Microsoft 365) | Inversión total | Diseña para que invertido siga legible |

Outlook clásico usa el motor de Word y tiene soporte «hasta al menos 2029»; el Outlook nuevo para Windows usa WebView2, como Outlook en la web ([Microsoft](https://learn.microsoft.com/en-us/microsoft-365-apps/outlook/get-started/guide-product-availability)). Outlook clásico no soporta `background-image` ni `border-radius`, aplica `max-width` solo en parte e ignora las fuentes web (cae en Times New Roman si no das `mso-font-alt`); de ahí las tablas «fantasma» con comentarios `<!--[if mso]>` ([caniemail](https://www.caniemail.com/features/css-max-width/)).

**Preheader:** de menos de 90 caracteres ([Litmus](https://www.litmus.com/blog/the-ultimate-guide-to-preview-text-support)). Ocultarlo con `display:none` es común, pero las pautas de Google para remitentes dicen «Don't use HTML and CSS to hide content»: lo más seguro es que la primera línea visible funcione como vista previa.

## Cómo comprobarlo

1. Peso: `python3 -c "import sys;print(len(open(sys.argv[1],'rb').read()))" correo.html` (en Windows, `py -3`) debe dar menos de ~80,000 bytes.
2. Pares de los dos temas que tú declaras con `color.py pares`. En los clientes que invierten no controlas el color final: revísalo en capturas.
3. Envíate pruebas a cuentas propias (Gmail en Android e iOS, Apple Mail, Outlook clásico y Outlook.com), en claro y en oscuro, con imágenes apagadas. Mira las capturas antes de entregar.
4. Busca en el HTML: `lang=`, `role="presentation"` en cada tabla de maquetación, `alt=` en cada `<img>`, ningún `font-size` menor de 14 px en el cuerpo.

## Checklist antes de entregar

- [ ] 600–640 px, tablas con `role="presentation"`, CSS en línea, menos de 80 KB.
- [ ] Botones con relleno en la celda, ≥ 44 px de alto, VML para Outlook clásico.
- [ ] Cuerpo ≥ 14 px; contraste medido en claro y en oscuro.
- [ ] Metas de `color-scheme`, logo con placa o contorno, `alt` en todas las imágenes.
- [ ] `lang`, `<title>`, `<h1>` y parte de texto plano.

## Ejemplos resueltos

### 1. «Panadería Luna»: el logo desaparece en modo oscuro

**Antes:** `<img src="logo.png" width="160">`, un PNG transparente con letras `#2B1A0E`, sobre un cuerpo `#FFFFFF`, sin metas de `color-scheme`.

**Qué falla:** Gmail en iOS y Outlook para Windows invierten el fondo. Contra un fondo oscuro como `#121212` (el tono exacto cambia por cliente), el logo da **1.12:1** y **Lc 0.0**: no se ve. Sin `alt`, con imágenes apagadas tampoco queda el nombre.

**Después:** el logo se exporta con su propia placa `#FFF8EE` (esquinas redondas, dentro del PNG) y `alt="Panadería Luna"`; se añaden las metas de `color-scheme`.

**Medido:** letras sobre la placa, **15.84:1** y **Lc 99.9**; placa contra el fondo oscuro, **17.76:1**. En claro, letras sobre blanco **16.71:1**.

### 2. «Ferretería El Tornillo»: el botón de ofertas

**Antes:**

```html
<a href="https://example.com/ofertas" style="background:#F4A261;color:#FFFFFF;padding:6px 10px;border-radius:4px;font-size:12px">Ver ofertas</a>
```

**Qué falla:** blanco sobre `#F4A261` da **2.06:1** (Lc −44.5). Mide unos 26 px de alto (menos de 44). En Outlook para Windows el `padding` del `<a>` no se aplica y el «botón» queda como texto subrayado. 12 px es menos de 13: iOS lo agranda.

**Después:**

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td align="center" bgcolor="#9C4A1A" style="border-radius:6px;">
<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="https://example.com/ofertas" style="height:48px;width:220px;v-text-anchor:middle;" arcsize="13%" stroke="f" fillcolor="#9C4A1A"><center style="color:#FFFFFF;font:bold 16px Arial,sans-serif;">Ver ofertas</center></v:roundrect><![endif]-->
<!--[if !mso]><!--><a href="https://example.com/ofertas" style="display:inline-block;padding:14px 28px;font:bold 16px/20px Arial,sans-serif;color:#FFFFFF;text-decoration:none;border-radius:6px;">Ver ofertas</a><!--<![endif]-->
</td></tr></table>
```

**Medido:** blanco sobre `#9C4A1A`, **6.16:1** y **Lc −85.4**; alto de 14 + 20 + 14 = **48 px**; letra de 16 px.
