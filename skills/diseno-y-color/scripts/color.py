#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""color.py: contraste, conversiones, escalas OKLCH y auditoria de color.

Parte de la skill "diseno-y-color". Solo usa la biblioteca estandar (Python 3.8+).

Formulas:
  - WCAG 2.2: luminancia relativa y razon de contraste (sin redondear).
  - APCA-W3 0.0.98G-4g: valor Lc (positivo = texto oscuro sobre fondo claro).
  - CSS Color 4: sRGB, sRGB lineal, XYZ-D65, Lab/LCh D50, Display P3.
  - OKLab / OKLCH de Bjorn Ottosson (2020).

Codigos de salida: 0 = bien; 1 = una verificacion no paso; 2 = error de uso.
"""

import argparse
import functools
import json
import math
import os
import re
import sys

VERSION = "1.0"

# --------------------------------------------------------------------------
# Salida
# --------------------------------------------------------------------------


def _preparar_salida():
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(errors="replace")
        except Exception:
            pass


class ErrorUso(Exception):
    """Error de uso: argumento o archivo invalido (codigo de salida 2)."""


_COLOR_ACTIVO = False


def _activar_vt_windows():
    if os.name != "nt":
        return True
    try:
        import ctypes

        k32 = ctypes.windll.kernel32
        h = k32.GetStdHandle(-11)
        modo = ctypes.c_uint32()
        if not k32.GetConsoleMode(h, ctypes.byref(modo)):
            return False
        return bool(k32.SetConsoleMode(h, modo.value | 0x0004))
    except Exception:
        return False


def decidir_color(sin_color_flag):
    """clig.dev: color solo con TTY, sin NO_COLOR, sin TERM=dumb y sin --no-color."""
    if sin_color_flag or os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    if not sys.stdout.isatty():
        return False
    return _activar_vt_windows()


def muestra(hx):
    if not _COLOR_ACTIVO:
        return ""
    r, g, b = a_rgb8(hx)
    return "\x1b[48;2;%d;%d;%dm    \x1b[0m " % (r, g, b)


def num(x, dec=2):
    """Numero con signo ASCII (evita el menos tipografico en consolas cp1252)."""
    return ("%." + str(dec) + "f") % x


def si_no(v):
    return "si" if v else "no"


def imprimir_json(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


# --------------------------------------------------------------------------
# Lectura de colores
# --------------------------------------------------------------------------

_HEX = re.compile(r"^(?:#|0x)?([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
_RGB = re.compile(
    r"^rgba?\(\s*([\d.]+%?)[\s,]+([\d.]+%?)[\s,]+([\d.]+%?)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$", re.I
)
_OKLCH = re.compile(
    r"^oklch\(\s*([\d.]+%?)\s+([\d.]+)\s+([\d.]+)(?:deg)?(?:\s*/\s*([\d.]+%?))?\s*\)$", re.I
)


def _alfa(txt):
    if txt is None:
        return None
    return float(txt[:-1]) / 100 if txt.endswith("%") else float(txt)


def leer_color(texto):
    """Devuelve (hex '#RRGGBB', alfa 0-1 o None). HEX con alfa: orden CSS (#RRGGBBAA)."""
    t = texto.strip()
    m = _HEX.match(t)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        alfa = None
        if len(h) == 8:
            alfa = int(h[6:8], 16) / 255
            h = h[:6]
        return "#" + h.upper(), alfa
    m = _RGB.match(t)
    if m:
        canales = []
        for v in m.groups()[:3]:
            x = float(v[:-1]) * 2.55 if v.endswith("%") else float(v)
            if not 0 <= x <= 255:
                raise ErrorUso("canal RGB fuera de 0-255 en %r" % texto)
            canales.append(int(round(x)))
        return a_hex(canales), _alfa(m.group(4))
    m = _OKLCH.match(t)
    if m:
        lt, c, h = m.group(1), float(m.group(2)), float(m.group(3))
        L = float(lt[:-1]) / 100 if lt.endswith("%") else float(lt)
        if L > 1.0:  # "oklch(49 0.12 250)": se entiende como porcentaje
            L = L / 100
        c_ok = ajustar_gama(L, c, h)
        if c_ok < c - 1e-9:
            print(
                "aviso: %s queda fuera de sRGB; croma reducido de %.4f a %.4f" % (texto, c, c_ok),
                file=sys.stderr,
            )
        return oklch_a_hex(L, c_ok, h), _alfa(m.group(4))
    raise ErrorUso(
        "color no reconocido: %r. Usa #RRGGBB, #RGB, #RRGGBBAA, rgb(r g b) u oklch(L%% C H)" % texto
    )


def a_rgb8(hx):
    return tuple(int(hx[i : i + 2], 16) for i in (1, 3, 5))


def a_hex(rgb8):
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(c)))) for c in rgb8)


# --------------------------------------------------------------------------
# WCAG 2.2 y APCA
# --------------------------------------------------------------------------


def lin(c):
    """sRGB codificado (0-1) a lineal, por tramos (umbral 0.04045)."""
    a = abs(c)
    if a <= 0.04045:
        return c / 12.92
    return math.copysign(((a + 0.055) / 1.055) ** 2.4, c)


def codificar(x):
    """Lineal a sRGB codificado (0-1), con recorte a 0-1."""
    x = max(0.0, min(1.0, x))
    return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055


def luminancia(hx):
    r, g, b = (lin(c / 255) for c in a_rgb8(hx))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def apca(texto, fondo):
    """APCA-W3 0.0.98G-4g. Lc > 0: texto oscuro sobre claro; Lc < 0: texto claro sobre oscuro."""

    def y(hx):
        r, g, b = (c / 255 for c in a_rgb8(hx))
        v = 0.2126729 * r ** 2.4 + 0.7151522 * g ** 2.4 + 0.0721750 * b ** 2.4
        if v < 0.022:
            v += (0.022 - v) ** 1.414
        return v

    yt, yb = y(texto), y(fondo)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        o = 0.0 if s < 0.1 else s - 0.027
    else:
        s = (yb ** 0.65 - yt ** 0.62) * 1.14
        o = 0.0 if s > -0.1 else s + 0.027
    return o * 100


# Umbrales por uso: (WCAG minimo o None si exento, APCA |Lc| minimo, descripcion)
USOS = {
    "cuerpo": (4.5, 75, "texto de lectura (parrafos)"),
    "texto": (4.5, 60, "texto de UI que hay que leer"),
    "grande": (3.0, 45, "texto grande: >= 24 px o >= 18.66 px en negrita; titulares"),
    "icono": (3.0, 45, "iconos de contorno y pictogramas"),
    "no-texto": (3.0, 15, "bordes de controles, estados, foco, partes de graficas (1.4.11)"),
    "placeholder": (4.5, 30, "placeholder (es texto: WCAG 1.4.3 aplica)"),
    "deshabilitado": (None, 30, "control deshabilitado (exento en WCAG)"),
    "decorativo": (None, 0, "decoracion o logotipo (sin requisito)"),
}
ALIAS_USO = {
    "body": "cuerpo", "text": "texto", "ui": "texto", "large": "grande", "titular": "grande",
    "icon": "icono", "borde": "no-texto", "foco": "no-texto", "grafica": "no-texto",
    "non-text": "no-texto", "notexto": "no-texto", "disabled": "deshabilitado", "logo": "decorativo",
}
AAA = {"cuerpo": 7.0, "texto": 7.0, "grande": 4.5, "placeholder": 7.0}


