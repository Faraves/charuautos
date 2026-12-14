#!/usr/bin/env python3
"""
Renderer V3 — Póster Automotriz de Alto Contraste (6 láminas 4:5, 1080x1350)
Paleta: Negro Carbón (#111111), Rojo Carrera (#D90429), Blanco Puro (#FFFFFF), Gris Metálico (#9CA3AF).
Cabecera: DMONIZREC | LA GUÍA +58 (izq) + 01/06..06/06 en caja roja (der).
Pie: silueta de tribuna de estadio + puntos de paginación.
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
OUT_BASE = REPO / "marketing/social_media/Vehiculos/GWM/Haval_Jolion_Exp_V3/imagenes_y_posts"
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
        im.convert("RGB").save(buf, format="JPEG", quality=93)
        mime = "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:ital,wght@0,600;0,700;0,800;1,800;1,900&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px; height: 1350px; overflow: hidden;
  background: #111111; color: #FFFFFF;
  font-family: 'Montserrat', sans-serif;
  -webkit-font-smoothing: antialiased;
}
.slide {
  width: 1080px; height: 1350px; position: relative;
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 36px 46px 26px 46px;
  background: radial-gradient(circle at 50% 25%, #1E1E22 0%, #111111 72%);
}
.header {
  display: flex; align-items: center; justify-content: space-between;
  z-index: 10; position: relative;
  padding-bottom: 14px; border-bottom: 2px solid rgba(255,255,255,0.14);
}
.hdr-left {
  font-weight: 800; font-size: 21px; letter-spacing: 2px; color: #FFFFFF;
}
.hdr-left span { color: #D90429; }
.hdr-num {
  background: #D90429; color: #FFFFFF;
  font-family: 'Bebas Neue', sans-serif; font-size: 32px; letter-spacing: 2px;
  padding: 4px 18px; border-radius: 6px;
}

.title-block { z-index: 10; position: relative; margin-top: 12px; }
h1 {
  font-family: 'Montserrat', sans-serif; font-weight: 900; font-style: italic;
  font-size: 62px; line-height: 1.02; letter-spacing: -1px;
  text-transform: uppercase; color: #FFFFFF;
}
h1 .red { color: #D90429; }
.hook {
  font-size: 24px; font-weight: 700; color: #D1D5DB; margin-top: 8px;
  letter-spacing: 0.4px;
}

.hero-img {
  width: 100%; border-radius: 14px; overflow: hidden;
  border: 2px solid rgba(255,255,255,0.14); position: relative; background: #0B0B0D;
}
.hero-img img { width: 100%; height: 100%; object-fit: cover; display: block; }

.red-box {
  background: #D90429; color: #FFFFFF; border-radius: 12px; padding: 18px 22px;
}
.dark-box {
  background: #1B1B1F; color: #FFFFFF; border: 1.5px solid #374151;
  border-radius: 12px; padding: 18px 22px;
}
.grid-8 {
  display: grid; grid-template-columns: 1fr 1fr; gap: 12px;
}
.spec-cell {
  background: #1A1A1E; border-left: 5px solid #D90429;
  border-radius: 10px; padding: 14px 18px;
  display: flex; align-items: center; justify-content: space-between;
}
.spec-k { font-size: 15px; font-weight: 800; color: #9CA3AF; letter-spacing: 1px; text-transform: uppercase; }
.spec-v { font-family: 'Bebas Neue', sans-serif; font-size: 36px; color: #FFFFFF; letter-spacing: 0.8px; line-height: 1; }
.spec-s { font-size: 15px; color: #D1D5DB; font-weight: 600; }

.footer-wrap {
  z-index: 10; position: relative; margin-top: 10px;
}
.stadium-svg { width: 100%; height: 34px; display: block; opacity: 0.55; }
.footer-bar {
  display: flex; align-items: center; justify-content: space-between;
  padding-top: 8px; border-top: 1.5px solid rgba(255,255,255,0.14);
}
.dots { display: flex; gap: 10px; align-items: center; }
.dot { width: 10px; height: 10px; border-radius: 50%; background: #4B5563; }
.dot.on { width: 28px; border-radius: 6px; background: #D90429; }
.cta-txt { font-size: 18px; font-weight: 800; color: #FFFFFF; letter-spacing: 1px; text-transform: uppercase; }
.cta-txt span { color: #D90429; }
"""


