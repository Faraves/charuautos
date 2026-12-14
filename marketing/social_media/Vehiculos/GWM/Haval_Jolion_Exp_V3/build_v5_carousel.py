#!/usr/bin/env python3
"""
V5 — @charuautopics | FÁBRICA DE CARRUSELES AUTOMOTRICES 4K (AZUL CHARU)
Reads vehicle_config.json, builds ./dist/index.html, and exports
./dist/slides/slide_01.png .. slide_06.png at 2160x2700 px (4K 4:5).
"""
import base64
import json
import os
from pathlib import Path
from PIL import Image, ImageEnhance
from playwright.sync_api import sync_playwright

BASE = Path("/home/antigravity/Faraves/charuautos/marketing/social_media/Vehiculos/GWM/Haval_Jolion_Exp_V3")
CFG_PATH = BASE / "vehicle_config.json"
ASSETS = BASE / "assets"
DIST = BASE / "dist"
SLIDES_DIR = DIST / "slides"
DIST.mkdir(parents=True, exist_ok=True)
SLIDES_DIR.mkdir(parents=True, exist_ok=True)

cfg = json.loads(CFG_PATH.read_text(encoding="utf-8"))

def b64_img(path: Path, enhance_white=False) -> str:
    if enhance_white:
        im = Image.open(path).convert("RGBA")
        rgb = im.convert("RGB")
        rgb = ImageEnhance.Brightness(rgb).enhance(1.12)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.06)
        rgb = ImageEnhance.Color(rgb).enhance(0.85)
        r, g, b = rgb.split()
        out = Image.merge("RGBA", (r, g, b, im.split()[3]))
        tmp = DIST / "_tmp_white.png"
        out.save(tmp, "PNG")
        data = tmp.read_bytes()
        tmp.unlink(missing_ok=True)
    else:
        data = path.read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")

IMG_WHITE = b64_img(ASSETS / "jolion-front-classic.png", enhance_white=True)
IMG_SILVER = b64_img(ASSETS / "jolion-front-premium.png")
IMG_REAR = b64_img(ASSETS / "jolion-rear.png")
IMG_SIDE = b64_img(ASSETS / "jolion-side.png")
IMG_FRONT = b64_img(ASSETS / "jolion-front.png")

FLAGS_SVG = """
<div class="flags">
  <svg viewBox="0 0 60 40" class="flag"><rect width="60" height="40" fill="#003399"/><circle cx="15" cy="14" r="5" fill="#00C8FF"/><circle cx="25" cy="8" r="1.8" fill="#00C8FF"/><circle cx="28" cy="13" r="1.8" fill="#00C8FF"/><circle cx="28" cy="19" r="1.8" fill="#00C8FF"/><circle cx="25" cy="24" r="1.8" fill="#00C8FF"/></svg>
  <svg viewBox="0 0 60 40" class="flag"><rect width="60" height="13.3" fill="#C8CFD8"/><rect y="13.3" width="60" height="13.4" fill="#0057FF"/><rect y="26.7" width="60" height="13.3" fill="#003399"/><circle cx="30" cy="20" r="2" fill="#FFFFFF"/><circle cx="23" cy="21" r="1.6" fill="#FFFFFF"/><circle cx="37" cy="21" r="1.6" fill="#FFFFFF"/></svg>
</div>
"""

STADIUM_SVG = """
<svg class="stadium" viewBox="0 0 1080 120" preserveAspectRatio="none">
  <path d="M0,120 L0,78 L110,62 L240,68 L390,46 L540,40 L690,46 L840,68 L970,62 L1080,78 L1080,120 Z" fill="rgba(0,87,255,0.16)"/>
  <path d="M0,120 L0,92 L180,80 L360,86 L540,66 L720,86 L900,80 L1080,92 L1080,120 Z" fill="rgba(7,9,14,0.88)"/>
</svg>
"""

def header_html(num: int) -> str:
    return f"""
    <header class="hdr">
      <div class="hdr-left">
        <span class="brand-handle">{cfg['handle']}</span>
        <span class="hdr-sep"></span>
        <span class="hdr-label">{cfg['header_label']}</span>
      </div>
      <div class="hdr-num">0{num}/06</div>
    </header>
    """

def footer_html(num: int) -> str:
    dots = "".join(f'<span class="dot {"active" if i == num else ""}"></span>' for i in range(1, 7))
    return f"""
    {STADIUM_SVG}
    <footer class="ftr">
      <div class="ftr-src">Fuente: ficha oficial GWM {cfg['country']} / REF. VE*</div>
      <div class="dots">{dots}</div>
      <div class="ftr-tag">{cfg['origin_badge']}</div>
    </footer>
    """