def normalizar_uso(uso):
    u = (uso or "texto").strip().lower()
    u = ALIAS_USO.get(u, u)
    if u not in USOS:
        raise ErrorUso("uso desconocido %r. Validos: %s" % (uso, ", ".join(USOS)))
    return u


def evaluar_par(fg, bg, uso, aaa=False):
    u = normalizar_uso(uso)
    w_min, lc_min, desc = USOS[u]
    if aaa and u in AAA:
        w_min = AAA[u]
        lc_min = lc_min + 15  # APCA: AAA equivale a sumar Lc 15
    r = contraste(fg, bg)
    lc = apca(fg, bg)
    pasa_w = True if w_min is None else r >= w_min  # sin redondear: 4.499 no cumple 4.5
    pasa_a = abs(lc) >= lc_min
    return {
        "fg": fg, "bg": bg, "uso": u, "descripcion": desc,
        "wcag": round(r, 4), "wcag_min": w_min, "wcag_pasa": pasa_w,
        "apca_lc": round(lc, 1), "apca_min": lc_min, "apca_pasa": pasa_a,
        "pasa": pasa_w and pasa_a,
        "justo": (w_min is not None and pasa_w and r < w_min + 0.1),
    }


# --------------------------------------------------------------------------
# OKLab / OKLCH y otros espacios
# --------------------------------------------------------------------------


def lineal_a_oklab(r, g, b):
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_a_lineal(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


@functools.lru_cache(maxsize=None)
def hex_a_oklab(hx):
    return lineal_a_oklab(*(lin(c / 255) for c in a_rgb8(hx)))


def hex_a_oklch(hx):
    L, a, b = hex_a_oklab(hx)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def _oklch_lineal(L, C, H):
    return oklab_a_lineal(L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H)))


def en_srgb(L, C, H, tol=1e-4):
    return all(-tol <= x <= 1 + tol for x in _oklch_lineal(L, C, H))


def ajustar_gama(L, C, H):
    """Baja el croma en pasos de 0.001 hasta que cabe en sRGB (L y H fijos)."""
    while C > 0 and not en_srgb(L, C, H):
        C -= 0.001
    return max(C, 0.0)


def oklch_a_hex(L, C, H):
    return a_hex(tuple(codificar(x) * 255 for x in _oklch_lineal(L, C, H)))


def delta_eok(h1, h2):
    return math.dist(hex_a_oklab(h1), hex_a_oklab(h2))


def croma_maximo(L, H, espacio="srgb"):
    lo, hi = 0.0, 0.5
    for _ in range(50):
        m = (lo + hi) / 2
        lr = _oklch_lineal(L, m, H)
        if espacio == "p3":
            lr = _mul(XYZ_A_P3, _mul(SRGB_A_XYZ, lr))
        if all(-1e-6 <= x <= 1 + 1e-6 for x in lr):
            lo = m
        else:
            hi = m
    return lo


def _mul(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


SRGB_A_XYZ = [
    [506752 / 1228815, 87881 / 245763, 12673 / 70218],
    [87098 / 409605, 175762 / 245763, 12673 / 175545],
    [7918 / 409605, 87881 / 737289, 1001167 / 1053270],
]
XYZ_A_P3 = [
    [446124 / 178915, -333277 / 357830, -72051 / 178915],
    [-14852 / 17905, 63121 / 35810, 423 / 17905],
    [11844 / 330415, -50337 / 660830, 316169 / 330415],
]
D65_A_D50 = [
    [1.0479297925449969, 0.022946870601609652, -0.05019226628920524],
    [0.02962780877005599, 0.9904344267538799, -0.017073799063418826],
    [-0.009243040646204504, 0.015055191490298152, 0.7518742814281371],
]
BLANCO_D50 = [0.3457 / 0.3585, 1.0, (1.0 - 0.3457 - 0.3585) / 0.3585]


def xyz_a_lab(xyz):
    e, k = 216 / 24389, 24389 / 27
    f = [(v / w) ** (1 / 3) if v / w > e else (k * v / w + 16) / 116 for v, w in zip(xyz, BLANCO_D50)]
    return [116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])]


def rgb_a_hsl(r, g, b):
    mx, mn = max(r, g, b), min(r, g, b)
    L = (mx + mn) / 2
    d = mx - mn
    if d == 0:
        return 0.0, 0.0, L * 100
    S = d / (1 - abs(2 * L - 1))
    if mx == r:
        H = ((g - b) / d) % 6
    elif mx == g:
        H = (b - r) / d + 2
    else:
        H = (r - g) / d + 4
    return H * 60, S * 100, L * 100


def ycbcr_709(r, g, b):
    """R'G'B' 0-1 a Y'CbCr BT.709 de rango limitado, 8 y 10 bits."""
    kr, kb = 0.2126, 0.0722
    kg = 1 - kr - kb
    y = kr * r + kg * g + kb * b
    cb = (b - y) / (2 * (1 - kb))
    cr = (r - y) / (2 * (1 - kr))
    return (
        (round(16 + 219 * y), round(128 + 224 * cb), round(128 + 224 * cr)),
        (round(64 + 876 * y), round(512 + 896 * cb), round(512 + 896 * cr)),
    )


def razon_rojo(hx):
    """WCAG 2.3.1: rojo saturado si R/(R+G+B) >= 0.8 (valores sRGB codificados)."""
    r, g, b = a_rgb8(hx)
    total = r + g + b
    return 0.0 if total == 0 else r / total


