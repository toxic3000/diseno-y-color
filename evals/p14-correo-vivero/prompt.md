---
name: p14-correo-vivero
tags: [positivo, correo, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Hice este boletín para los clientes de mi vivero, Vivero La Ceiba, y lo mandamos con nuestro proveedor de correo. En mi Gmail se ve bien, pero un cliente dice que en Outlook el botón se ve raro y otro que en su iPhone en modo oscuro no se ve el logo. ¿Qué le corrijo? Pásame el HTML corregido.

```html
<html>
<head><meta name="viewport" content="width=device-width"></head>
<body style="margin:0;background:#FFFFFF">
<table width="800" cellpadding="0" cellspacing="0">
  <tr><td><img src="https://example.com/logo-verde-oscuro.png" width="180"></td></tr>
  <tr><td style="font-family:Arial;font-size:11px;color:#9B9B9B">Esta semana llegaron suculentas y helechos. Aprovecha 20 % de descuento hasta el domingo.</td></tr>
  <tr><td><a href="https://example.com/ofertas" style="background:#7BC47F;color:#FFFFFF;padding:8px 12px;border-radius:6px;font-size:12px">Ver ofertas</a></td></tr>
</table>
</body>
</html>
```
