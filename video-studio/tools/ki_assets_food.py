#!/usr/bin/env python3
"""KI-Bilder für die Serie „Food Inside You“ (ab 12.12.2026). Erstes Thema: Spaziergang nach dem Essen -> Blutzucker.

Wie ki_assets_1212.py: erst Code-Vorlage (Lage stimmt), dann SDXL-Turbo img2img lokal, je 3 Seeds.
  python3 tools/ki_assets_food.py vorlagen
  python3 tools/ki_assets_food.py ki [name ...]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import koerper as K                    # noqa: E402
from koerper import W, H              # noqa: E402

VID = os.path.join(os.path.dirname(HERE), "videos")
D_WALK = os.path.join(VID, "2026-12-13-walk-after-eating-en", "assets")
os.makedirs(os.path.join(D_WALK, "vorlage"), exist_ok=True)


def scene_pasta():
    """Teller Spaghetti mit Tomatensoße auf dunklem Holztisch, leicht schräg von oben. Teller-Mitte (540, 1150)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 7)
    grain = 0.5 + 0.5 * np.sin(xs / 9 + n1 * 8 + ys / 400)
    wood = np.array((80, 48, 28), np.float32) * (0.65 + 0.3 * grain + 0.15 * n1)[..., None]
    wood *= (0.55 + 0.6 * np.exp(-(((xs - 700) / 700) ** 2 + ((ys - 700) / 900) ** 2)))[..., None]
    img = Image.fromarray(np.clip(wood, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = 540, 1150
    d.ellipse([cx - 470, cy - 330 + 30, cx + 470, cy + 330 + 30], fill=(0, 0, 0, 110))
    d.ellipse([cx - 460, cy - 330, cx + 460, cy + 330], fill=(236, 236, 232, 255))
    d.ellipse([cx - 330, cy - 235, cx + 330, cy + 235], fill=(222, 222, 216, 255))
    rng = np.random.default_rng(3)
    for _ in range(260):                       # Spaghetti-Schlingen
        a0 = rng.uniform(0, 2 * math.pi)
        r0 = rng.uniform(20, 250)
        pts = []
        for k in range(14):
            a = a0 + k * rng.uniform(0.15, 0.35)
            r = r0 + 40 * math.sin(k * 0.7)
            pts.append((cx + r * math.cos(a), cy + 0.7 * r * math.sin(a)))
        col = (int(rng.uniform(225, 250)), int(rng.uniform(185, 210)), int(rng.uniform(95, 130)), 255)
        d.line(pts, fill=col, width=7, joint="curve")
    for _ in range(18):                        # Tomatensoße oben drauf
        x, y = cx + rng.uniform(-120, 120), cy - 40 + rng.uniform(-70, 70)
        r = rng.uniform(40, 80)
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(178, 34, 24, 230))
    for _ in range(25):                        # Basilikum + Käse
        x, y = cx + rng.uniform(-140, 140), cy - 40 + rng.uniform(-90, 90)
        d.ellipse([x - 10, y - 6, x + 10, y + 6], fill=(50, 120, 40, 255) if rng.random() < 0.4 else (250, 245, 220, 255))
    d.line([(cx + 380, cy + 260), (cx + 120, cy - 60)], fill=(200, 200, 205, 255), width=18)   # Gabel
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    return img.convert("RGB")


def tissue_walk():
    """Querschnitt: Blutgefäß waagerecht (Lumen y 600-820), Muskelzell-Membran y ~930, Muskelfasern darunter."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 30, 11)
    bg = np.array((14, 18, 26), np.float32) * (0.8 + 0.4 * n1)[..., None]
    out = bg.copy()
    # Gefäßwand + Lumen
    wall = np.exp(-((ys - 710) / 165) ** 6)
    lumen = np.exp(-((ys - 710) / 112) ** 6)
    out = out * (1 - wall[..., None]) + np.array((190, 90, 100), np.float32) * (0.8 + 0.3 * n1)[..., None] * wall[..., None]
    out = out * (1 - lumen[..., None]) + np.array((120, 20, 30), np.float32) * (0.75 + 0.4 * n1)[..., None] * lumen[..., None]
    # Muskel: Fasern waagerecht mit Querstreifen
    m = np.clip((ys - 930) / 12, 0, 1)
    fib = 0.5 + 0.5 * np.sin(ys / 22 + n1 * 3)
    stri = 0.75 + 0.25 * np.sin(xs / 9)
    mus = np.array((170, 40, 46), np.float32) * (0.45 + 0.5 * fib * stri)[..., None]
    out = out * (1 - m[..., None]) + mus * m[..., None]
    memb = np.exp(-((ys - 930) / 9) ** 2)
    out = out * (1 - memb[..., None]) + np.array((240, 170, 160), np.float32) * memb[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


JOBS = {
    "walk_scene": (scene_pasta, D_WALK, "close-up food photo of a big white plate of spaghetti with tomato sauce, parmesan and basil, fork, on a dark wooden table, warm evening light, realistic food photography, shallow depth of field", 0.6, "576x1024"),
    "walk_tissue": (tissue_walk, D_WALK, "medical 3d render cross section of a large blood vessel running horizontally with red blood cells inside, below it red striated skeletal muscle fibers, glossy membranes, crimson and teal lighting, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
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


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen()
    elif cmd == "ki":
        ki(sys.argv[2:] or list(JOBS))
