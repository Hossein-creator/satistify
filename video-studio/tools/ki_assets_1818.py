#!/usr/bin/env python3
"""KI-Bilder für Fr 18.12.2026: Blutegel-Biss (Body From the Inside).
Wie ki_assets_1515.py (Code-Vorlage, dann SDXL-Turbo img2img):
  python3 tools/ki_assets_1818.py vorlagen
  python3 tools/ki_assets_1818.py ki [name ...]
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
D_LE = os.path.join(VID, "2026-12-18-leech-bite-en", "assets")
os.makedirs(os.path.join(D_LE, "vorlage"), exist_ok=True)


def scene_leech():
    """Unterschenkel steht im flachen, trüben Seewasser zwischen Schilf; Bissstelle bei (560, 1000)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 30, 411)
    n2 = K.vnoise(W, H, 6, 412, 2)
    sky = np.array((150, 170, 140), np.float32) * (0.7 + 0.25 * n1)[..., None]
    water = np.array((70, 84, 52), np.float32) * (0.65 + 0.3 * n1 + 0.12 * n2)[..., None]
    wm = (ys > 1380).astype(np.float32)[..., None]
    bg = sky * (1 - wm) + water * wm
    bg += np.array((255, 240, 190), np.float32) * 0.15 * np.exp(-(((xs - 850) / 450) ** 2 + ((ys - 250) / 450) ** 2))[..., None]
    img0 = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(18)
    for _ in range(90):                                    # Schilfhalme im Hintergrund
        x = rng.uniform(0, W)
        y0 = rng.uniform(1300, 1420)
        L = rng.uniform(500, 1100)
        d.line([(x, y0), (x + rng.uniform(-40, 40), y0 - L)], fill=(60, int(rng.uniform(90, 130)), 50, 220), width=int(rng.uniform(5, 10)))
    for k in range(14):                                    # Wellenringe
        y = 1420 + k * 36
        d.arc([60 - k * 20, y - 20, 1020 + k * 20, y + 20], 0, 180, fill=(170, 180, 140, 120), width=3)
    img0.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    bg = np.asarray(img0.convert("RGB"), np.float32)
    leg = [(380, -40), (700, -40), (690, 400), (660, 800), (650, 1100), (660, 1420), (440, 1420), (430, 1100), (410, 700), (380, 300)]
    out, _ = shade_limb(bg, leg, skin=(224, 172, 140), light=(-0.4, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 1395, W, 1440], fill=(110, 120, 80, 200))    # Wasserlinie am Bein
    for _ in range(40):                                    # Wassertropfen auf der Haut
        x, y = rng.uniform(430, 670), rng.uniform(900, 1380)
        d.ellipse([x - 5, y - 7, x + 5, y + 7], fill=(235, 240, 235, 150))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img.convert("RGB")


def skin_top():
    """Nasse Beinhaut von oben (Makro) für den Zwischenschnitt: Poren, Härchen, Wassertropfen."""
    n1 = K.vnoise(W, H, 12, 421)
    n2 = K.vnoise(W, H, 3, 422, 2)
    sk = np.array((216, 166, 134), np.float32) * (0.82 + 0.12 * n1 + 0.08 * n2)[..., None]
    img = Image.fromarray(np.clip(sk, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(19)
    for _ in range(800):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(150, 100, 80, 150))
    for _ in range(120):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        a = rng.uniform(1.2, 1.9)
        d.line([(x, y), (x + 70 * math.cos(a), y + 70 * math.sin(a))], fill=(90, 60, 40, 170), width=2)
    for _ in range(50):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(8, 26)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 240, 235, 110))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img.convert("RGB")


JOBS = {
    "le_scene": (scene_leech, D_LE, "photo of a person's bare lower leg standing in shallow murky green lake water among tall reeds, wet skin with water droplets, calm pond, soft summer daylight, realistic nature photography, shallow depth of field, high detail", 0.58, "576x1024"),
    "le_tissue": (tissue_vorlage, D_LE, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, muted olive green tissue with plum purple and crimson vessels, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "le_skin": (skin_top, D_LE, "extreme macro photo of wet human leg skin seen from above, pores, fine dark hairs and water droplets, soft natural light, realistic skin texture, high detail", 0.5, "576x1024"),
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
