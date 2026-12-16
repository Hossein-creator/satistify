#!/usr/bin/env python3
"""KI-Bilder für Do 17.12.2026: Feuerameisen-Stich (Body From the Inside).
Wie ki_assets_1515.py (Code-Vorlage, dann SDXL-Turbo img2img):
  python3 tools/ki_assets_1717.py vorlagen
  python3 tools/ki_assets_1717.py ki [name ...]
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
D_FA = os.path.join(VID, "2026-12-17-fire-ant-sting-en", "assets")
os.makedirs(os.path.join(D_FA, "vorlage"), exist_ok=True)


def scene_ant():
    """Nackter Fuß im Gras, rote Feuerameisen krabbeln hoch; Stichstelle bei (540, 1060)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 30, 311)
    n2 = K.vnoise(W, H, 5, 312, 2)
    grass = np.array((70, 128, 52), np.float32) * (0.6 + 0.35 * n1 + 0.15 * n2)[..., None]
    grass += np.array((255, 230, 150), np.float32) * 0.18 * np.exp(-(((xs - 800) / 500) ** 2 + ((ys - 200) / 500) ** 2))[..., None]
    img0 = Image.fromarray(np.clip(grass, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(17)
    for _ in range(260):                                   # Grashalme
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        L = rng.uniform(40, 120)
        g = int(rng.uniform(90, 170))
        d.line([(x, y), (x + rng.uniform(-20, 20), y - L)], fill=(40, g, 30, 230), width=5)
    d.ellipse([620, 1500, 1040, 1760], fill=(150, 100, 60, 255))   # Erdhügel (Ameisennest)
    img0.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    bg = np.asarray(img0.convert("RGB"), np.float32)
    foot = [(330, -40), (640, -40), (660, 700), (700, 980), (820, 1250), (900, 1420), (760, 1480),
            (520, 1420), (400, 1200), (380, 900), (360, 600)]
    out, _ = shade_limb(bg, foot, skin=(226, 176, 146), light=(-0.4, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(9):                                     # Ameisen: Kopf, Brust, Hinterleib
        x, y = 560 + 60 * math.sin(k * 1.7), 1100 + k * 55
        if k > 4:
            x, y = 700 + k * 30, 1450 + (k - 4) * 40
        for dx, r in ((0, 9), (14, 7), (32, 12)):
            d.ellipse([x + dx - r, y - r, x + dx + r, y + r], fill=(170, 50, 20, 255))
        d.ellipse([x + 26, y - 8, x + 46, y + 8], fill=(60, 20, 10, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img.convert("RGB")


def skin_top():
    """Haut von oben (Makro) für den Zwischenschnitt: Poren, feine Härchen."""
    n1 = K.vnoise(W, H, 12, 321)
    n2 = K.vnoise(W, H, 3, 322, 2)
    sk = np.array((214, 160, 128), np.float32) * (0.82 + 0.12 * n1 + 0.08 * n2)[..., None]
    img = Image.fromarray(np.clip(sk, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(18)
    for _ in range(900):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(150, 100, 80, 160))
    for _ in range(60):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        a = rng.uniform(0, 6.28)
        d.line([(x, y), (x + 50 * math.cos(a), y + 50 * math.sin(a))], fill=(120, 80, 60, 150), width=2)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img.convert("RGB")


SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
JOBS = {
    "fa_scene": (scene_ant, D_FA, "macro photo of red fire ants crawling on a bare human foot in green grass next to a dirt ant mound, shiny red brown ants, sunny summer garden, realistic nature photography, shallow depth of field, high detail", 0.58, "576x1024"),
    "fa_tissue": (tissue_vorlage, D_FA, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, warm sandstone beige tissue with ember orange vessels and teal highlights, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "fa_skin": (skin_top, D_FA, "extreme macro photo of human skin seen from above, pores and fine hairs, soft natural light, realistic skin texture, high detail", 0.5, "576x1024"),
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