v = cfg["vehicle"]
m = cfg["mechanics"]
d = cfg["dimensions"]
v0, v1, v2 = cfg["versions"]

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, initial-scale=1.0" />
<title>{v['brand']} {v['model']} {v['engine_badge']} — V5 Azul Charu (@charuautopics)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bebas+Neue&family=Montserrat:ital,wght@0,700;0,800;0,900;1,800;1,900&display=swap" rel="stylesheet">
<style>
  :root {{
    --bg-track: #07090E;
    --bg-panel: #0F1420;
    --blue-primary: #0057FF;
    --blue-deep: #003399;
    --cyan: #00C8FF;
    --white: #FFFFFF;
    --silver: #C8CFD8;
    --titanium: #9AA6B8;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #04060A;
    font-family: 'Montserrat', sans-serif;
    color: var(--white);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 32px;
    padding: 24px 0;
  }}
  .slide {{
    position: relative;
    width: 1080px;
    height: 1350px;
    overflow: hidden;
    background:
      radial-gradient(ellipse 85% 55% at 50% 42%, rgba(0, 87, 255, 0.28), transparent 70%),
      radial-gradient(ellipse 60% 35% at 50% 58%, rgba(0, 200, 255, 0.14), transparent 72%),
      linear-gradient(180deg, #07090E 0%, #0F1420 55%, #05070C 100%);
  }}
  .floor {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 410px;
    background: linear-gradient(180deg, rgba(0, 87, 255, 0.12) 0%, rgba(7, 9, 14, 0.92) 32%, #05070B 100%);
    border-top: 1px solid rgba(0, 200, 255, 0.28);
    z-index: 5;
  }}
  .grid-lines {{
    position: absolute; inset: 0;
    background-image:
      linear-gradient(rgba(0, 200, 255, 0.04) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0, 200, 255, 0.04) 1px, transparent 1px);
    background-size: 60px 60px;
    z-index: 2;
  }}
  .hdr {{
    position: absolute; top: 34px; left: 46px; right: 46px;
    display: flex; justify-content: space-between; align-items: center;
    z-index: 50;
  }}
  .hdr-left {{ display: flex; align-items: center; gap: 14px; }}
  .brand-handle {{
    font-weight: 900; font-size: 24px; letter-spacing: 1px;
    color: var(--cyan);
  }}
  .hdr-sep {{ width: 3px; height: 22px; background: var(--blue-primary); transform: skewX(-14deg); }}
  .hdr-label {{
    font-weight: 800; font-size: 18px; letter-spacing: 2.2px;
    color: var(--silver);
  }}
  .hdr-num {{
    background: linear-gradient(135deg, var(--blue-primary), var(--blue-deep));
    border-left: 4px solid var(--cyan);
    padding: 8px 22px;
    font-family: 'Anton', sans-serif;
    font-size: 28px; letter-spacing: 2px;
    transform: skewX(-12deg);
    box-shadow: 0 6px 24px rgba(0, 87, 255, 0.45);
  }}
  .flags {{
    position: absolute; top: 96px; right: 48px;
    display: flex; gap: 10px; opacity: 0.48; z-index: 10;
  }}
  .flag {{ width: 54px; height: 36px; border: 1px solid rgba(255,255,255,0.22); }}
  .stadium {{
    position: absolute; left: 0; right: 0; bottom: 0; width: 1080px; height: 120px; z-index: 45;
  }}
  .ftr {{
    position: absolute; left: 46px; right: 46px; bottom: 26px;
    display: flex; justify-content: space-between; align-items: center;
    z-index: 50;
  }}
  .ftr-src, .ftr-tag {{ font-size: 15px; font-weight: 700; color: var(--titanium); letter-spacing: 0.6px; }}
  .ftr-tag {{ color: var(--cyan); }}
  .dots {{ display: flex; gap: 10px; }}
  .dot {{ width: 22px; height: 6px; background: rgba(200, 207, 216, 0.25); transform: skewX(-18deg); }}
  .dot.active {{ width: 42px; background: var(--cyan); box-shadow: 0 0 12px var(--cyan); }}

  /* Giant background typography */
  .bg-word {{
    position: absolute; left: 0; right: 0; text-align: center;
    font-family: 'Anton', sans-serif; font-style: italic;
    line-height: 0.85; letter-spacing: 4px;
    user-select: none; z-index: 20;
  }}
  .kicker {{
    display: inline-block;
    background: rgba(0, 87, 255, 0.22);
    border-left: 5px solid var(--cyan);
    padding: 8px 20px;
    font-size: 20px; font-weight: 900; letter-spacing: 3px;
    color: var(--cyan);
    transform: skewX(-10deg);
  }}
  .title-main {{
    font-family: 'Anton', sans-serif;
    font-style: italic;
    font-size: 82px;
    line-height: 0.96;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-top: 14px;
    text-shadow: 0 8px 28px rgba(0,0,0,0.65);
  }}
  .title-main .accent {{ color: var(--cyan); }}
  .title-sub {{
    font-size: 24px; font-weight: 800; font-style: italic;
    color: var(--silver); margin-top: 12px; letter-spacing: 0.8px;
  }}

  /* Car hero layers */
  .car-hero {{
    position: absolute; z-index: 30;
    filter: drop-shadow(0 28px 34px rgba(0,0,0,0.88)) drop-shadow(0 0 24px rgba(0, 87, 255, 0.22));
  }}
  .car-refl {{
    position: absolute; z-index: 18;
    transform: scaleY(-1);
    opacity: 0.22;
    filter: blur(3px);
    mask-image: linear-gradient(to bottom, rgba(0,0,0,0.9), transparent 55%);
    -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,0.9), transparent 55%);
  }}

  /* Diagonal racing panels (no dashboard border-radius cards) */
  .diag-band {{
    clip-path: polygon(18px 0, 100% 0, calc(100% - 18px) 100%, 0 100%);
    padding: 18px 30px;
  }}
  .diag-blue {{
    background: linear-gradient(135deg, var(--blue-primary), var(--blue-deep));
    border-left: 6px solid var(--cyan);
  }}
  .diag-dark {{
    background: rgba(15, 20, 32, 0.92);
    border-left: 6px solid var(--blue-primary);
  }}
  .ver-tag {{
    position: absolute; z-index: 42;
    background: rgba(7, 9, 14, 0.85);
    border-left: 4px solid var(--cyan);
    padding: 6px 16px;
    font-size: 16px; font-weight: 900; letter-spacing: 2px;
    color: var(--white);
    transform: skewX(-10deg);
  }}

  /* Slide 01 */
  #s1 .top-copy {{ position: absolute; top: 112px; left: 46px; right: 46px; z-index: 40; }}
  #s1 .bg-word {{ top: 380px; font-size: 235px; color: rgba(255,255,255,0.08); }}
  #s1 .bg-word .b2 {{ color: rgba(0, 87, 255, 0.24); font-size: 170px; display: block; margin-top: -12px; }}
  #s1 .car-hero {{ width: 920px; left: 80px; top: 530px; }}
  #s1 .car-refl {{ width: 920px; left: 80px; top: 935px; }}
  #s1 .bottom-banners {{
    position: absolute; left: 46px; right: 46px; bottom: 108px;
    display: grid; grid-template-columns: 1fr 1.25fr; gap: 18px; z-index: 40;
  }}
  .b-lbl {{ font-size: 16px; font-weight: 800; letter-spacing: 1.5px; color: var(--cyan); }}
  .b-val {{ font-family: 'Anton', sans-serif; font-size: 46px; letter-spacing: 1px; line-height: 1.05; margin-top: 4px; }}
  .b-sub {{ font-size: 17px; font-weight: 800; color: var(--silver); margin-top: 4px; }}

  /* Slide 02 */
  #s2 .top-copy {{ position: absolute; top: 104px; left: 46px; right: 46px; z-index: 40; }}
  #s2 .spec-grid {{
    position: absolute; top: 300px; left: 46px; right: 46px;
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px 20px; z-index: 40;
  }}
  .spec-item {{
    display: flex; align-items: center; gap: 16px;
    background: rgba(15, 20, 32, 0.86);
    border-left: 6px solid var(--blue-primary);
    padding: 14px 18px;
    clip-path: polygon(0 0, 100% 0, calc(100% - 12px) 100%, 0 100%);
  }}
  .spec-slash {{ width: 6px; height: 48px; background: var(--cyan); transform: skewX(-14deg); flex-shrink: 0; }}
  .spec-k {{ font-size: 14px; font-weight: 800; letter-spacing: 1.8px; color: var(--titanium); text-transform: uppercase; }}
  .spec-v {{ font-family: 'Anton', sans-serif; font-size: 30px; letter-spacing: 0.8px; color: var(--white); line-height: 1.05; }}
  #s2 .car-hero {{ width: 760px; left: 160px; top: 755px; }}
  #s2 .callout {{
    position: absolute; left: 46px; right: 46px; bottom: 100px; z-index: 40;
    background: rgba(0, 51, 153, 0.35); border-left: 6px solid var(--cyan);
    padding: 14px 22px; font-size: 18px; font-weight: 700; color: var(--silver); line-height: 1.35;
  }}
  #s2 .callout strong {{ color: var(--white); }}

  /* Slide 03 */
  #s3 .top-copy {{ position: absolute; top: 104px; left: 46px; right: 46px; z-index: 40; }}
  #s3 .bp-side {{
    position: absolute; top: 315px; left: 70px; width: 940px; height: 390px; z-index: 30;
    display: flex; align-items: center; justify-content: center;
  }}
  #s3 .bp-side img {{ width: 820px; filter: drop-shadow(0 18px 24px rgba(0,0,0,0.75)); }}
  .dim-line {{
    position: absolute; border-color: var(--cyan); z-index: 35;
    font-family: 'Anton', sans-serif; font-size: 24px; letter-spacing: 1px; color: var(--cyan);
    text-shadow: 0 2px 10px #000;
  }}
  #s3 .orthos-row {{
    position: absolute; top: 735px; left: 46px; right: 46px;
    display: grid; grid-template-columns: 1fr 1fr; gap: 20px; z-index: 30;
  }}
  .ortho-box {{
    background: rgba(15, 20, 32, 0.72); border-top: 3px solid var(--blue-primary);
    padding: 14px; text-align: center;
  }}
  .ortho-box img {{ height: 155px; filter: drop-shadow(0 12px 16px rgba(0,0,0,0.7)); }}
  .ortho-lbl {{ font-size: 16px; font-weight: 900; color: var(--cyan); letter-spacing: 1.5px; margin-top: 6px; }}
  #s3 .cap-row {{
    position: absolute; top: 990px; left: 46px; right: 46px;
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; z-index: 40;
  }}
  .cap-badge {{
    background: linear-gradient(135deg, rgba(0,87,255,0.28), rgba(15,20,32,0.92));
    border-left: 5px solid var(--cyan); padding: 14px 18px;
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
  }}
  .cap-k {{ font-size: 14px; font-weight: 800; color: var(--titanium); letter-spacing: 1.5px; }}
  .cap-v {{ font-family: 'Anton', sans-serif; font-size: 32px; color: var(--white); margin-top: 2px; }}
  #s3 .ve-strip {{
    position: absolute; left: 46px; right: 46px; bottom: 100px; z-index: 40;
    background: rgba(15, 20, 32, 0.9); border-left: 5px solid var(--blue-primary);
    padding: 14px 20px; font-size: 18px; font-weight: 700; color: var(--silver);
  }}

  /* Slide 04 — Split Classic White vs Premium Silver */
  #s4 {{
    background:
      linear-gradient(90deg, rgba(30, 40, 58, 0.96) 0%, rgba(18, 25, 38, 0.96) 49.6%, #00C8FF 49.6%, #00C8FF 50.4%, rgba(7, 14, 32, 0.98) 50.4%, rgba(0, 51, 153, 0.65) 100%);
  }}
  #s4 .top-copy {{ position: absolute; top: 104px; left: 46px; right: 46px; z-index: 40; text-align: center; }}
  #s4 .split-cars {{
    position: absolute; top: 315px; left: 0; right: 0; height: 290px; z-index: 30;
    display: flex; justify-content: space-between; align-items: flex-end; padding: 0 24px;
  }}
  #s4 .split-cars img.left {{ width: 500px; transform: scaleX(-1); filter: drop-shadow(0 20px 24px rgba(0,0,0,0.8)); }}
  #s4 .split-cars img.right {{ width: 500px; filter: drop-shadow(0 20px 24px rgba(0,0,0,0.85)) drop-shadow(0 0 18px rgba(0,200,255,0.3)); }}
  #s4 .cols {{
    position: absolute; top: 625px; left: 40px; right: 40px;
    display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 40;
  }}
  .col-panel {{
    padding: 20px 22px;
    clip-path: polygon(0 0, 100% 0, calc(100% - 14px) 100%, 0 100%);
  }}
  .col-classic {{ background: rgba(15, 20, 32, 0.92); border-left: 6px solid var(--silver); }}
  .col-premium {{ background: linear-gradient(160deg, rgba(0, 87, 255, 0.36), rgba(7, 9, 14, 0.95)); border-left: 6px solid var(--cyan); }}
  .col-h {{ font-family: 'Anton', sans-serif; font-size: 34px; letter-spacing: 1px; }}
  .col-p {{ font-size: 18px; font-weight: 900; color: var(--cyan); margin-bottom: 12px; }}
  .col-list {{ list-style: none; display: flex; flex-direction: column; gap: 8px; font-size: 19px; font-weight: 700; color: var(--silver); }}
  .col-premium .col-list {{ color: var(--white); }}
  #s4 .common-bar {{
    position: absolute; left: 40px; right: 40px; bottom: 162px; z-index: 40;
    background: rgba(7, 9, 14, 0.92); border-left: 5px solid var(--blue-primary);
    padding: 12px 18px; font-size: 16px; font-weight: 800; color: var(--silver);
  }}
  #s4 .alert-bar {{
    position: absolute; left: 40px; right: 40px; bottom: 98px; z-index: 40;
    background: linear-gradient(90deg, var(--blue-primary), var(--blue-deep));
    border-left: 6px solid var(--cyan);
    padding: 12px 18px; font-size: 18px; font-weight: 900; color: var(--white);
  }}

  /* Slide 05 */
  #s5 .top-copy {{ position: absolute; top: 104px; left: 46px; right: 46px; z-index: 40; }}
  #s5 .main-grid {{
    position: absolute; top: 270px; left: 46px; right: 46px;
    display: grid; grid-template-columns: 1.25fr 0.95fr; gap: 24px; z-index: 40;
  }}
  .price-stack {{ display: flex; flex-direction: column; gap: 14px; }}
  .p-box {{
    background: rgba(15, 20, 32, 0.9); border-left: 6px solid var(--blue-primary);
    padding: 16px 20px; clip-path: polygon(0 0, 100% 0, calc(100% - 14px) 100%, 0 100%);
  }}
  .p-box.top {{
    background: linear-gradient(135deg, var(--blue-primary), var(--blue-deep));
    border-left: 6px solid var(--cyan);
  }}
  .p-name {{ font-size: 17px; font-weight: 900; letter-spacing: 1.5px; color: var(--silver); }}
  .p-box.top .p-name {{ color: var(--cyan); }}
  .p-usd {{ font-family: 'Anton', sans-serif; font-size: 46px; line-height: 1.02; }}
  .p-note {{ font-size: 15px; font-weight: 800; color: var(--white); margin-top: 4px; }}
  .shield-box {{
    margin-top: 14px;
    background: rgba(0, 87, 255, 0.18); border: 2px solid var(--cyan);
    padding: 16px 20px; display: flex; align-items: center; gap: 16px;
  }}
  .shield-t {{ font-family: 'Anton', sans-serif; font-size: 32px; color: var(--white); line-height: 1.05; }}
  .rivals-col {{ display: flex; flex-direction: column; gap: 14px; }}
  .riv-hdr {{
    background: var(--blue-primary); padding: 10px 18px;
    font-family: 'Anton', sans-serif; font-size: 28px; letter-spacing: 1.5px;
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
  }}
  .riv-item {{
    background: rgba(15, 20, 32, 0.9); border-left: 5px solid var(--cyan);
    padding: 16px 18px; font-size: 22px; font-weight: 900; color: var(--white);
  }}
  .riv-sub {{ font-size: 14px; font-weight: 700; color: var(--titanium); margin-top: 4px; }}
  #s5 .car-hero {{ width: 690px; left: 30px; top: 880px; }}
  #s5 .note-box {{
    position: absolute; right: 46px; bottom: 112px; width: 350px; z-index: 40;
    background: rgba(15, 20, 32, 0.9); border-left: 4px solid var(--blue-primary);
    padding: 14px 16px; font-size: 15px; font-weight: 700; color: var(--titanium); line-height: 1.35;
  }}

  /* Slide 06 */
  #s6 .top-copy {{ position: absolute; top: 104px; left: 46px; right: 46px; z-index: 40; }}
  #s6 .verdict-grid {{
    position: absolute; top: 280px; left: 46px; right: 46px;
    display: grid; grid-template-columns: 1fr 1fr; gap: 22px; z-index: 40;
  }}
  .v-card {{
    background: rgba(15, 20, 32, 0.92); padding: 22px 24px;
    clip-path: polygon(0 0, 100% 0, calc(100% - 16px) 100%, 0 100%);
  }}
  .v-yes {{ border-left: 7px solid var(--cyan); }}
  .v-no {{ border-left: 7px solid var(--blue-primary); }}
  .v-h {{ font-family: 'Anton', sans-serif; font-size: 36px; letter-spacing: 1px; margin-bottom: 14px; }}
  .v-yes .v-h {{ color: var(--cyan); }}
  .v-no .v-h {{ color: var(--silver); }}
  .v-ul {{ list-style: none; display: flex; flex-direction: column; gap: 14px; font-size: 21px; font-weight: 700; line-height: 1.35; color: var(--white); }}
  #s6 .car-hero {{ width: 700px; left: 190px; top: 690px; }}
  #s6 .before-sign {{
    position: absolute; left: 46px; right: 46px; bottom: 204px; z-index: 40;
    background: rgba(0, 51, 153, 0.42); border-left: 6px solid var(--cyan);
    padding: 16px 22px; font-size: 20px; font-weight: 800; color: var(--white);
  }}
  #s6 .cta-band {{
    position: absolute; left: 46px; right: 46px; bottom: 102px; z-index: 40;
    background: linear-gradient(135deg, var(--blue-primary), var(--blue-deep));
    border-left: 6px solid var(--cyan);
    padding: 18px 24px; text-align: center;
    font-family: 'Anton', sans-serif; font-size: 32px; letter-spacing: 1.2px;
    clip-path: polygon(16px 0, 100% 0, calc(100% - 16px) 100%, 0 100%);
  }}
