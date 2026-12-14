#!/usr/bin/env python3
"""KI-Bilder für Di 15.12.2026: Zeckenbiss, Schluckauf.

Wie ki_assets_1414.py (Code-Vorlage, dann SDXL-Turbo img2img):
  python3 tools/ki_assets_1515.py vorlagen
  python3 tools/ki_assets_1515.py ki [name ...]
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
D_TIC = os.path.join(VID, "2026-12-15-tick-bite-en", "assets")
D_HIC = os.path.join(VID, "2026-12-15-hiccups-en", "assets")
for d_ in (D_TIC, D_HIC):
    os.makedirs(os.path.join(d_, "vorlage"), exist_ok=True)


def scene_tick():
    """Unterschenkel schräg im hohen Gras, Abendlicht; Zecke sitzt auf der Haut bei (560, 1150)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 30, 111)
    n2 = K.vnoise(W, H, 5, 112, 2)
    grass = np.array((70, 120, 50), np.float32) * (0.55 + 0.35 * n1 + 0.15 * n2)[..., None]
    grass += np.array((255, 210, 120), np.float32) * 0.22 * np.exp(-(((xs - 850) / 420) ** 2 + ((ys - 300) / 380) ** 2))[..., None]
    img0 = Image.fromarray(np.clip(grass, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(3)
    for _ in range(260):                                   # Grashalme
        x = rng.uniform(-20, W + 20)
        y = rng.uniform(200, H + 60)
        L = rng.uniform(120, 320)
        bend = rng.uniform(-60, 60)
        g = int(rng.uniform(90, 170))
        d.line([(x, y), (x + bend * 0.4, y - L * 0.5), (x + bend, y - L)], fill=(60, g, 40, 200), width=int(rng.uniform(3, 7)))
    img0.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    bg = np.asarray(img0.convert("RGB"), np.float32)
    outline = [(-40, 980), (300, 1040), (620, 1090), (860, 1120), (1120, 1150),
               (1120, 1360), (860, 1330), (620, 1300), (300, 1270), (-40, 1230)]
    out, _ = shade_limb(bg, outline, skin=(226, 178, 150), light=(-0.3, -0.7))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = 560, 1150
    for k in range(4):                                     # 8 Beine
        for s in (-1, 1):
            a = math.radians(-60 + k * 40)
            x1, y1 = cx + s * 40 * math.cos(a), cy + 30 * math.sin(a)
            x2, y2 = cx + s * 90 * math.cos(a), cy + 70 * math.sin(a)
            d.line([(cx, cy), (x1, y1), (x2, y2)], fill=(40, 22, 14, 255), width=6)
    K.aa_poly(lay, oval(cx, cy + 6, 46, 60, 0), (90, 40, 26, 255))             # Körper
    K.aa_poly(lay, oval(cx, cy - 22, 30, 26, 0), (30, 16, 10, 255))            # Rückenschild
    d.polygon([(cx - 8, cy - 46), (cx + 8, cy - 46), (cx, cy - 70)], fill=(30, 16, 10, 255))   # Mundwerkzeug
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img.convert("RGB")


def scene_hiccup():
    """Gläserner Oberkörper von vorn, Lunge rosa, Zwerchfell-Kuppel rot darunter (Mitte 540, 1180), Luftröhre, Kehlkopf."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = np.array((30, 8, 18), np.float32) + np.array((120, 40, 60), np.float32) * np.exp(
        -(((xs - 540) / 560) ** 2 + ((ys - 900) / 700) ** 2))[..., None]
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    body = [(540, 150), (630, 180), (660, 300), (620, 420), (600, 520), (820, 600), (920, 700), (930, 1000),
            (900, 1400), (880, 1800), (200, 1800), (180, 1400), (150, 1000), (160, 700), (260, 600), (480, 520),
            (460, 420), (420, 300), (450, 180)]
    K.aa_poly(lay, body, (240, 200, 150, 110))
    d.line(body + [body[0]], fill=(255, 225, 180, 200), width=6)
    d.rectangle([520, 430, 560, 760], fill=(240, 220, 210, 200))               # Luftröhre
    d.ellipse([505, 440, 575, 500], fill=(255, 170, 150, 220))                 # Kehlkopf
    K.aa_poly(lay, oval(380, 940, 170, 260, 0.08), (255, 150, 170, 170))       # Lungenflügel
    K.aa_poly(lay, oval(700, 940, 170, 260, -0.08), (255, 150, 170, 170))
    d.line([(540, 760), (420, 830)], fill=(240, 220, 210, 200), width=18)
    d.line([(540, 760), (660, 830)], fill=(240, 220, 210, 200), width=18)
    dome = [(x, 1180 - 120 * math.cos((x - 540) / 380 * math.pi / 2)) for x in range(160, 921, 10)]
    d.line(dome, fill=(220, 50, 60, 255), width=34, joint="curve")             # Zwerchfell
    K.aa_poly(lay, oval(560, 1330, 140, 90, 0.2), (240, 170, 110, 160))        # Magen
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    return img.convert("RGB")


def tissue_muscle():
    """Hintergrund für die Schluckauf-Welt: dunkle Brustraum-Fläche mit Muskelfasern."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n = K.vnoise(W, H, 50, 121)
    base = np.array((70, 20, 34), np.float32) * (0.6 + 0.5 * n)[..., None]
    fib = 0.5 + 0.5 * np.sin(ys / 9 + np.sin(xs / 80) * 4)
    musc = np.clip((ys - 1150) / 60, 0, 1)[..., None]
    base = base * (1 - musc) + np.array((190, 60, 70), np.float32) * (0.6 + 0.4 * fib)[..., None] * musc
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGB")


SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
JOBS = {
    "tic_scene": (scene_tick, D_TIC, "macro photo of a small dark brown deer tick crawling on a bare human lower leg in tall summer grass, warm evening sunlight, realistic nature photography, shallow depth of field", 0.55, "576x1024"),
    "tic_tissue": (tissue_vorlage, D_TIC, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, dark forest green lighting with warm rust orange accents, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "tic_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_TIC, "symmetrical front view of a realistic full human body, translucent smoky charcoal glass skin, glowing lime green nervous system and spine, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
    "hic_scene": (scene_hiccup, D_HIC, "medical 3d render of a translucent amber glass human upper body front view, pink lungs, red dome shaped diaphragm muscle under the lungs, windpipe and larynx, dark burgundy wine red background, educational anatomy animation, high detail", 0.55, "576x1024"),
    "hic_tissue": (tissue_muscle, D_HIC, "medical 3d render inside the human chest, dark burgundy cavity at the top, striated coral red muscle fibers of the diaphragm at the bottom, soft glow, educational anatomy illustration, high detail", 0.6, "576x1024"),
}
SEEDS = (5, 9)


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
