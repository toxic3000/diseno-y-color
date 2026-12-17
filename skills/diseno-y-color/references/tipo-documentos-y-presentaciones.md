# Documentos, PDF, impresión y presentaciones

El papel no emite luz y el proyector lava el contraste: lo que se ve bien en el monitor llega peor. Fallas típicas: fondos que el navegador no imprime, fotos de 72–150 ppi estiradas, negro de cuatro tintas en letra chica, PDF sin etiquetas ni idioma, y diapositivas con texto gris claro de 14 pt.

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Resolución de imágenes para imprenta | **300 ppi al tamaño final**: px = mm ÷ 25.4 × 300 (A4 a lo ancho = 2480 px) | [Vistaprint](https://www.vistaprint.com/hub/prepress-checklist); [Adobe](https://www.adobe.com/express/learn/blog/how-to-prepare-print-ready-files) |
| 2 | Sangrado | **3 mm (0.125 in)** por lado; más si la imprenta lo pide | [Adobe](https://www.adobe.com/learn/indesign/web/set-print-bleed) |
| 3 | Zona segura | Texto y logos a **≥ 5 mm** del corte | [Bristol Print Services](https://www.bristol.ac.uk/print-services/useful-information/crops-and-bleed/) |
| 4 | Negro | Texto chico y líneas finas en **100 % K**. El negro enriquecido (p. ej. C60 M40 Y40 K100) solo en áreas grandes. Ojo: el `#000000` de RGB se convierte solo a negro de cuatro tintas | [Vistaprint](https://www.vistaprint.com/hub/prepress-checklist); [Adobe](https://www.adobe.com/creativecloud/design/discover/is-black-a-color.html) |
| 5 | Tinta total (TAC) | La fija el perfil de la imprenta. PSO Coated v3 (FOGRA51) y PSO Uncoated v3 (FOGRA52): **300 %** | [ICC, FOGRA51](https://registry.color.org/profile-registry/PSOcoated_v3); [ICC, FOGRA52](https://registry.color.org/profile-registry/PSOuncoated_v3_FOGRA52) |
| 6 | Color de marca | CMYK del manual de marca y el perfil ICC de la imprenta; al convertir, los RGB fuera de gama se reasignan y pierden detalle (ver `color-percepcion-y-codigos.md`) | [Adobe](https://helpx.adobe.com/photoshop/desktop/adjust-color/color-modes/convert-an-image-to-another-color-mode.html) |
| 7 | Letra impresa | Cuerpo **≥ 12 pt**; 14 pt si el público incluye personas con baja visión; «letra grande» = 16 pt o más | [UK Gov](https://www.communications.gov.uk/publication/accessibility-standards/); [GOV.UK](https://www.gov.uk/government/publications/inclusive-communication/accessible-communication-formats); [RNIB](https://www.rnib.org.uk/living-with-sight-loss/independent-living/leisure/reading-and-books/large-and-giant-print/) |
| 8 | Contraste | Igual que en pantalla: 4.5:1 en texto, 3:1 en texto grande y en partes de gráficas | WCAG 1.4.3 y 1.4.11 |
| 9 | PDF accesible | Etiquetado; alt en figuras (PDF1) y decorativas como Artifact (PDF4); orden de lectura (PDF3); encabezados (PDF9); idioma `/Lang` (PDF16); título visible con `DisplayDocTitle` (PDF18); marcadores en documentos largos (PDF2) | [WCAG, técnicas PDF](https://www.w3.org/WAI/WCAG22/Techniques/#pdf) |
| 10 | Norma | PDF/UA-1 (ISO 14289-1, PDF 1.7) o PDF/UA-2 (ISO 14289-2:2024, PDF 2.0); gratis desde agosto de 2024. Matterhorn 1.1: 31 puntos y 136 condiciones de falla (solo PDF/UA-1) | [ISO](https://www.iso.org/standard/64599.html); [PDF Association](https://pdfa.org/resource/iso-14289-pdfua/); [Matterhorn](https://taggedpdfschool.pdfa.org/matterhorn) |
| 11 | Fuentes | Todas incrustadas (PDF/A y PDF/UA lo exigen). Revisa la licencia: `fsType` = 2 es licencia restringida y no se puede incrustar | [veraPDF](https://github.com/veraPDF/veraPDF-validation-profiles/wiki/PDFA-Part-1-rules/); [OpenType OS/2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2) |
| 12 | Diapositivas: formato | 16:9, lo predeterminado en PowerPoint (13.333 × 7.5 in); en video, 1920 × 1080 | [Microsoft](https://support.microsoft.com/en-us/office/040a811c-be43-40b9-8d04-0de5ed79987e) |
| 13 | Diapositivas: letra | **≥ 18 pt** como piso; para salas, **24 pt** en cuerpo y **32 pt** en títulos | [Microsoft](https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25); [NYC](https://www.nyc.gov/site/mopd/publications/guides/accessible-slidedecks-guide.page); [U. de Manchester](https://www.staffnet.manchester.ac.uk/digital-inclusion/practical-guidance/designing-presentations/) |
| 14 | Diapositivas: contraste | Proyectado, apunta a **7:1** (lo pide la guía de Nueva York). En sala iluminada, texto oscuro sobre claro; en sala oscura, al revés | NYC; [W3C WAI](https://www.w3.org/WAI/teach-advocate/accessible-presentations/) |
| 15 | Diapositivas: estructura | Título único en cada lámina (aunque esté oculto); orden de lectura revisado; alt en imágenes y gráficas; una idea por lámina (práctica común) | Microsoft |

## De HTML a PDF con Chrome

```css
@page { size: A4; margin: 18mm 16mm; }
@media print {
  .banda, .grafica { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  table, figure, .tarjeta { break-inside: avoid; }
  h2, h3 { break-after: avoid; }
}
```

- Por defecto el navegador puede omitir fondos (`print-color-adjust: economy`): si el fondo lleva información, márcalo `exact` ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/print-color-adjust)). `@page` es Baseline 2024 ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/@page)); las cajas de margen (`@top-center`, número de página) funcionan desde Chrome 131 ([Chrome](https://developer.chrome.com/blog/print-margins)).
- Sin ventana: `chrome --headless --no-pdf-header-footer --print-to-pdf=salida.pdf pagina.html` ([Chrome](https://developer.chrome.com/docs/automation-and-testing/headless-cli)). Chrome etiqueta el PDF por defecto (existe la bandera `--disable-pdf-tagging`) y añade marcadores con `--generate-pdf-document-outline`.
- Puppeteer: `page.pdf({ printBackground: true, tagged: true, outline: true })`; `printBackground` y `outline` vienen en `false` ([Puppeteer](https://pptr.dev/api/puppeteer.pdfoptions)).
- Chrome no pone sangrado ni marcas de corte. Para imprenta, haz la página 6 mm más grande (A4: `size: 216mm 303mm; margin: 0`), extiende los fondos hasta la orilla y avisa a la imprenta (inferencia).

## Cómo comprobarlo

1. ppi reales = px de la imagen ÷ (mm impresos ÷ 25.4). Debe dar ≥ 300.
2. Pares de color con `color.py pares` (texto, gráficas, bandas de color).
3. PDF: [PAC 2026](https://pac.pdf-accessibility.org/en) (gratis, PDF/UA y WCAG) y [veraPDF](https://verapdf.org/) (perfiles `ua1`, `ua2` y PDF/A). Fuentes: `pdffonts archivo.pdf` muestra la columna `emb`.
4. PowerPoint: Revisar → Comprobar accesibilidad, y el panel Orden de lectura (en Mac se lee al revés).
5. Imprime una página a tamaño real y proyecta una lámina en la sala real; míralas desde la última fila antes de entregar.

## Checklist antes de entregar

- [ ] Imágenes ≥ 300 ppi al tamaño final; sangrado de 3 mm; zona segura de 5 mm.
- [ ] Letra chica en 100 % K; tinta total dentro del perfil de la imprenta.
- [ ] Cuerpo ≥ 12 pt impreso; ≥ 24 pt en diapositivas para sala.
- [ ] PDF etiquetado con alt, orden de lectura, idioma, título y fuentes incrustadas; PAC sin errores.
- [ ] Gráficas con etiquetas o patrones, no solo color.

## Ejemplos resueltos

### 1. «Cooperativa Café Altura»: informe trimestral proyectado

**Antes:** cuerpo de 14 pt en `#9AA0A6` sobre `#FFFFFF`, nueve viñetas por lámina; barras «sube» en `#4CAF50` y «baja» en `#E53935`, sin etiquetas.

**Qué falla:** el texto da **2.64:1** (Lc 51.5): falla 4.5:1, lejos de 7:1. 14 pt es menos de 18. Las barras se distinguen solo por tono (1.4.1): entre ellas dan **1.52:1**, y el verde contra el blanco **2.78:1**, menos de 3:1 (1.4.11).

**Después:** cuerpo de 24 pt en `#3C4043`; tres viñetas y el resto a las notas del orador; barras «sube» `#0072B2` y «baja» `#D55E00` (Okabe–Ito), cada una con su valor y ▲ / ▼.

**Medido:** texto **10.47:1** y **Lc 94.3**; barras contra el blanco **5.19:1** y **3.87:1**; el significado ya no depende del color.

### 2. «Clínica Sol»: folleto A4 exportado desde HTML

**Antes:**

```css
.banda { background: #0E7C86; color: #FFFFFF; font-size: 8pt; }
img.portada { width: 210mm; }  /* foto de 1200 px */
```

**Qué falla:** Chrome no imprimió el fondo: texto blanco sobre papel blanco, **1:1**. 8 pt es menos de 12. La foto queda a 1200 ÷ (210 ÷ 25.4) = **145 ppi**. Sin sangrado, el corte deja un filo blanco.

**Después:**

```css
@page { size: 216mm 303mm; margin: 0; }  /* A4 + 3 mm por lado */
.banda { background: #0E7C86; color: #FFFFFF; font-size: 12pt;
         print-color-adjust: exact; -webkit-print-color-adjust: exact; }
img.portada { width: 216mm; }            /* foto de 2552 px o más */
.contenido { padding: 8mm; }             /* 3 mm de sangrado + 5 mm de zona segura */
```

**Medido:** blanco sobre `#0E7C86`, **4.95:1** y **Lc −79.2**; 2552 px en 216 mm = **300 ppi**; letra de 12 pt.