</style>
</head>
<body>

<!-- SLIDE 01: PORTADA (BLANCO CLASSIC) -->
<section class="slide" id="s1">
  <div class="grid-lines"></div>
  <div class="floor"></div>
  {FLAGS_SVG}
  {header_html(1)}
  <div class="top-copy">
    <div class="kicker">{v['segment']} • {cfg['country']} • {cfg['origin_badge']}</div>
    <h1 class="title-main">{v['brand']} {v['model']} <span class="accent">{v['engine_badge']}</span></h1>
    <div class="title-sub">{cfg['hook_question']}</div>
  </div>
  <div class="bg-word">{v['model']}<span class="b2">{v['engine_badge']}</span></div>
  <div class="ver-tag" style="top: 525px; left: 48px;">VERSIÓN CLASSIC • BLANCO PERLA</div>
  <img class="car-refl" src="{IMG_WHITE}" alt="" />
  <img class="car-hero" src="{IMG_WHITE}" alt="Haval Jolion Classic Blanco" />
  <div class="bottom-banners">
    <div class="diag-band diag-dark">
      <div class="b-lbl">ENTRADA REF. VE*</div>
      <div class="b-val">DESDE {cfg['price_entry']}</div>
      <div class="b-sub">SOLO VERSIÓN CLASSIC 6MT</div>
    </div>
    <div class="diag-band diag-blue">
      <div class="b-lbl">SALTO CLASSIC DCT → PREMIUM</div>
      <div class="b-val">{cfg['price_gap']}</div>
      <div class="b-sub">{cfg['gap_summary']}</div>
    </div>
  </div>
  {footer_html(1)}
