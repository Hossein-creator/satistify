#!/usr/bin/env python3
"""KI-Bilder für Mo 14.12.2026: Quallenstich, Blauer Fleck, Hirnfrost.

Wie ki_assets_1313.py (Code-Vorlage, dann SDXL-Turbo img2img):
  python3 tools/ki_assets_1414.py vorlagen
  python3 tools/ki_assets_1414.py ki [name ...]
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
from ki_assets_1212 import shade_limb, oval, tissue_vorlage   # noqa: E402

VID = os.path.join(os.path.dirname(HERE), "videos")
D_JEL = os.path.join(VID, "2026-12-14-jellyfish-sting-en", "assets")
D_BRU = os.path.join(VID, "2026-12-14-bruise-en", "assets")
D_FRZ = os.path.join(VID, "2026-12-14-brain-freeze-en", "assets")
for d_ in (D_JEL, D_BRU, D_FRZ):
    os.makedirs(os.path.join(d_, "vorlage"), exist_ok=True)


def scene_jelly():
    """Unterschenkel schräg im flachen, klaren Meerwasser von oben, Sand; Qualle oben rechts. Stichstelle (560, 1180)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 91)
    n2 = K.vnoise(W, H, 6, 92, 2)
    sand = np.array((214, 196, 150), np.float32) * (0.75 + 0.2 * n1 + 0.1 * n2)[..., None]
    water = np.array((40, 150, 170), np.float32)
    caus = 0.5 + 0.5 * np.sin(xs / 38 + np.sin(ys / 50) * 3) * np.sin(ys / 44 + np.sin(xs / 57) * 3)
    bg = sand * 0.55 + water * 0.45 + np.array((90, 140, 130), np.float32) * 0.25 * caus[..., None]
    outline = [(-40, 1000), (300, 1060), (620, 1120), (860, 1160), (1120, 1190),
               (1120, 1380), (860, 1350), (620, 1330), (300, 1290), (-40, 1250)]
    out, _ = shade_limb(bg, outline, skin=(222, 176, 150), light=(-0.3, -0.7))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    K.aa_poly(lay, oval(790, 640, 190, 130, 0.1), (230, 200, 240, 150))        # Quallenschirm
    K.aa_poly(lay, oval(790, 630, 110, 70, 0.1), (250, 170, 220, 150))
    for k in range(4):                                                          # Mund-Arme
        d.ellipse([735 + k * 30, 600, 760 + k * 30, 660], fill=(255, 150, 210, 140))
    for k in range(9):                                                          # Tentakel
        x0 = 640 + k * 36
        pts = [(x0 + 40 * math.sin(j * 0.35 + k), 740 + j * 32) for j in range(16)]
        d.line(pts, fill=(255, 190, 230, 160), width=5, joint="curve")
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    return img.convert("RGB")


