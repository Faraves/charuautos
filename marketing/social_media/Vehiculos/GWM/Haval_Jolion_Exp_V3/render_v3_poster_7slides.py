#!/usr/bin/env python3
"""
Renderer V3 — @charuautopics | ANÁLISIS INDEPENDIENTE (7 láminas 4:5, 1080x1350)
Paleta: Negro Carbón (#111111), Rojo Carrera (#D90429), Blanco Puro (#FFFFFF),
Gris Metálico (#9CA3AF) y Naranja Acento (#FF5A00) para @charuautopics.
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
  padding: 34px 46px 24px 46px;
  background: radial-gradient(circle at 50% 22%, #1F1F24 0%, #111111 72%);
}
.header {
  display: flex; align-items: center; justify-content: space-between;
  z-index: 10; position: relative;
  padding-bottom: 12px; border-bottom: 2px solid rgba(255,255,255,0.14);
}
.hdr-left {
  font-weight: 800; font-size: 20px; letter-spacing: 1.4px; color: #FFFFFF;
}
.hdr-left .brand { color: #FF5A00; }
.hdr-left .sep { color: #6B7280; margin: 0 8px; }
.hdr-num {
  background: #D90429; color: #FFFFFF;
  font-family: 'Bebas Neue', sans-serif; font-size: 32px; letter-spacing: 2px;
  padding: 4px 18px; border-radius: 6px;
}

.title-block { z-index: 10; position: relative; margin-top: 10px; }
.kicker {
  font-size: 16px; font-weight: 800; letter-spacing: 2px;
  color: #FF5A00; text-transform: uppercase; margin-bottom: 4px;
}
h1 {
  font-family: 'Montserrat', sans-serif; font-weight: 900; font-style: italic;
  font-size: 60px; line-height: 1.02; letter-spacing: -1px;
  text-transform: uppercase; color: #FFFFFF;
}
h1 .red { color: #D90429; }
h1 .ora { color: #FF5A00; }
.hook {
  font-size: 23px; font-weight: 700; color: #D1D5DB; margin-top: 6px;
  letter-spacing: 0.3px;
}

.hero-img {
  width: 100%; border-radius: 14px; overflow: hidden;
  border: 2px solid rgba(255,255,255,0.14); position: relative; background: #0B0B0D;
}
.hero-img img { width: 100%; height: 100%; object-fit: cover; display: block; }

.red-box { background: #D90429; color: #FFFFFF; border-radius: 12px; padding: 16px 20px; }
.ora-box { background: #FF5A00; color: #FFFFFF; border-radius: 12px; padding: 16px 20px; }
.dark-box {
  background: #1B1B1F; color: #FFFFFF; border: 1.5px solid #374151;
  border-radius: 12px; padding: 16px 20px;
}
.grid-8 { display: grid; grid-template-columns: 1fr 1fr; gap: 11px; }
.spec-cell {
  background: #1A1A1E; border-left: 5px solid #D90429;
  border-radius: 10px; padding: 12px 16px;
  display: flex; align-items: center; justify-content: space-between;
}
.spec-k { font-size: 14px; font-weight: 800; color: #9CA3AF; letter-spacing: 1px; text-transform: uppercase; }
.spec-v { font-family: 'Bebas Neue', sans-serif; font-size: 35px; color: #FFFFFF; letter-spacing: 0.8px; line-height: 1; }
.spec-s { font-size: 14px; color: #D1D5DB; font-weight: 600; }

.footer-wrap { z-index: 10; position: relative; margin-top: 8px; }
.stadium-svg { width: 100%; height: 30px; display: block; opacity: 0.55; }
.footer-bar {
  display: flex; align-items: center; justify-content: space-between;
  padding-top: 8px; border-top: 1.5px solid rgba(255,255,255,0.14);
}
.dots { display: flex; gap: 8px; align-items: center; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: #4B5563; }
.dot.on { width: 26px; border-radius: 6px; background: #FF5A00; }
.src-txt { font-size: 15px; font-weight: 700; color: #9CA3AF; }
"""


def shell(num, body_html):
    dots = "".join(f'<div class="dot{" on" if i == num else ""}"></div>' for i in range(1, 8))
    stadium = """<svg class="stadium-svg" viewBox="0 0 988 30" preserveAspectRatio="none">
      <path d="M0,30 L0,20 L90,20 L110,10 L240,10 L260,20 L380,20 L405,5 L583,5 L608,20 L728,20 L748,10 L878,10 L898,20 L988,20 L988,30 Z" fill="#2A2A30"/>
      <line x1="0" y1="29" x2="988" y2="29" stroke="#D90429" stroke-width="2"/>
    </svg>"""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><style>{CSS}</style></head>
