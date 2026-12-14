#!/usr/bin/env python3
"""
Renderer Editorial Independiente (@charuautopics) — MÓDULO VISUAL v2.1
Estética: Póster automotriz clásico (tipo Mustang Boss 429) adaptado a Instagram 4:5 (1080x1350).
Regla de Oro: El vehículo es el protagonista real (55-70% del lienzo), cero diagramas vectoriales
reemplazando el auto, cero texto tapando parrilla/faros/ruedas, barra horizontal fina de specs y
tira walkaround sincronizada.
"""
import base64
import io
import pathlib
import shutil
import subprocess
from PIL import Image

REPO = pathlib.Path("/home/antigravity/Faraves/charuautos")
ORIG_ASSETS = REPO / "marketing/social_media/Vehiculos/GWM/Haval_Jolion/imagenes_y_posts/assets"
RIVALS_DIR = REPO / "marketing/social_media/assets_rivales"
OUT_BASE = REPO / "marketing/social_media/Vehiculos/GWM/Haval_Jolion_Exp_Editorial/imagenes_y_posts"
SLIDES_DIR = OUT_BASE / "slides_png"
SLIDES_DIR.mkdir(parents=True, exist_ok=True)


def find_browser():
    for c in ["google-chrome", "chromium", "chromium-browser", "/usr/bin/google-chrome", "/usr/bin/chromium"]:
        p = shutil.which(c)
        if p:
            return p
    raise RuntimeError("No Chromium/Chrome found")


def b64_img(path: pathlib.Path, fmt="JPEG"):
    im = Image.open(path)
    buf = io.BytesIO()
    if fmt == "PNG" or im.mode == "RGBA":
        im.convert("RGBA").save(buf, format="PNG")
        mime = "image/png"
    else:
        im.convert("RGB").save(buf, format="JPEG", quality=94)
        mime = "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Oswald:wght@600;700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px; height: 1350px; overflow: hidden;
  background: #F4F5F7; color: #111827;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}
