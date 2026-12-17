---
name: p15-rn-gimnasio
tags: [positivo, movil, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Esta es la fila de una clase en la app de reservas de mi gimnasio, Gimnasio Atlas (React Native, iOS y Android, fondo blanco). Un usuario mayor se quejó de que no puede leer el horario y de que le cuesta atinarle al botón de reservar. Revísala y dame el código corregido.

```jsx
<View style={{ flexDirection: 'row', alignItems: 'center', padding: 8 }}>
  <Text allowFontScaling={false} style={{ fontSize: 11, color: '#A0A0A0' }}>
    Spinning · 7:00 · 3 lugares
  </Text>
  <Pressable onPress={reservar} style={{ width: 28, height: 28 }}>
    <Image source={iconoMas} style={{ width: 16, height: 16 }} />
  </Pressable>
</View>
```