</section>

<!-- SLIDE 02: MECÁNICA -->
<section class="slide" id="s2">
  <div class="grid-lines"></div>
  <div class="floor"></div>
  {FLAGS_SVG}
  {header_html(2)}
  <div class="top-copy">
    <div class="kicker">MECÁNICA EN LENGUAJE REAL</div>
    <h1 class="title-main">1.5T DE <span class="accent">CADENA METÁLICA</span></h1>
    <div class="title-sub">{m['engine']} • {m['chain']}</div>
  </div>
  <div class="spec-grid">
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">MOTOR</div><div class="spec-v">{m['engine']}</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">POTENCIA</div><div class="spec-v">141 HP @ 5.600–6.000</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">TORQUE</div><div class="spec-v">210 Nm @ 2.000–4.500</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">TRANSMISIÓN</div><div class="spec-v">6MT / 7DCT</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">TRACCIÓN</div><div class="spec-v">{m['traction']}</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">TANQUE</div><div class="spec-v">{m['tank_l']}</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">CONSUMO MIXTO</div><div class="spec-v">12,6 / 12,9 km/L</div></div></div>
    <div class="spec-item"><div class="spec-slash"></div><div><div class="spec-k">FRENOS</div><div class="spec-v">{m['brakes']}</div></div></div>
  </div>
  <img class="car-hero" src="{IMG_REAR}" alt="Haval Jolion 3/4 Trasero" />
  <div class="callout">
    <strong>CADENA METÁLICA:</strong> sin cambio periódico de correa. La 7DCT exige tacto suave en tráfico denso; peso oficial {m['weight']}.
  </div>
  {footer_html(2)}