def shell(num, body_html, cta_text="DESLIZA ➔"):
    dots = "".join(f'<div class="dot{" on" if i == num else ""}"></div>' for i in range(1, 7))
    stadium = """<svg class="stadium-svg" viewBox="0 0 988 34" preserveAspectRatio="none">
      <path d="M0,34 L0,22 L90,22 L110,12 L240,12 L260,22 L380,22 L405,6 L583,6 L608,22 L728,22 L748,12 L878,12 L898,22 L988,22 L988,34 Z" fill="#2A2A30"/>
      <line x1="0" y1="33" x2="988" y2="33" stroke="#D90429" stroke-width="2"/>
    </svg>"""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><style>{CSS}</style></head>
<body><div class="slide">
  <div class="header">
    <div class="hdr-left">DMONIZREC <span>|</span> LA GUÍA +58</div>
    <div class="hdr-num">{num:02d}/06</div>
  </div>
  {body_html}
  <div class="footer-wrap">
    {stadium}
    <div class="footer-bar">
      <div class="dots">{dots}</div>
      <div class="cta-txt">{cta_text}</div>
    </div>
  </div>
</div></body></html>"""


# Preload real Haval Jolion assets
img_cover = b64_img(ORIG_ASSETS / "jolion_01_avila_grey.jpg")
img_rear = b64_img(ORIG_ASSETS / "jolion_02_spec_rear.jpg")
img_cutout = b64_img(ORIG_ASSETS / "haval_jolion_blue_front_right_cutout.png", "PNG")
img_compare = b64_img(ORIG_ASSETS / "jolion_body_compare.jpg")
img_coast = b64_img(ORIG_ASSETS / "jolion_11_coast_blue.jpg")
img_r_tiggo = b64_img(RIVALS_DIR / "chery_tiggo_4_pro_max_34.png", "PNG")
img_r_cs35p = b64_img(RIVALS_DIR / "changan_cs35_plus_34.png", "PNG")
img_r_cs35m = b64_img(RIVALS_DIR / "changan_cs35_max_34.png", "PNG")

SLIDES = []

# 01/06 PORTADA
SLIDES.append(shell(1, f"""
  <div class="title-block">
    <h1 style="font-size:74px;">HAVAL JOLION <span class="red">1.5T</span></h1>
    <div class="hook" style="font-size:28px; color:#FFFFFF;">¿PAGARÍAS <span style="color:#D90429;">$1.000 MÁS</span> POR 6 AIRBAGS Y 360°?</div>
  </div>
  <div class="hero-img" style="height:710px;">
    <img src="{img_cover}" style="object-position:center 58%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1.35fr; gap:14px;">
    <div class="dark-box">
      <div class="spec-k">DESDE (SOLO 6MT)</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:56px; line-height:1.05;">$29.000 <span style="font-size:22px; color:#9CA3AF;">REF. VE*</span></div>
    </div>
    <div class="red-box">
      <div style="font-size:15px; font-weight:800; letter-spacing:1px; color:#FFE4E6;">SALTO CLASSIC DCT → PREMIUM</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:44px; line-height:1.05;">+$1.000 = +4 AIRBAGS, 360° HD, FULL LED</div>
    </div>
  </div>
""", "DESLIZA EL ANÁLISIS <span>➔</span>"))

# 02/06 MECÁNICA
SLIDES.append(shell(2, f"""
  <div class="title-block">
    <h1>1.5T DE <span class="red">CADENA METÁLICA</span></h1>
    <div class="hook">MISMO BLOQUE TURBO EN LAS 3 VERSIONES • SIN CORREA DE DISTRIBUCIÓN</div>
  </div>
  <div class="grid-8">
    <div class="spec-cell"><div><div class="spec-k">MOTOR</div><div class="spec-s">Cadena metálica</div></div><div class="spec-v">1.5L TURBO</div></div>
    <div class="spec-cell"><div><div class="spec-k">POTENCIA</div><div class="spec-s">5.600–6.000 rpm</div></div><div class="spec-v">141 HP</div></div>
    <div class="spec-cell"><div><div class="spec-k">TORQUE</div><div class="spec-s">2.000–4.500 rpm</div></div><div class="spec-v">210 NM</div></div>
    <div class="spec-cell"><div><div class="spec-k">TRANSMISIÓN</div><div class="spec-s">Manual / Doble embrague</div></div><div class="spec-v">6MT / 7DCT</div></div>
    <div class="spec-cell"><div><div class="spec-k">TRACCIÓN</div><div class="spec-s">Eje delantero</div></div><div class="spec-v">2WD</div></div>
    <div class="spec-cell"><div><div class="spec-k">TANQUE</div><div class="spec-s">Combustible</div></div><div class="spec-v">48 L</div></div>
    <div class="spec-cell"><div><div class="spec-k">CONSUMO MIXTO</div><div class="spec-s">6MT vs 7DCT</div></div><div class="spec-v">12,6 / 12,9</div></div>
    <div class="spec-cell"><div><div class="spec-k">FRENOS</div><div class="spec-s">EPB + AutoHold</div></div><div class="spec-v">4 DISCOS</div></div>
  </div>
  <div class="hero-img" style="height:375px;">
    <img src="{img_rear}" style="object-position:center 60%;" />
  </div>