<body><div class="slide">
  <div class="header">
    <div class="hdr-left"><span class="brand">@charuautopics</span><span class="sep">|</span>ANÁLISIS INDEPENDIENTE</div>
    <div class="hdr-num">{num:02d}/07</div>
  </div>
  {body_html}
  <div class="footer-wrap">
    {stadium}
    <div class="footer-bar">
      <div class="dots">{dots}</div>
      <div class="src-txt">Fuente: ficha oficial GWM Venezuela / REF. VE*</div>
    </div>
  </div>
</div></body></html>"""


# Preload real Haval Jolion assets
img_cover = b64_img(ORIG_ASSETS / "jolion_01_avila_grey.jpg")
img_rear = b64_img(ORIG_ASSETS / "jolion_02_spec_rear.jpg")
img_cutout = b64_img(ORIG_ASSETS / "haval_jolion_blue_front_right_cutout.png", "PNG")
img_compare = b64_img(ORIG_ASSETS / "jolion_body_compare.jpg")
img_coast = b64_img(ORIG_ASSETS / "jolion_11_coast_blue.jpg")
img_white = b64_img(ORIG_ASSETS / "jolion_08_caracas_white.jpg")
img_r_tiggo = b64_img(RIVALS_DIR / "chery_tiggo_4_pro_max_34.png", "PNG")
img_r_cs35p = b64_img(RIVALS_DIR / "changan_cs35_plus_34.png", "PNG")
img_r_cs35m = b64_img(RIVALS_DIR / "changan_cs35_max_34.png", "PNG")

SLIDES = []

# 01/07 PORTADA
SLIDES.append(shell(1, f"""
  <div class="title-block">
    <div class="kicker">SUV URBANO • VENEZUELA • CHINA / GWM</div>
    <h1 style="font-size:74px;">HAVAL JOLION <span class="red">1.5T</span></h1>
    <div class="hook" style="font-size:27px; color:#FFFFFF;">¿PAGARÍAS <span style="color:#FF5A00;">$1.000 MÁS</span> POR 6 AIRBAGS Y 360°?</div>
  </div>
  <div class="hero-img" style="height:680px;">
    <img src="{img_cover}" style="object-position:center 58%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1.38fr; gap:14px;">
    <div class="dark-box">
      <div class="spec-k">DESDE (SOLO 6MT)</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:54px; line-height:1.05;">US$ 29.000 <span style="font-size:20px; color:#9CA3AF;">REF. VE*</span></div>
    </div>
    <div class="red-box">
      <div style="font-size:15px; font-weight:800; letter-spacing:1px; color:#FFE4E6;">BRECHA CLASSIC DCT → PREMIUM</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:42px; line-height:1.05;">+US$ 1.000 = +4 AIRBAGS, 360° HD, FULL LED</div>
    </div>
  </div>
"""))

# 02/07 MECÁNICA
SLIDES.append(shell(2, f"""
  <div class="title-block">
    <div class="kicker">MECÁNICA EN LENGUAJE REAL • BLOQUE GW4G15K</div>
    <h1>1.5T DE <span class="red">CADENA METÁLICA</span></h1>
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
  <div class="hero-img" style="height:315px;">
    <img src="{img_rear}" style="object-position:center 60%;" />
  </div>
  <div class="dark-box" style="border-left:6px solid #FF5A00; padding:12px 18px; font-size:18px; font-weight:600; color:#E5E7EB;">
    <strong style="color:#FF5A00;">DURABILIDAD:</strong> Cadena metálica (sin correa). La 7DCT exige tacto suave en tráfico denso; peso 1.345 kg (6MT) vs 1.255 kg (7DCT, dato a verificar en ficha).
  </div>
"""))

# 03/07 DIMENSIONES Y VIDA REAL EN VENEZUELA
SLIDES.append(shell(3, f"""
  <div class="title-block">
    <div class="kicker">DIMENSIONES, ESPACIO Y USO EN VENEZUELA</div>
    <h1>AMPLIO ATRÁS Y <span class="red">PERFIL ALTO</span></h1>
  </div>
  <div class="dark-box" style="height:520px; display:flex; flex-direction:column; align-items:center; justify-content:center; position:relative;">
    <div style="display:flex; justify-content:space-between; width:100%; position:absolute; top:18px; padding:0 24px;">
      <div><div class="spec-k">LARGO</div><div class="spec-v" style="color:#D90429;">4.477 MM</div></div>
      <div style="text-align:center;"><div class="spec-k">ENTRE EJES</div><div class="spec-v" style="color:#FF5A00;">2.700 MM</div></div>
      <div style="text-align:right;"><div class="spec-k">ALTO</div><div class="spec-v">1.626 MM</div></div>
    </div>
    <img src="{img_cutout}" style="max-width:760px; max-height:310px; object-fit:contain; margin-top:34px; filter:drop-shadow(0 22px 24px rgba(0,0,0,0.9));" />
    <div style="position:absolute; bottom:18px; font-size:19px; font-weight:800; color:#D1D5DB;">ANCHO TOTAL: <span style="color:#FFFFFF;">1.874 MM</span> • TAMAÑO DE C-SUV</div>
  </div>
  <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
    <div class="dark-box"><div class="spec-k">PESO REF.</div><div class="spec-v">1.255–1.345 KG</div></div>
    <div class="red-box"><div style="font-size:14px; font-weight:800; color:#FFE4E6;">MALETERO</div><div class="spec-v">430 L</div></div>
    <div class="dark-box"><div class="spec-k">CAPACIDAD</div><div class="spec-v">5 PLAZAS</div></div>
  </div>
  <div class="dark-box" style="border-left:6px solid #FF5A00; padding:12px 18px; font-size:18px; font-weight:600; color:#E5E7EB;">
    <strong style="color:#FF5A00;">VIDA REAL VE:</strong> Despeje 163 mm • Neumático 215/60 R17 (flanco alto para baches) • Protector de cárter de serie • Eje trasero de barra de torsión.
  </div>