</section>

<!-- SLIDE 03: DIMENSIONES Y CAPACIDADES -->
<section class="slide" id="s3">
  <div class="grid-lines"></div>
  <div class="floor" style="height: 300px;"></div>
  {FLAGS_SVG}
  {header_html(3)}
  <div class="top-copy">
    <div class="kicker">ESPACIO Y VIDA REAL EN {cfg['country']}</div>
    <h1 class="title-main">DIMENSIONES Y <span class="accent">CAPACIDADES</span></h1>
    <div class="title-sub">TAMAÑO REAL DE C-SUV PARA {d['seats'].upper()}</div>
  </div>
  <div class="bp-side">
    <img src="{IMG_SIDE}" alt="Perfil lateral Jolion" />
    <div class="dim-line" style="top: 8px; left: 90px; right: 90px; border-bottom: 2px solid #00C8FF; text-align: center; padding-bottom: 4px;">LARGO {d['length_mm']}</div>
    <div class="dim-line" style="bottom: 12px; left: 230px; right: 230px; border-top: 2px solid #00C8FF; text-align: center; padding-top: 4px;">ENTRE EJES {d['wheelbase_mm']}</div>
    <div class="dim-line" style="right: 0px; top: 95px; bottom: 85px; border-left: 2px solid #00C8FF; padding-left: 10px; display: flex; align-items: center;">ALTO<br/>{d['height_mm']}</div>
  </div>
  <div class="orthos-row">
    <div class="ortho-box">
      <img src="{IMG_FRONT}" alt="Frontal Jolion" />
      <div class="ortho-lbl">ANCHO TOTAL: {d['width_mm']}</div>
    </div>
    <div class="ortho-box">
      <img src="{IMG_REAR}" alt="Trasera Jolion" />
      <div class="ortho-lbl">DESPEJE AL SUELO: {d['clearance_mm']}</div>
    </div>
  </div>
  <div class="cap-row">
    <div class="cap-badge"><div class="cap-k">PESO REFERENCIAL</div><div class="cap-v">{m['weight']}</div></div>
    <div class="cap-badge"><div class="cap-k">MALETERO</div><div class="cap-v">{d['trunk_l']}</div></div>
    <div class="cap-badge"><div class="cap-k">CAPACIDAD</div><div class="cap-v">{d['seats'].upper()}</div></div>
  </div>
  <div class="ve-strip">
    Neumático <strong>{d['tire']}</strong> (flanco alto para irregularidades) • Eje trasero: <strong>{d['rear_axle']}</strong> • Protector de cárter de serie
  </div>
  {footer_html(3)}
