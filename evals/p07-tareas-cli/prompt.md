---
name: p07-tareas-cli
tags: [positivo, cli, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Este es mi CLI de pendientes, «tareas». Quiero que su salida esté bien diseñada y funcione en cualquier terminal. Revísalo. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```python
"""tareas: CLI de ejemplo para una lista de pendientes."""
import sys

ROJO = "\033[31m"
VERDE = "\033[32m"
FIN = "\033[0m"

def listar(tareas):
    for t in tareas:
        color = VERDE if t["hecha"] else ROJO
        print(color + t["texto"] + FIN)

def main():
    tareas = [{"texto": "Comprar tortillas", "hecha": False}, {"texto": "Pagar la luz", "hecha": True}]
    if len(sys.argv) < 2:
        print(ROJO + "Error" + FIN)
        return
    if sys.argv[1] == "listar":
        listar(tareas)

main()
```
