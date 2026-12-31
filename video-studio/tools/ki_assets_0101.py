#!/usr/bin/env python3
"""KI-Bilder für Fr 01.01.2027: Brennnessel (Body From the Inside).
Wie ki_assets_3112.py (Code-Vorlage, dann SDXL-Turbo img2img, Sprites mit rembg):
  python3 tools/ki_assets_0101.py vorlagen | ki [name ...] | sprites | arm
Neu (Stil-Log): Querschnitt-Vorlage selbst schiefer-blau eingefärbt (nicht nur im Prompt).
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
from ki_assets_1212 import oval, tissue_vorlage   # noqa: E402

VID = os.path.join(os.path.dirname(HERE), "videos")
D_NE = os.path.join(VID, "2027-01-01-stinging-nettle-en", "assets")
os.makedirs(os.path.join(D_NE, "vorlage"), exist_ok=True)


def nettle_leaf(d, cx, cy, L, ang, col=(46, 110, 40, 255), vein=(120, 170, 90, 255)):
    """Gesägtes Nesselblatt (Herzform, Spitze in Richtung ang)."""
    c, s = math.cos(ang), math.sin(ang)
    pts = []
    n = 44
    for i in range(n + 1):
        u = i / n
        w = math.sin(math.pi * u) ** 0.8 * (1 - 0.35 * u) * L * 0.42
        w *= 1 + 0.12 * (1 if i % 2 else -1)              # Zähne
        pts.append((u * L, w))
    pts += [(x, -y) for x, y in reversed(pts)]
    P = [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]
    d.polygon(P, fill=col)
    d.line([(cx, cy), (cx + L * c, cy + L * s)], fill=vein, width=max(2, int(L / 60)))
    for k in range(1, 6):
        u = k / 6.5
        bx, by = cx + u * L * c, cy + u * L * s
        for sg in (-1, 1):
            ex = bx + (0.18 * L) * c - sg * 0.25 * L * s
            ey = by + (0.18 * L) * s + sg * 0.25 * L * c
            d.line([(bx, by), (ex, ey)], fill=vein, width=max(1, int(L / 120)))


def scene_nettle():
    """Garten: dichte Brennnesseln oben + unten, Mitte frei für den Arm (KI-Arm wird später eingesetzt)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 60, 11)
    base = np.array((40, 80, 34), np.float32) * (0.7 + 0.5 * n1)[..., None]
    base += np.array((255, 240, 180), np.float32) * 0.25 * np.exp(-(((xs - 820) / 400) ** 2 + ((ys - 250) / 300) ** 2))[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(101)
    for _ in range(46):
        y = float(rng.choice([rng.uniform(80, 980), rng.uniform(1440, 1900)]))
        x = float(rng.uniform(-60, W + 60))
        sh = rng.uniform(0.75, 1.15)
        nettle_leaf(d, x, y, rng.uniform(150, 280), rng.uniform(0, 2 * math.pi),
                    col=(int(40 * sh), int(105 * sh), int(38 * sh), 255))
    for x in (140, 470, 900):
        d.line([(x, 0), (x + 40, 980)], fill=(70, 110, 50, 255), width=14)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    return img.convert("RGB")


def sprite_nettle():
    """Nesselzweig mit 3 Blättern und Brennhaaren, hellgrauer Grund."""
    S = 1024
    img = Image.new("RGBA", (S, S), (210, 210, 210, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line([(120, 900), (900, 160)], fill=(70, 120, 50, 255), width=22)
    for (u, sg) in ((0.25, 1), (0.5, -1), (0.75, 1)):
        bx, by = 120 + 780 * u, 900 - 740 * u
        nettle_leaf(d, bx, by, 320, -0.75 + sg * 0.9)
    rng = np.random.default_rng(7)
    for _ in range(140):
        u = rng.uniform(0, 1)
        bx, by = 120 + 780 * u, 900 - 740 * u
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(10, 150)
        x, y = bx + math.cos(a) * r, by + math.sin(a) * r
        d.line([(x, y), (x + 14 * math.cos(a), y + 14 * math.sin(a))], fill=(235, 245, 230, 255), width=2)
    img.alpha_composite(lay)
    return img.convert("RGB")


def tissue_blue():
    """PS-Querschnitt, aber selbst kühl eingefärbt: rosa -> schiefer-blau, Fett gelb -> blassblau."""
    a = np.asarray(tissue_vorlage(), np.float32)
    g = a.mean(-1, keepdims=True)
    red = np.clip((a[..., :1] - a[..., 1:2] - 95) / 50, 0, 1)        # nur Gefäße (stark rot) behalten
    cool = g * np.array((0.62, 0.74, 1.0), np.float32) + np.array((-6, 4, 26), np.float32)
    out = cool * (1 - red) + a * red
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


JOBS = {
    "ne_scene": (scene_nettle, D_NE, "photo of a dense patch of stinging nettle plants in a summer garden, serrated green leaves covered in fine white stinging hairs, soft sunlight from the top right, realistic macro photography, shallow depth of field", 0.6, "576x1024"),
    "ne_sprite": (sprite_nettle, D_NE, "macro photo of a single stinging nettle sprig with three serrated green leaves, fine white stinging hairs on stem and leaves, isolated on plain light gray studio background, sharp focus", 0.58, "768x768"),
    "ne_tissue": (tissue_blue, D_NE, "medical 3d render of a human skin cross section, epidermis and dermis layers with visible cells, crimson blood vessels with red blood cells, pale fat cells at the bottom, cool slate blue and steel gray tissue, dark background, educational anatomy illustration, high detail", 0.6, "576x1024"),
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
    vd = os.path.join(D_NE, "vorlage")
    for f in sorted(os.listdir(vd)):
        if "sprite" in f and "_s" in f and not f.endswith("_cut.png"):
            out = os.path.join(vd, f.replace(".png", "_cut.png"))
            if not os.path.exists(out):
                remove(Image.open(os.path.join(vd, f)).convert("RGB"), session=sess).save(out)
                print(f)


def arm(seed):
    """Den echten KI-Arm aus dem Bienen-Video (gleiche Pose, Stichstelle 560/1185) in die Nessel-Szene setzen."""
    bg = Image.open(os.path.join(D_NE, "vorlage", f"ne_scene_s{seed}.png")).convert("RGB").resize((W, H))
    arm_im = Image.open(os.path.join(VID, "2026-12-13-bee-sting-en", "assets", "scene_ki.png")).convert("RGB").resize((W, H))
    outline = [(-40, 1090), (300, 1095), (620, 1112), (860, 1130), (1120, 1150),
               (1120, 1330), (860, 1316), (620, 1320), (300, 1338), (-40, 1350)]
    A = np.asarray(arm_im).copy()
    f = A.astype(int)
    skin = ((f[..., 0] > f[..., 1] + 8) & (f[..., 0] > 110)).astype(np.uint8) * 255
    poly = Image.new("L", (W, H), 0)
    ImageDraw.Draw(poly).polygon([(x, y - 40) for x, y in outline[:5]] + [(x, y + 40) for x, y in outline[5:]], fill=255)
    sk = Image.fromarray(np.minimum(skin, np.asarray(poly)))
    full = sk.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(15))
    fm = np.asarray(full) > 128
    med = np.asarray(arm_im.filter(ImageFilter.MedianFilter(25))).astype(int)
    bad = fm & ~(np.asarray(sk) > 128)
    bad = (np.asarray(Image.fromarray((bad * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0) & fm
    A[bad] = med[bad]
    m = full.filter(ImageFilter.GaussianBlur(2.5))
    sh = Image.new("L", (W, H), 0)
    sh.paste(m.point(lambda v: int(v * 0.6)), (14, 30))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    out = Image.composite(Image.new("RGB", (W, H), (8, 16, 6)), bg, sh)
    out = Image.composite(Image.fromarray(A), out, m)
    out.save(os.path.join(D_NE, "scene_ki.png"))
    print("scene_ki.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "vorlagen":
        vorlagen()
    elif cmd == "ki":
        ki(sys.argv[2:] or list(JOBS))
    elif cmd == "sprites":
        sprites()
    elif cmd == "arm":
        arm(int(sys.argv[2]))
