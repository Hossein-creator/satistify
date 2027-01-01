#!/usr/bin/env python3
"""KI-Bilder für Sa 02.01.2027: Cat scratch (Body From the Inside).
Wie ki_assets_0101.py (Code-Vorlage, dann SDXL-Turbo img2img, Sprites mit rembg):
  python3 tools/ki_assets_0102.py vorlagen | ki [name ...] | sprites | arm <seed>
Neu (Stil-Log): Wohnzimmer-Sofa mit Strickdecke (Winter, warmes Lampenlicht), Querschnitt selbst petrol/türkis eingefärbt.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koerper as K                    # noqa: E402
from koerper import W, H              # noqa: E402
from ki_assets_1212 import tissue_vorlage   # noqa: E402
import ki_assets_0101 as P0101        # noqa: E402

VID = os.path.join(os.path.dirname(HERE), "videos")
D_CS = os.path.join(VID, "2027-01-02-cat-scratch-en", "assets")
os.makedirs(os.path.join(D_CS, "vorlage"), exist_ok=True)


def scene_sofa():
    """Wohnzimmer: rotbraunes Sofa oben, cremefarbene Strickdecke unten, warme Lampe links oben. Mitte frei für den Arm."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 50, 21)
    sofa = np.array((120, 46, 36), np.float32) * (0.75 + 0.4 * n1)[..., None]
    knit = np.array((222, 206, 180), np.float32) * (0.85 + 0.2 * n1)[..., None]
    stitch = (np.sin(xs / 14.0) * np.sin(ys / 22.0 + np.sin(xs / 14.0)) > 0.2).astype(np.float32)
    knit = knit * (0.88 + 0.12 * stitch[..., None])
    top = (ys < 980).astype(np.float32)[..., None]
    base = sofa * top + knit * (1 - top)
    base += np.array((255, 200, 120), np.float32) * 0.35 * np.exp(-(((xs - 180) / 380) ** 2 + ((ys - 220) / 320) ** 2))[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in (420, 760):                                    # Sofa-Polsternähte
        d.line([(0, y), (W, y + 20)], fill=(80, 28, 22, 255), width=10)
    d.ellipse([700, 120, 1020, 420], fill=(200, 160, 90, 255))   # Kissen
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))
    return img.convert("RGB")


def sprite_paw():
    """Orange getigerte Katzenpfote mit 4 ausgefahrenen Krallen, hellgrauer Grund."""
    S = 1024
    img = Image.new("RGBA", (S, S), (210, 210, 210, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(330, 1024), (700, 1024), (680, 560), (350, 560)], fill=(214, 130, 60, 255))     # Bein
    for k in range(6):
        d.line([(350, 620 + k * 70), (690, 600 + k * 70)], fill=(170, 90, 40, 255), width=20)
    d.ellipse([280, 360, 760, 700], fill=(222, 140, 70, 255))                              # Pfote
    for k, (x, y) in enumerate(((330, 300), (440, 250), (560, 250), (670, 300))):          # Zehen + Krallen
        d.ellipse([x - 70, y - 70, x + 70, y + 80], fill=(226, 146, 76, 255))
        tip = (x + (k - 1.5) * 30, y - 230)
        d.polygon([(x - 22, y - 50), (x + 22, y - 50), tip], fill=(245, 240, 232, 255))
    d.ellipse([430, 470, 610, 620], fill=(230, 140, 150, 255))                             # Ballen
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    return img.convert("RGB")


def tissue_teal():
    """PS-Querschnitt, selbst petrol/türkis eingefärbt (Gefäße bleiben rot)."""
    a = np.asarray(tissue_vorlage(), np.float32)
    g = a.mean(-1, keepdims=True)
    red = np.clip((a[..., :1] - a[..., 1:2] - 95) / 50, 0, 1)
    cool = g * np.array((0.5, 0.88, 0.84), np.float32) + np.array((-4, 10, 8), np.float32)
    out = cool * (1 - red) + a * red
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


JOBS = {
    "cs_scene": (scene_sofa, D_CS, "photo of a cozy living room in winter, dark red velvet sofa in the back, a cream chunky knitted wool blanket in the front, warm golden lamp light from the top left, realistic interior photography, shallow depth of field", 0.6, "576x1024"),
    "cs_sprite": (sprite_paw, D_CS, "macro photo of a single orange tabby cat paw reaching forward with four sharp white claws fully extended, soft fur, pink paw pad, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "cs_tissue": (tissue_teal, D_CS, "medical 3d render of a human skin cross section, epidermis and dermis layers with visible cells, crimson blood vessels with red blood cells, pale fat cells at the bottom, deep teal and petrol green tissue, dark background, educational anatomy illustration, high detail", 0.6, "576x1024"),
}
SEEDS = (5, 9, 13)


def vorlagen():
    for name, (fn, dd, *_r) in JOBS.items():
        p = os.path.join(dd, "vorlage", name + ".png")
        fn().save(p)
        print(p)


def arm(seed):
    """KI-Arm aus dem Bienen-Video (Stichstelle 560/1185) auf das Sofa setzen (gleiche Technik wie 01.01.)."""
    P0101.D_NE = D_CS
    src = os.path.join(D_CS, "vorlage", f"cs_scene_s{seed}.png")
    tmp = os.path.join(D_CS, "vorlage", f"ne_scene_s{seed}.png")
    Image.open(src).save(tmp)
    P0101.arm(seed)
    os.remove(tmp)


if __name__ == "__main__":
    P0101.JOBS = JOBS
    P0101.D_NE = D_CS
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen()
    elif cmd == "ki":
        P0101.ki(sys.argv[2:] or list(JOBS))
    elif cmd == "sprites":
        P0101.sprites()
    elif cmd == "arm":
        arm(int(sys.argv[2]))
