"""Mückenstich im Skorpion-v3-Look (12.12.2026), Serie „Animal Stings & Bites“, Sprecher Liam.

Fakten (Mayo Clinic „Mosquito bites“, CDC, NIH/NIAID): nur Weibchen stechen; der Stechrüssel besteht aus
6 feinen Teilen (Stilette); Speichel enthält Gerinnungshemmer; Mastzellen schütten Histamin aus; eine
juckende Quaddel kommt nach Minuten (ca. 20 min); Jucken meist nach 3-4 Tagen weg, Fleck nach ca. 1 Woche;
nicht kratzen (Infektion), waschen, kühlen; bei Fieber/Kopfschmerz zum Arzt.

Neu gegenüber Skorpion (Stil-Log): Unterarm auf Holztisch bei Lampenlicht, Mücke fliegt ein (KI-Sprite),
Mikroskop-Linse statt Sucher-Ecken, Querschnitt in Violett/Magenta, Blut fließt den Rüssel hoch,
platzende Mastzellen, Haut wölbt sich zur Quaddel, Körper in lila Glas mit cyan Nerven.

Aufruf: python3 video-studio/koerper.py mueckenstich [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-12-mosquito-bite-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
TIPP = (CX, 1030.0)         # Rüsselspitze im Gefäß (Plexus)
C_SAL = (90, 220, 255)      # Speichel
C_HIS = (255, 90, 220)      # Histamin

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Don't move. Bite! What is she spitting into you?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Only females bite. 6 tiny needles slide into your skin and hunt for a blood vessel.", 0.3),
    ("s2", "Her spit stops your blood from clotting, so she can drink.", 0.3),
    ("s3", "Your mast cells spot the spit and dump histamine.", 0.3),
    ("s4", "Within 20 minutes, the spot leaks fluid and swells into a bump.", 0.3),
    ("s5", "Itch nerves fire, and your brain screams: scratch it!", 0.3),
    ("s6", "Over 3 or 4 days, your body cleans up the spit, and the itch fades.", 0.4),
    ("e1", "Most bites are gone in about 7 days!", 0.6),
    ("e2", "Tip: don't scratch, wash it, cool it, and if you get a fever, see a doctor.", 0.3),
    ("e3", "Which bite should be next?", 0.7),
]
STAGES = [
    (1, "THE BITE", "FIRST SECONDS", C_RED, ["tief", "spit"]),
    (2, "HISTAMINE ALARM", "FIRST MINUTES", C_YEL, ["mast"]),
    (3, "THE ITCHY BUMP", "AFTER 20 MIN", (255, 120, 200), ["schwell", "cut"]),
    (4, "HEALING", "3-4 DAYS", C_CYA, ["ruhe", "zu"]),
]
SUBS = {
    "tief": ("6 TINY NEEDLES", "HUNT FOR BLOOD"),
    "spit": ("HER SPIT STOPS", "YOUR BLOOD CLOTTING"),
    "mast": ("MAST CELLS", "DUMP HISTAMINE"),
    "schwell": ("FLUID LEAKS OUT", "A BUMP SWELLS UP"),
    "cut": ("ITCH NERVES FIRE", "SCRATCH IT!"),
    "ruhe": ("YOUR BODY", "CLEANS UP THE SPIT"),
    "zu": ("THE ITCH", "FADES AWAY"),
}
HP = [("tief", 92), ("spit", 86), ("mast", 74), ("schwell", 64), ("cut", 58), ("ruhe", 78), ("zu", 94), ("heil", 100)]
MAST = [(CX - 250, 840), (CX + 240, 880), (CX - 150, 1180), (CX + 170, 1190), (CX - 320, 1060)]
LABELS = [
    ("tief", 0.12, None, (CX + 190, 780), "PROBOSCIS", "6 NEEDLES"),
    ("tief", 0.62, TIPP, (CX - 300, 1170), "BLOOD VESSEL", "FOUND!"),
    ("spit", 0.1, None, (CX - 300, 1190), "SPIT", "STOPS CLOTTING"),
    ("mast", 0.05, MAST[1], (CX + 150, 760), "MAST CELL", "SPOTS IT"),
    ("mast", 0.5, (CX - 160, 960), (CX - 300, 800), "HISTAMINE", "ALARM!"),
    ("schwell", 0.15, (CX + 120, 560), (CX + 170, 760), "BUMP", "FLUID LEAKS"),
    ("ruhe", 0.15, None, (CX + 170, 1000), "IMMUNE CELLS", "CLEAN UP"),
    ("zu", 0.1, (CX, 640), (CX + 170, 780), "ITCH", "FADES"),
]
ORDER = ["hook", "zoom", "tief", "spit", "mast", "schwell", "cut", "ruhe", "zu", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What a Mosquito Bite Does Inside Your Skin",
        "Why Mosquito Bites Itch So Much (Inside View)",
        "Bitten by a Mosquito: What Your Body Does Next",
    ],
    "cover_top": "MOSQUITO",
    "cover_main": "BITE INSIDE",
    "badge": "WHY IT ITCHES",
}
HOOK = {
    "pre": [("DON'T", 120, (255, 255, 255)), ("MOVE...", 150, C_YEL)],
    "act": "BITE!",
    "q": [("WHAT IS SHE", 84, (255, 255, 255)), ("SPITTING", 150, C_SAL), ("INTO YOU?", 84, (255, 255, 255))],
}
TIP = ("FIRST AID TIP", [("DON'T SCRATCH", "GERMS GET IN", C_YEL), ("WASH + COOL", "SOAP, ICE PACK", C_GRN),
                          ("FEVER?", "SEE A DOCTOR!", C_RED)], C_GRN)
ASK = ("WHICH BITE", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1185.0)
BASE = (610.0, 1130.0, 1.55)
ZOOM_STYLE = "lens"
ZOOM_COL = (255, 140, 220)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "ITCH ALARM", "ITCH!")
CUT_COL = (255, 150, 230)
CAM_KEYS = [("tief", (540, 880, 1.1)), ("spit", (540, 940, 1.15)), ("mast", (540, 980, 1.05)),
            ("schwell", (540, 820, 1.08)), ("ruhe", (540, 940, 1.1)), ("zu", (540, 780, 1.25)),
            ("heil", (540, 880, 1.1)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Bite")
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tief"] = c - 0.05
    c = put("s1", 3.2)
    T["spit"] = c - 0.1
    c = put("s2", 2.6)
    T["mast"] = c - 0.1
    c = put("s3", 2.6)
    T["schwell"] = c - 0.1
    c = put("s4", 2.8)
    T["cut"] = c - 0.1
    c = put("s5", 3.0)
    T["ruhe"] = c - 0.1
    c = put("s6", 3.6)
    T["zu"] = at("s6", "and the itch") - 0.1
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "scratch"), at("e2", "wash"), at("e2", "fever")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ KI-Sprites
def load_sprite(k):
    im = Image.open(os.path.join(A, f"mosquito_ki_{k}.png")).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    return im.crop(bb)


def sprite_tip(im):
    """Rüsselspitze = unterster deckender Punkt in der linken Hälfte."""
    a = np.asarray(im.getchannel("A")) > 60
    h, w = a.shape
    ys, xs = np.nonzero(a[:, : int(w * 0.5)])
    i = np.argmax(ys)
    return xs[i], ys[i]


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    sc = 460 / 1024
    sp = []
    for k in (0, 1):
        im = load_sprite(k)
        im = im.resize((max(1, int(im.size[0] * sc * 1024 / 760)), max(1, int(im.size[1] * sc * 1024 / 760))), Image.LANCZOS)
        sp.append(im)
    G["mos"] = sp
    G["mos_tip"] = [sprite_tip(s) for s in sp]
    # großer Kopf für den Querschnitt (Rüssel senkrecht nach unten)
    big = load_sprite(1)
    tx, ty = sprite_tip(big)
    ang = math.degrees(math.atan2(ty - big.size[1] * 0.35, tx - big.size[0] * 0.45))
    rot = big.rotate(ang - 90, resample=Image.BICUBIC, expand=True)
    s2 = 330 / max(rot.size)
    rot = rot.resize((int(rot.size[0] * s2), int(rot.size[1] * s2)), Image.LANCZOS)
    G["head"] = rot
    G["head_tip"] = sprite_tip(rot)
    rng = np.random.default_rng(31)
    G["sal"] = [dict(e=rng.uniform(0.0, 0.9), a=rng.uniform(0, 2 * math.pi), r=abs(rng.normal(0, 1)) * 110 + 25,
                     s=rng.uniform(3.5, 6.5), eat=rng.random() < 0.5, go=rng.uniform(0, 0.9), ph=rng.uniform(0, 6))
                for _ in range(120)]
    G["his"] = [dict(m=int(rng.integers(0, len(MAST))), a=rng.uniform(0, 2 * math.pi), r=rng.uniform(40, 220),
                     d=rng.uniform(0, 0.4), ph=rng.uniform(0, 6)) for _ in range(140)]
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX - 110, 900)),
                   ((CX + 290, float(PS.plexus_y(CX + 290))), (CX + 120, 930)),
                   ((CX - 80, float(PS.artery_y(CX - 80))), (CX - 20, 1010)),
                   ((CX + 120, float(PS.artery_y(CX + 120))), (CX + 40, 860))]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(170 * np.exp(-(((xs - CX) / 320) ** 2 + ((ys - 780) / 260) ** 2)), 0, 255)


# ================================================================ Hook-Szene
def fly_pos(t):
    """Anflug (oben rechts -> Arm), Sitzen, Abflug nach der Frage. Liefert (x, y, pose, alpha) der Rüsselspitze."""
    ts, tq = V["slice"], V["question"]
    land = max(0.5, ts - 0.9)
    if t < land:
        q = ease_out(t / land)
        x = lerp(820, SP[0] + 10, q) + 40 * math.sin(t * 9) * (1 - q)
        y = lerp(990, SP[1] - 6, q) + 30 * math.sin(t * 13) * (1 - q)
        return x, y, 0.0, 1.0
    if t < tq + 0.3:
        pose = ease(clamp((t - (ts - 0.25)) / 0.25)) * (1 - ease(clamp((t - tq) / 0.3)))
        return SP[0] + (10 - 10 * pose), SP[1] - 6 + 6 * pose, pose, 1.0
    q = ease_in(clamp((t - tq - 0.3) / 0.9))
    return SP[0] + 600 * q, SP[1] - 700 * q + 20 * math.sin(t * 12), 0.0, 1 - clamp((q - 0.8) / 0.2)


def draw_mosquito(lay, x, y, pose, alpha=1.0):
    K.aa_poly(lay, oval(x + 70, SP[1] + 26, 110, 10, 0), (0, 0, 0, int(70 * alpha * clamp(1 - abs(y - SP[1]) / 300))))
    for k, a in ((0, 1 - pose), (1, pose)):
        if a * alpha <= 0.01:
            continue
        sp = G["mos"][k]
        if a * alpha < 0.99:
            sp = sp.copy()
            sp.putalpha(sp.getchannel("A").point(lambda v: int(v * a * alpha)))
        tx, ty = G["mos_tip"][k]
        tmp = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        tmp.paste(sp, (int(round(x - tx)), int(round(y - ty))), sp)
        lay.alpha_composite(tmp)


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 1.2))
        K.aa_poly(lay, oval(SP[0], SP[1], 30 * q, 20 * q, 0), (225, 90, 100, int(90 * q)))
        K.aa_poly(lay, oval(SP[0], SP[1], 3.5, 3.5, 0), (120, 20, 30, 255))
    if not healed:
        x, y, pose, al = fly_pos(t)
        if al > 0.01:
            draw_mosquito(lay, x, y, pose, al)
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 120 * bp, 90 + 200 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 240, 250, int(255 * (1 - bp))), width=8)
    img.alpha_composite(lay)
    return img


# ================================================================ Querschnitt
def depth_at(t):
    if t < T["tief"]:
        return 0.0
    q = Q("tief", t)
    out = ease(clamp((t - T["mast"] - 0.5) / 0.6))           # sie hat getrunken und fliegt weg
    return ease_out(clamp(q / 0.55)) * (1 - out)


def needle_tip(t):
    dp = depth_at(t)
    surf = float(PS.surf(CX))
    hunt = (1 - clamp((Q("tief", t) - 0.45) / 0.15)) if t < seg_end("tief") else 0.0
    x = CX + 60 * math.sin(t * 7) * hunt * dp
    return x, lerp(surf, TIPP[1], dp)


def sal_pos(v, t):
    t0, t1 = T["spit"], seg_end("spit")
    te = lerp(t0, t1 - 0.4, v["e"])
    if t < te:
        return None
    s = ease_out(clamp((t - te) / 2.0))
    rr = v["r"] * (0.25 + 0.75 * s) * (1 + 0.3 * ease(clamp((t - T["mast"]) / 2.0)))
    x = TIPP[0] + math.cos(v["a"]) * rr * 1.3 + 3 * math.sin(t * 2 + v["ph"])
    y = TIPP[1] - 70 + math.sin(v["a"]) * rr * 0.8 + 3 * math.cos(t * 2.3 + v["ph"])
    a = 1.0
    if t >= T["ruhe"]:
        te2 = T["ruhe"] + (seg_end("ruhe") - T["ruhe"]) * (0.2 + 0.7 * v["go"])
        a *= 1 - clamp((t - te2) / 0.3)
    return (x, y, a) if a > 0.02 else None


def burst(k, t):
    """0 = Mastzelle ganz, 1 = geplatzt."""
    t0 = T["mast"] + 0.35 + 0.18 * k
    return ease(clamp((t - t0) / 0.3))


def bump_level(t):
    up = ease(clamp((t - T["schwell"]) / 1.2))
    down = ease(clamp((t - T["ruhe"] - 0.6) / max(0.5, T["heil"] - T["ruhe"] - 0.6)))
    return up * (1 - down)


def itch_level(t):
    if t < T["mast"] + 0.8:
        return 0.0
    if t < T["ruhe"]:
        return clamp((t - T["mast"] - 0.8) / 1.0)
    return 1 - clamp((t - T["ruhe"]) / 2.0)


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["ruhe"] - 0.1 * k) / 1.2))
    leave = ease(clamp((t - T["zu"] - 0.4) / 1.0))
    x = lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k)
    y = lerp(sy, ty, mv) + 380 * leave
    return x, y, 1 - leave


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(36):
        xx = (i * 31.7 + 160 * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3))
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    surf = float(PS.surf(CX))
    bl = bump_level(t)
    # Rötung + Quaddel (Haut wölbt sich)
    if bl > 0.01:
        a = (G["heat"] * bl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 60, 140, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
        hgt = 95 * bl
        top = [(CX + x, float(PS.surf(CX + x)) - hgt * math.exp(-(x / 170) ** 2)) for x in range(-420, 421, 12)]
        base = [(CX + x, float(PS.surf(CX + x)) + 4) for x in range(420, -421, -12)]
        K.aa_poly(lay, top + base, (236, 176, 172, 255))
        d.line(top, fill=(250, 214, 200, 255), width=6)
        d.line([(x, y + 14) for x, y in top], fill=(200, 120, 130, 140), width=8)
        for j in range(14):          # Flüssigkeit tritt aus dem Gefäß aus
            ph = (t * 0.6 + j / 14) % 1
            x0 = CX - 260 + j * 40
            y = float(PS.plexus_y(x0)) - ph * 300
            al = int(200 * bl * math.sin(math.pi * ph))
            d.ellipse([x0 - 7, y - 9, x0 + 7, y + 9], fill=(170, 220, 255, al), outline=(110, 170, 230, al))
    # Juck-Nerven feuern (rosa)
    fl = itch_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 27 + path[0][0])
            d.line(path, fill=(255, 120, 220, int(170 * fl * fk)), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 235, 250, int(al * fl)))
    # Mastzellen + Histamin
    for k, (mx, my) in enumerate(MAST):
        b = burst(k, t)
        reform = ease(clamp((t - T["zu"]) / 1.0))
        if b < 1 or reform > 0:
            sw = 1 + 0.18 * clamp((t - T["mast"]) / 0.35) * (1 - b)
            al = int(255 * max(1 - b, reform))
            r = 46 * sw
            K.aa_poly(lay, oval(mx, my, r, r * 0.86, 0.3 * k, 32), (186, 120, 210, al))
            d.ellipse([mx - 16, my - 14, mx + 16, my + 14], fill=(120, 60, 150, al))
            for g in range(16):
                ga = g * 2.4 + k
                gr = r * 0.62 * ((g * 37 % 10) / 10 * 0.6 + 0.35)
                gx, gy = mx + math.cos(ga) * gr, my + math.sin(ga) * gr * 0.86
                d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=C_HIS + (al,))
    if t >= T["mast"]:
        fade = 1 - clamp((t - T["ruhe"] - 0.5) / 1.5)
        for h in G["his"]:
            b = burst(h["m"], t - h["d"])
            if b <= 0:
                continue
            mx, my = MAST[h["m"]]
            rr = h["r"] * ease_out(b)
            x = mx + math.cos(h["a"]) * rr + 4 * math.sin(t * 3 + h["ph"])
            y = my + math.sin(h["a"]) * rr * 0.8 + 4 * math.cos(t * 2.6 + h["ph"])
            al = int(230 * fade)
            if al > 4:
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=C_HIS + (al,))
    # Speichel
    for v in G["sal"]:
        p = sal_pos(v, t)
        if p is None:
            continue
        x, y, a = p
        r = v["s"]
        d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=C_SAL + (int(45 * a),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_SAL + (int(230 * a),), outline=(40, 140, 200, int(255 * a)))
    # Abwehrzellen räumen auf
    if t >= T["ruhe"]:
        for k in range(len(G["immune"])):
            x, y, al = immune_pos(k, t)
            alpha = int(255 * al * clamp((t - T["ruhe"]) * 6))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 34 * (1 + 0.13 * math.sin(3 * ang + t * 4 + k) + 0.07 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (240, 236, 222, alpha))
            d.line(pts + [pts[0]], fill=(176, 160, 140, alpha), width=3)
            d.ellipse([x - 13, y - 9, x + 11, y + 11], fill=(150, 120, 190, alpha))
            eaten = int(clamp((t - T["ruhe"] - 0.6) / 1.5) * 3)
            for q in range(eaten):
                d.ellipse([x + 6 - q * 9, y + 12, x + 14 - q * 9, y + 20], fill=C_SAL + (alpha,))
    # Einstichloch schließt sich
    if t >= T["zu"]:
        for j in range(8):
            y = lerp(surf + 10, surf + 150, j / 7)
            g = ease_out(clamp((t - T["zu"] - j * 0.05) / 0.4)) * (1 - clamp((t - seg_end("zu") + 0.3) / 0.3))
            for s in (-1, 1):
                rr = 7 * g
                d.ellipse([CX + s * 8 - rr, y - rr, CX + s * 8 + rr, y + rr], fill=(246, 178, 200, int(255 * g)),
                          outline=(190, 110, 150, int(255 * g)))
    # Rüssel (6 Stilette) + Kopf (KI-Sprite)
    dp = depth_at(t)
    if dp > 0.01:
        nx, ny = needle_tip(t)
        for s, c in ((-7, (70, 40, 30)), (-3, (110, 70, 50)), (2, (90, 55, 40)), (6, (60, 36, 26))):
            d.line([(CX + s * 0.6, surf - 10), (nx + s * 0.5, ny)], fill=c + (255,), width=4)
        if T["tief"] + 0.55 * (seg_end("tief") - T["tief"]) < t < T["mast"]:          # Blut steigt hoch
            for j in range(9):
                f = ((t * 1.6) + j / 9) % 1
                x, y = lerp(nx, CX, f), lerp(ny, surf - 10, f)
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(210, 20, 40, 255))
        if T["spit"] <= t < seg_end("spit"):                                          # Speichel fließt runter
            for j in range(6):
                f = ((t * 1.4) + j / 6) % 1
                x, y = lerp(CX, nx, f), lerp(surf - 10, ny, f)
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=C_SAL + (255,))
    fly = ease_in(clamp((t - T["mast"] - 0.5) / 0.9))
    if t >= T["tief"] and fly < 1:
        hd = G["head"]
        hx, hy = G["head_tip"]
        bob = 3 * math.sin(t * 8)
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(hd, (int(CX - hx + 500 * fly), int(surf - 6 - hy + bob - 500 * fly)), hd)
        lay.alpha_composite(tmp)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def dyn_anchor(l1, t):
    if l1 == "PROBOSCIS":
        return needle_tip(t)
    if l1 == "SPIT":
        return (TIPP[0] - 60, TIPP[1] - 60)
    if l1 == "IMMUNE CELLS":
        x, y, _ = immune_pos(1, t)
        return (x, y)
    return (CX, 800)


def shakes():
    return ((V["slice"], 22), (T["tief"] + 0.12, 14))


def flashes():
    return ((V["slice"], 0.85, False), (T["tief"], 0.7, True), (T["mast"] + 0.35, 0.35, False),
            (T["cut"], 0.6, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.0, "buzz", 0.9), (max(0.0, ts - 1.0), "buzz", 0.6), (ts - 0.08, "whoosh", 0.5), (ts, "hit", 0.7),
          (ts, "boom", 0.4), (ts + 0.05, "squish", 0.6), (tq + 0.3, "buzz", 0.8)]
    ev += [(S["tief"], "glitch", 0.6), (S["tief"] + 0.1, "stretch", 0.7), (S["tief"] + 0.12, "hit", 0.4)]
    ev += [(S["tief"] + D["tief"] * x, "wiggle", 0.4) for x in (0.15, 0.3)]
    ev += [(S["tief"] + D["tief"] * 0.55, "pop", 0.7)]
    ev += [(S["tief"] + D["tief"] * x, "gulp", 0.6) for x in (0.62, 0.74, 0.86)]
    ev += [(S["spit"] + 0.1, "bubble", 0.7), (S["spit"] + D["spit"] * 0.5, "drip", 0.6)]
    ev += [(S["mast"] + 0.35 + 0.18 * k, "pop", 0.8) for k in range(len(MAST))]
    ev += [(S["mast"] + 0.4, "crackle", 0.5)]
    ev += [(S["schwell"] + 0.1, "stretch", 0.7), (S["schwell"] + 0.6, "bubble", 0.5)]
    ev += [(S["ruhe"] + 0.1, "wiggle", 0.6), (S["ruhe"] + 0.9, "gulp", 0.5), (S["ruhe"] + 1.5, "gulp", 0.4)]
    ev += [(S["zu"] + x, "pop", 0.4) for x in (0.05, 0.2, 0.35)]
    return ev


def cover_time():
    return T["mast"] + (seg_end("mast") - T["mast"]) * 0.8


COVER_FOCUS = (540, 860, 1.9)


def cover_inset():
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_mosquito(lay, SP[0], SP[1], 1.0)
    img.alpha_composite(lay)
    return img.crop((int(SP[0] - 200), int(SP[1] - 300), int(SP[0] + 280), int(SP[1] + 180)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