def scene_bruise():
    """Schienbein von der Seite stößt gegen die Ecke eines Holz-Couchtischs, Wohnzimmer. Stoßstelle (560, 1160)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 60, 101)
    room = np.array((120, 112, 104), np.float32) * (0.6 + 0.5 * n1)[..., None]
    room += np.array((255, 200, 140), np.float32) * 0.25 * np.exp(-(((xs - 250) / 380) ** 2 + ((ys - 400) / 300) ** 2))[..., None]
    carpet = np.array((150, 120, 100), np.float32) * (0.7 + 0.2 * K.vnoise(W, H, 4, 102, 2))[..., None]
    gm = np.clip((ys - 1500) / 8 + 0.5, 0, 1)[..., None]
    bg = room * (1 - gm) + carpet * gm
    img0 = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(568, 1124), (1120, 1060), (1120, 1150), (568, 1214)], fill=(120, 74, 40, 255))   # Tischplatte
    d.polygon([(568, 1214), (1120, 1150), (1120, 1180), (568, 1244)], fill=(80, 48, 26, 255))
    d.rectangle([580, 1244, 620, 1640], fill=(90, 54, 30, 255))                                 # Tischbein
    img0.alpha_composite(lay)
    bg2 = np.asarray(img0.convert("RGB"), np.float32)
    leg = [(80, -40), (330, -40), (420, 600), (560, 1100), (580, 1300), (560, 1700), (520, 1960),
           (300, 1960), (330, 1700), (360, 1300), (340, 1100), (220, 600)]
    out, _ = shade_limb(bg2, leg, skin=(226, 172, 142), light=(-0.6, -0.4))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGB")


def scene_freeze():
    """Gläserner Kopf im Profil (schaut nach links), Eiswaffel am Mund, Gehirn sichtbar. Gaumen (430, 1030)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.array((14, 40, 44), np.float32) + np.array((40, 120, 110), np.float32) * np.exp(
        -(((xs - 560) / 520) ** 2 + ((ys - 860) / 600) ** 2))[..., None]
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    head = [(700, 420), (560, 430), (440, 500), (380, 610), (360, 720), (330, 800), (300, 880), (330, 900),
            (345, 960), (330, 1000), (350, 1030), (345, 1075), (370, 1110), (380, 1170), (440, 1210),
            (540, 1220), (600, 1300), (610, 1500), (860, 1500), (850, 1260), (900, 1100), (930, 900),
            (900, 640), (820, 480)]
    K.aa_poly(lay, head, (150, 230, 220, 120))
    d.line(head + [head[0]], fill=(200, 255, 245, 200), width=6)
    K.aa_poly(lay, oval(660, 700, 220, 165, -0.15), (255, 170, 190, 150))       # Gehirn
    for k in range(9):
        d.arc([480 + k * 25, 560 + (k % 3) * 40, 640 + k * 25, 700 + (k % 3) * 40], 200, 340, fill=(230, 120, 150, 180), width=5)
    d.line([(400, 1035), (520, 1020), (600, 990)], fill=(255, 150, 170, 220), width=12)        # Gaumen
    d.line([(600, 990), (640, 880), (650, 790)], fill=(255, 230, 120, 200), width=6)           # Nerv
    K.aa_poly(lay, oval(250, 1040, 85, 78, 0), (250, 240, 230, 255))                           # Eiskugel
    d.polygon([(185, 1090), (315, 1090), (240, 1330)], fill=(210, 160, 90, 255))               # Waffel
    for k in range(5):
        d.line([(195 + k * 25, 1095), (240, 1320)], fill=(170, 120, 60, 255), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    return img.convert("RGB")


SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
JOBS = {
    "jel_scene": (scene_jelly, D_JEL, "photo from above of a human lower leg standing in shallow clear turquoise sea water over sand, a translucent pink jellyfish with long trailing tentacles drifting next to the leg, sunlight caustics, realistic underwater photography", 0.6, "576x1024"),
    "jel_tissue": (tissue_vorlage, D_JEL, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, deep ocean navy blue lighting with neon pink bioluminescent glow, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "jel_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_JEL, "symmetrical front view of a realistic full human body, translucent deep ocean blue glass skin, glowing neon pink nervous system and spine, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
    "bru_scene": (scene_bruise, D_BRU, "photo of a bare human shin bumping into the sharp corner of a wooden coffee table in a cozy living room, warm lamp light, carpet, realistic photography, shallow depth of field", 0.58, "576x1024"),
    "bru_tissue": (tissue_vorlage, D_BRU, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, soft peach skin tones with cool steel blue gray lighting, dark slate background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "bru_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_BRU, "symmetrical front view of a realistic full human body, translucent milky white porcelain glass skin, glowing deep purple nervous system and spine, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
    "frz_scene": (scene_freeze, D_FRZ, "medical 3d render of a translucent glass human head in side profile facing left, pink brain visible inside, glowing nerve, a vanilla ice cream cone touching the mouth, dark teal background, frost particles, educational anatomy animation, high detail", 0.6, "576x1024"),
    "frz_tissue": (tissue_vorlage, D_FRZ, "medical 3d render of a cross section of the roof of the mouth, pink mucosa layer, blood vessels with red blood cells, nerve fibers, frosty mint green and white ice crystals on top, dark teal background, educational anatomy illustration, high detail", 0.62, "576x1024"),
}
SEEDS = (5, 9, 13)


def vorlagen(names=None):
    for name, (fn, dd, *_r) in JOBS.items():
        if names and name not in names:
            continue
        p = os.path.join(dd, "vorlage", name + ".png")
        fn().save(p)
        print(p)


def ki(names):
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    import torch
    from diffusers import AutoPipelineForImage2Image
    torch.set_num_threads(os.cpu_count() or 4)
    pipe = AutoPipelineForImage2Image.from_pretrained("stabilityai/sdxl-turbo", variant="fp16", torch_dtype=torch.bfloat16)
    pipe.enable_attention_slicing()
    for name in names:
        fn, dd, prompt, strength, size = JOBS[name]
        src = Image.open(os.path.join(dd, "vorlage", name + ".png")).convert("RGB")
        w, h = map(int, size.split("x"))
        init = src.resize((w, h), Image.LANCZOS)
        for seed in SEEDS:
            out = os.path.join(dd, "vorlage", f"{name}_s{seed}.png")
            if os.path.exists(out):
                continue
            g = torch.Generator().manual_seed(seed)
            img = pipe(prompt=prompt, image=init, strength=strength, num_inference_steps=4,
                       guidance_scale=0.0, generator=g).images[0]
            img.resize(src.size, Image.LANCZOS).save(out)
            print(out, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen(sys.argv[2:])
    elif cmd == "ki":
        ki(sys.argv[2:] or list(JOBS))
