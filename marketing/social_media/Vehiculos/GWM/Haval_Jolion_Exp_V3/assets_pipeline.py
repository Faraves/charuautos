#!/usr/bin/env python3
"""
assets_pipeline.py — Recorta renders reales del GWM Haval Jolion a PNG transparente RGBA
para el Motor de Pósteres Editoriales Automotrices V3 (@charuautopics).
"""
import pathlib
from PIL import Image
from rembg import remove

REPO = pathlib.Path("/home/antigravity/Faraves/charuautos")
ORIG = REPO / "marketing/social_media/Vehiculos/GWM/Haval_Jolion/imagenes_y_posts/assets"
OUT = REPO / "marketing/social_media/Vehiculos/GWM/Haval_Jolion_Exp_V3/assets"
OUT.mkdir(parents=True, exist_ok=True)

SLOTS = {
    "jolion-front.png": ORIG / "haval-jolion-ayers-grey-gwm-venezuela.webp",
    "jolion-rear.png": ORIG / "jolion_classic_rear_vzla.jpg",
    "jolion-side.png": ORIG / "haval_jolion_blue_front_right_cutout.png",
    "jolion-front-classic.png": ORIG / "haval_jolion_classic_6mt_cutout.png",
    "jolion-front-premium.png": ORIG / "haval-jolion-white-gwm-venezuela.webp",
}

def main():
    for dst_name, src in SLOTS.items():
        dst = OUT / dst_name
        if dst.exists():
            im = Image.open(dst)
            print(f"OK (cached) {dst_name}: {im.size} mode={im.mode}")
            continue
        im = Image.open(src).convert("RGBA")
        # Check if already transparent on corners
        px = [im.getpixel((0, 0))[3], im.getpixel((im.width - 1, 0))[3]]
        if max(px) < 20:
            cut = im
        else:
            im.thumbnail((1280, 1280), Image.Resampling.LANCZOS)
            cut = remove(im)
        bbox = cut.getbbox()
        if bbox:
            cut = cut.crop(bbox)
        cut.save(dst)
        print(f"SAVED RGBA cutout {dst_name}: {cut.size}")

if __name__ == "__main__":
    main()