""", "VER DIMENSIONES <span>➔</span>"))

# 03/06 DIMENSIONES Y CAPACIDADES
SLIDES.append(shell(3, f"""
  <div class="title-block">
    <h1>DIMENSIONES Y <span class="red">CAPACIDADES</span></h1>
    <div class="hook">TAMAÑO DE C-SUV PARA 5 PASAJEROS</div>
  </div>
  <div class="dark-box" style="height:560px; display:flex; flex-direction:column; align-items:center; justify-content:center; position:relative;">
    <div style="display:flex; justify-content:space-between; width:100%; position:absolute; top:20px; padding:0 26px;">
      <div><div class="spec-k">LARGO</div><div class="spec-v" style="color:#D90429;">4.477 MM</div></div>
      <div style="text-align:center;"><div class="spec-k">ENTRE EJES</div><div class="spec-v">2.700 MM</div></div>
      <div style="text-align:right;"><div class="spec-k">ALTO</div><div class="spec-v">1.630 MM</div></div>
    </div>
    <img src="{img_cutout}" style="max-width:780px; max-height:330px; object-fit:contain; margin-top:40px; filter:drop-shadow(0 22px 24px rgba(0,0,0,0.9));" />
    <div style="position:absolute; bottom:20px; font-size:20px; font-weight:800; color:#D1D5DB;">ANCHO TOTAL: <span style="color:#FFFFFF;">1.841 MM</span></div>
  </div>
  <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
    <div class="dark-box"><div class="spec-k">PESO</div><div class="spec-v">1.255–1.345 KG</div></div>
    <div class="red-box"><div style="font-size:15px; font-weight:800; color:#FFE4E6;">MALETERO</div><div class="spec-v">430 L</div></div>
    <div class="dark-box"><div class="spec-k">CAPACIDAD</div><div class="spec-v">5 PASAJEROS</div></div>
  </div>
  <div style="text-align:center; font-size:19px; font-weight:700; color:#D1D5DB;">Despeje 163 mm • Neumático 215/60 R17 • Eje trasero de barra de torsión</div>
""", "VER SEGURIDAD <span>➔</span>"))

# 04/06 SEGURIDAD Y VERSIONES
SLIDES.append(shell(4, f"""
  <div class="title-block">
    <h1>LA MAYOR BRECHA: <span class="red">2 VS 6 AIRBAGS</span></h1>
    <div class="hook">POR +$1.000 SOBRE CLASSIC DCT CAMBIA TODO EL EQUIPO</div>
  </div>
  <div class="hero-img" style="height:360px;">
    <img src="{img_compare}" style="object-position:center 55%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div class="dark-box">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#9CA3AF; margin-bottom:8px;">CLASSIC (6MT / 7DCT)</div>
      <div style="font-size:20px; line-height:1.45; font-weight:600; color:#E5E7EB;">
        • 2 airbags frontales<br>• Cámara de reversa simple<br>• Óptica halógena • Tela<br>• Clúster 3.5" • Clima manual<br>• 4 parlantes
      </div>
    </div>
    <div class="red-box">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#FFFFFF; margin-bottom:8px;">PREMIUM (+$1.000)</div>
      <div style="font-size:20px; line-height:1.45; font-weight:700; color:#FFFFFF;">
        • 6 airbags (frontales + lat. + cortina)<br>• Cámara 360° HD • Full LED<br>• Cuero • Asiento eléctrico<br>• Clúster 7" LCD • Clima bizona<br>• 6 parlantes
      </div>
    </div>
  </div>
  <div class="dark-box" style="text-align:center; padding:14px 18px; border-color:#D90429;">
    <div style="font-size:17px; font-weight:800; color:#FFFFFF;">SERIE COMÚN: ESC+TCS+RMI • HHC+HDC • TPMS • ISOFIX • Pantalla 10,25" CarPlay/Android Auto • Llave inteligente</div>
  </div>