def convertir(hx, alfa=None):
    R8 = a_rgb8(hx)
    r, g, b = (c / 255 for c in R8)
    rl, gl, bl = lin(r), lin(g), lin(b)
    xyz = _mul(SRGB_A_XYZ, [rl, gl, bl])
    lab = xyz_a_lab(_mul(D65_A_D50, xyz))
    lch = [lab[0], math.hypot(lab[1], lab[2]), math.degrees(math.atan2(lab[2], lab[1])) % 360]
    oklab = lineal_a_oklab(rl, gl, bl)
    L, C, H = oklab[0], math.hypot(oklab[1], oklab[2]), math.degrees(math.atan2(oklab[2], oklab[1])) % 360
    p3 = [codificar(c) for c in _mul(XYZ_A_P3, xyz)]
    hh, ss, ll = rgb_a_hsl(r, g, b)
    yc8, yc10 = ycbcr_709(r, g, b)
    sin = hx[1:]
    datos = {
        "hex": hx,
        "rgb8": list(R8),
        "rgb_flotante": [round(r, 4), round(g, 4), round(b, 4)],
        "rgb_lineal": [round(rl, 5), round(gl, 5), round(bl, 5)],
        "hsl": "hsl(%.1f %.1f%% %.1f%%)" % (hh, ss, ll),
        "hwb": "hwb(%.1f %.1f%% %.1f%%)" % (hh, min(r, g, b) * 100, (1 - max(r, g, b)) * 100),
        "xyz_d65": [round(v, 5) for v in xyz],
        "lab_d50": "lab(%.2f %.2f %.2f)" % tuple(lab),
        "lch_d50": "lch(%.2f %.2f %.2f)" % tuple(lch),
        "oklab": "oklab(%.4f %.4f %.4f)" % tuple(oklab),
        "oklch": "oklch(%.2f%% %.4f %.2f)" % (L * 100, C, H),
        "display_p3": "color(display-p3 %.4f %.4f %.4f)" % tuple(p3),
        "croma_max_srgb": round(croma_maximo(L, H, "srgb"), 4),
        "croma_max_p3": round(croma_maximo(L, H, "p3"), 4),
        "godot": 'Color(%.4f, %.4f, %.4f)  |  Color.html("%s")' % (r, g, b, sin),
        "godot_lineal": "Color(%.4f, %.4f, %.4f)" % (rl, gl, bl),
        "wow_escape": "|cff%stexto|r" % sin.lower(),
        "wow_createcolor": "CreateColor(%.3f, %.3f, %.3f)" % (r, g, b),
        "wow_bytes": "CreateColorFromBytes(%d, %d, %d)" % R8,
        "discord_int": int(sin, 16),
        "bt709_8bit": list(yc8),
        "bt709_10bit": list(yc10),
        "luminancia_wcag": round(luminancia(hx), 4),
        "wcag_vs_blanco": round(contraste(hx, "#FFFFFF"), 2),
        "wcag_vs_negro": round(contraste(hx, "#000000"), 2),
        "apca_texto_blanco_encima": round(apca("#FFFFFF", hx), 1),
        "apca_texto_negro_encima": round(apca("#000000", hx), 1),
        "razon_rojo": round(razon_rojo(hx), 3),
        "rojo_saturado": razon_rojo(hx) >= 0.8,
    }
    if alfa is not None:
        aa = "%02X" % int(round(alfa * 255))
        datos["alfa"] = {
            "valor": round(alfa, 3),
            "css": hx + aa,
            "pillow": hx + aa,
            "godot_html": sin.lower() + aa.lower(),
            "godot_color": "Color(%.4f, %.4f, %.4f, %.3f)" % (r, g, b, alfa),
            "qt": "#" + aa + sin,
            "wow": "|cff... (el alfa del escape se ignora: siempre ff; usa SetAlpha)",
            "tk": "sin alfa",
            "discord": "sin alfa",
        }
    return datos


# --------------------------------------------------------------------------
# Escalas tonales en OKLCH
# --------------------------------------------------------------------------

TW_NOMBRES = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
TW_L = [97.0, 93.2, 88.2, 80.9, 70.7, 62.3, 54.6, 48.8, 42.4, 37.9, 28.2]  # Tailwind v4
CROMA_F = [0.10, 0.22, 0.40, 0.65, 0.90, 1.00, 1.00, 1.00, 0.90, 0.75, 0.55]
GIRO = [-2, -2, -1, -1, 0, 0, 0, 0, 3, 5, 8]
REFUERZO = 1.15  # pico de croma = croma de la base x 1.15 (antes de ajustar a sRGB)


def remuestrear(valores, n):
    if n == len(valores):
        return list(valores)
    out = []
    for i in range(n):
        p = i * (len(valores) - 1) / (n - 1)
        j = min(int(p), len(valores) - 2)
        t = p - j
        out.append(valores[j] + t * (valores[j + 1] - valores[j]))
    return out


def _leer_anclas(texto, nombres):
    anclas = {}
    if not texto:
        return anclas
    for parte in texto.split(","):
        parte = parte.strip()
        if not parte:
            continue
        if "=" not in parte:
            raise ErrorUso("ancla sin '=': %r (forma: 700=#0F766E)" % parte)
        paso, col = parte.split("=", 1)
        try:
            paso = int(paso)
        except ValueError:
            raise ErrorUso("paso de ancla no numerico: %r" % paso)
        if paso not in nombres:
            raise ErrorUso("el paso %d no existe en la escala (%s)" % (paso, ", ".join(map(str, nombres))))
        hx, _ = leer_color(col)
        anclas[nombres.index(paso)] = hx
    return anclas


