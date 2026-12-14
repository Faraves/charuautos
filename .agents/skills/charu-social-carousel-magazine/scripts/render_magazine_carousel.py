#!/usr/bin/env python3
"""
Motor Reutilizable de Carruseles Editoriales v2.0 — @charuautopics
(Estilo 3 Pro: Acción Atmosférica / Editorial Magazine + Layouts Modulares de Alta Legibilidad)

Soporta ilimitadas láminas por vehículo (sin tope fijo), escala tipográfica móvil (>=20px),
logo oficial + nombre de marca en cabecera, detección multiplataforma Chrome/Chromium (Linux/Windows),
recorte automático de fondos sólidos para vistas ortográficas y rivales, y 8 layouts modulares:
  - cover_hero (y dual_cover retrocompatible)
  - spec_grid (grilla técnica 2x4 / 2x3 gigante + vehículo en la base)
  - dimensions_blueprint (perfil + frente + trasera con cotas SVG + capacidades)
  - feature_cards (tarjetas Glassmorphism grandes 2x2 o 1x3)
  - dual_compare_big (comparativa grande 2 columnas Cian vs Ámbar)
  - price_warranty_rivals (precio gigante + garantía + vehículo + 3 rivales foto+nombre)
  - verdict_clean (balance objetivo 2 tarjetas grandes)
  - cta_closing (cierre limpio de debate ¿LO COMPRARÍAS? + Comenta/Guarda/Comparte)
  - comp_table / single_table (retrocompatibilidad con configs v1)

Uso:
  python3 render_magazine_carousel.py <ruta_a_carousel_config.json> [--only 1,4,9]
"""

import base64
from collections import deque
import io
import json
import os
import shutil
import subprocess
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageOps

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS_CACHE_PATH = os.path.join(SKILL_DIR, "resources", "fonts_cache.css")


# ---------------------------------------------------------------------------
# Biblioteca de Íconos SVG Vectoriales (Trazo nítido 2.1px)
# ---------------------------------------------------------------------------
ICONS_SVG = {
    "tacho": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 14l4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/></svg>""",
    "engine": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10V7h10v3"/><path d="M9 7V4h6v3"/><path d="M4 11h2v6H4z"/><path d="M18 11h2v6h-2z"/><path d="M6 10h12v8a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1v-8z"/><path d="M2 13v2"/><path d="M22 12v4"/><path d="M10 14h4"/></svg>""",
    "power": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 14l4.5-4.5"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/><circle cx="12" cy="14" r="1.5" fill="currentColor"/><path d="M7 19h10"/></svg>""",
    "transmission": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="5" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="18" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="18" cy="19" r="2"/><path d="M6 7v10M12 7v10M18 7v5H6"/></svg>""",
    "torque": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3.5"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.08a1.65 1.65 0 0 0 .92-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.08a1.65 1.65 0 0 0 1.51.92H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>""",
    "fuel": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v15"/><path d="M3 20h13"/><path d="M7 7h5v4H7z"/><path d="M15 9h2a2 2 0 0 1 2 2v5a2 2 0 0 0 2 2v-8l-3-3"/></svg>""",
    "speed": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5"/><path d="M9 2h6"/><path d="M12 2v3"/></svg>""",
    "consumption": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/><path d="M9.5 14.5a3 3 0 0 0 4 0"/></svg>""",
    "brakes": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3.5"/><path d="M17.5 6.5a8.5 8.5 0 0 1 2.2 7.5"/><path d="M12 6.5v1M12 16.5v1M6.5 12h1"/></svg>""",
    "shield": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>""",
    "airbag": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="15" cy="6" r="2.2"/><circle cx="7.5" cy="10.5" r="4"/><path d="M13 11l3 3.5V20"/><path d="M16 14.5h4.5"/><path d="M10.5 18.5h5"/></svg>""",
    "camera": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>""",
    "screen": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/></svg>""",
    "wheel": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5"/><path d="M12 3v6.5M20.5 10l-6 1.5M17.5 19l-3.8-5M6.5 19l3.8-5M3.5 10l6 1.5"/></svg>""",
    "suspension": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3h8M8 21h8M12 3v3M12 18v3"/><path d="M8 7l8 2.5-8 2.5 8 2.5-8 2.5"/></svg>""",
    "trunk": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="7" width="16" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M9 11v5M15 11v5"/></svg>""",
    "weight": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 8h11l2.5 12H4L6.5 8z"/><path d="M9 8a3 3 0 1 1 6 0"/><text x="12" y="16.5" text-anchor="middle" font-size="6.5" font-weight="700" fill="currentColor" stroke="none" font-family="sans-serif">KG</text></svg>""",
    "passengers": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="3"/><path d="M6 20v-1.5A4.5 4.5 0 0 1 10.5 14h3A4.5 4.5 0 0 1 18 18.5V20"/><circle cx="5" cy="9" r="2"/><path d="M2 19v-1a3 3 0 0 1 2.5-2.95"/><circle cx="19" cy="9" r="2"/><path d="M22 19v-1a3 3 0 0 0-2.5-2.95"/></svg>""",
    "clearance": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 19h18"/><path d="M5 10h14"/><path d="M12 10v9"/><path d="M9 13l3-3 3 3"/><path d="M9 16l3 3 3-3"/></svg>""",
    "key": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="15" r="4"/><path d="M10.85 12.15L19 4"/><path d="M18 5l2 2"/><path d="M15 8l2 2"/></svg>""",
    "led": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12c0-4 3-7 7-7h2v14h-2c-4 0-7-3-7-7z"/><path d="M16 7h5M16 12h6M16 17h5"/></svg>""",
    "ac": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M2 12h20M4.93 4.93l14.14 14.14M19.07 4.93L4.93 19.07"/></svg>""",
    "audio": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>""",
    "seat": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18V7a2 2 0 0 1 2-2h1l2 9h6a2 2 0 0 1 2 2v2H7z"/><path d="M5 18h14"/><path d="M7 21h10"/></svg>""",
    "steering": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.2"/><path d="M3.5 11h6.3M14.2 11h6.3M12 14.2V21"/></svg>""",
    "star": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>""",
    "check": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="m8.5 12.2 2.4 2.4 4.8-5"/></svg>""",
    "alert": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>""",
    "comment": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>""",
    "save": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>""",
    "share": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>""",
}

# Logos vectoriales limpios de marcas automotrices (alta nitidez en cabecera)
BRAND_LOGOS_SVG = {
    "jetta": """
    <svg width="48" height="38" viewBox="0 0 120 96" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M12 18 L108 18 L92 66 C86 82 72 90 60 90 C48 90 34 82 28 66 Z" stroke="#FFFFFF" stroke-width="5.5" fill="rgba(255,255,255,0.06)"/>
      <path d="M36 30 L84 30 L74 58 C71 66 65 71 58 71 C51 71 45 66 42 58 L54 58 C56 61 62 61 64 56 L70 40 L36 40 Z" fill="#FFFFFF"/>
    </svg>
    """,
    "honda": """
    <svg width="46" height="38" viewBox="0 0 120 98" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="4" y="4" width="112" height="90" rx="22" stroke="#FFFFFF" stroke-width="6.5" fill="rgba(255,255,255,0.06)"/>
      <path d="M27 17 L40 17 L44 50 C45 55 49 58 60 58 C71 58 75 55 76 50 L80 17 L93 17 L86 81 L74 81 L72 68 C69 65 65 64 60 64 C55 64 51 65 48 68 L46 81 L34 81 Z" fill="#FFFFFF"/>
    </svg>
    """,
    "gwm": """
    <svg width="56" height="38" viewBox="0 0 150 96" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="4" y="8" width="142" height="80" rx="14" stroke="#FFFFFF" stroke-width="5.5" fill="rgba(255,255,255,0.06)"/>
      <text x="75" y="64" text-anchor="middle" font-family="'Oswald', sans-serif" font-weight="700" font-size="44" letter-spacing="4" fill="#FFFFFF">GWM</text>
    </svg>
    """,
    "haval": """
    <svg width="112" height="36" viewBox="0 0 220 70" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="3" y="4" width="214" height="62" rx="10" stroke="#FFFFFF" stroke-width="4.5" fill="rgba(255,255,255,0.06)"/>
      <text x="110" y="49" text-anchor="middle" font-family="'Oswald', sans-serif" font-weight="700" font-size="38" letter-spacing="9" fill="#FFFFFF">HAVAL</text>
    </svg>
    """,
    "gwm_haval": """
    <svg width="54" height="40" viewBox="0 0 120 96" fill="none" xmlns="http://www.w3.org/2000/svg">
      <ellipse cx="60" cy="48" rx="54" ry="42" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.06)"/>
      <path d="M60 15 L72 48 L60 80 L48 48 Z" fill="#FFFFFF"/>
      <path d="M36 52 L60 28 L84 52 L75 52 L60 37 L45 52 Z" fill="#FF9E2C"/>
    </svg>
    """,
    "toyota": """
    <svg width="58" height="40" viewBox="0 0 130 88" fill="none" xmlns="http://www.w3.org/2000/svg">
      <ellipse cx="65" cy="44" rx="56" ry="36" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.04)"/>
      <ellipse cx="65" cy="31" rx="35" ry="13" stroke="#FFFFFF" stroke-width="5.2"/>
      <ellipse cx="65" cy="44" rx="14" ry="34" stroke="#FFFFFF" stroke-width="5.2"/>
    </svg>
    """,
    "hyundai": """
    <svg width="60" height="36" viewBox="0 0 140 84" fill="none" xmlns="http://www.w3.org/2000/svg">
      <ellipse cx="70" cy="42" rx="62" ry="34" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.04)"/>
      <path d="M46 13 C40 31 35 51 30 70 L42 68 C45 55 48 48 53 45 C61 40 73 41 84 37 C89 35 93 29 97 15 L85 16 C82 28 79 33 74 35 C65 38 54 38 49 41 L57 12 Z" fill="#FFFFFF"/>
      <path d="M107 14 C101 33 96 52 91 71 L80 69 C83 56 86 48 90 42 C93 36 95 27 97 15 Z" fill="#FFFFFF"/>
    </svg>
    """,
    "chery": """
    <svg width="60" height="38" viewBox="0 0 140 86" fill="none" xmlns="http://www.w3.org/2000/svg">
      <ellipse cx="70" cy="43" rx="62" ry="34" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.04)"/>
      <path d="M22 63 C34 45 48 24 62 12 L78 12 C92 24 106 45 118 63 L103 63 C92 47 82 32 70 21 C58 32 48 47 37 63 Z" fill="#FFFFFF"/>
      <path d="M51 45 L89 45 L83 54 L57 54 Z" fill="#FFFFFF"/>
    </svg>
    """,
    "jetour": """
    <svg width="106" height="34" viewBox="0 0 220 68" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="3" y="4" width="214" height="60" rx="10" stroke="#FFFFFF" stroke-width="4.5" fill="rgba(255,255,255,0.06)"/>
      <text x="110" y="47" text-anchor="middle" font-family="'Oswald', sans-serif" font-weight="700" font-size="36" letter-spacing="8" fill="#FFFFFF">JETOUR</text>
    </svg>
    """,
    "volkswagen": """
    <svg width="44" height="44" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
      <circle cx="50" cy="50" r="44" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.04)"/>
      <path d="M24 22 L42 64 L50 47 L58 64 L76 22" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M18 38 L39 82 L50 58 L61 82 L82 38" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """,
    "mg": """
    <svg width="46" height="44" viewBox="0 0 104 100" fill="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="30,6 74,6 98,30 98,70 74,94 30,94 6,70 6,30" stroke="#FFFFFF" stroke-width="6" fill="rgba(255,255,255,0.05)"/>
      <text x="52" y="66" text-anchor="middle" font-family="'Oswald', sans-serif" font-weight="700" font-size="44" letter-spacing="2" fill="#FFFFFF">MG</text>
    </svg>
    """,
}