""", "VER PRECIOS Y RIVALES <span>➔</span>"))

# 05/06 PRECIO, GARANTÍA Y RIVALES
SLIDES.append(shell(5, f"""
  <div class="title-block">
    <h1>PRECIO Y <span class="red">GARANTÍA</span> EN VENEZUELA</h1>
    <div class="hook">3 VERSIONES OFICIALES • 1 PUNTO CLAVE DE DECISIÓN</div>
  </div>
  <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
    <div class="dark-box">
      <div class="spec-k">CLASSIC 6MT</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:58px; line-height:1.05;">$29.000</div>
      <div class="spec-s">Caja manual</div>
    </div>
    <div class="dark-box">
      <div class="spec-k">CLASSIC 7DCT</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:58px; line-height:1.05;">$33.900</div>
      <div class="spec-s">Automática 2 airbags</div>
    </div>
    <div class="red-box">
      <div style="font-size:15px; font-weight:800; color:#FFE4E6;">PREMIUM 7DCT • CLAVE</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:58px; line-height:1.05;">$34.900</div>
      <div style="font-size:16px; font-weight:800;">+$1.000 = 6 airbags + 360°</div>
    </div>
  </div>
  <div class="dark-box" style="display:flex; align-items:center; justify-content:space-between; border-left:8px solid #D90429;">
    <div style="font-size:22px; font-weight:800;">🛡️ GARANTÍA OFICIAL GWM VENEZUELA</div>
    <div style="font-family:'Bebas Neue',sans-serif; font-size:44px; color:#D90429;">6 AÑOS O 150.000 KM</div>
  </div>
  <div class="dark-box" style="padding:18px 22px;">
    <div class="spec-k" style="text-align:center; margin-bottom:14px;">RIVALES DEL SEGMENTO EN VENEZUELA</div>
    <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
      <div><img src="{img_r_tiggo}" style="height:125px; object-fit:contain; margin:0 auto;" /><div style="font-size:18px; font-weight:800; margin-top:8px;">Chery Tiggo 4 Pro Max</div></div>
      <div><img src="{img_r_cs35p}" style="height:125px; object-fit:contain; margin:0 auto;" /><div style="font-size:18px; font-weight:800; margin-top:8px;">Changan CS35 Plus</div></div>
      <div><img src="{img_r_cs35m}" style="height:125px; object-fit:contain; margin:0 auto;" /><div style="font-size:18px; font-weight:800; margin-top:8px;">Changan CS35 Max</div></div>
    </div>
  </div>
""", "VER VEREDICTO <span>➔</span>"))

# 06/06 VEREDICTO
SLIDES.append(shell(6, f"""
  <div class="title-block">
    <h1 style="font-size:66px;">¿CON CUÁL TE <span class="red">QUEDAS HOY</span>?</h1>
    <div class="hook">DECISIÓN DIRECTA SIN RODEOS</div>
  </div>
  <div class="hero-img" style="height:445px;">
    <img src="{img_coast}" style="object-position:center 60%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div class="dark-box" style="border-left:6px solid #22C55E;">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#22C55E; margin-bottom:6px;">PARA QUIÉN SÍ</div>
      <div style="font-size:19px; line-height:1.4; font-weight:600;">
        • <strong>6MT ($29K):</strong> menor desembolso y caja manual.<br>
        • <strong>Premium ($34.9K):</strong> 6 airbags, 360° HD y confort completo.
      </div>
    </div>
    <div class="dark-box" style="border-left:6px solid #D90429;">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#D90429; margin-bottom:6px;">PARA QUIÉN NO</div>
      <div style="font-size:19px; line-height:1.4; font-weight:600;">
        • Quien busca 4×4 o despeje off-road alto.<br>
        • Pagar $33.9K por solo 2 airbags (Classic DCT).
      </div>
    </div>
  </div>
  <div class="red-box" style="text-align:center;">
    <div style="font-family:'Bebas Neue',sans-serif; font-size:40px; letter-spacing:1px;">COMENTA: 1 (6MT) • 2 (CLASSIC DCT) • 3 (PREMIUM DCT)</div>
  </div>
""", "GUARDA Y COMPARTE <span>➔</span>"))


def main():
    browser = find_browser()
    for idx, html in enumerate(SLIDES, 1):
        tmp = OUT_BASE / f"_tmp_v3_{idx:02d}.html"
        out_png = SLIDES_DIR / f"Haval_Jolion_V3_Slide_{idx:02d}.png"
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
        print(f"Rendered V3 {out_png.name} (1080x1350)")


if __name__ == "__main__":
    main()