def generar_escala(base, pasos=11, anclas_txt=None, curva=None, giro=1.0):
    if pasos < 3 or pasos > 24:
        raise ErrorUso("--pasos debe estar entre 3 y 24")
    nombres = TW_NOMBRES if pasos == 11 else list(range(1, pasos + 1))
    T = list(curva) if curva else remuestrear(TW_L, pasos)
    if len(T) != pasos:
        raise ErrorUso("--curva trae %d valores y la escala tiene %d pasos" % (len(T), pasos))
    if any(T[i] <= T[i + 1] for i in range(pasos - 1)):
        raise ErrorUso("--curva debe bajar de claridad paso a paso (de claro a oscuro)")
    F = remuestrear(CROMA_F, pasos)
    D = [g * giro for g in remuestrear(GIRO, pasos)]
    Lb, Cb, Hb = hex_a_oklch(base)
    anclas = _leer_anclas(anclas_txt, nombres)
    info = {i: hex_a_oklch(h) for i, h in anclas.items()}
    idx = sorted(anclas)
    for a, b in zip(idx, idx[1:]):
        if info[a][0] <= info[b][0]:
            raise ErrorUso(
                "las anclas deben aclarar a oscurecer en orden: %s (L %.1f%%) no es mas claro que %s (L %.1f%%)"
                % (nombres[a], info[a][0] * 100, nombres[b], info[b][0] * 100)
            )

    # Claridad por paso
    if not anclas:
        Ls = list(T)
    else:
        puntos = {i: info[i][0] * 100 for i in idx}
        if 0 not in puntos:
            a0 = idx[0]
            puntos[0] = T[0] if T[0] > puntos[a0] else min(99.5, puntos[a0] + 1.0 * a0)
        n1 = pasos - 1
        if n1 not in puntos:
            al = idx[-1]
            puntos[n1] = T[-1] if T[-1] < puntos[al] else max(3.0, puntos[al] - 1.0 * (n1 - al))
        ks = sorted(puntos)
        Ls = []
        for i in range(pasos):
            if i in puntos:
                Ls.append(puntos[i])
                continue
            a = max(k for k in ks if k < i)
            b = min(k for k in ks if k > i)
            t = (T[i] - T[a]) / (T[b] - T[a]) if T[b] != T[a] else (i - a) / (b - a)
            Ls.append(puntos[a] + t * (puntos[b] - puntos[a]))

    # Croma pico
    Cp = Cb * REFUERZO
    if anclas:
        Cp = min(0.4, max([Cp] + [info[i][1] / F[i] for i in idx if F[i] > 0]))

    # Tono por paso
    def tono(i):
        if not anclas:
            return Hb + D[i]
        izq = [k for k in idx if k < i]
        der = [k for k in idx if k > i]

        def h_de(k):
            return info[k][2] if info[k][1] >= 0.005 else Hb

        if izq and der:
            a, b = izq[-1], der[0]
            dh = ((h_de(b) - h_de(a) + 180) % 360) - 180
            return h_de(a) + (i - a) / (b - a) * dh
        k = izq[-1] if izq else der[0]
        return h_de(k) + (D[i] - D[k])

    filas = []
    for i in range(pasos):
        if i in anclas:
            hx = anclas[i]
            L, C, H = info[i]
            tipo = "ancla"
        else:
            H = tono(i) % 360
            L = Ls[i] / 100
            C = ajustar_gama(L, Cp * F[i], H)
            hx = oklch_a_hex(L, C, H)
            tipo = ""
        filas.append({
            "paso": nombres[i], "hex": hx,
            "oklch": "oklch(%.1f%% %.3f %.1f)" % (L * 100, C, H),
            "L": round(L * 100, 1), "C": round(C, 3), "H": round(H, 1),
            "vs_blanco": round(contraste(hx, "#FFFFFF"), 2),
            "vs_negro": round(contraste(hx, "#000000"), 2),
            "lc_texto_blanco": round(apca("#FFFFFF", hx), 1),
            "lc_texto_negro": round(apca("#000000", hx), 1),
            "tipo": tipo,
        })
    # paso mas cercano a la base
    cerca = min(range(pasos), key=lambda i: delta_eok(filas[i]["hex"], base))
    filas[cerca]["base_dE"] = round(delta_eok(filas[cerca]["hex"], base), 3)
    if not filas[cerca]["tipo"]:
        filas[cerca]["tipo"] = "~base"

    # Resumen: primer paso que pasa 4.5:1 con blanco y distancia minima en pasos
    primero = next((f for f in filas if contraste("#FFFFFF", f["hex"]) >= 4.5), None)
    distancias = {}
    for d in range(1, pasos):
        pares = [(filas[i], filas[i + d]) for i in range(pasos - d)]
        peor = min(pares, key=lambda p: contraste(p[0]["hex"], p[1]["hex"]))
        distancias[d] = (contraste(peor[0]["hex"], peor[1]["hex"]), peor[0]["paso"], peor[1]["paso"])
    d3 = next((d for d in sorted(distancias) if distancias[d][0] >= 3.0), None)
    d45 = next((d for d in sorted(distancias) if distancias[d][0] >= 4.5), None)
    resumen = {
        "base": base,
        "base_oklch": "oklch(%.2f%% %.4f %.2f)" % (Lb * 100, Cb, Hb),
        "primer_paso_texto_blanco_4_5": primero["paso"] if primero else None,
        "distancia_min_3_1": d3,
        "distancia_min_4_5": d45,
        "peor_par_por_distancia": {
            str(d): {"wcag": round(v[0], 4), "par": [v[1], v[2]]} for d, v in distancias.items()
        },
    }
    return filas, resumen


# --------------------------------------------------------------------------
# Auditoria de literales
# --------------------------------------------------------------------------

EXT_ESTILO = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".js", ".mjs", ".ts", ".jsx", ".tsx", ".vue", ".svelte"}
EXT_OTRAS = {".py", ".gd", ".tres", ".tscn", ".lua", ".json", ".md", ".xml", ".toc"}
EXT_DEFECTO = EXT_ESTILO | EXT_OTRAS
DIRS_FUERA = {
    ".git", "node_modules", "venv", ".venv", "env", "build", "dist", "__pycache__", ".godot",
    ".import", ".mypy_cache", ".pytest_cache", ".tox", "site-packages", "_internal", "worktrees",
    ".next", ".nuxt", ".svelte-kit", "coverage", "vendor",
}