"""))

# 04/07 EL DILEMA DE VERSIONES / SEGURIDAD
SLIDES.append(shell(4, f"""
  <div class="title-block">
    <div class="kicker">EL DILEMA DE VERSIONES • EL SLIDE MÁS GUARDADO</div>
    <h1>LA MAYOR BRECHA: <span class="red">2 VS 6 AIRBAGS</span></h1>
  </div>
  <div class="hero-img" style="height:325px;">
    <img src="{img_compare}" style="object-position:center 55%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div class="dark-box">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:34px; color:#9CA3AF; margin-bottom:6px;">CLASSIC (6MT / 7DCT)</div>
      <div style="font-size:19px; line-height:1.42; font-weight:600; color:#E5E7EB;">
        • 2 airbags frontales<br>• Cámara de reversa simple<br>• Halógena • Tela • Clúster 3.5"<br>• Clima manual • 4 parlantes
      </div>
    </div>
    <div class="red-box">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:34px; color:#FFFFFF; margin-bottom:6px;">PREMIUM (+US$ 1.000)</div>
      <div style="font-size:19px; line-height:1.42; font-weight:700; color:#FFFFFF;">
        • 6 airbags (front. + lat. + cortina)<br>• Cámara 360° HD • Full LED<br>• Cuero • Eléctrico • Clúster 7"<br>• Clima bizona • 6 parlantes
      </div>
    </div>
  </div>
  <div class="dark-box" style="padding:12px 18px; border-color:#D90429; font-size:16px; font-weight:700; text-align:center;">
    SERIE EN LAS 3: ESC+TCS+RMI • HHC+HDC • TPMS • ISOFIX • Pantalla 10,25" CarPlay/Android Auto • Llave inteligente
  </div>
  <div style="text-align:center; font-size:18px; font-weight:800; color:#FF5A00;">⚠️ Classic 7DCT ($33.900) queda en "tierra de nadie" frente a Premium ($34.900).</div>
"""))

# 05/07 PRECIO, GARANTÍA Y RIVALES
SLIDES.append(shell(5, f"""
  <div class="title-block">
    <div class="kicker">POSICIONAMIENTO OFICIAL EN VENEZUELA</div>
    <h1>PRECIO Y <span class="red">GARANTÍA</span> EN VENEZUELA</h1>
  </div>
  <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
    <div class="dark-box">
      <div class="spec-k">CLASSIC 6MT</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:56px; line-height:1.05;">$29.000</div>
      <div class="spec-s">Solo manual • REF. VE*</div>
    </div>
    <div class="dark-box">
      <div class="spec-k">CLASSIC 7DCT</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:56px; line-height:1.05;">$33.900</div>
      <div class="spec-s">Auto 2 airbags • REF. VE*</div>
    </div>
    <div class="red-box">
      <div style="font-size:14px; font-weight:800; color:#FFE4E6;">PREMIUM 7DCT • CLAVE</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:56px; line-height:1.05;">$34.900</div>
      <div style="font-size:15px; font-weight:800;">+$1.000 = 6 airbags + 360°</div>
    </div>
  </div>
  <div class="dark-box" style="display:flex; align-items:center; justify-content:space-between; border-left:8px solid #FF5A00;">
    <div style="font-size:21px; font-weight:800;">🛡️ GARANTÍA OFICIAL GWM VENEZUELA</div>
    <div style="font-family:'Bebas Neue',sans-serif; font-size:44px; color:#FF5A00;">6 AÑOS O 150.000 KM</div>
  </div>
  <div class="dark-box" style="padding:16px 20px;">
    <div class="spec-k" style="text-align:center; margin-bottom:12px;">RIVALES DEL SEGMENTO EN VENEZUELA (POSICIONAMIENTO)</div>
    <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; text-align:center;">
      <div><img src="{img_r_tiggo}" style="height:120px; object-fit:contain; margin:0 auto;" /><div style="font-size:17px; font-weight:800; margin-top:6px;">Chery Tiggo 4 Pro Max</div></div>
      <div><img src="{img_r_cs35p}" style="height:120px; object-fit:contain; margin:0 auto;" /><div style="font-size:17px; font-weight:800; margin-top:6px;">Changan CS35 Plus</div></div>
      <div><img src="{img_r_cs35m}" style="height:120px; object-fit:contain; margin:0 auto;" /><div style="font-size:17px; font-weight:800; margin-top:6px;">Changan CS35 Max</div></div>
    </div>
  </div>
  <div style="font-size:16px; font-weight:600; color:#9CA3AF; text-align:center;">*Precios referenciales (REF. VE) sujetos a disponibilidad y variación. Validar red de repuestos en tu ciudad.</div>
