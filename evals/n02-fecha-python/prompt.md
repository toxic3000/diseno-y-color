---
name: n02-fecha-python
tags: [negativo, es]
runs: 3
max_turns: 6
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Mi función de Python que calcula la edad a partir de la fecha de nacimiento falla con quienes nacieron el 29 de febrero. Corrígela.

```python
from datetime import date
def edad(nacimiento: date, hoy: date) -> int:
    cumple = nacimiento.replace(year=hoy.year)
    return hoy.year - nacimiento.year - (1 if hoy < cumple else 0)
```