.slide {
  width: 1080px; height: 1350px; position: relative;
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 36px 48px 30px 48px;
  background: #F4F5F7;
}
.header {
  display: flex; align-items: center; justify-content: space-between;
  padding-bottom: 12px; border-bottom: 2px solid #E5E7EB;
}
.brand-id {
  display: flex; align-items: center; gap: 12px;
  font-weight: 800; font-size: 20px; letter-spacing: 0.4px;
}
.brand-dot { width: 11px; height: 11px; border-radius: 50%; background: #EA580C; }
.brand-sep { color: #9CA3AF; font-weight: 400; }
.brand-role { font-size: 16px; font-weight: 700; letter-spacing: 1.6px; color: #4B5563; text-transform: uppercase; }
.pill-num {
  font-size: 16px; font-weight: 800; letter-spacing: 1px;
  padding: 6px 16px; border-radius: 999px; background: #111827; color: #FFFFFF;
}

.title-zone { padding: 14px 0 12px 0; }
.kicker {
  font-size: 17px; font-weight: 800; letter-spacing: 1.8px;
  color: #EA580C; text-transform: uppercase; margin-bottom: 4px;
}
h1 {
  font-family: 'Oswald', 'Inter', sans-serif;
  font-size: 64px; line-height: 1.02; font-weight: 700;
  letter-spacing: -0.4px; color: #111827; text-transform: uppercase;
}
.accent { color: #EA580C; }

/* HERO PHOTO: 55-70% of canvas, ZERO text boxes covering grille/lights/wheels */
.hero-frame {
  width: 100%; border-radius: 18px; overflow: hidden;
  border: 1.5px solid #D1D5DB; position: relative; background: #111827;
  box-shadow: 0 14px 32px rgba(17,24,39,0.10);
}
.hero-frame img { width: 100%; height: 100%; object-fit: cover; display: block; }
.corner-label {
  position: absolute; top: 14px; left: 14px;
  background: rgba(17,24,39,0.86); color: #FFFFFF;
  font-size: 15px; font-weight: 800; letter-spacing: 1.1px; text-transform: uppercase;
  padding: 6px 14px; border-radius: 8px;
}

/* POSTER HORIZONTAL SPEC BAR (max 5 items, big numbers, small units) */
.spec-bar {
  display: grid; grid-template-columns: repeat(5, 1fr);
  background: #111827; color: #FFFFFF; border-radius: 14px;
  padding: 14px 10px; text-align: center;
}
.spec-item { border-right: 1px solid rgba(255,255,255,0.16); padding: 0 6px; }
.spec-item:last-child { border-right: none; }
.spec-lbl { font-size: 13px; font-weight: 700; letter-spacing: 1.2px; color: #9CA3AF; text-transform: uppercase; }
.spec-val { font-family: 'Oswald', sans-serif; font-size: 32px; font-weight: 700; color: #FFFFFF; line-height: 1.12; margin-top: 2px; }
.spec-val .u { font-size: 16px; color: #FB923C; font-weight: 600; }

/* SYNCHRONIZED WALKAROUND STRIP (3 frames) */
.walk-strip {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px;
}
.walk-card {
  border-radius: 12px; overflow: hidden; border: 1.5px solid #D1D5DB;
  background: #FFFFFF; position: relative; height: 158px;
}
.walk-card img { width: 100%; height: 100%; object-fit: cover; display: block; }
.walk-tag {
  position: absolute; bottom: 8px; left: 8px;
  background: rgba(17,24,39,0.85); color: #FFFFFF;
  font-size: 13px; font-weight: 800; letter-spacing: 1px; padding: 3px 10px; border-radius: 6px;
}

/* BOTTOM SPLIT PANEL: 55-60% real detail photo + 40-45% neutral editorial block */
.split-panel {
  display: grid; grid-template-columns: 1.32fr 1fr; gap: 16px; height: 292px;
}
.detail-photo {
  border-radius: 16px; overflow: hidden; border: 1.5px solid #D1D5DB; position: relative; background: #111827;
}
.detail-photo img { width: 100%; height: 100%; object-fit: cover; display: block; }
.editorial-box {
  background: #FFFFFF; border-radius: 16px; border: 1.5px solid #E5E7EB;
  border-left: 6px solid #EA580C; padding: 18px 20px;
  display: flex; flex-direction: column; justify-content: center; gap: 10px;
}
.ed-title { font-size: 20px; font-weight: 800; color: #111827; text-transform: uppercase; letter-spacing: 0.4px; }
.ed-text { font-size: 21px; line-height: 1.34; color: #374151; font-weight: 500; }
.ed-text strong { color: #111827; }

.price-strip {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;
}
.p-card {
  background: #FFFFFF; border: 1.5px solid #D1D5DB; border-radius: 14px; padding: 16px 18px;
}
.p-card.hi { background: #FFF7ED; border: 2.5px solid #EA580C; }
.p-tag { font-size: 14px; font-weight: 800; letter-spacing: 1px; color: #6B7280; text-transform: uppercase; }
.p-card.hi .p-tag { color: #C2410C; }
.p-num { font-family: 'Oswald', sans-serif; font-size: 42px; font-weight: 700; color: #111827; line-height: 1.08; margin: 4px 0; }
.p-card.hi .p-num { color: #EA580C; }
.p-desc { font-size: 18px; line-height: 1.3; color: #374151; font-weight: 600; }

.footer {
  display: flex; align-items: center; justify-content: space-between;
  padding-top: 12px; border-top: 1.5px solid #D1D5DB;
  font-size: 17px; color: #4B5563; font-weight: 600;
}
.footer-cta { color: #EA580C; font-weight: 800; }
.footnote { font-size: 15px; color: #6B7280; text-align: left; }
"""


def shell(num, body_html, footer_cta="Desliza →"):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><style>{CSS}</style></head>
<body><div class="slide">
  <div class="header">
    <div class="brand-id">
      <span class="brand-dot"></span>
      <span>@charuautopics</span>
      <span class="brand-sep">|</span>
      <span class="brand-role">ANÁLISIS INDEPENDIENTE</span>
    </div>
    <div class="pill-num">{num:02d} / 08</div>
  </div>
  {body_html}
  <div class="footer">
    <span>@charuautopics &nbsp;|&nbsp; Fuente: ficha oficial GWM Venezuela</span>
    <span class="footer-cta">{footer_cta}</span>
  </div>
</div></body></html>"""


# Load real Haval Jolion photos
img_cover = b64_img(ORIG_ASSETS / "jolion_01_avila_grey.jpg")
img_compare = b64_img(ORIG_ASSETS / "jolion_body_compare.jpg")
img_rear = b64_img(ORIG_ASSETS / "jolion_02_spec_rear.jpg")
img_6mt = b64_img(ORIG_ASSETS / "jolion_6mt_shifter.jpg")
img_white = b64_img(ORIG_ASSETS / "jolion_08_caracas_white.jpg")
img_cabin = b64_img(ORIG_ASSETS / "control-crucero-jolion.webp")
img_ayers = b64_img(ORIG_ASSETS / "haval-jolion-ayers-grey-gwm-venezuela.webp")
img_classic_rear = b64_img(ORIG_ASSETS / "jolion_classic_rear_vzla.jpg")
img_trunk = b64_img(ORIG_ASSETS / "maletero-haval-jolion.webp")
img_wheel = b64_img(ORIG_ASSETS / "jolion_wheel_macro.jpg")
img_coast = b64_img(ORIG_ASSETS / "jolion_11_coast_blue.jpg")
img_screen = b64_img(ORIG_ASSETS / "pantalla-jolion.webp")
img_white_studio = b64_img(ORIG_ASSETS / "haval-jolion-white-gwm-venezuela.webp")
img_blue_studio = b64_img(ORIG_ASSETS / "haval-jolion-blue-gwm-venezuela.webp")

img_r_tiggo = b64_img(RIVALS_DIR / "chery_tiggo_4_pro_max_34.png", "PNG")
img_r_cs35p = b64_img(RIVALS_DIR / "changan_cs35_plus_34.png", "PNG")
img_r_cs35m = b64_img(RIVALS_DIR / "changan_cs35_max_34.png", "PNG")

SLIDES = []

# SLIDE 1 — PORTADA PÓSTER (Hero ~62% limpio + barra horizontal 5 specs)
SLIDES.append(shell(1, f"""
  <div class="title-zone">
    <div class="kicker">HAVAL JOLION 1.5T • VENEZUELA (CLASSIC VS PREMIUM)</div>
    <h1>¿PAGARÍAS <span class="accent">$1.000 MÁS</span> POR 4 AIRBAGS Y 360°?</h1>
  </div>
  <div class="hero-frame" style="height:775px;">
    <img src="{img_cover}" style="object-position:center 58%;" />
    <div class="corner-label">GWM HAVAL JOLION 1.5T • DESDE $29.000 REF. VE*</div>
  </div>
  <div class="spec-bar">
    <div class="spec-item"><div class="spec-lbl">Motor</div><div class="spec-val">1.5<span class="u">T</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Potencia</div><div class="spec-val">141<span class="u"> HP</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Torque</div><div class="spec-val">210<span class="u"> Nm</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Caja</div><div class="spec-val">6MT<span class="u">/7DCT</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Mixto</div><div class="spec-val">12,9<span class="u"> km/L</span></div></div>
  </div>
  <div class="footnote">*Precios de referencia Venezuela (REF. VE): 6MT $29.000 / Classic DCT $33.900 / Premium DCT $34.900; sujetos a variación.</div>
""", footer_cta="Ver dilema de precios →"))

# SLIDE 2 — EL DILEMA DEL PRECIO + COMPARATIVA SINCRONIZADA CLASSIC VS PREMIUM
SLIDES.append(shell(2, f"""
  <div class="title-zone">
    <div class="kicker">SINCRONIZACIÓN DE VERSIONES • CLASSIC VS PREMIUM</div>
    <h1>3 VERSIONES, <span class="accent">UNA DECISIÓN</span> DE +$1.000</h1>
  </div>
  <div class="hero-frame" style="height:640px;">
    <img src="{img_compare}" style="object-position:center 55%;" />
    <div class="corner-label">IZQ: CLASSIC (SIN RIELES, HALÓGENA) &nbsp;|&nbsp; DER: PREMIUM (RIELES, FULL LED)</div>
  </div>
  <div class="price-strip">
    <div class="p-card">
      <div class="p-tag">Classic 6MT (Manual)</div>
      <div class="p-num">$29.000</div>
      <div class="p-desc">Solo caja manual • 2 airbags • Tela • Clima manual</div>
    </div>
    <div class="p-card">
      <div class="p-tag">Classic 7DCT (Auto)</div>
      <div class="p-num">$33.900</div>
      <div class="p-desc">Mismo equipo Classic (2 airbags) • +$4.900 por DCT</div>
    </div>
    <div class="p-card hi">
      <div class="p-tag">Premium 7DCT (+$1.000)</div>
      <div class="p-num">$34.900</div>
      <div class="p-desc">6 airbags • 360° HD • Full LED • Cuero • Clúster 7"</div>
    </div>
  </div>
  <div class="footnote">*Precios de referencia Venezuela (REF. VE) según ficha oficial GWM Venezuela; pueden variar.</div>
""", footer_cta="Motor 1.5T y cajas →"))

# SLIDE 3 — MOTOR 1.5T + BARRA SPECS + PANEL DIVIDIDO 6MT VS 7DCT
SLIDES.append(shell(3, f"""
  <div class="title-zone">
    <div class="kicker">MECÁNICA EN BENEFICIO REAL • GW4G15K</div>
    <h1>MOTOR 1.5T DE <span class="accent">CADENA METÁLICA</span></h1>
  </div>
  <div class="hero-frame" style="height:545px;">
    <img src="{img_rear}" style="object-position:center 58%;" />
    <div class="corner-label">TRACCIÓN 2WD • TANQUE 48 L • SIN CORREA DE DISTRIBUCIÓN</div>
  </div>
  <div class="spec-bar">
    <div class="spec-item"><div class="spec-lbl">Cadena</div><div class="spec-val">METÁLICA</div></div>
    <div class="spec-item"><div class="spec-lbl">6MT Mixto</div><div class="spec-val">12,6<span class="u"> km/L</span></div></div>
    <div class="spec-item"><div class="spec-lbl">7DCT Mixto</div><div class="spec-val">12,9<span class="u"> km/L</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Peso 6MT</div><div class="spec-val">1.345<span class="u"> kg</span></div></div>
    <div class="spec-item"><div class="spec-lbl">Peso 7DCT*</div><div class="spec-val">1.255<span class="u"> kg</span></div></div>
  </div>
  <div class="split-panel" style="height:265px;">
    <div class="detail-photo">
      <img src="{img_6mt}" style="object-position:center 55%;" />
      <div class="corner-label">DETALLE REAL: PALANCA CLASSIC 6MT</div>
    </div>
    <div class="editorial-box">
      <div class="ed-title">A favor / A considerar</div>
      <div class="ed-text"><strong>A favor:</strong> cadena metálica reduce mantenimiento periódico.<br><strong>A considerar:</strong> la 7DCT exige tacto suave en tráfico denso. (*Peso 7DCT según ficha oficial, a verificar).</div>
    </div>
  </div>
""", footer_cta="Seguridad: 2 vs 6 airbags →"))

# SLIDE 4 — SEGURIDAD (AUTO HEROICO + CABINA REAL, CERO DIAGRAMAS VECTORIALES)
SLIDES.append(shell(4, f"""
  <div class="title-zone">
    <div class="kicker">SEGURIDAD ACTIVA Y PASIVA • PUNTO CLAVE DE DECISIÓN</div>
    <h1>BRECHA REAL: <span class="accent">2 VS 6 AIRBAGS</span></h1>
  </div>
  <div class="hero-frame" style="height:600px;">
    <img src="{img_white}" style="object-position:center 58%;" />
    <div class="corner-label">4 DISCOS + EPB + AUTOHOLD + ESC / TCS / RMI / HHC / HDC DE SERIE</div>
  </div>
  <div class="split-panel" style="height:310px;">
    <div class="detail-photo">
      <img src="{img_cabin}" style="object-position:center 50%;" />
      <div class="corner-label">CABINA Y ASISTENCIAS DE CONDUCCIÓN</div>
    </div>
    <div class="editorial-box">
      <div class="ed-title">Classic vs Premium (+$1.000)</div>
      <div class="ed-text"><strong>Classic (6MT/7DCT):</strong> solo 2 airbags frontales y cámara de reversa.<br><strong>Premium:</strong> suma 4 airbags (laterales y cortina = <strong>6 totales</strong>), cámara <strong>360° HD</strong> y Full LED automático.</div>
    </div>
  </div>
""", footer_cta="Espacio y walkaround →"))

# SLIDE 5 — ESPACIO Y WALKAROUND SINCRONIZADO (FRENTE / PERFIL / TRASERA + MALETERO)
SLIDES.append(shell(5, f"""
  <div class="title-zone">
    <div class="kicker">WALKAROUND Y USO FAMILIAR EN VENEZUELA</div>
    <h1>4,47 M, <span class="accent">430 L</span> Y PERFIL ALTO</h1>
  </div>
  <div class="hero-frame" style="height:450px;">
    <img src="{img_ayers}" style="object-position:center 55%;" />
    <div class="corner-label">4.477 MM LARGO • 2.700 MM ENTRE EJES • 163 MM DESPEJE</div>
  </div>
  <div class="walk-strip">
    <div class="walk-card"><img src="{img_white_studio}" /><div class="walk-tag">FRENTE 3/4</div></div>
    <div class="walk-card"><img src="{img_wheel}" /><div class="walk-tag">215/60 R17 (BACHES)</div></div>
    <div class="walk-card"><img src="{img_classic_rear}" /><div class="walk-tag">TRASERA LED EN L</div></div>
  </div>
  <div class="split-panel" style="height:260px;">
    <div class="detail-photo">
      <img src="{img_trunk}" />
      <div class="corner-label">MALETERO REAL: 430 L + ABATIBLES</div>
    </div>
    <div class="editorial-box">
      <div class="ed-title">Uso diario en Venezuela</div>
      <div class="ed-text"><strong>A favor:</strong> salidas de A/C y USB traseros, flanco 215/60 R17 y protector de cárter.<br><strong>A considerar:</strong> despeje 163 mm, barra de torsión atrás y repuesto temporal.</div>
    </div>
  </div>
""", footer_cta="Confort y garantía →"))

# SLIDE 6 — CONFORT, TECNOLOGÍA Y COSTO DE PROPIEDAD
SLIDES.append(shell(6, f"""
  <div class="title-zone">
    <div class="kicker">TECNOLOGÍA DE SERIE Y GARANTÍA OFICIAL</div>
    <h1>PANTALLA 10,25" Y <span class="accent">6 AÑOS</span> DE RESPALDO</h1>
  </div>
  <div class="hero-frame" style="height:595px;">
    <img src="{img_coast}" style="object-position:center 58%;" />
    <div class="corner-label">GARANTÍA OFICIAL GWM VENEZUELA: 6 AÑOS O 150.000 KM</div>
  </div>
  <div class="split-panel" style="height:310px;">
    <div class="detail-photo">
      <img src="{img_screen}" />
      <div class="corner-label">PANTALLA 10,25" CARPLAY / ANDROID AUTO</div>
    </div>
    <div class="editorial-box">
      <div class="ed-title">Equipamiento real</div>
      <div class="ed-text"><strong>De serie:</strong> CarPlay/Android Auto, llave inteligente y botón.<br><strong>Solo Premium:</strong> clúster digital 7" (vs 3,5"), cuero, asiento eléctrico, clima bizona, 6 parlantes y levas.</div>
    </div>
  </div>
""", footer_cta="Rivales y veredicto →"))

# SLIDE 7 — RIVALES Y VEREDICTO NEUTRAL (AUTO HEROICO + TIRA RIVALES + PARA QUIÉN SÍ/NO)
SLIDES.append(shell(7, f"""
  <div class="title-zone">
    <div class="kicker">POSICIONAMIENTO Y VEREDICTO NEUTRAL</div>
    <h1>TAMAÑO <span class="accent">C-SUV</span> FRENTE A RIVALES</h1>
  </div>
  <div class="hero-frame" style="height:455px;">
    <img src="{img_blue_studio}" style="object-position:center 56%;" />
    <div class="corner-label">HAVAL JOLION: 4.477 MM LARGO • 2.700 MM ENTRE EJES</div>
  </div>
  <div class="walk-strip" style="height:150px;">
    <div class="walk-card" style="height:150px; background:#FFFFFF; display:flex; align-items:center; justify-content:center; padding:10px;">
      <img src="{img_r_tiggo}" style="object-fit:contain; height:105px;" /><div class="walk-tag">CHERY TIGGO 4 PRO MAX</div>
    </div>
    <div class="walk-card" style="height:150px; background:#FFFFFF; display:flex; align-items:center; justify-content:center; padding:10px;">
      <img src="{img_r_cs35p}" style="object-fit:contain; height:105px;" /><div class="walk-tag">CHANGAN CS35 PLUS</div>
    </div>
    <div class="walk-card" style="height:150px; background:#FFFFFF; display:flex; align-items:center; justify-content:center; padding:10px;">
      <img src="{img_r_cs35m}" style="object-fit:contain; height:105px;" /><div class="walk-tag">CHANGAN CS35 MAX</div>
    </div>
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div class="editorial-box" style="border-left-color:#16A34A; padding:16px 18px;">
      <div class="ed-title" style="color:#15803D;">Para quién SÍ</div>
      <div class="ed-text" style="font-size:20px;"><strong>6MT ($29K):</strong> busca espacio con caja manual.<br><strong>Premium ($34.9K):</strong> prioriza 6 airbags, 360° y confort.</div>
    </div>
    <div class="editorial-box" style="border-left-color:#DC2626; padding:16px 18px;">
      <div class="ed-title" style="color:#B91C1C;">Para quién NO</div>
      <div class="ed-text" style="font-size:20px;">Quien necesita 4×4 o alto despeje (es 2WD / 163 mm), o evita Classic DCT ($33.9K) con 2 airbags.</div>
    </div>
  </div>
""", footer_cta="Tu voto en comentarios →"))

# SLIDE 8 — CTA PÓSTER DE CRECIMIENTO (AUTO PROTAGONISTA 60% + TIRA DE DECISIÓN)
SLIDES.append(shell(8, f"""
  <div class="title-zone">
    <div class="kicker">DEBATE INDEPENDIENTE • @CHARUAUTOPICS</div>
    <h1>¿CUÁL VERSIÓN <span class="accent">ELEGIRÍAS</span> HOY?</h1>
  </div>
  <div class="hero-frame" style="height:610px;">
    <img src="{img_cover}" style="object-position:center 60%;" />
    <div class="corner-label">GUARDA PARA COMPARAR • SIGUE A @CHARUAUTOPICS</div>
  </div>
  <div class="price-strip">
    <div class="p-card">
      <div class="p-tag">Opción 1 • 6MT</div>
      <div class="p-num">$29.000*</div>
      <div class="p-desc">Manual, menor desembolso</div>
    </div>
    <div class="p-card">
      <div class="p-tag">Opción 2 • Classic DCT</div>
      <div class="p-num">$33.900*</div>
      <div class="p-desc">Automática, 2 airbags</div>
    </div>
    <div class="p-card hi">
      <div class="p-tag">Opción 3 • Premium</div>
      <div class="p-num">$34.900*</div>
      <div class="p-desc">+$1.000 por 6 airbags y 360°</div>
    </div>
  </div>
  <div class="footnote">*Precios de referencia Venezuela (REF. VE), sujetos a cambio en red oficial GWM Venezuela.</div>
""", footer_cta="Comenta 1, 2 o 3 👇"))


def main():
    browser = find_browser()
    for idx, html in enumerate(SLIDES, 1):
        tmp = OUT_BASE / f"_tmp_ed_{idx:02d}.html"
        out_png = SLIDES_DIR / f"Haval_Jolion_Editorial_Slide_{idx:02d}.png"
        tmp.write_text(html, encoding="utf-8")
        cmd = [
            browser, "--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
            "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
            "--window-size=1080,1400", f"--screenshot={out_png}", f"file://{tmp}"
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        im = Image.open(out_png)
        if im.size != (1080, 1350):
            im.crop((0, 0, 1080, 1350)).save(out_png)
        tmp.unlink(missing_ok=True)
        print(f"Rendered v2.1 Poster {out_png.name} (1080x1350)")


if __name__ == "__main__":
    main()
