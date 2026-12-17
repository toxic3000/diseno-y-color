---
name: p04-shorts-subtitulos
tags: [positivo, video, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Tengo un canal de Shorts, Datos Curiosos MX, y este script quema los subtítulos. Se ven mal y a veces quedan tapados. Revísalo y corrígelo. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```python
"""Datos Curiosos MX (canal de ejemplo): quema subtítulos en un Short 1080x1920."""
import subprocess

def quemar(video, srt, salida):
    estilo = "FontName=Arial,FontSize=12,PrimaryColour=&H00FFFFFF,Outline=0,Alignment=2,MarginV=20"
    subprocess.run([
        "ffmpeg", "-y", "-i", video,
        "-vf", f"subtitles={srt}:force_style='{estilo}'",
        "-c:v", "libx264", "-crf", "28", "-pix_fmt", "yuv444p",
        salida,
    ], check=True)
```