def get_icon_svg(name, size=44, color="#00F2FE"):
    raw = ICONS_SVG.get(name, ICONS_SVG["shield"])
    return raw.replace("<svg ", f'<svg width="{size}" height="{size}" style="color:{color}; flex-shrink:0;" ', 1)


def img_to_b64(pil_img, fmt="PNG", quality=93):
    buf = io.BytesIO()
    if fmt == "JPEG":
        pil_img.convert("RGB").save(buf, format="JPEG", quality=quality)
        mime = "image/jpeg"
    else:
        pil_img.save(buf, format="PNG")
        mime = "image/png"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode('utf-8')}"


def remove_solid_bg_cutout(src_path, mode="white", tol=36):
    """
    Elimina limpiamente un fondo sólido exterior (blanco o negro de estudio) mediante flood-fill
    conectado desde los bordes, preservando partes blancas/oscuras internas del vehículo.
    Retorna una PIL Image RGBA recortada al bounding box real del vehículo.
    """
    im = Image.open(src_path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    h, w, _ = arr.shape

    # Si ya tiene transparencia significativa en los bordes, respetarla
    border_alpha = np.concatenate([arr[0, :, 3], arr[-1, :, 3], arr[:, 0, 3], arr[:, -1, 3]])
    if np.mean(border_alpha < 200) > 0.35:
        bbox = im.getbbox()
        return im.crop(bbox) if bbox else im

    rgb = arr[:, :, :3].astype(np.int16)
    if mode == "white":
        # Color de fondo cercano a blanco neutro + sombras grises suaves del suelo en estudio
        dist = np.max(255 - rgb, axis=2)
        sat = np.max(rgb, axis=2) - np.min(rgb, axis=2)
        lum = np.min(rgb, axis=2)
        y_idx = np.arange(h)[:, None]
        # En el 30% inferior permitimos absorber sombras de suelo grises claras neutras
        floor_shadow = (y_idx >= int(h * 0.68)) & (lum >= 148) & (sat <= 18)
        is_bg_cand = ((dist <= tol) & (sat <= 28)) | floor_shadow
    else:
        dist = np.max(rgb, axis=2)
        is_bg_cand = dist <= tol

    visited = np.zeros((h, w), dtype=bool)
    q = deque()

    # Sembrar desde los 4 bordes
    for x in range(w):
        if is_bg_cand[0, x]:
            visited[0, x] = True
            q.append((0, x))
        if is_bg_cand[h - 1, x]:
            visited[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_bg_cand[y, 0] and not visited[y, 0]:
            visited[y, 0] = True
            q.append((y, 0))
        if is_bg_cand[y, w - 1] and not visited[y, w - 1]:
            visited[y, w - 1] = True
            q.append((y, w - 1))

    # Flood-fill BFS 4-conectado
    while q:
        cy, cx = q.popleft()
        if cy > 0 and not visited[cy - 1, cx] and is_bg_cand[cy - 1, cx]:
            visited[cy - 1, cx] = True
            q.append((cy - 1, cx))
        if cy + 1 < h and not visited[cy + 1, cx] and is_bg_cand[cy + 1, cx]:
            visited[cy + 1, cx] = True
            q.append((cy + 1, cx))
        if cx > 0 and not visited[cy, cx - 1] and is_bg_cand[cy, cx - 1]:
            visited[cy, cx - 1] = True
            q.append((cy, cx - 1))
        if cx + 1 < w and not visited[cy, cx + 1] and is_bg_cand[cy, cx + 1]:
            visited[cy, cx + 1] = True
            q.append((cy, cx + 1))

    # Crear máscara alfa con leve suavizado anti-halo
    alpha = np.where(visited, 0, 255).astype(np.uint8)
    alpha_img = Image.fromarray(alpha, mode="L")
    # Contraer 1px y suavizar suavemente para eliminar halo blanco en bordes
    alpha_eroded = alpha_img.filter(ImageFilter.MinFilter(3))
    alpha_soft = alpha_eroded.filter(ImageFilter.GaussianBlur(radius=0.8))

    out = arr.copy()
    out[:, :, 3] = np.array(alpha_soft, dtype=np.uint8)

    # Defringe sutil en píxeles semitransparentes del borde
    if mode == "white":
        edge = (out[:, :, 3] > 0) & (out[:, :, 3] < 235)
        out[edge, 0] = np.clip(out[edge, 0].astype(np.float32) * 0.72, 0, 255).astype(np.uint8)
        out[edge, 1] = np.clip(out[edge, 1].astype(np.float32) * 0.72, 0, 255).astype(np.uint8)
        out[edge, 2] = np.clip(out[edge, 2].astype(np.float32) * 0.72, 0, 255).astype(np.uint8)

    res = Image.fromarray(out, mode="RGBA")
    bbox = res.getbbox()
    return res.crop(bbox) if bbox else res


def load_cutout_b64(base_dir, path_rel, auto_cutout="white", tol=38):
    full_path = os.path.join(base_dir, path_rel)
    if auto_cutout in ("white", "black"):
        pil_im = remove_solid_bg_cutout(full_path, mode=auto_cutout, tol=tol)
    else:
        pil_im = Image.open(full_path).convert("RGBA")
        bbox = pil_im.getbbox()
        if bbox:
            pil_im = pil_im.crop(bbox)
    return img_to_b64(pil_im, "PNG")


def make_magazine_scene(
    src_path,
    crop_box=None,
    paste_y=250,
    paste_h=760,
    top_rgb=(12, 14, 18),
    bot_rgb=(9, 11, 15),
    top_blend_h=375,
    bot_blend_start=905,
    crop_centering=(0.5, 0.5),
    slide_idx=1,
    full_bleed=False,
):
    raw = Image.open(src_path).convert("RGB")
    if crop_box:
        raw = raw.crop(tuple(crop_box))

    eff_w, eff_h = raw.size
    if eff_w < 800 or eff_h < 500:
        print(
            f"[WARN Slide {slide_idx:02d}] Baja resolucion efectiva tras recorte ({eff_w}x{eff_h} px < 800x500 px) en '{os.path.basename(src_path)}'."
        )

    if full_bleed == "cover":
        # Escena continua de borde a borde (1080x1350) para paisajes puros o escenas nativas 4:5
        canvas = ImageOps.fit(
            raw,
            (1080, 1350),
            method=Image.Resampling.LANCZOS,
            centering=tuple(crop_centering),
        )
        arr = np.array(canvas, dtype=np.float32)
        t_col = np.array(top_rgb, dtype=np.float32)
        b_col = np.array(bot_rgb, dtype=np.float32)
        if top_blend_h > 0:
            for y in range(min(top_blend_h, 1350)):
                t = (y / float(top_blend_h)) ** 1.15
                arr[y, :, :] = arr[y, :, :] * (0.58 + 0.42 * t) + t_col * (0.42 * (1.0 - t))
        if bot_blend_start < 1350:
            span = float(max(1, 1350 - bot_blend_start))
            for y in range(max(0, bot_blend_start), 1350):
                t = ((y - bot_blend_start) / span) ** 1.1
                arr[y, :, :] = arr[y, :, :] * (1.0 - 0.65 * t) + b_col * (0.65 * t)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    if full_bleed is True:
        # Preserva el encuadre horizontal completo del vehículo y extiende el cielo/paisaje suavemente hasta y=0
        scaled = ImageOps.fit(
            raw,
            (1080, paste_h),
            method=Image.Resampling.LANCZOS,
            centering=tuple(crop_centering),
        )
        canvas = Image.new("RGB", (1080, 1350), tuple(top_rgb))
        if paste_y > 0:
            # Extensión atmosférica natural usando reflexión vertical suave de la franja superior
            sample_h = min(paste_h // 2, max(120, paste_y))
            top_band = scaled.crop((0, 0, 1080, sample_h)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            top_ext = top_band.resize((1080, paste_y), Image.Resampling.BICUBIC).filter(
                ImageFilter.GaussianBlur(radius=14)
            )
            canvas.paste(top_ext, (0, 0))
        canvas.paste(scaled, (0, paste_y))
        bot_y = paste_y + paste_h
        if bot_y < 1350:
            sample_bh = min(paste_h // 3, max(100, 1350 - bot_y))
            bot_band = scaled.crop((0, paste_h - sample_bh, 1080, paste_h)).transpose(
                Image.Transpose.FLIP_TOP_BOTTOM
            )
            bot_ext = bot_band.resize((1080, 1350 - bot_y), Image.Resampling.BICUBIC).filter(
                ImageFilter.GaussianBlur(radius=12)
            )
            canvas.paste(bot_ext, (0, bot_y))

        # Costura suavizada (crossfade de 64px en paste_y y en bot_y para eliminar cortes horizontales)
        arr = np.array(canvas, dtype=np.float32)
        blurred = np.array(
            canvas.filter(ImageFilter.GaussianBlur(radius=14)), dtype=np.float32
        )
        if paste_y > 0:
            seam_h = min(64, paste_y, paste_h // 4)
            for dy in range(-seam_h, seam_h):
                yy = paste_y + dy
                if 0 <= yy < 1350:
                    w_b = 1.0 - abs(dy) / float(seam_h)
                    arr[yy, :, :] = arr[yy, :, :] * (1.0 - 0.65 * w_b) + blurred[yy, :, :] * (0.65 * w_b)
        if bot_y < 1350:
            seam_bh = min(72, 1350 - bot_y, paste_h // 3)
            for dy in range(-seam_bh, seam_bh):
                yy = bot_y + dy
                if 0 <= yy < 1350:
                    w_b = 1.0 - abs(dy) / float(seam_bh)
                    arr[yy, :, :] = arr[yy, :, :] * (1.0 - 0.78 * w_b) + blurred[yy, :, :] * (0.78 * w_b)

        t_col = np.array(top_rgb, dtype=np.float32)
        b_col = np.array(bot_rgb, dtype=np.float32)
        if top_blend_h > 0:
            for y in range(min(top_blend_h, 1350)):
                t = (y / float(top_blend_h)) ** 1.15
                # Máximo 38% de velo oscuro arriba para dejar ver el cielo/paisaje hasta y=0
                arr[y, :, :] = arr[y, :, :] * (0.62 + 0.38 * t) + t_col * (0.38 * (1.0 - t))
        if bot_blend_start < 1350:
            span = float(max(1, 1350 - bot_blend_start))
            for y in range(max(0, bot_blend_start), 1350):
                t = ((y - bot_blend_start) / span) ** 1.1
                arr[y, :, :] = arr[y, :, :] * (1.0 - 0.65 * t) + b_col * (0.65 * t)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    # Bloqueo 1:1 con LANCZOS — nunca estirar
    scaled = ImageOps.fit(
        raw,
        (1080, paste_h),
        method=Image.Resampling.LANCZOS,
        centering=tuple(crop_centering),
    )

    canvas = Image.new("RGB", (1080, 1350), tuple(top_rgb))
    if paste_y > 0:
        top_strip = scaled.crop((0, 0, 1080, min(40, paste_h))).resize(
            (1080, paste_y), Image.Resampling.BICUBIC
        )
        canvas.paste(top_strip, (0, 0))
    canvas.paste(scaled, (0, paste_y))
    bot_y = paste_y + paste_h
    if bot_y < 1350:
        bot_strip = scaled.crop((0, max(0, paste_h - 45), 1080, paste_h)).resize(
            (1080, 1350 - bot_y), Image.Resampling.BICUBIC
        )
        canvas.paste(bot_strip, (0, bot_y))

    arr = np.array(canvas, dtype=np.float32)
    t_col = np.array(top_rgb, dtype=np.float32)
    b_col = np.array(bot_rgb, dtype=np.float32)

    if top_blend_h > 0:
        for y in range(min(top_blend_h, 1350)):
            t = (y / float(top_blend_h)) ** 1.25
            arr[y, :, :] = arr[y, :, :] * t + t_col * (1.0 - t)

    if bot_blend_start < 1350:
        span = float(max(1, 1350 - bot_blend_start))
        for y in range(max(0, bot_blend_start), 1350):
            t = ((y - bot_blend_start) / span) ** 1.1
            arr[y, :, :] = arr[y, :, :] * (1.0 - 0.82 * t) + b_col * (0.82 * t)

    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def get_common_css(font_css):
    return f"""
{font_css}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{
  width: 1080px; height: 1350px; overflow: hidden;
  font-family: 'Poppins', sans-serif; background: #0A0B0E; color: #F8FAFC;
  -webkit-font-smoothing: antialiased;
}}
.canvas {{ position: relative; width: 1080px; height: 1350px; overflow: hidden; background: #0A0B0E; }}
.bg-scene {{ position: absolute; inset: 0; width: 1080px; height: 1350px; object-fit: cover; z-index: 1; }}
.atmo-overlay {{
  position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(10,12,16,0.68) 0%, rgba(12,14,19,0.28) 24%, rgba(0,0,0,0.0) 48%, rgba(10,12,16,0.52) 74%, rgba(8,9,13,0.90) 100%);
  z-index: 2;
}}
.atmo-overlay.studio-dark {{
  background: linear-gradient(180deg, rgba(8,10,16,0.58) 0%, rgba(10,14,22,0.28) 34%, rgba(9,12,18,0.38) 70%, rgba(7,9,14,0.84) 100%);
}}
.atmo-overlay.rivals-scene {{
  background: linear-gradient(180deg, rgba(8,10,16,0.62) 0%, rgba(10,13,20,0.34) 36%, rgba(9,12,18,0.48) 68%, rgba(7,9,14,0.86) 100%);
}}
.atmo-overlay.spec-dark {{
  background: linear-gradient(180deg, rgba(8,10,16,0.58) 0%, rgba(10,12,18,0.34) 44%, rgba(0,0,0,0.04) 68%, rgba(8,10,14,0.16) 85%, rgba(7,9,13,0.88) 100%);
}}
.studio-floor-glow {{
  position: absolute; left: 0; right: 0; bottom: 85px; height: 240px; z-index: 3; pointer-events: none;
  background: radial-gradient(ellipse 75% 45% at 50% 60%, rgba(255,255,255,0.09) 0%, rgba(0,242,254,0.03) 45%, rgba(0,0,0,0) 75%);
}}

/* CALLOUTS TÉCNICOS SVG (RUEDAS / SUSPENSIÓN / DIFERENCIAS DE CARROCERÍA) */
.callouts-svg {{
  position: absolute; inset: 0; width: 1080px; height: 1350px; z-index: 23; pointer-events: none;
}}
.callout-tag {{
  position: absolute; z-index: 24;
  background: rgba(8, 12, 22, 0.80);
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1.5px solid rgba(255,255,255,0.22); border-left: 5.5px solid #00F2FE; border-radius: 14px;
  padding: 11px 20px; box-shadow: 0 12px 28px rgba(0,0,0,0.68);
  white-space: nowrap;
}}
.callout-tag.amber {{ border-left-color: #FF9E2C; }}
.callout-title {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 28px;
  color: #00F2FE; text-transform: uppercase; line-height: 1.04; letter-spacing: 0.9px;
}}
.callout-tag.amber .callout-title {{ color: #FF9E2C; }}
.callout-sub {{
  font-family: 'Poppins', sans-serif; font-weight: 600; font-size: 20px;
  color: #F8FAFC; line-height: 1.18; margin-top: 4px;
}}

/* HEADER UNIFICADO CON LOGO + NOMBRE DE MARCA (SEPARADOR VERTICAL COCKPIT, CERO "/") */
.header-bar {{
  position: absolute; top: 44px; left: 54px; right: 54px;
  display: flex; justify-content: space-between; align-items: center; z-index: 25;
}}
.brand-lockup {{
  display: flex; align-items: center; gap: 14px;
}}
.brand-slash {{
  width: 3px; height: 32px; background: linear-gradient(180deg, #FF9E2C 0%, rgba(255,158,44,0.35) 100%);
  border-radius: 2px;
}}
.brand-slash.cyan {{ background: linear-gradient(180deg, #00F2FE 0%, rgba(0,242,254,0.35) 100%); }}
.brand-name-stack {{ display: flex; flex-direction: column; justify-content: center; }}
.brand-text-logo {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 29px;
  letter-spacing: 3px; color: #FFFFFF; text-transform: uppercase; line-height: 1.0;
  text-shadow: 0 3px 12px rgba(0,0,0,0.75);
}}
.brand-sub-label {{
  font-family: 'Poppins', sans-serif; font-weight: 600; font-size: 12.5px;
  letter-spacing: 2.5px; color: #E2E8F0; text-transform: uppercase; margin-top: 2px;
  text-shadow: 0 2px 8px rgba(0,0,0,0.8);
}}
.mag-badge {{
  padding: 8px 20px; background: rgba(14, 18, 28, 0.52);
  backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
  border: 1.5px solid rgba(255, 158, 44, 0.65); border-radius: 30px;
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 18px;
  letter-spacing: 2px; color: #FF9E2C; text-transform: uppercase;
}}

/* TITULAR CENTRADO */
.mag-header-center {{
  position: absolute; top: 108px; left: 54px; right: 54px;
  text-align: center; z-index: 22;
}}
.mag-kicker {{
  font-size: 16.5px; font-weight: 600; letter-spacing: 3.5px;
  color: #FDE68A; text-transform: uppercase; margin-bottom: 6px;
  text-shadow: 0 3px 14px rgba(0,0,0,0.85);
}}
.mag-title {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 66px;
  line-height: 1.0; color: #FFFFFF; text-transform: uppercase;
  text-shadow: 0 8px 28px rgba(0,0,0,0.85);
}}
.mag-title span.amber {{ color: #FF9E2C; }}
.mag-title span.cyan {{ color: #00F2FE; }}
.title-accent-bar {{
  display: inline-block; width: 140px; height: 5px; margin-top: 10px;
  background: linear-gradient(90deg, #00F2FE 0%, #FF9E2C 100%);
  border-radius: 3px;
}}

.overlap-svg {{
  position: absolute; inset: 0; width: 1080px; height: 1350px;
  z-index: 5; pointer-events: none;
}}

/* FLOATING PILL MEJORADO (>=15px sub, 23px titulo) */
.floating-pill {{
  position: absolute; background: rgba(10, 14, 24, 0.56);
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1.5px solid rgba(253, 230, 138, 0.52); border-radius: 18px;
  padding: 13px 20px; display: flex; align-items: center; gap: 14px;
  z-index: 24; box-shadow: 0 14px 32px rgba(0,0,0,0.55);
}}
.fp-title {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 24px; color: #FDE68A; line-height: 1.08; letter-spacing: 0.5px; }}
.fp-sub {{ font-size: 15px; color: #E2E8F0; font-weight: 600; margin-top: 2px; }}

/* =========================================================================
   1. COVER HERO (PORTADA CON CIFRAS GRANDES >=20px + GLASS TRANSLÚCIDO)
   ========================================================================= */
.mag-dock {{
  position: absolute; left: 52px; right: 52px; bottom: 102px;
  background: rgba(10, 14, 24, 0.58);
  backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.22); border-radius: 24px;
  padding: 22px 26px; z-index: 22; box-shadow: 0 22px 48px rgba(0,0,0,0.65);
}}
.dual-hero-cards {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 14px; }}
.v-card {{ background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.18); border-radius: 18px; padding: 16px 20px; }}
.v-card.sinc {{ border-top: 4px solid #00F2FE; }}
.v-card.aut {{ border-top: 4px solid #FF9E2C; }}
.vc-tag {{ display: inline-block; font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 17px; letter-spacing: 1.5px; padding: 4px 12px; border-radius: 7px; margin-bottom: 8px; text-transform: uppercase; }}
.vc-tag.sinc {{ background: rgba(0,242,254,0.18); color: #00F2FE; }}
.vc-tag.aut {{ background: rgba(255,158,44,0.22); color: #FF9E2C; }}
.vc-price {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 48px; color: #FFFFFF; line-height: 1.02; }}
.vc-price span {{ font-family: 'Poppins', sans-serif; font-size: 16px; font-weight: 600; color: #CBD5E1; margin-left: 6px; }}
.vc-specs {{ margin-top: 10px; font-size: 19px; color: #F1F5F9; font-weight: 500; line-height: 1.38; }}
.vc-specs strong {{ color: #FFFFFF; font-weight: 700; }}
.summary-strip {{ display: flex; justify-content: space-between; align-items: center; padding-top: 12px; border-top: 1px solid rgba(255,255,255,0.16); font-size: 17.5px; color: #F1F5F9; font-weight: 600; }}
.summary-strip strong {{ color: #FDE68A; }}

/* =========================================================================
   2. SPEC GRID — ESTILO ORIGINAL "COCKPIT TELEMETRY" (CERO "/", SQUIRCLE + BARRA LATERAL)
   ========================================================================= */
.spec-grid-wrap {{
  position: absolute; top: 230px; left: 54px; right: 54px; z-index: 22;
  display: grid; grid-template-columns: 1fr 1fr; gap: 18px 22px;
}}
.sg-card {{
  display: flex; align-items: center; gap: 18px;
  background: rgba(10, 14, 24, 0.48);
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.20);
  border-left: 5px solid #00F2FE;
  border-radius: 18px;
  padding: 14px 18px 14px 16px;
  box-shadow: 0 14px 30px rgba(0,0,0,0.44);
}}
.sg-card.amber {{ border-left-color: #FF9E2C; }}
.sg-icon-badge {{
  width: 66px; height: 66px; flex-shrink: 0;
  border-radius: 16px;
  display: flex; align-items: center; justify-content: center;
  background: rgba(0, 242, 254, 0.13);
  border: 1.5px solid rgba(0, 242, 254, 0.40);
  box-shadow: inset 0 0 14px rgba(0, 242, 254, 0.16), 0 6px 14px rgba(0,0,0,0.30);
}}
.sg-icon-badge.amber {{
  background: rgba(255, 158, 44, 0.15);
  border-color: rgba(255, 158, 44, 0.45);
  box-shadow: inset 0 0 14px rgba(255, 158, 44, 0.18), 0 6px 14px rgba(0,0,0,0.30);
}}
.sg-text {{ display: flex; flex-direction: column; min-width: 0; }}
.sg-label {{
  font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16.5px;
  letter-spacing: 1.8px; color: #CBD5E1; text-transform: uppercase; line-height: 1.1;
  text-shadow: 0 2px 8px rgba(0,0,0,0.75);
}}
.sg-val {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 42px;
  color: #FFFFFF; line-height: 1.03; letter-spacing: 0.6px; margin-top: 2px;
  text-shadow: 0 4px 14px rgba(0,0,0,0.72);
}}
.sg-val.cyan {{ color: #00F2FE; }}
.sg-val.amber {{ color: #FF9E2C; }}
.sg-sub {{
  font-family: 'Poppins', sans-serif; font-weight: 600; font-size: 18.5px;
  color: #E2E8F0; line-height: 1.18; margin-top: 3px;
  text-shadow: 0 2px 8px rgba(0,0,0,0.75);
}}

/* =========================================================================
   3. DIMENSIONS BLUEPRINT (CÁPSULAS SEMI-TRANSPARENTES SEPARADAS SOBRE PAISAJE FULL-BLEED)
   ========================================================================= */
.dim-stage {{
  position: absolute; top: 230px; left: 52px; right: 52px; height: 742px; z-index: 20;
  display: flex; flex-direction: column; gap: 18px;
}}
.dim-capsule {{
  position: relative;
  background: rgba(9, 13, 22, 0.54);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border: 1.5px solid rgba(255, 255, 255, 0.22);
  border-top: 3.5px solid rgba(0, 242, 254, 0.78);
  border-radius: 24px;
  box-shadow: 0 18px 40px rgba(0,0,0,0.52);
  overflow: hidden;
}}
.dim-capsule.amber {{ border-top-color: rgba(255, 158, 44, 0.82); }}
.dim-capsule-glow {{
  position: absolute; left: 10%; right: 10%; bottom: 16px; height: 86px; z-index: 2; pointer-events: none;
  background: radial-gradient(ellipse 68% 55% at 50% 62%, rgba(255,255,255,0.14) 0%, rgba(0,242,254,0.06) 45%, rgba(0,0,0,0) 78%);
}}
.dim-capsule.amber .dim-capsule-glow {{
  background: radial-gradient(ellipse 68% 55% at 50% 62%, rgba(255,255,255,0.14) 0%, rgba(255,158,44,0.07) 45%, rgba(0,0,0,0) 78%);
}}
.dim-side-box {{
  position: relative; width: 100%; height: 386px;
}}
.dim-side-img {{
  position: absolute; left: 50%; top: 48%; transform: translate(-55%, -52%);
  max-width: 650px; max-height: 235px; object-fit: contain; z-index: 5;
  filter: drop-shadow(0 18px 22px rgba(0,0,0,0.85));
}}
.dim-ortho-row {{
  position: relative; display: grid; grid-template-columns: 1fr 1fr;
  gap: 18px; height: 334px;
}}
.dim-ortho-cell {{
  position: relative; height: 100%; display: flex; flex-direction: column;
  align-items: center; justify-content: center; padding: 16px 20px 14px;
}}
.dim-ortho-img {{
  max-width: 385px; max-height: 215px; object-fit: contain; z-index: 5;
  filter: drop-shadow(0 16px 20px rgba(0,0,0,0.85));
}}
.dim-ortho-caption {{
  margin-top: 12px; font-family: 'Oswald', sans-serif; font-weight: 700;
  font-size: 19px; letter-spacing: 2.2px; color: #E2E8F0; text-transform: uppercase;
  padding: 5px 18px; border-radius: 10px; background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.16); z-index: 8;
}}
.dim-svg-overlay {{
  position: absolute; inset: 0; width: 100%; height: 100%; z-index: 10; pointer-events: none;
}}
.dim-pill {{
  display: inline-flex; align-items: center; gap: 10px; white-space: nowrap;
  padding: 6px 18px; border-radius: 11px;
  font-family: 'Oswald', sans-serif; font-weight: 700;
  box-shadow: 0 8px 20px rgba(0,0,0,0.50);
}}
.dim-pill > span {{ display: inline-block; }}
.dim-pill.amber {{ background: #FF9E2C; color: #0A0B0E; }}
.dim-pill.cyan {{ background: #00F2FE; color: #0A0B0E; }}
.dim-pill.dark {{ background: rgba(10, 15, 28, 0.86); border: 1.5px solid #00F2FE; color: #FFFFFF; }}
.dim-pill-lbl {{ font-size: 17px; letter-spacing: 1px; opacity: 0.92; }}
.dim-pill-num {{ font-size: 28px; letter-spacing: 0.5px; }}

.cap-strip {{
  position: absolute; left: 52px; right: 52px; bottom: 106px; z-index: 22;
  display: grid; gap: 16px;
  background: rgba(9, 13, 22, 0.56);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border: 1.5px solid rgba(255,255,255,0.22); border-radius: 22px;
  padding: 16px 20px; box-shadow: 0 18px 40px rgba(0,0,0,0.55);
}}
.cap-item {{
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; gap: 6px; padding: 4px 8px;
  border-right: 1px solid rgba(255,255,255,0.14);
}}
.cap-item:last-child {{ border-right: none; }}
.cap-lbl {{
  font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16.5px;
  letter-spacing: 1.2px; color: #E2E8F0; text-transform: uppercase;
}}
.cap-val-pill {{
  margin-top: 2px; padding: 5px 18px; border-radius: 10px;
  background: rgba(255, 158, 44, 0.18); border: 1.5px solid #FF9E2C;
}}
.cap-val-pill.cyan {{ background: rgba(0, 242, 254, 0.15); border-color: #00F2FE; }}
.cap-val-pill span {{
  display: inline-block;
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 34px; color: #FFFFFF;
  line-height: 1.05;
}}
.cap-val-pill.cyan span {{ color: #00F2FE; }}
.cap-val-pill.amber-solid {{ background: #FF9E2C; border-color: #FF9E2C; }}
.cap-val-pill.amber-solid span {{ color: #0A0B0E; }}

/* =========================================================================
   4. FEATURE CARDS (TARJETAS GRANDES GLASSMORPHISM TRANSLÚCIDO 2x2 o 1x3)
   ========================================================================= */
.fc-dock {{
  position: absolute; left: 52px; right: 52px; bottom: 102px; z-index: 22;
}}
.fc-grid-2x2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
.fc-grid-3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; }}
.fc-card {{
  background: rgba(10, 14, 24, 0.54);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border: 1px solid rgba(255,255,255,0.22); border-top: 3.5px solid #00F2FE;
  border-radius: 20px; padding: 18px 20px;
  box-shadow: 0 16px 36px rgba(0,0,0,0.55);
  display: flex; flex-direction: column; gap: 8px;
}}
.fc-card.amber {{ border-top-color: #FF9E2C; }}
.fc-top {{ display: flex; align-items: center; gap: 12px; }}
.fc-title {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 27px;
  color: #FFFFFF; text-transform: uppercase; line-height: 1.08; letter-spacing: 0.4px;
  text-shadow: 0 2px 10px rgba(0,0,0,0.65);
}}
.fc-title.cyan {{ color: #00F2FE; }}
.fc-title.amber {{ color: #FF9E2C; }}
.fc-desc {{
  font-family: 'Poppins', sans-serif; font-weight: 500; font-size: 20px;
  color: #F1F5F9; line-height: 1.32;
  text-shadow: 0 2px 8px rgba(0,0,0,0.6);
}}
.fc-desc strong {{ color: #FFFFFF; font-weight: 700; }}

/* =========================================================================
   5. DUAL COMPARE BIG (COMPARATIVA GRANDE 2 COLUMNAS GLASS TRANSLÚCIDO)
   ========================================================================= */
.dc-dock {{
  position: absolute; left: 52px; right: 52px; bottom: 102px; z-index: 22;
  display: grid; grid-template-columns: 1fr 1fr; gap: 18px;
}}
.dc-col {{
  background: rgba(10, 14, 24, 0.56);
  backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255,255,255,0.22); border-radius: 22px;
  padding: 20px 22px; box-shadow: 0 18px 42px rgba(0,0,0,0.60);
}}
.dc-col.cyan {{ border-top: 4.5px solid #00F2FE; }}
.dc-col.amber {{ border-top: 4.5px solid #FF9E2C; }}
.dc-head {{
  display: flex; justify-content: space-between; align-items: baseline;
  padding-bottom: 12px; margin-bottom: 12px; border-bottom: 1px solid rgba(255,255,255,0.16);
}}
.dc-title {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 31px;
  text-transform: uppercase; line-height: 1.05;
}}
.dc-col.cyan .dc-title {{ color: #00F2FE; }}
.dc-col.amber .dc-title {{ color: #FF9E2C; }}
.dc-sub {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 22px; color: #FFFFFF; }}
.dc-list {{ display: flex; flex-direction: column; gap: 11px; }}
.dc-item {{
  display: flex; align-items: flex-start; gap: 11px;
  font-family: 'Poppins', sans-serif; font-weight: 500; font-size: 20.5px;
  color: #F1F5F9; line-height: 1.28; text-shadow: 0 2px 8px rgba(0,0,0,0.6);
}}
.dc-item strong {{ color: #FFFFFF; font-weight: 700; }}

/* =========================================================================
   6. PRICE + WARRANTY + RIVALS (GLASS TRANSLÚCIDO SOBRE PAISAJE DE VENEZUELA)
   ========================================================================= */
.pwr-top {{
  position: absolute; top: 232px; left: 52px; right: 52px; z-index: 22;
  display: grid; grid-template-columns: 1fr 1fr; gap: 20px;
}}
.pwr-box {{
  background: rgba(10, 14, 24, 0.50);
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.24); border-radius: 22px;
  padding: 16px 22px; box-shadow: 0 18px 36px rgba(0,0,0,0.48);
  display: flex; flex-direction: column; justify-content: center;
}}
.pwr-tag {{
  display: inline-flex; align-items: center; gap: 10px; align-self: flex-start;
  background: rgba(255,255,255,0.10); padding: 5px 15px; border-radius: 10px;
  border: 1px solid rgba(255,255,255,0.16); margin-bottom: 10px;
}}
.pwr-tag span {{
  font-family: 'Oswald', sans-serif; font-weight: 700;
  font-size: 19px; letter-spacing: 1.8px; color: #F8FAFC; text-transform: uppercase;
}}
.pwr-tag-slash {{
  width: 9px; height: 9px; background: #FF9E2C; border-radius: 50%;
  box-shadow: 0 0 10px rgba(255, 158, 44, 0.85); flex-shrink: 0;
}}
.pwr-tag-slash.cyan {{
  background: #00F2FE; box-shadow: 0 0 10px rgba(0, 242, 254, 0.85);
}}

.price-banner {{
  background: linear-gradient(90deg, #FF9E2C 0%, #FFB75E 100%);
  padding: 8px 22px; border-radius: 14px;
  display: inline-block; align-self: flex-start;
  box-shadow: 0 10px 26px rgba(255, 158, 44, 0.35);
}}
.price-banner span {{
  display: inline-block; white-space: nowrap;
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 54px;
  color: #0A0B0E; line-height: 1.02; letter-spacing: 0.5px;
}}
.price-note {{
  margin-top: 10px; font-family: 'Poppins', sans-serif; font-weight: 600;
  font-size: 18.5px; color: #F1F5F9; line-height: 1.28; text-shadow: 0 2px 8px rgba(0,0,0,0.7);
}}
.price-note strong {{ color: #00F2FE; }}

.warranty-row {{ display: flex; align-items: center; gap: 16px; }}
.warranty-big {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 44px;
  color: #FFFFFF; line-height: 1.0; text-transform: uppercase;
  text-shadow: 0 4px 14px rgba(0,0,0,0.75);
}}
.warranty-big span {{ color: #00F2FE; display: block; font-size: 46px; }}
.warranty-sub {{
  margin-top: 8px; font-family: 'Poppins', sans-serif; font-weight: 600;
  font-size: 18.5px; color: #E2E8F0; line-height: 1.28; text-shadow: 0 2px 8px rgba(0,0,0,0.7);
}}

.pwr-bottom {{
  position: absolute; top: 492px; left: 52px; right: 52px; bottom: 102px; z-index: 22;
  display: flex; flex-direction: column; justify-content: space-between; align-items: center; gap: 12px;
}}
.pwr-hero-wrap {{
  position: relative; width: 100%; flex: 1; display: flex; flex-direction: column;
  align-items: center; justify-content: center; min-height: 0;
}}
.pwr-hero-img {{
  max-width: 720px; max-height: 365px; object-fit: contain;
  filter: drop-shadow(0 24px 26px rgba(0,0,0,0.92));
}}
.pwr-hero-label {{
  margin-top: 6px; font-family: 'Oswald', sans-serif; font-weight: 700;
  font-size: 25px; letter-spacing: 3px; color: #FDE68A; text-transform: uppercase;
  padding: 4px 22px; border-radius: 12px;
  background: rgba(9, 13, 22, 0.52); backdrop-filter: blur(10px);
  border: 1px solid rgba(253, 230, 138, 0.35);
  text-shadow: 0 3px 12px rgba(0,0,0,0.95);
}}
.rivals-panel {{
  width: 100%; flex-shrink: 0;
  display: flex; flex-direction: column; gap: 12px;
  background: rgba(10, 14, 24, 0.54);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border: 1px solid rgba(255,255,255,0.24); border-top: 3.5px solid #00F2FE;
  border-radius: 22px; padding: 14px 20px 16px;
  box-shadow: 0 18px 36px rgba(0,0,0,0.52);
}}
.rivals-heading {{
  display: flex; align-items: center; justify-content: center; gap: 10px;
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 22px;
  letter-spacing: 2.2px; color: #FFFFFF; text-transform: uppercase;
  padding-bottom: 8px; border-bottom: 1px solid rgba(255,255,255,0.14);
}}
.rivals-grid {{
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; align-items: end;
}}
.rival-row {{
  display: flex; flex-direction: column; align-items: center; text-align: center; gap: 6px;
  padding: 6px 10px 4px;
  border-right: 1px solid rgba(255,255,255,0.12);
}}
.rival-row:last-child {{ border-right: none; }}
.rival-img {{
  width: 240px; height: 120px; object-fit: contain; flex-shrink: 0;
  filter: drop-shadow(0 12px 14px rgba(0,0,0,0.80));
}}
.rival-slash {{ display: none; }}
.rival-name {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 24px;
  color: #FFFFFF; line-height: 1.06; text-transform: uppercase;
}}
.rival-brand {{
  font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 14.5px;
  color: #00F2FE; text-transform: uppercase; letter-spacing: 1.4px;
}}

/* =========================================================================
   7. CTA CLOSING (SLIDE FINAL DE DEBATE EN DARK MAGAZINE COCKPIT)
   ========================================================================= */
.cta-bottom {{
  position: absolute; left: 54px; right: 54px; bottom: 112px; z-index: 22;
  text-align: center;
}}
.cta-mega-q {{
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 88px;
  line-height: 0.98; text-transform: uppercase; color: #FFFFFF;
  text-shadow: 0 14px 36px rgba(0,0,0,0.8);
}}
.cta-mega-q span.amber {{ color: #FF9E2C; }}
.cta-mega-q span.cyan {{ color: #00F2FE; }}
.cta-prompt-box {{
  margin: 18px auto 26px; max-width: 860px;
  display: inline-flex; align-items: center; gap: 16px;
  background: rgba(12, 16, 25, 0.64); backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.20); border-left: 5px solid #00F2FE;
  border-radius: 18px; padding: 16px 26px; text-align: left;
}}
.cta-prompt-slash {{ display: none; }}
.cta-prompt-text {{
  font-family: 'Poppins', sans-serif; font-weight: 600; font-size: 25px;
  color: #F8FAFC; line-height: 1.3;
}}
.cta-actions-row {{
  display: flex; justify-content: center; align-items: center; gap: 46px;
}}
.cta-act {{
  display: flex; align-items: center; gap: 12px;
  font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 24px;
  letter-spacing: 2px; color: #FFFFFF; text-transform: uppercase;
}}
.cta-act-sep {{
  width: 2px; height: 24px; background: rgba(255,255,255,0.24); border-radius: 2px;
}}

/* =========================================================================
   RETROCOMPATIBILIDAD V1 (comp_table / single_table con letra mejorada >=20px)
   ========================================================================= */
.dock-header {{
  display: grid; grid-template-columns: 245px 1fr 1fr; align-items: center;
  padding-bottom: 11px; border-bottom: 1px solid rgba(255,255,255,0.14); margin-bottom: 8px;
}}
.dock-header-single {{
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 11px; border-bottom: 1px solid rgba(255,255,255,0.14); margin-bottom: 8px;
}}
.dh-label {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 20px; letter-spacing: 1.5px; color: #94A3B8; text-transform: uppercase; }}
.dh-col {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 23px; text-align: center; padding: 6px 14px; border-radius: 10px; }}
.dh-col.sinc {{ background: rgba(0, 242, 254, 0.15); color: #00F2FE; margin-right: 8px; }}
.dh-col.aut {{ background: rgba(255, 138, 0, 0.18); color: #FF9E2C; margin-left: 8px; }}
.comp-row {{
  display: grid; grid-template-columns: 245px 1fr 1fr; align-items: center;
  padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.08);
}}
.single-row {{
  display: grid; grid-template-columns: 280px 1fr; align-items: center;
  padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.08);
}}
.comp-row:last-child, .single-row:last-child {{ border-bottom: none; padding-bottom: 2px; }}
.cr-name {{ font-size: 17px; font-weight: 700; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.5px; }}
.cr-val {{ font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 19.5px; color: #FFFFFF; text-align: center; }}
.single-row .cr-val {{ text-align: right; }}
.cr-val.cyan-big {{ color: #00F2FE; font-family: 'Oswald', sans-serif; font-size: 26px; }}
.cr-val.amber-big {{ color: #FF9E2C; font-family: 'Oswald', sans-serif; font-size: 26px; }}
.decision-banner {{ margin-top: 10px; padding-top: 11px; border-top: 1px solid rgba(255,255,255,0.14); font-size: 18px; line-height: 1.38; color: #E2E8F0; text-align: center; }}
.decision-banner strong.cyan {{ color: #00F2FE; }}
.decision-banner strong.amber {{ color: #FF9E2C; }}

/* FOOTER EDITORIAL ÚNICO (@charuautopics) */
.charu-footer {{
  position: absolute; left: 52px; right: 52px; bottom: 32px; height: 56px;
  display: flex; align-items: center; justify-content: space-between; padding: 0 26px;
  background: rgba(8, 12, 20, 0.84); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.16); border-radius: 28px; z-index: 30;
}}
.footer-left {{ display: flex; align-items: center; gap: 12px; font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 20px; color: #F8FAFC; letter-spacing: 0.5px; }}
.footer-cta {{ font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 18px; letter-spacing: 1.6px; color: #00F2FE; text-transform: uppercase; }}
"""


def build_brand_header(cfg, base_dir):
    brand_name = cfg.get("brand_name", "CHARU")
    brand_sub = cfg.get("brand_sub", "")
    slash_cls = "brand-slash cyan" if cfg.get("brand_accent") == "cyan" else "brand-slash"

    logo_markup = ""
    logo_rel = cfg.get("brand_logo_path")
    brand_key = (cfg.get("brand_logo_key") or "").lower().strip()
    if logo_rel and os.path.exists(os.path.join(base_dir, logo_rel)):
        logo_pil = Image.open(os.path.join(base_dir, logo_rel)).convert("RGBA")
        logo_b64 = img_to_b64(logo_pil, "PNG")
        inv = "filter: brightness(0) invert(1);" if cfg.get("invert_logo", False) else ""
        logo_markup = f'<img src="{logo_b64}" style="height: 38px; width: auto; object-fit: contain; {inv}" alt="Logo" />'
    elif brand_key in BRAND_LOGOS_SVG:
        logo_markup = BRAND_LOGOS_SVG[brand_key]

    sub_html = f'<div class="brand-sub-label">{brand_sub}</div>' if brand_sub else ""
    if logo_markup:
        return f"""
        <div class="brand-lockup">
          {logo_markup}
          <div class="{slash_cls}"></div>
          <div class="brand-name-stack">
            <div class="brand-text-logo">{brand_name}</div>
            {sub_html}
          </div>
        </div>
        """
    return f"""
    <div class="brand-lockup">
      <div class="brand-name-stack">
        <div class="brand-text-logo">{brand_name}</div>
        {sub_html}
      </div>
    </div>
    """


def build_overlap_svg(slide_cfg, idx):
    ov = slide_cfg.get("overlap_text")
    if not ov:
        return ""
    text_str = ov.get("text", "")
    font_sz = ov.get("font_size", 195)
    y_pos = ov.get("y", 450)
    mask_path = ov.get(
        "mask_path",
        "M 180,680 L 210,500 L 380,420 L 700,420 L 860,510 L 900,680 Z",
    )
    grad_end = ov.get("grad_color", "#FDE68A")
    return f"""
    <svg class="overlap-svg" viewBox="0 0 1080 1350">
      <defs>
        <linearGradient id="g_{idx}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="{grad_end}" stop-opacity="0.06"/>
        </linearGradient>
        <mask id="m_{idx}">
          <rect x="0" y="0" width="1080" height="1350" fill="white"/>
          <path d="{mask_path}" fill="black"/>
        </mask>
      </defs>
      <text x="540" y="{y_pos}" text-anchor="middle" font-family="'Oswald', sans-serif" font-weight="700" font-size="{font_sz}" letter-spacing="5" fill="url(#g_{idx})" mask="url(#m_{idx})">{text_str}</text>
    </svg>
    """


def build_floating_pill(slide_cfg):
    fp = slide_cfg.get("floating_pill")
    if not fp:
        return ""
    pos_style = fp.get("style", "top: 295px; right: 54px;")
    icon_type = fp.get("icon", "shield")
    if icon_type in ICONS_SVG:
        icon_markup = get_icon_svg(icon_type, size=36, color=fp.get("metric_color", "#FDE68A"))
    else:
        icon_markup = f'<div style="font-family:\'Oswald\',sans-serif; font-size:32px; font-weight:700; color:{fp.get("metric_color", "#00F2FE")};">{fp.get("metric_text", "")}</div>'
    return f"""
    <div class="floating-pill" style="{pos_style}">
      {icon_markup}
      <div>
        <div class="fp-title">{fp.get("title", "")}</div>
        <div class="fp-sub">{fp.get("sub", "")}</div>
      </div>
    </div>
    """


def build_callouts_html(slide_cfg):
    callouts = slide_cfg.get("callouts")
    if not callouts:
        return ""
    svg_parts = []
    tags_parts = []
    for c in callouts:
        tx = c["target_x"]
        ty = c["target_y"]
        lx = c["label_x"]
        ly = c["label_y"]
        accent = c.get("accent", "cyan")
        col = "#FF9E2C" if accent == "amber" else "#00F2FE"
        ring_r = c.get("ring_r", 34)
        ax = c.get("anchor_x", lx + 80)
        ay = c.get("anchor_y", ly + 42)
        # Codo técnico limpio (polyline ortogonal + diagonal con halo oscuro de contraste)
        elbow_x = ax + (tx - ax) * 0.35
        pts = f"{ax},{ay} {elbow_x:.1f},{ay} {tx},{ty}"
        if not c.get("no_line"):
            svg_parts.append(
                f'<polyline points="{pts}" fill="none" stroke="rgba(0,0,0,0.72)" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="{tx}" cy="{ty}" r="{ring_r}" fill="rgba(0,0,0,0.14)" stroke="{col}" stroke-width="3.4" stroke-dasharray="10,6"/>'
                f'<circle cx="{tx}" cy="{ty}" r="11" fill="rgba(0,0,0,0.75)"/>'
                f'<circle cx="{tx}" cy="{ty}" r="7.5" fill="{col}" stroke="#FFFFFF" stroke-width="2.2"/>'
            )
        cls = "callout-tag amber" if accent == "amber" else "callout-tag"
        sub_h = f'<div class="callout-sub">{c["sub"]}</div>' if c.get("sub") else ""
        tags_parts.append(
            f'<div class="{cls}" style="left:{lx}px; top:{ly}px;">'
            f'<div class="callout-title">{c["title"]}</div>{sub_h}</div>'
        )
    return f'<svg class="callouts-svg" viewBox="0 0 1080 1350">{"".join(svg_parts)}</svg>{"".join(tags_parts)}'


def build_slide_html(slide_cfg, brand_html, common_css, idx, total_slides, base_dir):
    dock_type = slide_cfg.get("dock_type", "feature_cards")
    badge = slide_cfg.get("badge", f"{idx:02d} / {total_slides:02d} • FICHA EDITORIAL")
    kicker = slide_cfg.get("kicker", "")
    title_html = slide_cfg.get("title_html", "")
    cta = slide_cfg.get("cta", "DESLIZA PARA MÁS DETALLES ➔")

    # Determinar fondo y overlay según layout
    bg_markup = ""
    if slide_cfg.get("_bg_b64"):
        bg_opacity = slide_cfg.get("bg_opacity", 1.0)
        bg_markup = f'<img class="bg-scene" src="{slide_cfg["_bg_b64"]}" style="opacity:{bg_opacity};" alt="Slide {idx}" />'

    overlay_cls = "atmo-overlay"
    if dock_type == "dimensions_blueprint":
        overlay_cls = "atmo-overlay studio-dark"
    elif dock_type == "price_warranty_rivals":
        overlay_cls = "atmo-overlay rivals-scene"
    elif dock_type == "spec_grid":
        overlay_cls = "atmo-overlay spec-dark"

    show_floor = dock_type in ("dimensions_blueprint", "price_warranty_rivals")
    floor_html = '<div class="studio-floor-glow"></div>' if show_floor else ""

    overlap_html = build_overlap_svg(slide_cfg, idx)
    pill_html = build_floating_pill(slide_cfg)
    callouts_html = build_callouts_html(slide_cfg)
    accent_bar = '<div class="title-accent-bar"></div>' if slide_cfg.get("title_accent_bar") else ""

    body_content = ""

    # -----------------------------------------------------------------------
    # LAYOUT 1: COVER HERO / DUAL COVER
    # -----------------------------------------------------------------------
    if dock_type in ("cover_hero", "dual_cover"):
        c1 = slide_cfg["card_left"]
        c2 = slide_cfg.get("card_right")
        strip_left = slide_cfg.get("strip_left", "")
        strip_right = slide_cfg.get("strip_right", "")
        if c2:
            cards_html = f"""
            <div class="dual-hero-cards">
              <div class="v-card sinc">
                <div class="vc-tag sinc">{c1["tag"]}</div>
                <div class="vc-price">{c1["price"]} <span>{c1.get("price_sub", "")}</span></div>
                <div class="vc-specs">{c1["specs_html"]}</div>
              </div>
              <div class="v-card aut">
                <div class="vc-tag aut">{c2["tag"]}</div>
                <div class="vc-price">{c2["price"]} <span>{c2.get("price_sub", "")}</span></div>
                <div class="vc-specs">{c2["specs_html"]}</div>
              </div>
            </div>
            """
        else:
            cards_html = f"""
            <div style="margin-bottom:14px;">
              <div class="v-card aut">
                <div class="vc-tag aut">{c1["tag"]}</div>
                <div class="vc-price">{c1["price"]} <span>{c1.get("price_sub", "")}</span></div>
                <div class="vc-specs">{c1["specs_html"]}</div>
              </div>
            </div>
            """
        body_content = f"""
        <div class="mag-dock">
          {cards_html}
          <div class="summary-strip">
            <span>{strip_left}</span>
            <span>{strip_right}</span>
          </div>
        </div>
        """

    # -----------------------------------------------------------------------
    # LAYOUT 2: SPEC GRID — ESTILO ORIGINAL "COCKPIT TELEMETRY" (CERO "/")
    # -----------------------------------------------------------------------
    elif dock_type == "spec_grid":
        specs_html = ""
        for i, item in enumerate(slide_cfg.get("specs", [])):
            accent = item.get("accent", "cyan" if i % 2 == 0 else "amber")
            icon_col = "#00F2FE" if accent == "cyan" else "#FF9E2C"
            card_cls = "sg-card amber" if accent == "amber" else "sg-card"
            badge_cls = "sg-icon-badge amber" if accent == "amber" else "sg-icon-badge"
            val_cls = f"sg-val {item.get('val_color', '')}".strip()
            icon_svg = get_icon_svg(item.get("icon", "engine"), size=38, color=icon_col)
            sub_html = f'<div class="sg-sub">{item["sub"]}</div>' if item.get("sub") else ""
            specs_html += f"""
            <div class="{card_cls}">
              <div class="{badge_cls}">{icon_svg}</div>
              <div class="sg-text">
                <div class="sg-label">{item["label"]}</div>
                <div class="{val_cls}">{item["value"]}</div>
                {sub_html}
              </div>
            </div>
            """
        top_offset = slide_cfg.get("grid_top", 235)
        body_content = f'<div class="spec-grid-wrap" style="top:{top_offset}px;">{specs_html}</div>'

    # -----------------------------------------------------------------------
    # LAYOUT 3: DIMENSIONS BLUEPRINT (CÁPSULAS SEMI-TRANSPARENTES SEPARADAS + PISO DE LUZ)
    # -----------------------------------------------------------------------
    elif dock_type == "dimensions_blueprint":
        d = slide_cfg["dimensions"]
        cut_mode = d.get("auto_cutout", "white")
        cut_tol = d.get("cutout_tol", 38)

        # Capacidades inferiores (3 o 4 bloques)
        caps = slide_cfg.get("capacities", [])
        cap_cols = f"grid-template-columns: repeat({len(caps)}, 1fr);"
        cap_html = ""
        for ci, c in enumerate(caps):
            accent = c.get("accent", "amber" if ci % 2 == 0 else "cyan")
            icon_col = "#00F2FE" if accent == "cyan" else "#FF9E2C"
            pill_cls = "cap-val-pill cyan" if accent == "cyan" else "cap-val-pill amber-solid"
            cap_html += f"""
            <div class="cap-item">
              {get_icon_svg(c.get("icon", "trunk"), size=42, color=icon_col)}
              <div class="cap-lbl">{c["label"]}</div>
              <div class="{pill_cls}"><span>{c["value"]}</span></div>
            </div>
            """

        if d.get("layout_mode") == "hero_single":
            hero_b64 = load_cutout_b64(base_dir, d["hero_image"], auto_cutout=cut_mode, tol=cut_tol)
            clearance_box = ""
            if d.get("clearance"):
                clearance_box = f"""
                <div style="position:absolute; left:28px; top:24px; z-index:12;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:17px; letter-spacing:1.5px; color:#CBD5E1; margin-bottom:5px;">DESPEJE AL SUELO</div>
                  <div class="dim-pill cyan" style="padding:5px 18px;"><span class="dim-pill-num" style="font-size:30px;">{d["clearance"]}</span></div>
                </div>
                """
            body_content = f"""
            <div class="dim-stage">
              <div class="dim-capsule" style="height:562px; display:flex; align-items:center; justify-content:center;">
                <div class="dim-capsule-glow" style="bottom:48px; height:110px;"></div>
                <img src="{hero_b64}" style="max-width:750px; max-height:330px; object-fit:contain; margin-top:70px; filter:drop-shadow(0 28px 28px rgba(0,0,0,0.88)); z-index:5;" alt="Dimensiones" />
                <svg class="dim-svg-overlay" viewBox="0 0 976 562">
                  <!-- Cota Largo inferior -->
                  <line x1="100" y1="516" x2="848" y2="516" stroke="#FF9E2C" stroke-width="2.6"/>
                  <line x1="100" y1="450" x2="100" y2="528" stroke="rgba(255,158,44,0.7)" stroke-width="2" stroke-dasharray="5,4"/>
                  <line x1="848" y1="450" x2="848" y2="528" stroke="rgba(255,158,44,0.7)" stroke-width="2" stroke-dasharray="5,4"/>
                  <polygon points="100,516 116,509 116,523" fill="#FF9E2C"/>
                  <polygon points="848,516 832,509 832,523" fill="#FF9E2C"/>
                  <!-- Cota Alto derecha -->
                  <line x1="904" y1="145" x2="904" y2="482" stroke="#FF9E2C" stroke-width="2.5"/>
                  <line x1="725" y1="145" x2="914" y2="145" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
                  <line x1="815" y1="482" x2="914" y2="482" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
                  <polygon points="904,145 897,161 911,161" fill="#FF9E2C"/>
                  <polygon points="904,482 897,466 911,466" fill="#FF9E2C"/>
                </svg>
                {clearance_box}
                <div style="position:absolute; left:50%; top:22px; transform:translateX(-50%); text-align:center; z-index:12;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:17px; letter-spacing:1.5px; color:#CBD5E1; margin-bottom:5px;">DISTANCIA ENTRE EJES</div>
                  <div class="dim-pill dark" style="padding:5px 22px;"><span class="dim-pill-num" style="font-size:32px; color:#00F2FE;">{d["wheelbase"]}</span></div>
                </div>
                <div style="position:absolute; right:28px; top:24px; text-align:right; z-index:12;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:17px; letter-spacing:1.5px; color:#CBD5E1; margin-bottom:5px;">ALTO TOTAL</div>
                  <div class="dim-pill amber" style="padding:5px 18px;"><span class="dim-pill-num" style="font-size:30px;">{d["height"]}</span></div>
                </div>
              </div>

              <div class="dim-capsule amber" style="height:142px; display:flex; align-items:center; justify-content:space-evenly; padding:0 28px;">
                <div style="display:flex; align-items:center; gap:18px;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:22px; letter-spacing:1.8px; color:#E2E8F0;">LARGO TOTAL</div>
                  <div class="dim-pill amber" style="padding:7px 24px;"><span class="dim-pill-num" style="font-size:36px;">{d["length"]}</span></div>
                </div>
                <div style="width:2px; height:58px; background:rgba(255,255,255,0.18);"></div>
                <div style="display:flex; align-items:center; gap:18px;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:22px; letter-spacing:1.8px; color:#E2E8F0;">ANCHO TOTAL</div>
                  <div class="dim-pill cyan" style="padding:7px 24px;"><span class="dim-pill-num" style="font-size:36px;">{d["width"]}</span></div>
                </div>
              </div>
            </div>
            <div class="cap-strip" style="{cap_cols}">
              {cap_html}
            </div>
            """
        else:
            side_b64 = load_cutout_b64(base_dir, d["side_image"], auto_cutout=cut_mode, tol=cut_tol)
            front_b64 = load_cutout_b64(base_dir, d["front_image"], auto_cutout=cut_mode, tol=cut_tol)
            rear_b64 = (
                load_cutout_b64(base_dir, d["rear_image"], auto_cutout=cut_mode, tol=cut_tol)
                if d.get("rear_image")
                else None
            )

            clearance_html = ""
            if d.get("clearance"):
                clearance_html = f"""
                <div style="position:absolute; left:18px; top:135px; text-align:center; z-index:12;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:17px; letter-spacing:1.4px; color:#CBD5E1; margin-bottom:4px;">DESPEJE</div>
                  <div class="dim-pill cyan" style="padding:5px 14px;"><span class="dim-pill-num" style="font-size:24px;">{d["clearance"]}</span></div>
                </div>
                """

            side_svg = """
            <svg class="dim-svg-overlay" viewBox="0 0 976 386">
              <line x1="130" y1="342" x2="738" y2="342" stroke="#FF9E2C" stroke-width="2.5"/>
              <line x1="130" y1="238" x2="130" y2="354" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
              <line x1="738" y1="238" x2="738" y2="354" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
              <polygon points="130,342 144,336 144,348" fill="#FF9E2C"/>
              <polygon points="738,342 724,336 724,348" fill="#FF9E2C"/>
              <line x1="242" y1="288" x2="626" y2="288" stroke="#00F2FE" stroke-width="2.2"/>
              <line x1="242" y1="248" x2="242" y2="296" stroke="#00F2FE" stroke-width="2"/>
              <line x1="626" y1="248" x2="626" y2="296" stroke="#00F2FE" stroke-width="2"/>
              <polygon points="242,288 254,283 254,293" fill="#00F2FE"/>
              <polygon points="626,288 614,283 614,293" fill="#00F2FE"/>
              <line x1="784" y1="62" x2="784" y2="262" stroke="#FF9E2C" stroke-width="2.5"/>
              <line x1="635" y1="62" x2="794" y2="62" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
              <line x1="700" y1="262" x2="794" y2="262" stroke="rgba(255,158,44,0.65)" stroke-width="1.8" stroke-dasharray="5,4"/>
              <polygon points="784,62 778,76 790,76" fill="#FF9E2C"/>
              <polygon points="784,262 778,248 790,248" fill="#FF9E2C"/>
            </svg>
            """

            rear_cell = ""
            if rear_b64:
                rear_cell = f"""
                <div class="dim-capsule amber dim-ortho-cell">
                  <div class="dim-capsule-glow"></div>
                  <img class="dim-ortho-img" src="{rear_b64}" alt="Vista Trasera" />
                  <div class="dim-ortho-caption">VISTA TRASERA</div>
                </div>
                """

            body_content = f"""
            <div class="dim-stage">
              <div class="dim-capsule dim-side-box">
                <div class="dim-capsule-glow" style="bottom:86px; height:82px;"></div>
                <img class="dim-side-img" src="{side_b64}" alt="Perfil Lateral" />
                {side_svg}
                {clearance_html}
                <div style="position:absolute; left:50%; top:264px; transform:translateX(-60%); z-index:12;">
                  <div class="dim-pill dark" style="padding:4px 16px;">
                    <span class="dim-pill-lbl">ENTRE EJES</span>
                    <span class="dim-pill-num" style="color:#00F2FE;">{d["wheelbase"]}</span>
                  </div>
                </div>
                <div style="position:absolute; left:50%; top:318px; transform:translateX(-60%); z-index:12;">
                  <div class="dim-pill amber" style="padding:5px 20px;">
                    <span class="dim-pill-lbl">LARGO</span>
                    <span class="dim-pill-num">{d["length"]}</span>
                  </div>
                </div>
                <div style="position:absolute; right:22px; top:122px; text-align:center; z-index:12;">
                  <div style="font-family:'Oswald',sans-serif; font-weight:700; font-size:18px; letter-spacing:1.5px; color:#E2E8F0; margin-bottom:4px;">ALTO</div>
                  <div class="dim-pill amber" style="padding:5px 15px;"><span class="dim-pill-num">{d["height"]}</span></div>
                </div>
              </div>

              <div class="dim-ortho-row">
                <div class="dim-capsule dim-ortho-cell">
                  <div class="dim-capsule-glow"></div>
                  <img class="dim-ortho-img" src="{front_b64}" alt="Vista Frontal" />
                  <div style="width:295px; height:2px; background:#00F2FE; margin-top:8px; position:relative; z-index:8;">
                    <div style="position:absolute; left:0; top:-5px; width:2px; height:12px; background:#00F2FE;"></div>
                    <div style="position:absolute; right:0; top:-5px; width:2px; height:12px; background:#00F2FE;"></div>
                  </div>
                  <div style="margin-top:8px; z-index:8;">
                    <div class="dim-pill cyan" style="padding:4px 18px;">
                      <span class="dim-pill-lbl">ANCHO</span>
                      <span class="dim-pill-num">{d["width"]}</span>
                    </div>
                  </div>
                </div>
                {rear_cell}
              </div>
            </div>
            <div class="cap-strip" style="{cap_cols}">
              {cap_html}
            </div>
            """

    # -----------------------------------------------------------------------
    # LAYOUT 4: FEATURE CARDS (TARJETAS GRANDES GLASSMORPHISM)
    # -----------------------------------------------------------------------
    elif dock_type == "feature_cards":
        cards = slide_cfg.get("cards", [])
        grid_cls = "fc-grid-3" if len(cards) == 3 else "fc-grid-2x2"
        cards_html = ""
        for ci, c in enumerate(cards):
            accent = c.get("accent", "cyan" if ci % 2 == 0 else "amber")
            icon_col = "#00F2FE" if accent == "cyan" else "#FF9E2C"
            card_cls = "fc-card amber" if accent == "amber" else "fc-card"
            title_cls = f"fc-title {accent}"
            cards_html += f"""
            <div class="{card_cls}">
              <div class="fc-top">
                {get_icon_svg(c.get("icon", "star"), size=34, color=icon_col)}
                <div class="{title_cls}">{c["title"]}</div>
              </div>
              <div class="fc-desc">{c["desc_html"]}</div>
            </div>
            """
        body_content = f'<div class="fc-dock"><div class="{grid_cls}">{cards_html}</div></div>'

    # -----------------------------------------------------------------------
    # LAYOUT 5: DUAL COMPARE BIG (COMPARATIVA 2 COLUMNAS GRANDES)
    # -----------------------------------------------------------------------
    elif dock_type in ("dual_compare_big", "verdict_clean"):
        left = slide_cfg["col_left_data"]
        right = slide_cfg["col_right_data"]

        def render_col(col_data, color_cls, default_icon):
            icon_col = "#00F2FE" if color_cls == "cyan" else "#FF9E2C"
            items_html = ""
            for it in col_data.get("items", []):
                ic = it.get("icon", default_icon) if isinstance(it, dict) else default_icon
                txt = it.get("html", "") if isinstance(it, dict) else str(it)
                items_html += f"""
                <div class="dc-item">
                  <div style="margin-top:3px;">{get_icon_svg(ic, size=24, color=icon_col)}</div>
                  <div>{txt}</div>
                </div>
                """
            sub_h = f'<div class="dc-sub">{col_data.get("sub", "")}</div>' if col_data.get("sub") else ""
            return f"""
            <div class="dc-col {color_cls}">
              <div class="dc-head">
                <div class="dc-title">{col_data["title"]}</div>
                {sub_h}
              </div>
              <div class="dc-list">{items_html}</div>
            </div>
            """

        l_icon = "check"
        r_icon = "alert" if dock_type == "verdict_clean" else "check"
        body_content = f"""
        <div class="dc-dock">
          {render_col(left, "cyan", l_icon)}
          {render_col(right, "amber", r_icon)}
        </div>
        """

    # -----------------------------------------------------------------------
    # LAYOUT 6: PRICE + WARRANTY + RIVALS (ESTILO SLIDE 7 EN DARK MAGAZINE)
    # -----------------------------------------------------------------------
    elif dock_type == "price_warranty_rivals":
        pr = slide_cfg["price_box"]
        wr = slide_cfg["warranty_box"]
        cut_mode = slide_cfg.get("auto_cutout", "white")
        cut_tol = slide_cfg.get("cutout_tol", 38)

        hero_b64 = load_cutout_b64(base_dir, slide_cfg["hero_cutout"], auto_cutout=cut_mode, tol=cut_tol)
        rivals_html = ""
        for rv in slide_cfg.get("rivals", []):
            rv_b64 = load_cutout_b64(base_dir, rv["image"], auto_cutout=rv.get("auto_cutout", cut_mode), tol=rv.get("cutout_tol", cut_tol))
            rivals_html += f"""
            <div class="rival-row">
              <img class="rival-img" src="{rv_b64}" alt="{rv["name"]}" />
              <div class="rival-slash"></div>
              <div>
                <div class="rival-brand">{rv.get("brand", "")}</div>
                <div class="rival-name">{rv["name"]}</div>
              </div>
            </div>
            """

        body_content = f"""
        <div class="pwr-top">
          <div class="pwr-box">
            <div class="pwr-tag"><div class="pwr-tag-slash"></div><span>{pr.get("tag", "PRECIO EN VENEZUELA")}</span></div>
            <div class="price-banner"><span>{pr["price"]}</span></div>
            <div class="price-note">{pr["note_html"]}</div>
          </div>
          <div class="pwr-box">
            <div class="pwr-tag"><div class="pwr-tag-slash cyan"></div><span>{wr.get("tag", "GARANTÍA OFICIAL")}</span></div>
            <div class="warranty-row">
              {get_icon_svg("shield", size=76, color="#00F2FE")}
              <div class="warranty-big">{wr["line1"]}<span>{wr["line2"]}</span></div>
            </div>
            <div class="warranty-sub">{wr.get("sub_html", "")}</div>
          </div>
        </div>

        <div class="pwr-bottom">
          <div class="pwr-hero-wrap">
            <img class="pwr-hero-img" src="{hero_b64}" alt="Protagonista" />
            <div class="pwr-hero-label">{slide_cfg.get("hero_label", "")}</div>
          </div>
          <div class="rivals-panel">
            <div class="rivals-heading">
              <div class="pwr-tag-slash cyan"></div>
              <span>RIVALES DEL SEGMENTO</span>
            </div>
            <div class="rivals-grid">
              {rivals_html}
            </div>
          </div>
        </div>
        """

    # -----------------------------------------------------------------------
    # LAYOUT 7: CTA CLOSING (SLIDE FINAL DE DEBATE ESTILO SLIDE 8)
    # -----------------------------------------------------------------------
    elif dock_type == "cta_closing":
        q_html = slide_cfg.get("mega_question_html", '¿LO <span class="amber">COMPRARÍAS?</span>')
        prompt_html = slide_cfg.get("prompt_html", "¿Con qué otro vehículo de su segmento lo compararías?")
        body_content = f"""
        <div class="cta-bottom">
          <div class="cta-mega-q">{q_html}</div>
          <div class="cta-prompt-box">
            <div class="cta-prompt-slash"></div>
            <div class="cta-prompt-text">{prompt_html}</div>
          </div>
          <div class="cta-actions-row">
            <div class="cta-act">{get_icon_svg("comment", size=34, color="#00F2FE")}<span>COMENTA</span></div>
            <div class="cta-act-sep"></div>
            <div class="cta-act">{get_icon_svg("save", size=34, color="#FF9E2C")}<span>GUARDA</span></div>
            <div class="cta-act-sep"></div>
            <div class="cta-act">{get_icon_svg("share", size=34, color="#00F2FE")}<span>COMPARTE</span></div>
          </div>
        </div>
        """

    # -----------------------------------------------------------------------
    # RETROCOMPATIBILIDAD: COMP_TABLE / SINGLE_TABLE
    # -----------------------------------------------------------------------
    elif dock_type == "comp_table":
        label = slide_cfg.get("table_label", "FICHA COMPARATIVA")
        col1 = slide_cfg.get("col_left", "VERSIÓN A")
        col2 = slide_cfg.get("col_right", "VERSIÓN B")
        rows_html = ""
        for r in slide_cfg.get("rows", []):
            c1_cls = "cr-val " + r.get("left_class", "")
            c2_cls = "cr-val " + r.get("right_class", "")
            rows_html += f"""
            <div class="comp-row">
              <div class="cr-name">{r["name"]}</div>
              <div class="{c1_cls.strip()}">{r["left"]}</div>
              <div class="{c2_cls.strip()}">{r["right"]}</div>
            </div>
            """
        banner_html = f'<div class="decision-banner">{slide_cfg["decision_html"]}</div>' if slide_cfg.get("decision_html") else ""
        body_content = f"""
        <div class="mag-dock">
          <div class="dock-header">
            <div class="dh-label">{label}</div>
            <div class="dh-col sinc">{col1}</div>
            <div class="dh-col aut">{col2}</div>
          </div>
          {rows_html}
          {banner_html}
        </div>
        """
    elif dock_type == "single_table":
        label = slide_cfg.get("table_label", "ESPECIFICACIONES CLAVE")
        badge_right = slide_cfg.get("col_right", "")
        rows_html = ""
        for r in slide_cfg.get("rows", []):
            v_cls = "cr-val " + r.get("val_class", "")
            rows_html += f"""
            <div class="single-row">
              <div class="cr-name">{r["name"]}</div>
              <div class="{v_cls.strip()}">{r["value"]}</div>
            </div>
            """
        banner_html = f'<div class="decision-banner">{slide_cfg["decision_html"]}</div>' if slide_cfg.get("decision_html") else ""
        body_content = f"""
        <div class="mag-dock">
          <div class="dock-header-single">
            <div class="dh-label">{label}</div>
            <div class="dh-col aut">{badge_right}</div>
          </div>
          {rows_html}
          {banner_html}
        </div>
        """

    tacho_svg = get_icon_svg("tacho", size=28, color="#00F2FE")

    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><style>{common_css}</style></head>
<body>
<div class="canvas">
  {bg_markup}
  <div class="{overlay_cls}"></div>
  {floor_html}
  <div class="header-bar">
    {brand_html}
    <div class="mag-badge">{badge}</div>
  </div>
  <div class="mag-header-center">
    <div class="mag-kicker">{kicker}</div>
    <div class="mag-title">{title_html}</div>
    {accent_bar}
  </div>
  {overlap_html}
  {pill_html}
  {callouts_html}
  {body_content}
  <div class="charu-footer">
    <div class="footer-left">{tacho_svg}<span>@charuautopics</span></div>
    <div class="footer-cta">{cta}</div>
  </div>
</div>
</body></html>
"""


def find_browser():
    # Linux / macOS PATH first
    for cmd_name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(cmd_name)
        if found:
            return found
    # Windows / macOS absolute paths
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    return next((p for p in candidates if os.path.exists(p)), None)


def validate_carousel_config(cfg, base_dir, strict=False):
    """
    Auditoría automática de calidad (estándar Honda City / GWM Haval Jolion) para que
    modelos ligeros (como Hydrogen) no degraden el formato ni la calidad visual.
    """
    import re

    errors = []
    warnings = []
    slides = cfg.get("slides", [])
    dock_types = [s.get("dock_type") for s in slides]

    if "cover_hero" not in dock_types and "dual_cover" not in dock_types:
        errors.append("Falta slide de portada ('cover_hero').")
    if "spec_grid" not in dock_types:
        errors.append("Falta slide de datos clave ('spec_grid').")
    if "dimensions_blueprint" not in dock_types:
        errors.append("Falta slide de dimensiones ('dimensions_blueprint').")
    if "price_warranty_rivals" not in dock_types:
        errors.append("Falta slide de precio, garantía y rivales ('price_warranty_rivals').")
    if "verdict_clean" not in dock_types:
        errors.append("Falta slide de Balance Objetivo ('verdict_clean': LO MÁS DESTACADO vs PUNTOS A EVALUAR).")
    if "cta_closing" not in dock_types:
        errors.append("Falta slide final de cierre ('cta_closing').")

    slang_patterns = [
        (r"\bhuecos?\b", "hueco(s) -> baches"),
        (r"\bbateas?\b", "batea(s) -> irregularidades"),
        (r"\bcauchos?\b", "caucho(s) -> neumáticos"),
        (r"\bcolas?\b", "cola(s) -> tráfico urbano"),
        (r"\bsincr[oó]nic[oa]s?\b", "sincrónico -> transmisión manual"),
        (r"\bveredicto\b", "veredicto -> balance objetivo / conclusiones"),
        (r"polic[ií]as?\s+acostados?", "policías acostados -> reductores de velocidad"),
    ]

    def _check_transparent_cutout(rel_p, label_str):
        fp = os.path.join(base_dir, rel_p)
        if not os.path.exists(fp):
            errors.append(f"{label_str}: archivo no encontrado '{rel_p}'.")
            return
        im_chk = Image.open(fp)
        if im_chk.mode != "RGBA":
            errors.append(f"{label_str}: '{rel_p}' NO tiene fondo transparente (modo {im_chk.mode}). Recórtalo con rembg antes de usar auto_cutout='none'.")
            return
        arr_a = np.array(im_chk)[:, :, 3]
        border_a = np.concatenate([arr_a[0, :], arr_a[-1, :], arr_a[:, 0], arr_a[:, -1]])
        if float(np.mean(border_a < 180)) < 0.25:
            errors.append(f"{label_str}: '{rel_p}' es un rectángulo opaco sin recorte limpio de fondo (borde transparente < 25%).")

    seen_imgs = {}
    for i, s in enumerate(slides, 1):
        dt = s.get("dock_type", "")
        ip = s.get("image_path", "")
        if ip and ip in seen_imgs and not s.get("allow_shared_bg", False):
            errors.append(f"Slide {i:02d} repite la misma imagen '{ip}' del Slide {seen_imgs[ip]:02d}. Cada slide debe usar una foto/ángulo distinto.")
        if ip:
            seen_imgs[ip] = i

        if dt in ("cover_hero", "dual_cover"):
            if not s.get("overlap_text"):
                errors.append(f"Slide {i:02d} (cover_hero): falta 'overlap_text' (marca de agua gigante detrás del vehículo).")
            if not s.get("floating_pill"):
                warnings.append(f"Slide {i:02d} (cover_hero): se recomienda 'floating_pill' con garantía oficial.")
        elif dt == "spec_grid":
            n_specs = len(s.get("specs", []))
            if n_specs != 8:
                errors.append(f"Slide {i:02d} (spec_grid): tiene {n_specs} tarjetas; el estándar canónico exige exactamente 8 (4x2).")
            if s.get("full_bleed") is True and (s.get("paste_y", 250) + s.get("paste_h", 760) < 1220):
                warnings.append(f"Slide {i:02d} (spec_grid): paste_y+paste_h < 1220; usa paste_y=660, paste_h=620 o full_bleed='cover' para evitar corte inferior.")
        elif dt == "dimensions_blueprint":
            dim = s.get("dimensions", {})
            if dim.get("layout_mode") == "hero_single" and dim.get("auto_cutout", "white") == "none" and dim.get("hero_image"):
                _check_transparent_cutout(dim["hero_image"], f"Slide {i:02d} (dimensions_blueprint)")
        elif dt == "feature_cards":
            n_cards = len(s.get("cards", []))
            if n_cards != 4:
                errors.append(f"Slide {i:02d} (feature_cards): tiene {n_cards} tarjetas; usa exactamente 4 (cuadrícula 2x2 como City/Jolion, nunca 3 columnas apretadas).")
        elif dt == "price_warranty_rivals":
            if len(s.get("rivals", [])) != 3:
                errors.append(f"Slide {i:02d} (price_warranty_rivals): debe incluir exactamente 3 rivales en fila inferior.")
            if s.get("auto_cutout", "white") == "none" and s.get("hero_cutout"):
                _check_transparent_cutout(s["hero_cutout"], f"Slide {i:02d} (price_warranty_rivals)")
            lbl = s.get("hero_label", "")
            if lbl.upper().startswith("PROTAGONISTA:"):
                s["hero_label"] = lbl.split(":", 1)[1].strip()
                warnings.append(f"Slide {i:02d}: se eliminó prefijo redundante 'PROTAGONISTA:' de hero_label.")

        # Chequear español neutro en los textos del slide
        slide_text = json.dumps(s, ensure_ascii=False)
        for pat, hint in slang_patterns:
            if re.search(pat, slide_text, re.IGNORECASE):
                errors.append(f"Slide {i:02d}: modismo prohibido detectado ({hint}).")

    for w in warnings:
        print(f"[QUALITY WARN] {w}")
    for e in errors:
        print(f"[QUALITY ERROR] {e}")
    if strict and errors:
        raise RuntimeError(f"Validación estricta fallida con {len(errors)} error(es). Corrige carousel_config.json antes de renderizar.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 render_magazine_carousel.py <path_to_carousel_config.json> [--only 1,4,9] [--strict]")
        sys.exit(1)

    cfg_path = os.path.abspath(sys.argv[1])
    strict_mode = "--strict" in sys.argv
    only_slides = None
    if "--only" in sys.argv:
        only_idx = sys.argv.index("--only")
        if only_idx + 1 < len(sys.argv):
            only_slides = {
                int(x.strip()) for x in sys.argv[only_idx + 1].split(",") if x.strip().isdigit()
            }

    base_dir = os.path.dirname(cfg_path)
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    validate_carousel_config(cfg, base_dir, strict=strict_mode)

    slides = cfg.get("slides", [])
    total_slides = len(slides)

    # Automated Check: Detect repeated primary image_path across slides
    seen_paths = {}
    for i, s in enumerate(slides, 1):
        p = s.get("image_path", "")
        if p and p in seen_paths and not s.get("allow_shared_bg", False):
            print(
                f"[WARN] Imagen repetida detectada en Slide {i:02d} y Slide {seen_paths[p]:02d}: '{p}'. Regla canonica exige angulos distintos."
            )
        if p:
            seen_paths[p] = i

    png_dir = os.path.join(base_dir, cfg.get("output_subdir", "slides_png"))
    os.makedirs(png_dir, exist_ok=True)

    with open(FONTS_CACHE_PATH, "r", encoding="utf-8") as f:
        font_css = f.read()

    common_css = get_common_css(font_css) + "\n" + cfg.get("extra_css", "")
    brand_html = build_brand_header(cfg, base_dir)

    scale_factor = int(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1
    browser = find_browser()
    if not browser:
        raise RuntimeError("No Chrome, Chromium or Edge found for headless rendering!")

    rendered_files = []
    for idx, s_cfg in enumerate(slides, 1):
        png_name = s_cfg.get("output_png", f"{cfg.get('file_prefix', 'Slide')}_{idx:02d}.png")
        if only_slides and idx not in only_slides:
            rendered_files.append((idx, png_name))
            continue

        if s_cfg.get("image_path"):
            img_src = os.path.join(base_dir, s_cfg["image_path"])
            scene_pil = make_magazine_scene(
                img_src,
                crop_box=s_cfg.get("crop_box"),
                paste_y=s_cfg.get("paste_y", 250),
                paste_h=s_cfg.get("paste_h", 760),
                top_rgb=s_cfg.get("top_rgb", [12, 14, 18]),
                bot_rgb=s_cfg.get("bot_rgb", [9, 11, 15]),
                top_blend_h=s_cfg.get("top_blend_h", 375),
                bot_blend_start=s_cfg.get("bot_blend_start", 905),
                crop_centering=s_cfg.get("crop_centering", [0.5, 0.5]),
                slide_idx=idx,
                full_bleed=s_cfg.get("full_bleed", False),
            )
            s_cfg["_bg_b64"] = img_to_b64(scene_pil, "JPEG")
        else:
            s_cfg["_bg_b64"] = ""

        html_code = build_slide_html(s_cfg, brand_html, common_css, idx, total_slides, base_dir)

        temp_html = os.path.join(base_dir, f"_tmp_slide_{idx:02d}.html")
        png_path = os.path.join(png_dir, png_name)

        with open(temp_html, "w", encoding="utf-8") as f:
            f.write(html_code)

        cmd = [
            browser,
            "--headless=new",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--force-device-scale-factor={scale_factor}",
            "--window-size=1080,1450",
            f"--screenshot={png_path}",
            f"file://{temp_html}" if temp_html.startswith("/") else f"file:///{temp_html.replace(os.sep, '/')}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(png_path)
        target_sz = (1080 * scale_factor, 1350 * scale_factor)
        if im.size != target_sz:
            im = im.crop((0, 0, target_sz[0], target_sz[1]))
            im.save(png_path)
        os.remove(temp_html)
        rendered_files.append((idx, png_name))
        print(f"Rendered {png_name} ({im.size[0]}x{im.size[1]}) [{s_cfg.get('dock_type', 'default')}]")

    # Generate carrusel_slides.html viewer
    cards_html = ""
    for idx, png_name in rendered_files:
        cards_html += f"""
        <div class="slide-card">
          <div class="slide-header">
            <span>LÁMINA {idx:02d} / {total_slides:02d} (MAGAZINE PRO v2.0)</span>
            <a href="slides_png/{png_name}" download class="dl-btn">⬇ Descargar PNG (1080×1350)</a>
          </div>
          <img src="slides_png/{png_name}" alt="Slide {idx:02d}" />
        </div>
        """
    viewer_html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8" /><title>{cfg.get("title", "Carrusel @charuautopics")}</title>
<style>
  body {{ margin: 0; padding: 40px; background: #07090E; color: #F8FAFC; font-family: system-ui, sans-serif; }}
  h1 {{ text-align: center; color: #FF9E2C; letter-spacing: 2px; margin-bottom: 8px; }}
  p.sub {{ text-align: center; color: #94A3B8; margin-bottom: 40px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 32px; max-width: 1400px; margin: 0 auto; }}
  .slide-card {{ background: #11151F; border: 1px solid rgba(255, 158, 44, 0.3); border-radius: 16px; overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.6); }}
  .slide-header {{ display: flex; justify-content: space-between; align-items: center; padding: 14px 20px; background: rgba(255, 158, 44, 0.1); font-weight: 700; color: #FF9E2C; }}
  .dl-btn {{ color: #07090E; background: #FF9E2C; text-decoration: none; padding: 6px 14px; border-radius: 8px; font-size: 13px; font-weight: 700; }}
  .slide-card img {{ width: 100%; height: auto; display: block; }}
</style></head>
<body>
  <h1>{cfg.get("title", "CARRUSEL EDITORIAL — ESTILO 3 MAGAZINE PRO v2.0")}</h1>
  <p class="sub">Resolución nativa 1080×1350 px (4:5 Vertical Instagram) • @charuautopics</p>
  <div class="grid">{cards_html}</div>
</body></html>
"""
    with open(os.path.join(base_dir, "carrusel_slides.html"), "w", encoding="utf-8") as f:
        f.write(viewer_html)
    print(f"Updated carrusel_slides.html successfully ({total_slides} slides)!")


if __name__ == "__main__":
    main()
