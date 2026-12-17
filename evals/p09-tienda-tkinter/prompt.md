---
name: p09-tienda-tkinter
tags: [positivo, escritorio, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Mi app de escritorio, Inventario Tienda, está hecha en Tkinter. Mis clientes dicen que no se lee bien. Corrígela. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```python
"""Inventario Tienda: app de ejemplo en Tkinter para una tiendita."""
import tkinter as tk

FONDO = "#2b2b2b"
TEXTO = "#cccccc"
TEXTO_GRIS = "#6b6b6b"
ALERTA = "#ff0000"
OK = "#00ff00"

def main():
    root = tk.Tk()
    root.title("Inventario Tienda")
    root.configure(bg=FONDO)
    tk.Label(root, text="Producto", bg=FONDO, fg=TEXTO, font=("Arial", 9)).grid(row=0, column=0)
    tk.Label(root, text="Existencias", bg=FONDO, fg=TEXTO, font=("Arial", 9)).grid(row=0, column=1)
    productos = [("Leche", 12), ("Pan", 0), ("Huevo", 3)]
    for i, (nombre, n) in enumerate(productos, start=1):
        tk.Label(root, text=nombre, bg=FONDO, fg=TEXTO_GRIS, font=("Arial", 8)).grid(row=i, column=0)
        color = ALERTA if n == 0 else OK
        tk.Label(root, text=str(n), bg=FONDO, fg=color, font=("Arial", 8)).grid(row=i, column=1)
    tk.Button(root, text="Guardar", bg="#3c3c3c", fg="#5a5a5a", relief="flat").grid(row=5, column=0)
    root.mainloop()

if __name__ == "__main__":
    main()
```
