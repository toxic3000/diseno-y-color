---
name: p06-biblioteca-api
tags: [positivo, api, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Tengo esta API de ejemplo, Biblioteca Abierta, para prestar libros. Quiero que los errores y las respuestas estén bien diseñados para quien la consuma. Revísala. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```python
"""Biblioteca Abierta: API de ejemplo para prestar libros (Flask)."""
from flask import Flask, jsonify, request

app = Flask(__name__)
LIBROS = [{"id": i, "titulo": f"Libro {i}"} for i in range(1, 501)]

@app.get("/libros")
def libros():
    return jsonify(LIBROS)

@app.get("/libros/<int:libro_id>")
def libro(libro_id):
    for l in LIBROS:
        if l["id"] == libro_id:
            return jsonify(l)
    return jsonify({"error": "no existe"}), 200

@app.post("/prestamos")
def prestar():
    datos = request.get_json()
    if "libro_id" not in datos:
        return "falta libro_id", 500
    return jsonify({"ok": True})
```
