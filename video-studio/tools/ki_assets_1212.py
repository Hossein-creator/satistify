#!/usr/bin/env python3
"""KI-Bilder für die 3 Videos vom 12.12.2026 (Mücke, Splitter, Gänsehaut).

Zeichnet zuerst die Code-Vorlagen (Lage von Arm/Finger/Tier stimmt damit), dann SDXL-Turbo img2img
(lokal, ein Modell-Ladevorgang für alle Bilder), Sprites danach mit rembg freistellen.
  python3 tools/ki_assets_1212.py vorlagen      # nur Vorlagen zeichnen
  python3 tools/ki_assets_1212.py ki [name ...] # KI-Bilder (je 3 Seeds)
  python3 tools/ki_assets_1212.py sprites       # rembg auf die Sprite-Kandidaten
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
D_MOS = os.path.join(VID, "2026-12-12-mosquito-bite-en", "assets")
D_SPL = os.path.join(VID, "2026-12-12-splinter-en", "assets")
D_GOO = os.path.join(VID, "2026-12-12-goosebumps-en", "assets")
SC_BODY = os.path.join(VID, "2026-12-10-scorpion-sting-en", "assets", "body_ki.png")
for d_ in (D_MOS, D_SPL, D_GOO):
    os.makedirs(os.path.join(d_, "vorlage"), exist_ok=True)


def oval(cx, cy, a, b, ang, n=28):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + a * math.cos(u) * c - b * math.sin(u) * s, cy + a * math.cos(u) * s + b * math.sin(u) * c)
            for u in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def shade_limb(bg, outline, skin=(228, 166, 136), light=(-0.45, -0.55)):
    """Körperteil aus Umriss: Höhenkarte aus Unschärfe, Lambert-Licht, Randabdunklung."""
    ss = 3
    m = Image.new("L", (W * ss, H * ss), 0)
    ImageDraw.Draw(m).polygon([(x * ss, y * ss) for x, y in outline], fill=255)
    m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    mask = np.asarray(m, np.float32) / 255
    h = (0.55 * np.asarray(m.filter(ImageFilter.GaussianBlur(46)), np.float32) +
         0.45 * np.asarray(m.filter(ImageFilter.GaussianBlur(14)), np.float32)) / 255 * 140
    gy, gx = np.gradient(h)
    nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    nx, ny = -gx * nz, -gy * nz
    lam = np.clip(light[0] * nx + light[1] * ny + 0.7 * nz, 0, 1)
    col = np.array(skin, np.float32) * (0.42 + 0.72 * lam)[..., None]
    rim = np.clip(1 - nz, 0, 1) ** 1.5
    col = col * (1 - 0.3 * rim[..., None]) + np.array((150, 80, 72), np.float32) * 0.3 * rim[..., None]
    col *= (0.96 + 0.08 * K.vnoise(W, H, 5, 23, 2))[..., None]
    out = bg * (1 - mask[..., None]) + col * mask[..., None]
    return out, mask


def scene_mosquito():
    """Unterarm (Innenseite) waagerecht auf dunklem Holztisch, Lampe oben rechts. Stichstelle (560, 1185)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 31)
    hz = 960.0
    room = np.array((22, 18, 16), np.float32) + np.array((120, 80, 40), np.float32) * np.exp(
        -(((xs - 900) / 420) ** 2 + ((ys - 300) / 380) ** 2))[..., None]
    grain = 0.5 + 0.5 * np.sin(ys / 7 + n1 * 9 + xs / 300)
    wood = np.array((92, 56, 32), np.float32) * (0.7 + 0.25 * grain + 0.15 * n1)[..., None]
    wood *= (0.75 + 0.35 * np.clip((ys - hz) / 900, 0, 1))[..., None]
    gm = np.clip((ys - hz) / 4 + 0.5, 0, 1)[..., None]
    bg = room * (1 - gm) + wood * gm
    outline = [(-40, 1090), (300, 1095), (620, 1112), (860, 1130), (1120, 1150),
               (1120, 1330), (860, 1316), (620, 1320), (300, 1338), (-40, 1350)]
    sh = np.exp(-(((ys - 1360) / 30) ** 2)) * (xs > -50)
    bg *= (1 - 0.5 * sh)[..., None]
    out, _ = shade_limb(bg, outline, light=(-0.3, -0.7))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def scene_splinter():
    """Zeigefinger von links, Fingerkuppe drückt auf altes Holzbrett. Splitter-Stelle (742, 1238)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 30, 41)
    n2 = K.vnoise(W, H, 6, 42, 2)
    top = 1250.0
    sky = np.array((150, 170, 160), np.float32) * (0.55 + 0.45 * (1 - ys / top))[..., None]
    sky = sky * 0.6 + np.array((60, 80, 60), np.float32) * 0.4 * n1[..., None]
    grain = 0.5 + 0.5 * np.sin(xs / 5 + n1 * 14 + ys / 400)
    wood = np.array((150, 118, 84), np.float32) * (0.62 + 0.25 * grain + 0.2 * n2)[..., None]
    for k in range(6):          # Risse im Brett
        y0 = top + 60 + k * 110
        wood *= (1 - 0.45 * np.exp(-((ys - y0 - 20 * np.sin(xs / 140 + k)) / 3) ** 2))[..., None]
    gm = np.clip((ys - top) / 4 + 0.5, 0, 1)[..., None]
    bg = sky * (1 - gm) + wood * gm
    outline = [(-40, 900), (180, 930), (380, 1010), (560, 1060), (700, 1090), (770, 1120), (800, 1170),
               (790, 1225), (740, 1246), (600, 1236), (420, 1220), (240, 1250), (60, 1330), (-40, 1360)]
    sh = np.exp(-(((xs - 600) / 260) ** 2 + ((ys - 1258) / 14) ** 2))
    bg *= (1 - 0.6 * sh)[..., None]
    out, _ = shade_limb(bg, outline, light=(-0.4, -0.6))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    K.aa_poly(lay, oval(770, 1150, 34, 22, 0.9), (240, 206, 196, 200))          # Fingernagel
    img.alpha_composite(lay)
    return img.convert("RGB")


def scene_goosebumps():
    """Nackter Unterarm schräg (unten links -> oben rechts) im Schneetreiben. Mitte (560, 1270)."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 60, 51)
    bg = np.array((70, 96, 130), np.float32) * (0.6 + 0.5 * (ys / H))[..., None] + 40 * n1[..., None]
    bg = bg * 0.8 + np.array((190, 210, 230), np.float32) * 0.2 * np.clip(1 - ys / 1100, 0, 1)[..., None]
    ang = math.atan2(-760, 1180)
    ux, uy = math.cos(ang), math.sin(ang)
    nxv, nyv = -uy, ux
    p0 = (-100, 1720)
    outline = []
    for s in np.linspace(0, 1.15, 16):
        x = p0[0] + ux * 1500 * s
        y = p0[1] + uy * 1500 * s
        w_ = 150 - 30 * s
        outline.append((x + nxv * w_, y + nyv * w_))
    for s in np.linspace(1.15, 0, 16):
        x = p0[0] + ux * 1500 * s
        y = p0[1] + uy * 1500 * s
        w_ = 150 - 30 * s
        outline.append((x - nxv * w_, y - nyv * w_))
    out, _ = shade_limb(bg, outline, skin=(222, 172, 150), light=(-0.6, -0.5))
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(3)
    for _ in range(140):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 9)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(245, 250, 255, int(rng.uniform(120, 230))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    return img.convert("RGB")


def sprite_mosquito(pose):
    """Mücke in Seitenansicht, schaut nach links, auf hellgrauem Grund (1024x1024). pose 0 = sitzt, 1 = sticht."""
    S = 1024
    img = Image.new("RGBA", (S, S), (206, 206, 206, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tilt = 0.0 if pose == 0 else 0.32
    cx, cy = 540, 470

    def R(x, y):                        # um (cx, cy) drehen
        c, s = math.cos(tilt), math.sin(tilt)
        return (cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c)
    body = (60, 48, 40, 255)
    for k, (ax, kx, fx) in enumerate(((470, 380, 300), (540, 540, 560), (600, 700, 820))):   # Beine
        j0, j1 = R(ax, 500), R(kx, 400)
        j2 = (fx, 760)
        d.line([j0, j1, j2], fill=(40, 32, 28, 255), width=7, joint="curve")
    K.aa_poly(lay, [R(*p) for p in oval(560, 470, 70, 52, 0)], body)                          # Brust
    K.aa_poly(lay, [R(*p) for p in oval(760, 520, 180, 46, 0.22)], (78, 60, 50, 255))          # Hinterleib
    for k in range(6):
        x = 640 + k * 42
        d.line([R(x, 470 + k * 9), R(x, 560 + k * 9)], fill=(220, 220, 210, 200), width=6)    # Streifen
    K.aa_poly(lay, [R(*p) for p in oval(468, 462, 40, 34, 0)], body)                          # Kopf
    K.aa_poly(lay, [R(*p) for p in oval(458, 452, 20, 18, 0)], (30, 20, 20, 255))             # Auge
    if pose == 0:
        prob = [R(432, 470), R(300, 560)]
    else:
        prob = [R(432, 470), R(380, 640)]
    d.line(prob, fill=(30, 22, 18, 255), width=7)
    K.aa_poly(lay, [R(*p) for p in oval(650, 360, 190, 40, -0.35)], (230, 230, 240, 120))     # Flügel
    img.alpha_composite(lay)
    return img.convert("RGB")


def sprite_splinter():
    """Holzsplitter, schräg, auf hellgrauem Grund (1024x1024)."""
    S = 1024
    img = Image.new("RGBA", (S, S), (206, 206, 206, 255))
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pts = [(160, 700), (190, 660), (860, 330), (900, 330), (880, 360), (210, 720)]
    K.aa_poly(lay, pts, (150, 108, 62, 255))
    d = ImageDraw.Draw(lay)
    for k in range(5):
        d.line([(200 + k * 6, 690 - k * 4), (860, 340 + k * 2)], fill=(110, 76, 40, 200), width=3)
    img.alpha_composite(lay)
    return img.convert("RGB")


def tissue_vorlage():
    import koerper_papierschnitt as PS
    return PS.build_tissue().convert("RGB")


JOBS = {
    # name: (vorlage, ausgabe-ordner, prompt, strength, size)
    "mos_scene": (lambda: scene_mosquito(), D_MOS, "close-up photo of a human forearm resting on a dark wooden table at night, inner arm skin with fine pores, warm lamp light from the top right, realistic macro photography, shallow depth of field, cinematic", 0.62, "576x1024"),
    "mos_sprite0": (lambda: sprite_mosquito(0), D_MOS, "macro photo of a single mosquito standing, side view, thin long legs, striped abdomen, translucent wings, long thin proboscis, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "mos_sprite1": (lambda: sprite_mosquito(1), D_MOS, "macro photo of a single mosquito biting, side view, body tilted, long thin proboscis pointing down, translucent wings, isolated on plain light gray studio background, sharp focus", 0.6, "768x768"),
    "mos_tissue": (tissue_vorlage, D_MOS, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, cool violet and magenta lighting, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "mos_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_MOS, "symmetrical front view of a realistic full human body, translucent dark purple glass skin, glowing cyan nervous system and spine, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
    "spl_scene": (lambda: scene_splinter(), D_SPL, "close-up photo of a human index finger pressing on an old weathered wooden plank with cracks and splinters, soft daylight, green garden background blurred, realistic macro photography", 0.6, "576x1024"),
    "spl_sprite": (lambda: sprite_splinter(), D_SPL, "macro photo of a single sharp thin wooden splinter, raw wood fibers, isolated on plain light gray studio background, sharp focus", 0.55, "768x768"),
    "spl_tissue": (tissue_vorlage, D_SPL, "medical 3d render of a human skin cross section of a fingertip, epidermis and dermis layers, blood vessels with red blood cells, fat cells at the bottom, warm orange and amber lighting, dark background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "spl_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_SPL, "symmetrical front view of a realistic full human body, translucent smoky dark glass skin, glowing orange red nervous system and spine, dark background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
    "goo_scene": (lambda: scene_goosebumps(), D_GOO, "close-up photo of a bare human forearm outdoors in winter, snowflakes falling, cold blue light, goosebumps on the skin, fine arm hair, realistic macro photography", 0.6, "576x1024"),
    "goo_tissue": (tissue_vorlage, D_GOO, "medical 3d render of a human skin cross section, epidermis and dermis layers, blood vessels, fat cells at the bottom, icy cold blue and white lighting, frost, dark navy background, educational anatomy illustration, high detail", 0.62, "576x1024"),
    "goo_body": (lambda: Image.open(SC_BODY).convert("RGB"), D_GOO, "symmetrical front view of a realistic full human body, translucent icy blue glass skin with frost, glowing white blue nervous system and spine, dark navy background, medical 3d render, educational anatomy animation, centered, high detail", 0.45, "576x1024"),
}
SEEDS = (5, 9, 13)


def vorlagen():
    for name, (fn, dd, *_r) in JOBS.items():
        p = os.path.join(dd, "vorlage", name + ".png")
        if name.endswith("body") or os.path.exists(p):
            continue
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
        vp = os.path.join(dd, "vorlage", name + ".png")
        src = Image.open(SC_BODY).convert("RGB") if name.endswith("body") else Image.open(vp).convert("RGB")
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
    for dd in (D_MOS, D_SPL):
        vd = os.path.join(dd, "vorlage")
        for f in sorted(os.listdir(vd)):
            if "sprite" in f and "_s" in f and not f.endswith("_cut.png"):
                im = Image.open(os.path.join(vd, f)).convert("RGB")
                cut = remove(im, session=sess)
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
