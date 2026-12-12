#!/usr/bin/env python3
"""KI-Bilder für So 13.12.2026: Bienenstich, Verbrennung (heiße Pfanne), Schrumpelfinger (Wasser).

Wie ki_assets_1212.py (Code-Vorlage, dann SDXL-Turbo img2img, Sprites mit rembg):
  python3 tools/ki_assets_1313.py vorlagen
  python3 tools/ki_assets_1313.py ki [name ...]
  python3 tools/ki_assets_1313.py sprites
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
D_BEE = os.path.join(VID, "2026-12-13-bee-sting-en", "assets")
D_BRN = os.path.join(VID, "2026-12-13-hot-pan-burn-en", "assets")
D_PRU = os.path.join(VID, "2026-12-13-pruney-fingers-en", "assets")
for d_ in (D_BEE, D_BRN, D_PRU):
    os.makedirs(os.path.join(d_, "vorlage"), exist_ok=True)

FINGER = [(-40, 900), (180, 930), (380, 1010), (560, 1060), (700, 1090), (770, 1120), (800, 1170),
          (790, 1225), (740, 1246), (600, 1236), (420, 1220), (240, 1250), (60, 1330), (-40, 1360)]


def scene_bee():
    """Unterarm waagerecht auf Gras im Garten, Sonne. Stichstelle (560, 1185) wie beim Mückenstich."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 61)
    n2 = K.vnoise(W, H, 5, 62, 2)
    top = np.array((120, 170, 90), np.float32) * (0.6 + 0.5 * n1)[..., None]
    top = top * 0.7 + np.array((250, 230, 150), np.float32) * 0.3 * np.exp(-(((xs - 850) / 400) ** 2 + ((ys - 250) / 300) ** 2))[..., None]
    grass = np.array((70, 140, 50), np.float32) * (0.55 + 0.35 * n2 + 0.2 * n1)[..., None]
    gm = np.clip((ys - 900) / 6 + 0.5, 0, 1)[..., None]
    bg = top * (1 - gm) + grass * gm
    outline = [(-40, 1090), (300, 1095), (620, 1112), (860, 1130), (1120, 1150),
               (1120, 1330), (860, 1316), (620, 1320), (300, 1338), (-40, 1350)]
    sh = np.exp(-(((ys - 1360) / 30) ** 2))
    bg *= (1 - 0.45 * sh)[..., None]
    out, _ = shade_limb(bg, outline, light=(-0.3, -0.7))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(5)
    for _ in range(14):                         # Gänseblümchen
        x, y = rng.uniform(0, W), rng.uniform(1400, 1900)
        for j in range(8):
            a = j * 0.785
            d.ellipse([x + math.cos(a) * 14 - 8, y + math.sin(a) * 10 - 5, x + math.cos(a) * 14 + 8, y + math.sin(a) * 10 + 5],
                      fill=(250, 250, 245))
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(250, 200, 40))
    return img.convert("RGB")


