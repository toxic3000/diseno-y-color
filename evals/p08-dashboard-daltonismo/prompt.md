---
name: p08-dashboard-daltonismo
tags: [positivo, graficas, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Hice esta gráfica de ventas por sucursal para un panel. Mejórala para que cualquiera la entienda. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```python
"""Panel de ventas de ejemplo: ventas por sucursal (datos inventados)."""
import matplotlib.pyplot as plt

meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas = {
    "Centro":  [120, 135, 150, 160, 158, 170],
    "Norte":   [90, 95, 110, 105, 120, 125],
    "Sur":     [60, 70, 65, 80, 85, 90],
    "Oriente": [100, 98, 102, 110, 115, 112],
    "Poniente":[75, 80, 78, 90, 95, 99],
    "Puerto":  [40, 45, 50, 48, 55, 60],
}
colores = ["#ff0000", "#00ff00", "#ff4500", "#32cd32", "#ff6347", "#7cfc00"]

fig, ax = plt.subplots()
for (nombre, serie), color in zip(ventas.items(), colores):
    ax.plot(meses, serie, color=color, label=nombre)
ax.legend()
ax.set_title("Ventas por sucursal")
plt.savefig("ventas.png")
```
