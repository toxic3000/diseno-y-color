# Apps móviles: iOS, Android, React Native y Flutter

En el teléfono el tamaño de letra lo elige la persona, y la pantalla tiene muescas, barras y gestos. Fallas típicas: texto que no crece con el ajuste del sistema, botones de solo ícono de 28 o 32 pt sin nombre accesible, el gris de sistema usado como texto (#8E8E93 sobre blanco da 3.26:1) y contenido tapado por la barra de gestos desde que Android 15 dibuja de borde a borde.

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Objetivo táctil en iOS | **44 × 44 pt** por defecto; 28 × 28 pt como mínimo absoluto | [Apple HIG, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| 2 | Objetivo táctil en Android | **≥ 48 × 48 dp**. En Compose, Checkbox, Switch, Slider y Surface interactiva ya reservan 48 dp | [Android, accesibilidad](https://developer.android.com/guide/topics/ui/accessibility/apps); [Compose](https://developer.android.com/develop/ui/compose/accessibility/api-defaults) |
| 3 | Mínimo legal (WCAG 2.5.8, AA) | 24 × 24 px CSS. Un botón de 28 × 28 pasa WCAG pero no las guías de iOS ni de Android | [WCAG 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |
| 4 | Contraste | iOS: hasta 17 pt → 4.5:1; 18 pt o más, o negrita → 3:1. Android: < 18 sp (o < 14 sp en negrita) → 4.5:1; lo demás, 3:1. En claro **y** en oscuro | HIG Accessibility; Android accesibilidad |
| 5 | Tamaño de texto en iOS | 17 pt por defecto, 11 pt mínimo. Usa estilos de Dynamic Type: 12 tamaños (xSmall…xxxLarge + AX1–AX5); Body va de 17 pt (Large) a **53 pt** (AX5) | [HIG, Typography](https://developer.apple.com/design/human-interface-guidelines/typography) |
| 6 | Tamaño de texto en Android | Texto y `lineHeight` en **sp**; padding en dp. Desde Android 14 la escala llega a **200 %** con curva no lineal: no calcules con `fontScale` | [Android 14](https://developer.android.com/about/versions/14/features#non-linear-font-scaling) |
| 7 | El texto crece | Hasta 200 % sin perder contenido (WCAG 1.4.4). Nada de `allowFontScaling={false}` en texto de lectura | [WCAG 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html); [React Native, Text](https://reactnative.dev/docs/text) |
| 8 | Borde a borde (Android) | Con target SDK 35 la app se dibuja debajo de las barras; con SDK 36 la salida `windowOptOutEdgeToEdgeEnforcement` queda desactivada. Aplica los insets `systemBars`, `displayCutout` y del teclado | [Edge-to-edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge); [Android 16](https://developer.android.com/about/versions/16/behavior-changes-16) |
| 9 | Áreas seguras (iOS) | Contenido dentro de `safeAreaLayoutGuide` o de la safe area de SwiftUI; `ignoresSafeArea` solo para fondos | [UIKit](https://developer.apple.com/documentation/uikit/uiview/safearealayoutguide); [SwiftUI](https://developer.apple.com/documentation/swiftui/view/ignoressafearea(_:edges:)) |
| 10 | Atrás predictivo | Con SDK 36, las animaciones de atrás vienen activas y `onBackPressed` ya no se llama: migra a `OnBackPressedCallback` | Android 16 |
| 11 | Nombre accesible | Todo botón de solo ícono tiene etiqueta y rol (WCAG 4.1.2) | [WCAG 4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html) |
| 12 | Arrastre y orientación | Todo arrastre tiene alternativa de un toque (2.5.7); vertical y horizontal salvo que sea esencial (1.3.4); contenido web a 320 px CSS sin scroll horizontal (1.4.10) | [2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html); [1.3.4](https://www.w3.org/WAI/WCAG22/Understanding/orientation.html); [1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) |
| 13 | Liquid Glass | Solo en la capa de controles y navegación, nunca en el contenido; sin abusar del efecto; cada color propio con variante clara, oscura y de **contraste aumentado** | [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) |
| 14 | Color dinámico (Android 12+) | Consume roles (`primary`, `onSurfaceVariant`…), no hex fijos. Desde Android 14 hay nivel de contraste del sistema: `UiModeManager.getContrast()` de −1 a 1 | [Dynamic colors](https://developer.android.com/develop/ui/views/theming/dynamic-colors); [ColorContrast](https://developer.android.com/reference/com/google/android/material/color/ColorContrast) |
| 15 | Hápticos | Patrones del sistema con su significado documentado, siempre los mismos, no en cada toque, y que se puedan apagar | [HIG, Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) |
| 16 | Ícono de notificación (Android) | Se ve monocromo en la barra de estado: diseña una silueta, no un logo a color; el acento va con `setColor` | [Notificaciones](https://developer.android.com/design/ui/mobile/guides/home-screen/notifications) |

Guía oficial: [WCAG2Mobile](https://www.w3.org/TR/wcag2mobile-22/) es un borrador de nota del W3C (6-may-2025), informativo. Lo que obliga sigue siendo WCAG 2.2 AA (ver `contraste-accesibilidad.md`).

## Ajustes del sistema que la app debe leer

| Ajuste | UIKit | SwiftUI | React Native | Flutter |
|---|---|---|---|---|
| Reducir movimiento | `UIAccessibility.isReduceMotionEnabled` | `accessibilityReduceMotion` | `AccessibilityInfo.isReduceMotionEnabled()` | iOS: `AccessibilityFeatures.reduceMotion`; Android: `MediaQuery.disableAnimationsOf` |
| Reducir transparencia | `isReduceTransparencyEnabled` | `accessibilityReduceTransparency` (fondos opacos) | `isReduceTransparencyEnabled()` (iOS) | — |
| Aumentar contraste | `isDarkerSystemColorsEnabled` | `colorSchemeContrast == .increased` | `isHighTextContrastEnabled()` (Android) | `MediaQuery.highContrastOf` |
| Tamaño de letra | `UIFontMetrics`, `adjustsFontForContentSizeCategory` | `.font(.body)`, `@ScaledMetric` | `allowFontScaling` (true por defecto), `maxFontSizeMultiplier` | `MediaQuery.textScalerOf` (`textScaleFactor` es obsoleto) |
| Nombre accesible | `accessibilityLabel` | `.accessibilityLabel("…")` | `accessibilityLabel` o `aria-label` + `role="button"` | `Semantics(label: …, button: true)` |

Android nativo: animaciones con `ValueAnimator.areAnimatorsEnabled()`; nombre con `contentDescription` o `Modifier.semantics { … }`. En iOS, Reducir movimiento pide quitar zoom, escala y movimiento periférico: cámbialos por fundido (ver `tipo-video-vertical-motion.md`). Fuentes: [UIAccessibility](https://developer.apple.com/documentation/uikit/uiaccessibility), [AccessibilityInfo](https://reactnative.dev/docs/accessibilityinfo), [disableAnimations](https://api.flutter.dev/flutter/widgets/MediaQueryData/disableAnimations.html).

## Cómo comprobarlo

1. Pares de color de cada tema (claro, oscuro y contraste aumentado) con `color.py pares pares.json`.
2. **iOS:** Accessibility Inspector de Xcode (auditoría de contraste, áreas táctiles y Dynamic Type) y una pasada con el texto en AX5.
3. **Android:** Accessibility Scanner; letra al máximo (`adb shell settings put system font_scale 2.0`); Compose con pruebas de semántica.
4. **Flutter:** en pruebas de widgets, `meetsGuideline(androidTapTargetGuideline)` (48 × 48), `iOSTapTargetGuideline` (44 × 44), `labeledTapTargetGuideline` y `textContrastGuideline` (4.5 y 3.0) ([AccessibilityGuideline](https://api.flutter.dev/flutter/flutter_test/AccessibilityGuideline-class.html)).
5. **Capturas reales** en el teléfono más chico y en una tableta, en vertical y horizontal, con letra al máximo y en modo oscuro. Míralas antes de entregar.

## Checklist antes de entregar

- [ ] Objetivos ≥ 44 × 44 pt (iOS) y ≥ 48 × 48 dp (Android); los íconos chicos crecen con relleno o `hitSlop`.
- [ ] Texto en estilos de Dynamic Type o en sp; nada recortado al 200 % ni en AX5.
- [ ] Botones de solo ícono con etiqueta y rol.
- [ ] Contenido fuera de muescas, barras y teclado (insets o safe area).
- [ ] Pares validados en claro, oscuro y contraste aumentado.
- [ ] Reducir movimiento y Reducir transparencia probados.
- [ ] Ningún estado comunicado solo con color ni solo con háptico.

## Ejemplos resueltos

### 1. «Clínica Sol» (React Native): lista de citas

**Antes** (fondo `#FFFFFF`):

```jsx
<Text allowFontScaling={false} style={{ fontSize: 12, color: '#8E8E93' }}>Dra. Ruiz · 10:30</Text>
<Pressable onPress={cancelar} style={{ width: 32, height: 32 }}><Icono nombre="x" /></Pressable>
```

**Qué falla:** #8E8E93 sobre blanco da **3.26:1** (Lc 59.9): no llega a 4.5:1. El texto no crece con el ajuste del sistema (1.4.4). El botón de 32 × 32 pasa el mínimo de 24 × 24 de WCAG, pero no los 44 pt ni los 48 dp, y el lector de pantalla solo dice «botón».

**Después:**

```jsx
<Text style={{ fontSize: 15, color: '#6C6C70' }}>Dra. Ruiz · 10:30</Text>
<Pressable onPress={cancelar} accessibilityRole="button" accessibilityLabel="Cancelar la cita de las 10:30"
  style={{ minWidth: 48, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}>
  <Icono nombre="x" />
</Pressable>
```

**Medido:** #6C6C70 sobre blanco, **5.23:1** y **Lc 76.0**; área táctil de 48 × 48 (cumple iOS y Android); el texto escala con el sistema.

### 2. «Huerta» (Jetpack Compose, tema oscuro, target SDK 35)

**Antes:** `Text("Último riego: hace 2 h", color = Color(0xFF6E7681), fontSize = 11.sp)` sobre `Color(0xFF0D1117)`, dentro de un `Column(Modifier.fillMaxSize())` sin insets.

**Qué falla:** **4.12:1** y **Lc −29.3**: falla WCAG y APCA. Con edge-to-edge obligatorio, el botón «Regar ahora» del fondo queda debajo de la barra de gestos.

**Después:** en el tema, `onSurfaceVariant = Color(0xFFB1BAC4)` sobre `surface = Color(0xFF0D1117)`; el texto usa `color = MaterialTheme.colorScheme.onSurfaceVariant` y `style = MaterialTheme.typography.bodyMedium`; el contenedor, `Column(Modifier.fillMaxSize().safeDrawingPadding())`.

**Medido:** **9.63:1** y **Lc −64.0**; el botón queda arriba de la barra de gestos (captura en el teléfono). Con color dinámico los hex cambian según el fondo de pantalla: mide los pares en capturas con dos o tres fondos distintos.
