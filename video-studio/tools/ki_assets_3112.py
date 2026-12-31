#!/usr/bin/env python3
"""KI-Bilder für Do 31.12.2026: Wespenstich (Body From the Inside).
Wie ki_assets_1313.py (Code-Vorlage, dann SDXL-Turbo img2img, Sprites mit rembg):
  python3 tools/ki_assets_3112.py vorlagen
  python3 tools/ki_assets_3112.py ki [name ...]
  python3 tools/ki_assets_3112.py sprites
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
D_WA = os.path.join(VID, "2026-12-31-wasp-sting-en", "assets")
os.makedirs(os.path.join(D_WA, "vorlage"), exist_ok=True)


def scene_wasp():
    """Unterarm waagerecht auf rot-weißer Picknickdecke, daneben eine Limo-Dose. Stichstelle (560, 1185)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 71)
    chk = ((np.floor(xs / 120) + np.floor((ys - 60) / 120)) % 2).astype(np.float32)
    red = np.array((200, 40, 40), np.float32)
    wht = np.array((240, 236, 228), np.float32)
    cloth = red * chk[..., None] + wht * (1 - chk[..., None])
    cloth *= (0.8 + 0.25 * n1)[..., None]
    cloth += np.array((255, 240, 200), np.float32) * 0.12 * np.exp(-(((xs - 850) / 420) ** 2 + ((ys - 300) / 380) ** 2))[..., None]
    outline = [(-40, 1090), (300, 1095), (620, 1112), (860, 1130), (1120, 1150),
               (1120, 1330), (860, 1316), (620, 1320), (300, 1338), (-40, 1350)]
    sh = np.exp(-(((ys - 1360) / 30) ** 2))
    cloth *= (1 - 0.45 * sh)[..., None]
    out, _ = shade_limb(cloth, outline, light=(-0.3, -0.7))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([700, 420, 940, 860], fill=(40, 160, 200, 255))          # Limo-Dose
    d.ellipse([700, 390, 940, 450], fill=(200, 205, 210, 255))
    d.ellipse([700, 830, 940, 890], fill=(30, 120, 160, 255))
    d.rectangle([760, 520, 880, 700], fill=(250, 210, 60, 255))
    d.ellipse([150, 520, 430, 800], fill=(190, 120, 60, 255))           # Brötchen
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2.0)))
    return img.convert("RGB")


def sprite_wasp(pose):
    """Wespe Seitenansicht, schaut nach links, hellgrauer Grund. pose 1 = Hinterleib nach unten (Stich)."""
    S = 1024
    img = Image.new("RGBA", (S, S), (206, 206, 206, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = 500, 470
    bend = 0.0 if pose == 0 else 0.6
    for (ax, fx) in ((450, 370), (500, 500), (550, 630)):
        d.line([(ax, 510), (ax - 20, 620), (fx, 720)], fill=(230, 180, 30, 255), width=8, joint="curve")
    K.aa_poly(lay, oval(cx, cy, 85, 66, 0), (30, 24, 16, 255))          # Brust, glatt
    d.ellipse([cx - 30, cy - 40, cx + 30, cy - 10], fill=(240, 200, 30, 255))
    ax0, ay0 = cx + 95, cy + 15                                          # dünne Taille
    d.line([(cx + 70, cy + 10), (ax0 + 5, ay0)], fill=(30, 24, 16, 255), width=20)
    c, s = math.cos(bend), math.sin(bend)
    ab = [(ax0 + 20 + (x * c - y * s), ay0 + (x * s + y * c)) for x, y in oval(150, 0, 165, 78, 0)]
    K.aa_poly(lay, ab, (248, 206, 20, 255))
    for k in range(4):
        x = 80 + k * 62
        p1 = (ax0 + 20 + (x * c - (-75) * s), ay0 + (x * s + (-75) * c))
        p2 = (ax0 + 20 + (x * c - 75 * s), ay0 + (x * s + 75 * c))
        d.line([p1, p2], fill=(20, 16, 10, 255), width=24)
    tip = (ax0 + 20 + 330 * c, ay0 + 330 * s)
    d.line([(ax0 + 20 + 305 * c, ay0 + 305 * s), tip], fill=(20, 14, 10, 255), width=7)
    K.aa_poly(lay, oval(cx - 115, cy - 5, 52, 50, 0), (240, 200, 30, 255))   # Kopf gelb
    K.aa_poly(lay, oval(cx - 128, cy - 18, 24, 34, 0.2), (20, 14, 10, 255))
    d.line([(cx - 140, cy - 50), (cx - 210, cy - 150)], fill=(20, 14, 10, 255), width=6)
    K.aa_poly(lay, oval(cx + 90, cy - 115, 180, 45, -0.45), (200, 190, 170, 140))
    K.aa_poly(lay, oval(cx + 40, cy - 95, 120, 34, -0.85), (200, 190, 170, 120))
    img.alpha_composite(lay)
    return img.convert("RGB")


JOBS = {
    "wa_scene": (scene_wasp, D_WA, "close-up photo of a bare human forearm resting on a red and white checkered picnic blanket, an open soda can and a bread roll in the background, sunny summer park picnic, realistic macro photography, shallow depth of field", 0.6, "576x1024"),
    "wa_sprite0": (lambda: sprite_wasp(0), D_WA, "macro photo of a single yellowjacket wasp standing, side view, smooth shiny black and bright yellow striped abdomen, thin wasp waist, translucent smoky wings, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "wa_sprite1": (lambda: sprite_wasp(1), D_WA, "macro photo of a single yellowjacket wasp stinging, side view, abdomen curled down with stinger out, smooth shiny black and bright yellow stripes, thin wasp waist, translucent wings, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "wa_tissue": (tissue_vorlage, D_WA, "medical 3d render of a human skin cross section, epidermis and dermis layers with visible cells, blood vessels with red blood cells, fat cells at the bottom, cool slate gray tissue with deep cobalt blue lighting and crimson vessels, dark background, educational anatomy illustration, high detail", 0.66, "576x1024"),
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
    vd = os.path.join(D_WA, "vorlage")
    for f in sorted(os.listdir(vd)):
        if "sprite" in f and "_s" in f and not f.endswith("_cut.png"):
            out = os.path.join(vd, f.replace(".png", "_cut.png"))
            if os.path.exists(out):
                continue
            cut = remove(Image.open(os.path.join(vd, f)).convert("RGB"), session=sess)
            cut.save(out)
            print(f)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen()
    elif cmd == "ki":
        ki(sys.argv[2:] or list(JOBS))
    elif cmd == "sprites":
        sprites()