def sprite_bee(pose):
    """Honigbiene Seitenansicht, schaut nach links, hellgrauer Grund. pose 1 = Hinterleib nach unten (Stich)."""
    S = 1024
    img = Image.new("RGBA", (S, S), (206, 206, 206, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = 520, 480
    bend = 0.0 if pose == 0 else 0.55
    for (ax, fx) in ((470, 380), (520, 520), (570, 650)):          # Beine
        d.line([(ax, 520), (ax - 20, 620), (fx, 720)], fill=(40, 30, 20, 255), width=9, joint="curve")
    K.aa_poly(lay, oval(cx, cy, 95, 80, 0), (120, 80, 30, 255))     # Brust, behaart
    for k in range(40):
        a = k * 0.157
        d.line([(cx + math.cos(a) * 70, cy + math.sin(a) * 60), (cx + math.cos(a) * 100, cy + math.sin(a) * 86)],
               fill=(200, 150, 70, 200), width=4)
    ax0, ay0 = cx + 80, cy + 10                                    # Hinterleib (gestreift), beim Stich nach unten
    c, s = math.cos(bend), math.sin(bend)
    ab = [(ax0 + (x * c - y * s), ay0 + (x * s + y * c)) for x, y in oval(150, 0, 160, 92, 0)]
    K.aa_poly(lay, ab, (232, 170, 40, 255))
    for k in range(4):
        x = 90 + k * 60
        p1 = (ax0 + (x * c - (-85) * s), ay0 + (x * s + (-85) * c))
        p2 = (ax0 + (x * c - 85 * s), ay0 + (x * s + 85 * c))
        d.line([p1, p2], fill=(40, 26, 14, 255), width=26)
    tip = (ax0 + 315 * c, ay0 + 315 * s)
    d.line([(ax0 + 300 * c, ay0 + 300 * s), tip], fill=(30, 20, 10, 255), width=8)   # Stachel
    K.aa_poly(lay, oval(cx - 120, cy - 10, 60, 55, 0), (50, 34, 18, 255))          # Kopf
    K.aa_poly(lay, oval(cx - 140, cy - 25, 26, 34, 0.2), (20, 14, 10, 255))        # Auge
    d.line([(cx - 150, cy - 55), (cx - 200, cy - 140)], fill=(30, 20, 10, 255), width=6)
    K.aa_poly(lay, oval(cx + 60, cy - 120, 170, 55, -0.5), (235, 240, 250, 130))   # Flügel
    K.aa_poly(lay, oval(cx + 10, cy - 100, 120, 40, -0.9), (235, 240, 250, 110))
    img.alpha_composite(lay)
    return img.convert("RGB")


def scene_burn():
    """Zeigefinger von links berührt den Rand einer heißen schwarzen Pfanne auf dem Herd. Kontakt (742, 1238)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 50, 71)
    bg = np.array((46, 44, 48), np.float32) * (0.7 + 0.5 * n1)[..., None]
    bg += np.array((255, 140, 60), np.float32) * 0.35 * np.exp(-(((xs - 760) / 420) ** 2 + ((ys - 1500) / 260) ** 2))[..., None]
    img0 = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([500, 1225, 1300, 1675], fill=(22, 22, 24, 255))      # Pfanne (Rand oben bei y ~1250)
    d.ellipse([530, 1250, 1270, 1655], fill=(36, 34, 36, 255))
    d.arc([500, 1225, 1300, 1675], 180, 360, fill=(120, 116, 120, 255), width=10)
    for k in range(8):                                              # Dampf
        x = 700 + k * 60
        d.line([(x, 1240), (x + 30 * math.sin(k), 1000), (x - 20, 800)], fill=(220, 220, 220, 60), width=18, joint="curve")
    img0.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))
    bg2 = np.asarray(img0.convert("RGB"), np.float32)
    out, _ = shade_limb(bg2, FINGER, light=(-0.4, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    l2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    K.aa_poly(l2, oval(770, 1150, 34, 22, 0.9), (240, 206, 196, 200))
    img.alpha_composite(l2)
    return img.convert("RGB")


def scene_prune():
    """Finger senkrecht von unten im Badewasser, Fingerkuppe (470, 1000), Blasen, Licht von oben."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 81)
    bg = np.array((40, 120, 150), np.float32) * (0.55 + 0.6 * (1 - ys / H))[..., None] + 30 * n1[..., None]
    caus = 0.5 + 0.5 * np.sin(xs / 40 + np.sin(ys / 55) * 3) * np.sin(ys / 47 + np.sin(xs / 60) * 3)
    bg += np.array((60, 120, 120), np.float32) * 0.35 * caus[..., None]
    rot = [(540 + (y - 1250), 1250 - (x - 540) + 40) for x, y in FINGER]
    out, _ = shade_limb(bg, rot, skin=(226, 176, 160), light=(-0.5, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(9):                                              # Falten an der Kuppe
        y = 1040 + k * 26
        d.arc([330, y - 20, 610, y + 20], 200, 340, fill=(170, 110, 100, 170), width=4)
    rng = np.random.default_rng(8)
    for _ in range(60):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 16)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(220, 250, 255, 180), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))
    return img.convert("RGB")


SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
JOBS = {
    "bee_scene": (scene_bee, D_BEE, "close-up photo of a bare human forearm resting on green grass in a sunny summer garden, daisies, warm sunlight, realistic macro photography, shallow depth of field", 0.6, "576x1024"),
    "bee_sprite0": (lambda: sprite_bee(0), D_BEE, "macro photo of a single honeybee standing, side view, fuzzy golden thorax, black and yellow striped abdomen, translucent wings, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "bee_sprite1": (lambda: sprite_bee(1), D_BEE, "macro photo of a single honeybee stinging, side view, abdomen curled down with stinger out, fuzzy golden thorax, black and yellow stripes, translucent wings, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "bee_tissue": (tissue_vorlage, D_BEE, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, warm honey gold and deep teal lighting, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "brn_scene": (scene_burn, D_BRN, "close-up photo of a human index finger touching the rim of a hot black frying pan on a stove, steam rising, dark kitchen, warm orange glow from the burner, realistic photography", 0.6, "576x1024"),
    "brn_tissue": (tissue_vorlage, D_BRN, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, glowing red hot and white heat lighting, charcoal dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "pru_scene": (scene_prune, D_PRU, "close-up photo of a wrinkled pruney human fingertip under clear bath water, bubbles, light caustics, turquoise water, realistic underwater macro photography", 0.6, "576x1024"),
    "pru_tissue": (tissue_vorlage, D_PRU, "medical 3d render of a human fingertip skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, aqua green underwater light caustics, dark teal background, educational anatomy illustration, high detail", 0.62, "576x1024"),
}
SEEDS = (5, 9, 13)


def vorlagen():
    for name, (fn, dd, *_r) in JOBS.items():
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


def sprites():
    from rembg import new_session, remove
    sess = new_session("isnet-general-use")
    vd = os.path.join(D_BEE, "vorlage")
    for f in sorted(os.listdir(vd)):
        if "sprite" in f and "_s" in f and not f.endswith("_cut.png"):
            cut = remove(Image.open(os.path.join(vd, f)).convert("RGB"), session=sess)
            cut.save(os.path.join(vd, f.replace(".png", "_cut.png")))
            print(f)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen()
    elif cmd == "ki":
        ki(sys.argv[2:] or list(JOBS))
    elif cmd == "sprites":
        sprites()