"""))

# 06/07 VEREDICTO INDEPENDIENTE (@charuautopics)
SLIDES.append(shell(6, f"""
  <div class="title-block">
    <div class="kicker">VEREDICTO INDEPENDIENTE • @CHARUAUTOPICS</div>
    <h1>¿PARA QUIÉN <span class="ora">SÍ</span> Y PARA QUIÉN <span class="red">NO</span>?</h1>
  </div>
  <div class="hero-img" style="height:385px;">
    <img src="{img_white}" style="object-position:center 58%;" />
  </div>
  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div class="dark-box" style="border-left:6px solid #22C55E;">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#22C55E; margin-bottom:6px;">PARA QUIÉN SÍ</div>
      <div style="font-size:19px; line-height:1.42; font-weight:600;">
        • <strong>6MT ($29K):</strong> menor desembolso, caja manual y tamaño C-SUV.<br>
        • <strong>Premium ($34.9K):</strong> prioridad familiar en 6 airbags, 360° HD y confort completo.
      </div>
    </div>
    <div class="dark-box" style="border-left:6px solid #D90429;">
      <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; color:#D90429; margin-bottom:6px;">PARA QUIÉN NO</div>
      <div style="font-size:19px; line-height:1.42; font-weight:600;">
        • Quien busca 4×4 real o despeje off-road alto (es 2WD / 163 mm).<br>
        • Quien evita pagar $33.9K por solo 2 airbags (Classic DCT).
      </div>
    </div>
  </div>
  <div class="dark-box" style="border-left:6px solid #FF5A00; padding:14px 18px; font-size:18px; font-weight:700;">
    <strong style="color:#FF5A00;">ANTES DE FIRMAR:</strong> Si vas por automática, los +$1.000 hacia Premium son la mejor inversión en seguridad del mazo.
  </div>
"""))

# 07/07 DEBATE Y CTA A SEGUIDORES
SLIDES.append(shell(7, f"""
  <div class="title-block">
    <div class="kicker">DEBATE EN COMENTARIOS • @CHARUAUTOPICS</div>
    <h1 style="font-size:66px;">¿CON CUÁL TE <span class="ora">QUEDAS HOY</span>?</h1>
  </div>
  <div class="hero-img" style="height:365px;">
    <img src="{img_coast}" style="object-position:center 60%;" />
  </div>
  <div style="display:flex; flex-direction:column; gap:12px;">
    <div class="dark-box" style="display:flex; justify-content:space-between; align-items:center;">
      <div style="font-size:23px; font-weight:800;"><span style="color:#FF5A00;">1.</span> CLASSIC 6MT (Manual • 2 airbags)</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:40px;">$29.000*</div>
    </div>
    <div class="dark-box" style="display:flex; justify-content:space-between; align-items:center;">
      <div style="font-size:23px; font-weight:800;"><span style="color:#FF5A00;">2.</span> CLASSIC 7DCT (Automática • 2 airbags)</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:40px;">$33.900*</div>
    </div>
    <div class="red-box" style="display:flex; justify-content:space-between; align-items:center;">
      <div style="font-size:23px; font-weight:800;">3. PREMIUM 7DCT (+$1.000 • 6 airbags + 360°)</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:42px;">$34.900*</div>
    </div>
  </div>
  <div class="ora-box" style="text-align:center; padding:14px 18px;">
    <div style="font-family:'Bebas Neue',sans-serif; font-size:36px; letter-spacing:1px;">COMENTA 1, 2 O 3 👇 • GUARDA Y SIGUE A @CHARUAUTOPICS</div>
  </div>
"""))


def main():
    # Clean old 6-slide PNGs
    for old in SLIDES_DIR.glob("*.png"):
        old.unlink()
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
        print(f"Rendered V3 (7-slide) {out_png.name} (1080x1350)")


if __name__ == "__main__":
    main()