</section>

<!-- SLIDE 04: EL DILEMA 2 VS 6 AIRBAGS (SPLIT CLASSIC BLANCO VS PREMIUM PLATA) -->
<section class="slide" id="s4">
  <div class="grid-lines"></div>
  {header_html(4)}
  <div class="top-copy">
    <div class="kicker">EL SLIDE CLAVE DE DECISIÓN</div>
    <h1 class="title-main">LA MAYOR BRECHA: <span class="accent">2 VS 6 AIRBAGS</span></h1>
    <div class="title-sub">POR {cfg['price_gap']} SOBRE CLASSIC DCT CAMBIA TODO EL EQUIPO</div>
  </div>
  <div class="split-cars">
    <img class="left" src="{IMG_WHITE}" alt="Classic Blanco" />
    <img class="right" src="{IMG_SILVER}" alt="Premium Plata" />
  </div>
  <div class="cols">
    <div class="col-panel col-classic">
      <div class="col-h">CLASSIC (6MT / 7DCT)</div>
      <div class="col-p">BLANCO PERLA • {v0['price_usd']} / {v1['price_usd']}</div>
      <ul class="col-list">
        {"".join(f"<li>▪ {f}</li>" for f in v0["features"])}
      </ul>
    </div>
    <div class="col-panel col-premium">
      <div class="col-h">PREMIUM 7DCT</div>
      <div class="col-p">PLATA METÁLICA • {v2['price_usd']} ({cfg['price_gap']})</div>
      <ul class="col-list">
        {"".join(f"<li>✦ {f}</li>" for f in v2["features"])}
      </ul>
    </div>
  </div>
  <div class="common-bar">SERIE EN LAS 3 VERSIONES: {cfg['common_features']}</div>
  <div class="alert-bar">⚠ Classic 7DCT ({v1['price_usd']}) queda en tierra de nadie frente a Premium ({v2['price_usd']}).</div>
  {footer_html(4)}