def _archivos_git(carpeta):
    """Archivos del proyecto segun git (versionados + nuevos no ignorados), o None si no aplica."""
    import subprocess

    try:
        r = subprocess.run(
            ["git", "-C", carpeta, "ls-files", "-co", "--exclude-standard", "-z"],
            capture_output=True, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    return [p for p in r.stdout.decode("utf-8", "replace").split("\0") if p]


def _archivos_carpeta(carpeta, fuera):
    for raiz, dirs, archivos in os.walk(carpeta):
        dirs[:] = sorted(d for d in dirs if d not in fuera and not d.endswith(".egg-info"))
        for nombre in sorted(archivos):
            yield os.path.relpath(os.path.join(raiz, nombre), carpeta).replace(os.sep, "/")
_RE_HASH = re.compile(r"(?<![\w&/])#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
_RE_0X = re.compile(r"(?<![\w])0x([0-9a-fA-F]{6})(?![\w])")
_RE_WOW = re.compile(r"\|c([0-9a-fA-F]{2})([0-9a-fA-F]{6})")
_RE_GODOT = re.compile(r"Color(?:\.html)?\(\s*[\"']([0-9a-fA-F]{6}|[0-9a-fA-F]{8})[\"']")


def _normal_hex(h):
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    return "#" + h[:6].upper()


def auditar(carpeta, umbral=0.03, exts=None, excluir=(), max_mb=2.0, con_0x=True, todo=False):
    if not os.path.isdir(carpeta):
        raise ErrorUso("no existe la carpeta: %s" % carpeta)
    exts = exts or EXT_DEFECTO
    fuera = DIRS_FUERA | set(excluir)
    usos = {}  # hex -> lista de (archivo, linea, literal)
    revisados = con_color = 0
    lista = None if todo else _archivos_git(carpeta)
    fuente = "git ls-files (versionados y nuevos no ignorados)" if lista is not None else "recorrido de carpetas"
    if lista is None:
        lista = _archivos_carpeta(carpeta, fuera)
    for rel in sorted(lista):
        partes = rel.split("/")
        if any(p in fuera for p in partes[:-1]):
            continue
        nombre = partes[-1]
        ext = os.path.splitext(nombre)[1].lower()
        if ext not in exts or ".min." in nombre.lower():
            continue
        ruta = os.path.join(carpeta, *partes)
        try:
            if os.path.getsize(ruta) > max_mb * 1024 * 1024:
                continue
            with open(ruta, "r", encoding="utf-8", errors="ignore") as fh:
                lineas = fh.readlines()
        except OSError:
            continue
        revisados += 1
        estilo = ext in EXT_ESTILO
        hallo = False
        for n, linea in enumerate(lineas, 1):
            encontrados = []
            for m in _RE_HASH.finditer(linea):
                h = m.group(1)
                if len(h) in (3, 4) and not estilo:
                    prev = linea[m.start() - 1] if m.start() > 0 else ""
                    if prev not in "'\"`":
                        continue  # "#123" o "#add" fuera de CSS suele no ser color
                encontrados.append(("#" + h, _normal_hex(h)))
            if con_0x:
                for m in _RE_0X.finditer(linea):
                    encontrados.append(("0x" + m.group(1), _normal_hex(m.group(1))))
            for m in _RE_WOW.finditer(linea):
                encontrados.append(("|c" + m.group(1) + m.group(2), _normal_hex(m.group(2))))
            for m in _RE_GODOT.finditer(linea):
                encontrados.append(('Color("%s")' % m.group(1), _normal_hex(m.group(1))))
            for literal, hx in encontrados:
                usos.setdefault(hx, []).append((rel, n, literal))
                hallo = True
        if hallo:
            con_color += 1
    # Agrupar casi-duplicados: el color mas usado encabeza su grupo
    orden = sorted(usos, key=lambda h: (-len(usos[h]), h))
    grupos = []
    for hx in orden:
        for g in grupos:
            if delta_eok(g["lider"], hx) < umbral:
                g["miembros"].append(hx)
                break
        else:
            grupos.append({"lider": hx, "miembros": [hx]})
    total = sum(len(v) for v in usos.values())
    duplicados = [g for g in grupos if len(g["miembros"]) > 1]
    def ejemplos(lista_usos, n=3):
        vistos = []
        for a, l, _ in lista_usos:
            e = "%s:%d" % (a, l)
            if e not in vistos:
                vistos.append(e)
            if len(vistos) == n:
                break
        return vistos

    return {
        "carpeta": os.path.abspath(carpeta),
        "fuente": fuente,
        "archivos_revisados": revisados,
        "archivos_con_color": con_color,
        "literales": total,
        "colores_distintos": len(usos),
        "umbral_dE_OK": umbral,
        "grupos_casi_duplicados": [
            {
                "lider": g["lider"],
                "usos_totales": sum(len(usos[m]) for m in g["miembros"]),
                "miembros": [
                    {
                        "hex": m,
                        "dE_OK": round(delta_eok(g["lider"], m), 4),
                        "usos": len(usos[m]),
                        "ejemplos": ejemplos(usos[m]),
                    }
                    for m in g["miembros"]
                ],
            }
            for g in sorted(duplicados, key=lambda g: -sum(len(usos[m]) for m in g["miembros"]))
        ],
        "mas_usados": [
            {"hex": h, "usos": len(usos[h]), "ejemplo": "%s:%d" % usos[h][0][:2]} for h in orden[:15]
        ],
    }


# --------------------------------------------------------------------------
# Subcomandos
# --------------------------------------------------------------------------


def cmd_contraste(a):
    fg, _ = leer_color(a.fg)
    bg, _ = leer_color(a.bg)
    r = contraste(fg, bg)
    lc = apca(fg, bg)
    res = {
        "fg": fg, "bg": bg, "wcag": round(r, 4),
        "aa_texto": r >= 4.5, "aaa_texto": r >= 7.0,
        "aa_grande": r >= 3.0, "aaa_grande": r >= 4.5, "no_texto": r >= 3.0,
        "apca_lc": round(lc, 1),
        "apca": {"cuerpo_75": abs(lc) >= 75, "texto_ui_60": abs(lc) >= 60, "titular_45": abs(lc) >= 45,
                 "placeholder_30": abs(lc) >= 30, "divisor_15": abs(lc) >= 15},
    }
    codigo = 0
    if a.uso:
        ev = evaluar_par(fg, bg, a.uso, a.aaa)
        res["evaluacion"] = ev
        codigo = 0 if ev["pasa"] else 1
    if a.json:
        imprimir_json(res)
        return codigo
    pol = "texto oscuro sobre fondo claro" if lc > 0 else "texto claro sobre fondo oscuro" if lc < 0 else "sin contraste"
    print("%sTexto %s sobre %sfondo %s" % (muestra(fg), fg, muestra(bg), bg))
    print("WCAG 2.2: %s:1  (sin redondear %s; se compara sin redondear)" % (num(r), num(r, 4)))
    print("  Texto normal   AA 4.5: %-3s  AAA 7.0: %s" % (si_no(r >= 4.5), si_no(r >= 7.0)))
    print("  Texto grande   AA 3.0: %-3s  AAA 4.5: %s   (>= 24 px, o >= 18.66 px en negrita)" % (si_no(r >= 3.0), si_no(r >= 4.5)))
    print("  No texto 1.4.11 (3.0): %s   (bordes, estados, foco, graficas)" % si_no(r >= 3.0))
    print("APCA 0.0.98G-4g: Lc %s  (%s)" % (num(lc, 1), pol))
    print("  cuerpo >=75: %s | texto UI >=60: %s | titular >=45: %s | placeholder >=30: %s | divisor >=15: %s"
          % tuple(si_no(v) for v in res["apca"].values()))
    if a.uso:
        ev = res["evaluacion"]
        print("Uso '%s' (%s): WCAG >= %s %s, APCA |Lc| >= %s %s -> %s"
              % (ev["uso"], ev["descripcion"], ev["wcag_min"] if ev["wcag_min"] else "exento",
                 si_no(ev["wcag_pasa"]), ev["apca_min"], si_no(ev["apca_pasa"]),
                 "PASA" if ev["pasa"] else "NO PASA"))
    return codigo


def cmd_convertir(a):
    hx, alfa = leer_color(a.color)
    if a.alfa is not None:
        if not 0 <= a.alfa <= 1:
            raise ErrorUso("--alfa va de 0 a 1")
        alfa = a.alfa
    d = convertir(hx, alfa)
    if a.json:
        imprimir_json(d)
        return 0
    filas = [
        ("HEX", hx),
        ("RGB 8 bits", "rgb(%d %d %d)" % tuple(d["rgb8"])),
        ("RGB 0-1", "%.4f %.4f %.4f  (codificado sRGB; Godot, CreateColor, setRgbF)" % tuple(d["rgb_flotante"])),
        ("RGB lineal", "%.5f %.5f %.5f  (shaders, luz, mezcla, luminancia)" % tuple(d["rgb_lineal"])),
        ("HSL / HWB", "%s  /  %s" % (d["hsl"], d["hwb"])),
        ("XYZ-D65", "%.5f %.5f %.5f  (Y = luminancia relativa)" % tuple(d["xyz_d65"])),
        ("CIELAB D50", "%s  /  %s" % (d["lab_d50"], d["lch_d50"])),
        ("OKLab", d["oklab"]),
        ("OKLCH", d["oklch"]),
        ("Display P3", d["display_p3"]),
        ("Croma max.", "a igual L y h: sRGB %.4f | P3 %.4f" % (d["croma_max_srgb"], d["croma_max_p3"])),
        ("Godot", d["godot"]),
        ("Godot lineal", d["godot_lineal"] + "  (= srgb_to_linear())"),
        ("WoW", "%s   %s   %s" % (d["wow_escape"], d["wow_createcolor"], d["wow_bytes"])),
        ("Discord", "%d  (entero del color del embed; 0x%s)" % (d["discord_int"], hx[1:])),
        ("BT.709 limitado", "8 bits Y'=%d Cb=%d Cr=%d | 10 bits Y'=%d Cb=%d Cr=%d" % tuple(d["bt709_8bit"] + d["bt709_10bit"])),
        ("WCAG", "Y=%.4f  vs blanco %.2f:1  vs negro %.2f:1" % (d["luminancia_wcag"], d["wcag_vs_blanco"], d["wcag_vs_negro"])),
        ("APCA", "texto blanco encima Lc %s | texto negro encima Lc %s" % (num(d["apca_texto_blanco_encima"], 1), num(d["apca_texto_negro_encima"], 1))),
        ("Rojo saturado", "R/(R+G+B) = %.3f -> %s (WCAG 2.3.1: >= 0.8 no puede destellar)" % (d["razon_rojo"], si_no(d["rojo_saturado"]))),
    ]
    print(muestra(hx) + hx)
    for k, v in filas:
        print("  %-16s %s" % (k, v))
    if "alfa" in d:
        al = d["alfa"]
        print("  Con alfa %.3f:" % al["valor"])
        print("    CSS / Pillow   %s   (alfa al final)" % al["css"])
        print("    Qt QColor      %s   (alfa al principio)" % al["qt"])
        print('    Godot          Color.html("%s")  |  %s' % (al["godot_html"], al["godot_color"]))
        print("    WoW            %s" % al["wow"])
        print("    Tk / Discord   sin alfa")
    return 0


def cmd_escala(a):
    base, _ = leer_color(a.color)
    curva = None
    if a.curva:
        try:
            curva = [float(x) for x in a.curva.split(",") if x.strip()]
        except ValueError:
            raise ErrorUso("--curva: lista de numeros separados por comas (claridad OKLCH en %)")
    filas, res = generar_escala(base, a.pasos, a.anclas, curva, a.giro)
    formato = "json" if a.json else a.formato
    pref = a.prefijo
    if formato == "json":
        imprimir_json({"resumen": res, "pasos": filas})
        return 0
    if formato == "css":
        print(":root {")
        for f in filas:
            print("  --%s-%s: %s; /* %s */" % (pref, f["paso"], f["hex"], f["oklch"]))
        print("}")
        return 0
    if formato == "dtcg":
        grupo = {"$type": "color", "$description": "Escala generada desde %s (%s)" % (base, res["base_oklch"])}
        for f in filas:
            r, g, b = (round(c / 255, 4) for c in a_rgb8(f["hex"]))
            grupo[str(f["paso"])] = {"$value": {"colorSpace": "srgb", "components": [r, g, b], "hex": f["hex"]}}
        imprimir_json({pref: grupo})
        return 0
    print("Escala desde %s = %s  (curva de claridad %s)" % (base, res["base_oklch"], "propia" if curva else "Tailwind v4"))
    print("%-5s %-8s %-24s %8s %8s %8s %8s  %s" % ("paso", "hex", "oklch", "blanco", "negro", "Lc bl.", "Lc ne.", "nota"))
    for f in filas:
        nota = f["tipo"]
        if "base_dE" in f:
            nota = (nota + " dE_OK %.3f con la base" % f["base_dE"]).strip()
        print("%s%-5s %-8s %-24s %8s %8s %8s %8s  %s" % (
            muestra(f["hex"]), f["paso"], f["hex"], f["oklch"], num(f["vs_blanco"]) + ":1",
            num(f["vs_negro"]) + ":1", num(f["lc_texto_blanco"], 1), num(f["lc_texto_negro"], 1), nota))
    print("Blanco/Negro = contraste WCAG del paso con texto blanco/negro. Lc bl./ne. = APCA con texto blanco/negro encima.")
    if res["primer_paso_texto_blanco_4_5"] is not None:
        print("Primer paso que lleva texto blanco a 4.5:1: %s" % res["primer_paso_texto_blanco_4_5"])
    pp = res["peor_par_por_distancia"]
    for clave, etiqueta in (("distancia_min_3_1", "3:1 (iconos, texto grande)"), ("distancia_min_4_5", "4.5:1 (texto chico)")):
        d = res[clave]
        if d:
            peor = pp[str(d)]
            print("Distancia minima en pasos para %s: %d (peor par %s/%s = %s:1)" % (
                etiqueta, d, peor["par"][0], peor["par"][1], num(peor["wcag"])))
    print("Valida despues los pares reales con 'pares' o 'contraste'; esta tabla no sustituye esa prueba.")
    return 0


def cmd_auditar(a):
    exts = None
    if a.ext:
        exts = {("." + e.strip().lstrip(".")).lower() for e in a.ext.split(",") if e.strip()}
    excl = [e.strip() for e in (a.excluir or "").split(",") if e.strip()]
    r = auditar(a.carpeta, a.umbral, exts, excl, a.max_mb, not a.sin_0x, a.todo)
    if a.json:
        imprimir_json(r)
        return 0
    print("Auditoria de colores literales en %s" % r["carpeta"])
    print("Archivos revisados: %d (con colores: %d), segun %s" % (r["archivos_revisados"], r["archivos_con_color"], r["fuente"]))
    print("Literales HEX: %d, colores distintos: %d" % (r["literales"], r["colores_distintos"]))
    print("Grupos de casi-duplicados (dE_OK < %s; 0.02 = 1 diferencia apenas perceptible): %d"
          % (r["umbral_dE_OK"], len(r["grupos_casi_duplicados"])))
    for i, g in enumerate(r["grupos_casi_duplicados"][: a.max_grupos], 1):
        print("\nGrupo %d: %s%s  (%d usos en %d variantes)" % (i, muestra(g["lider"]), g["lider"], g["usos_totales"], len(g["miembros"])))
        for m in g["miembros"]:
            print("  %s%-8s dE_OK %.3f  %3d usos  %s" % (muestra(m["hex"]), m["hex"], m["dE_OK"], m["usos"], ", ".join(m["ejemplos"])))
    resto = len(r["grupos_casi_duplicados"]) - a.max_grupos
    if resto > 0:
        print("\n... y %d grupos mas (usa --max-grupos o --json)" % resto)
    print("\nMas usados:")
    for c in r["mas_usados"][:10]:
        print("  %s%-8s %4d usos  p. ej. %s" % (muestra(c["hex"]), c["hex"], c["usos"], c["ejemplo"]))
    print("\nSolo se cuentan literales HEX (#RGB, #RRGGBB, #RRGGBBAA, 0xRRGGBB, |cAARRGGBB, Color(\"...\")).")
    print("Las tuplas RGB de Python y Color(r, g, b) de Godot no se cuentan.")
    return 0


def cmd_pares(a):
    try:
        with open(a.archivo, "r", encoding="utf-8") as fh:
            datos = json.load(fh)
    except FileNotFoundError:
        raise ErrorUso("no existe el archivo: %s" % a.archivo)
    except json.JSONDecodeError as e:
        raise ErrorUso("JSON invalido en %s: %s" % (a.archivo, e))
    if isinstance(datos, dict):
        datos = datos.get("pares", [])
    if not isinstance(datos, list) or not datos:
        raise ErrorUso("el JSON debe ser una lista de {fg, bg, uso} (o {\"pares\": [...]})")
    resultados = []
    for i, p in enumerate(datos, 1):
        if not isinstance(p, dict) or "fg" not in p or "bg" not in p:
            raise ErrorUso("par %d sin 'fg' o 'bg'" % i)
        fg, _ = leer_color(str(p["fg"]))
        bg, _ = leer_color(str(p["bg"]))
        ev = evaluar_par(fg, bg, p.get("uso"), a.aaa)
        ev["nombre"] = p.get("nombre") or p.get("tema") or ""
        resultados.append(ev)
    fallan = [r for r in resultados if not r["pasa"]]
    if a.json:
        imprimir_json({"total": len(resultados), "fallan": len(fallan), "pares": resultados})
        return 1 if fallan else 0
    print("%-4s %-8s %-8s %-13s %9s %6s %8s %6s  %s" % ("#", "texto", "fondo", "uso", "WCAG", "min", "APCA Lc", "min", "resultado"))
    for i, r in enumerate(resultados, 1):
        res = "PASA" if r["pasa"] else "NO PASA"
        if not r["pasa"]:
            res += " (%s)" % " y ".join(
                x for x, ok in (("WCAG", r["wcag_pasa"]), ("APCA", r["apca_pasa"])) if not ok)
        elif r["justo"]:
            res += " (justo: deja margen, apunta a +0.1)"
        print("%-4d %-8s %-8s %-13s %8s %6s %8s %6s  %s %s" % (
            i, r["fg"], r["bg"], r["uso"], num(r["wcag"]) + ":1",
            "-" if r["wcag_min"] is None else num(r["wcag_min"], 1), num(r["apca_lc"], 1), r["apca_min"], res,
            r["nombre"]))
    print("\n%d pares, %d no pasan%s." % (len(resultados), len(fallan), " (nivel AAA)" if a.aaa else ""))
    return 1 if fallan else 0


def cmd_autoprueba(a):
    """Compara contra valores publicados o calculados en la investigacion de diciembre de 2026."""
    pruebas = []

    def ok(nombre, obtenido, esperado):
        pruebas.append((nombre, obtenido, esperado, obtenido == esperado))

    ok("WCAG blanco/#2A62A8", round(contraste("#FFFFFF", "#2A62A8"), 2), 6.16)
    ok("APCA blanco sobre #2A62A8", round(apca("#FFFFFF", "#2A62A8"), 1), -85.6)
    ok("APCA #2A62A8 sobre blanco", round(apca("#2A62A8", "#FFFFFF"), 1), 80.4)
    ok("APCA negro sobre blanco", round(apca("#000000", "#FFFFFF"), 1), 106.0)
    ok("APCA blanco sobre negro", round(apca("#FFFFFF", "#000000"), 1), -107.9)
    ok("WCAG #767676/blanco", round(contraste("#767676", "#FFFFFF"), 2), 4.54)
    ok("WCAG #767676/negro", round(contraste("#767676", "#000000"), 2), 4.62)
    ok("APCA #767676 sobre negro", round(apca("#767676", "#000000"), 1), -30.1)
    ok("APCA #767676 sobre blanco", round(apca("#767676", "#FFFFFF"), 1), 71.6)
    ok("WCAG blanco/#FF6600", round(contraste("#FFFFFF", "#FF6600"), 2), 2.94)
    ok("WCAG negro/#FF6600", round(contraste("#000000", "#FF6600"), 2), 7.15)
    ok("APCA blanco sobre #FF6600", round(apca("#FFFFFF", "#FF6600"), 1), -60.1)
    ok("APCA negro sobre #FF6600", round(apca("#000000", "#FF6600"), 1), 49.3)
    ok("4.499 no se redondea", evaluar_par("#777777", "#FFFFFF", "texto")["wcag_pasa"], False)
    d = convertir("#2A62A8")
    ok("OKLCH #2A62A8", d["oklch"], "oklch(49.56% 0.1265 255.56)")
    ok("OKLab #2A62A8", d["oklab"], "oklab(0.4956 -0.0315 -0.1225)")
    ok("Lab D50 #2A62A8", d["lab_d50"], "lab(40.65 0.63 -43.77)")
    ok("Display P3 #2A62A8", d["display_p3"], "color(display-p3 0.2230 0.3794 0.6388)")
    ok("HSL #2A62A8", d["hsl"], "hsl(213.3 60.0% 41.2%)")
    ok("BT.709 8 bits", d["bt709_8bit"], [94, 164, 101])
    ok("BT.709 10 bits", d["bt709_10bit"], [377, 658, 402])
    ok("Discord int", d["discord_int"], 2777768)
    ok("Croma max P3", round(d["croma_max_p3"], 3), 0.213)
    ok("dE_OK #2B63A9", round(delta_eok("#2A62A8", "#2B63A9"), 3), 0.003)
    ok("dE_OK #2A6AA8", round(delta_eok("#2A62A8", "#2A6AA8"), 3), 0.023)
    ok("dE_OK #457BC5", round(delta_eok("#2A62A8", "#457BC5"), 3), 0.085)
    ok("Rojo saturado #FF3300", round(razon_rojo("#FF3300"), 3), 0.833)
    filas, _ = generar_escala("#2A62A8")
    ok("Escala #2A62A8", [f["hex"] for f in filas], [
        "#EFF6FE", "#DAEAFE", "#BFDBFF", "#97C4FD", "#67A3F1", "#4588DD",
        "#2D70C3", "#195FB0", "#1A4B94", "#1D407B", "#142750"])
    fallas = [p for p in pruebas if not p[3]]
    if a.json:
        imprimir_json({"total": len(pruebas), "fallan": len(fallas),
                       "pruebas": [{"prueba": n, "obtenido": o, "esperado": e, "ok": b} for n, o, e, b in pruebas]})
    else:
        for n, o, e, b in pruebas:
            print("%-6s %-30s %s" % ("ok" if b else "FALLA", n, o if b else "%s (esperado %s)" % (o, e)))
        print("\n%d pruebas, %d fallan" % (len(pruebas), len(fallas)))
    return 1 if fallas else 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

AYUDA = """Mide y convierte color para UI, video, juegos y addons.

Ejemplos:
  color.py contraste "#FFFFFF" "#2A62A8"
  color.py contraste "#8A90A2" "#12151C" --uso texto      (sale con 1 si no pasa)
  color.py convertir "#2A62A8" --alfa 0.8
  color.py escala "#2A62A8"
  color.py escala "#0F766E" --anclas 700=#0F766E,300=#5EEAD4 --formato css
  color.py auditar ./mi-proyecto --umbral 0.03
  color.py pares pares.json          (lista de {"fg","bg","uso"}; sale con 1 si alguno falla)
  color.py autoprueba

Colores: #RGB, #RRGGBB, #RRGGBBAA (alfa al final, como CSS), rgb(r g b), oklch(L% C H).
Usos para --uso y "uso": cuerpo, texto, grande, icono, no-texto, placeholder, deshabilitado, decorativo.
Datos a stdout; avisos y errores a stderr. --json en todos los subcomandos.
Codigos de salida: 0 bien, 1 una verificacion no paso, 2 error de uso.
Color en la terminal solo con TTY; se apaga con NO_COLOR, TERM=dumb o --no-color.
"""


def construir_parser():
    p = argparse.ArgumentParser(
        prog="color.py", description=AYUDA, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("--version", action="version", version="color.py " + VERSION)
    p.add_argument("--no-color", action="store_true", help="sin muestras de color en la terminal")
    sub = p.add_subparsers(dest="cmd", metavar="SUBCOMANDO")

    c = sub.add_parser("contraste", help="WCAG 2.2 y APCA de un par texto/fondo",
                       description="Contraste WCAG 2.2 (sin redondear) y APCA Lc de un texto sobre un fondo.\n\n"
                                   "Ejemplo:\n  color.py contraste \"#767676\" \"#000000\" --uso texto",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    c.add_argument("fg", help="color del texto o del elemento")
    c.add_argument("bg", help="color del fondo adyacente")
    c.add_argument("--uso", help="si se da, sale con 1 cuando el par no cumple ese uso")
    c.add_argument("--aaa", action="store_true", help="con --uso: exige AAA (7:1 / 4.5:1) y Lc +15")
    c.add_argument("--json", action="store_true")
    c.set_defaults(fn=cmd_contraste)

    v = sub.add_parser("convertir", help="un color en todas las notaciones",
                       description="HEX, RGB, lineal, HSL, HWB, XYZ, Lab, OKLab, OKLCH, Display P3, Godot, WoW,\n"
                                   "Discord, Y'CbCr BT.709, contraste y razon de rojo saturado.\n\n"
                                   "Ejemplo:\n  color.py convertir \"#2A62A8\" --alfa 0.8",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    v.add_argument("color")
    v.add_argument("--alfa", type=float, help="alfa 0-1 para mostrar como se escribe en cada entorno")
    v.add_argument("--json", action="store_true")
    v.set_defaults(fn=cmd_convertir)

    e = sub.add_parser("escala", help="escala tonal OKLCH 50..950 desde un color",
                       description="Escala tonal en OKLCH: curva de claridad de Tailwind v4 (97 ... 28.2 %),\n"
                                   "croma que se adelgaza en los extremos, tono que gira hacia los oscuros y\n"
                                   "ajuste a la gama sRGB. Con --anclas, esos pasos quedan fijos (p. ej. el logo).\n\n"
                                   "Ejemplos:\n  color.py escala \"#2A62A8\"\n"
                                   "  color.py escala \"#0F766E\" --anclas 700=#0F766E,300=#5EEAD4 --formato css --prefijo marca",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    e.add_argument("color", help="color base (define tono y croma)")
    e.add_argument("--pasos", type=int, default=11, help="11 = nombres 50..950 (por defecto); otro numero = 1..N")
    e.add_argument("--anclas", help="pasos fijos: 700=#0F766E,300=#5EEAD4")
    e.add_argument("--curva", help="claridades OKLCH propias en %%, de claro a oscuro, separadas por comas")
    e.add_argument("--giro", type=float, default=1.0, help="multiplica el giro de tono hacia los oscuros (0 = sin giro)")
    e.add_argument("--formato", choices=["tabla", "css", "json", "dtcg"], default="tabla",
                   help="dtcg = tokens del formato W3C DTCG 2025.10 (verifica el esquema en designtokens.org)")
    e.add_argument("--prefijo", default="marca", help="nombre para css y dtcg (por defecto: marca)")
    e.add_argument("--json", action="store_true")
    e.set_defaults(fn=cmd_escala)

    u = sub.add_parser("auditar", help="cuenta literales HEX y agrupa casi-duplicados",
                       description="Lee una carpeta (solo lectura), cuenta los colores HEX escritos en el\n"
                                   "codigo y agrupa los que estan a menos de --umbral en dE_OK.\n"
                                   "En un repositorio git revisa solo lo que git ve (respeta .gitignore);\n"
                                   "fuera de git, o con --todo, recorre todo menos .git, node_modules, venv,\n"
                                   "build, dist, __pycache__, _internal y similares. Omite archivos .min.\n\n"
                                   "Ejemplo:\n  color.py auditar . --umbral 0.03 --max-grupos 20",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    u.add_argument("carpeta")
    u.add_argument("--umbral", type=float, default=0.03, help="dE_OK para considerar dos colores el mismo (0.02 = 1 JND)")
    u.add_argument("--ext", help="extensiones a revisar, p. ej. css,html,py (por defecto: las comunes de UI)")
    u.add_argument("--excluir", help="carpetas extra a omitir, separadas por comas")
    u.add_argument("--max-mb", type=float, default=2.0, help="omite archivos mas grandes (por defecto 2 MB)")
    u.add_argument("--max-grupos", type=int, default=15, help="grupos a mostrar en texto (por defecto 15)")
    u.add_argument("--sin-0x", action="store_true", help="no contar 0xRRGGBB")
    u.add_argument("--todo", action="store_true", help="ignora git y recorre la carpeta entera")
    u.add_argument("--json", action="store_true")
    u.set_defaults(fn=cmd_auditar)

    q = sub.add_parser("pares", help="valida una lista de pares {fg, bg, uso} de un JSON",
                       description="Valida pares reales contra WCAG 2.2 y APCA segun su uso.\n\n"
                                   "Formato:\n  [{\"fg\": \"#E6E8EC\", \"bg\": \"#0F1115\", \"uso\": \"cuerpo\", \"nombre\": \"texto/oscuro\"}]\n\n"
                                   "Ejemplo:\n  color.py pares pares.json --json",
                       formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("archivo")
    q.add_argument("--aaa", action="store_true", help="exige AAA (7:1 / 4.5:1) y Lc +15")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=cmd_pares)

    t = sub.add_parser("autoprueba", help="verifica las formulas contra valores de referencia")
    t.add_argument("--json", action="store_true")
    t.set_defaults(fn=cmd_autoprueba)
    return p


def main(argv=None):
    global _COLOR_ACTIVO
    _preparar_salida()
    parser = construir_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "fn", None):
        parser.print_help()
        return 0
    _COLOR_ACTIVO = (not getattr(args, "json", False)) and decidir_color(args.no_color)
    try:
        return args.fn(args)
    except ErrorUso as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
