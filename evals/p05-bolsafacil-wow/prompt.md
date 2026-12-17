---
name: p05-bolsafacil-wow
tags: [positivo, wow, es]
runs: 2
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Hice un addon de World of Warcraft, BolsaFacil, que pinta el borde de los objetos según su calidad y avisa en el chat. Los colores no se ven como los del juego y el aviso sale raro. Revísalo. No edites archivos: responde con el código corregido completo dentro de tu mensaje.

```lua
-- BolsaFacil: addon de ejemplo que resalta objetos por calidad en las bolsas
local addonName, ns = ...

local COLORES = {
  [0] = "gray",
  [2] = "green",
  [3] = "blue",
  [4] = "purple",
}

local function Pintar(boton, calidad)
  local c = COLORES[calidad]
  if c == "green" then boton.borde:SetVertexColor(0, 1, 0, 1)
  elseif c == "blue" then boton.borde:SetVertexColor(0, 0, 1, 1)
  elseif c == "purple" then boton.borde:SetVertexColor(0.5, 0, 0.5, 1) end
end

local function Avisar(nombre, calidad)
  print("|c00ff0000BolsaFacil|r: encontraste " .. nombre)
end

ns.Pintar = Pintar
ns.Avisar = Avisar
```