</section>

<!-- SLIDE 05: PRECIO, GARANTÍA Y RIVALES (PLATA PREMIUM) -->
<section class="slide" id="s5">
  <div class="grid-lines"></div>
  <div class="floor" style="height: 360px;"></div>
  {FLAGS_SVG}
  {header_html(5)}
  <div class="top-copy">
    <div class="kicker">PRECIO REF. VE* Y POSICIONAMIENTO</div>
    <h1 class="title-main">PRECIO, GARANTÍA <span class="accent">Y RIVALES</span></h1>
  </div>
  <div class="main-grid">
    <div class="price-stack">
      <div class="p-box">
        <div class="p-name">{v0['name']} ({v0['alias'].upper()})</div>
        <div class="p-usd">{v0['price_usd']}</div>
      </div>
      <div class="p-box">
        <div class="p-name">{v1['name']} ({v1['alias'].upper()})</div>
        <div class="p-usd">{v1['price_usd']}</div>
      </div>
      <div class="p-box top">
        <div class="p-name">{v2['name']} • PUNTO CLAVE</div>
        <div class="p-usd">{v2['price_usd']}</div>
        <div class="p-note">{cfg['price_gap']} = {cfg['gap_summary']}</div>
      </div>
      <div class="shield-box">
        <svg width="56" height="64" viewBox="0 0 56 64"><path d="M28 2L4 12v18c0 16 10 28 24 32 14-4 24-16 24-32V12L28 2z" fill="#0057FF" stroke="#00C8FF" stroke-width="3"/><path d="M18 32l7 7 14-16" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div>
          <div class="cap-k">GARANTÍA OFICIAL GWM VE</div>
          <div class="shield-t">{cfg['warranty']}</div>
        </div>
      </div>
    </div>
    <div class="rivals-col">
      <div class="riv-hdr">RIVALES DEL SEGMENTO</div>
      {"".join(f'<div class="riv-item">{r}<div class="riv-sub">Competidor directo SUV compacto en VE</div></div>' for r in cfg['rivals'])}
    </div>
  </div>
  <img class="car-hero" src="{IMG_SILVER}" alt="Haval Jolion Premium Plata" />
  <div class="note-box">Precios referenciales REF. VE* (ficha oficial). Validar disponibilidad y red de repuestos en tu ciudad.</div>
  {footer_html(5)}
