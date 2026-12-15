#!/usr/bin/env python3
"""KI-Bilder für Mi 16.12.2026: Schlangenbiss (Body From the Inside).
Wie ki_assets_1515.py (Code-Vorlage, dann SDXL-Turbo img2img):
  python3 tools/ki_assets_1616.py vorlagen
  python3 tools/ki_assets_1616.py ki [name ...]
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
D_SNK = os.path.join(VID, "2026-12-16-snake-bite-en", "assets")
os.makedirs(os.path.join(D_SNK, "vorlage"), exist_ok=True)


def scene_snake():
    """Knöchel auf einem sandigen Wüstenpfad, Klapperschlange beißt von rechts; Bissstelle bei (520, 1180)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 211)
    n2 = K.vnoise(W, H, 6, 212, 2)
    sand = np.array((214, 176, 128), np.float32) * (0.7 + 0.25 * n1 + 0.1 * n2)[..., None]
    sand += np.array((255, 190, 120), np.float32) * 0.25 * np.exp(-(((xs - 300) / 500) ** 2 + ((ys - 200) / 420) ** 2))[..., None]
    img0 = Image.fromarray(np.clip(sand, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(16)
    for _ in range(70):                                    # Steine
        x, y, r = rng.uniform(0, W), rng.uniform(150, H), rng.uniform(8, 30)
        g = int(rng.uniform(120, 170))
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(g, g - 20, g - 45, 220))
    img0.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    bg = np.asarray(img0.convert("RGB"), np.float32)
    # Unterschenkel von oben links, Fuß nach unten rechts (Sneaker), Knöchel bei ~ (520, 1180)
    leg = [(250, -40), (520, -40), (600, 700), (620, 1100), (700, 1280), (900, 1420), (920, 1560),
           (600, 1600), (450, 1450), (410, 1150), (330, 700)]
    out, _ = shade_limb(bg, leg, skin=(222, 172, 140), light=(-0.4, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(440, 1380), (700, 1300), (930, 1430), (940, 1600), (560, 1640), (430, 1520)], fill=(235, 235, 240, 255))  # Schuh
    d.line([(450, 1520), (940, 1560)], fill=(120, 120, 130, 255), width=26)
    # Schlange: dicker Körper in S-Kurve von rechts unten, Kopf am Knöchel
    pts = [(1150, 1800), (980, 1720), (860, 1760), (760, 1700), (820, 1560), (980, 1500), (1080, 1380),
           (980, 1270), (800, 1230), (640, 1190)]
    d.line(pts, fill=(120, 92, 52, 255), width=70, joint="curve")
    for i in range(1, len(pts) - 1):                       # Rauten-Muster
        x, y = pts[i]
        d.polygon([(x - 26, y), (x, y - 22), (x + 26, y), (x, y + 22)], fill=(70, 50, 28, 255))
    K.aa_poly(lay, oval(610, 1180, 62, 40, 0.2), (130, 98, 56, 255))         # Kopf
    d.polygon([(560, 1170), (520, 1160), (530, 1200)], fill=(240, 240, 230, 255))  # Fangzahn
    d.ellipse([610, 1160, 626, 1172], fill=(20, 15, 10, 255))                  # Auge
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img.convert("RGB")


SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
JOBS = {
    "snk_scene": (scene_snake, D_SNK, "photo of a rattlesnake biting a bare human ankle above a white sneaker on a sandy desert trail with small stones, diamond pattern scales, warm golden sunlight, realistic nature photography, high detail", 0.58, "576x1024"),
    "snk_tissue": (tissue_vorlage, D_SNK, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, dark charcoal grey tissue with deep crimson vessels and acid yellow highlights, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "snk_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_SNK, "symmetrical front view of a realistic full human body, translucent deep teal glass skin, glowing yellow lymphatic vessels and lymph nodes, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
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