</section>

<!-- SLIDE 06: VEREDICTO Y CIERRE (PLATA PREMIUM) -->
<section class="slide" id="s6">
  <div class="grid-lines"></div>
  <div class="floor" style="height: 460px;"></div>
  {FLAGS_SVG}
  {header_html(6)}
  <div class="top-copy">
    <div class="kicker">VEREDICTO INDEPENDIENTE • {cfg['handle']}</div>
    <h1 class="title-main">¿PARA QUIÉN SÍ <span class="accent">Y PARA QUIÉN NO?</span></h1>
  </div>
  <div class="verdict-grid">
    <div class="v-card v-yes">
      <div class="v-h">PARA QUIÉN SÍ</div>
      <ul class="v-ul">
        {"".join(f"<li>✦ {item}</li>" for item in cfg['verdict_yes'])}
      </ul>
    </div>
    <div class="v-card v-no">
      <div class="v-h">PARA QUIÉN NO</div>
      <ul class="v-ul">
        {"".join(f"<li>▪ {item}</li>" for item in cfg['verdict_no'])}
      </ul>
    </div>
  </div>
  <img class="car-hero" src="{IMG_SILVER}" alt="Haval Jolion Premium Plata" />
  <div class="before-sign"><strong>ANTES DE FIRMAR:</strong> {cfg['before_sign']}</div>
  <div class="cta-band">COMENTA 1 (6MT), 2 (CLASSIC DCT) O 3 (PREMIUM DCT) 👇</div>
  {footer_html(6)}
</section>

</body>
</html>
"""

(DIST / "index.html").write_text(html, encoding="utf-8")
(BASE / "index.html").write_text(html, encoding="utf-8")
print("Wrote dist/index.html and index.html")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    page.goto(f"file://{(DIST / 'index.html').resolve()}", wait_until="networkidle")
    page.wait_for_timeout(800)
    for i in range(1, 7):
        el = page.locator(f"#s{i}")
        out_path = SLIDES_DIR / f"slide_0{i}.png"
        el.screenshot(path=str(out_path))
        im = Image.open(out_path)
        print(f"Exported {out_path.name}: {im.size} ({out_path.stat().st_size // 1024} KB)")
    browser.close()
