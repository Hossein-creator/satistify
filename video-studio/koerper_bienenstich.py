"""Bienenstich im Skorpion-v3-Look (13.12.2026), Serie „Animal Stings & Bites“, Sprecher Liam.

Fakten: Honigbienen-Stachel hat Widerhaken und bleibt mit Giftblase in der Haut; die Blase pumpt weiter
(Schumacher et al. 1994, Toxicon: der größte Teil des Gifts in ca. 20 s, fertig in unter 1 min); Melittin = ca. die Hälfte
des trockenen Gifts, zerstört Zellmembranen und reizt Schmerznerven (Pucca et al. 2019, Frontiers in Immunology); jede der 2 Stechborsten (Lanzetten) hat ca. 10 Widerhaken;
Mastzellen/Histamin -> Rötung, Schwellung; normale örtliche Reaktion klingt in Stunden bis 1-2 Tagen ab
(Mayo Clinic „Bee stings“); schnell entfernen, egal wie (Visscher, Vetter & Camazine 1996, The Lancet);
Atemnot = Notfall (Anaphylaxie).

Neu (Stil-Log): Unterarm auf Gras im Garten, KI-Biene fliegt ein und lässt den Stachel zurück, Sucher-Ecken in Honiggelb,
Querschnitt honiggold/türkis, Stachel mit Widerhaken + pumpende Giftblase, gelbes Gift, Schmerznerven gelb-orange,
Stachel wird herausgezogen, Körper in schwarzem Glas mit gelben Nerven.

Aufruf: python3 video-studio/koerper.py bienenstich [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-13-bee-sting-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
TIPP = (CX, 1030.0)         # Rüsselspitze im Gefäß (Plexus)
C_SAL = (215, 235, 60)      # Gift (gelb-grün)
C_PAIN = (255, 190, 60)
C_HIS = (255, 90, 220)      # Histamin

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Don't swat it. Sting! Why is it still pumping?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "A honeybee stinger has about 10 tiny barbs, so it hooks into your skin and stays.", 0.3),
    ("s2", "The bee flies off, but the venom sac keeps pumping for up to 60 seconds.", 0.3),
    ("s3", "About 50 percent of the venom is melittin. It punches holes in your cells and fires your pain nerves.", 0.3),
    ("s4", "Mast cells dump histamine, and the spot turns red and swells.", 0.3),
    ("s5", "Your nerves shout up to your brain: it burns!", 0.3),
    ("s6", "Within 1 or 2 days, your body clears the venom, and the swelling goes down.", 0.4),
    ("e1", "Gone in about 48 hours!", 0.6),
    ("e2", "Tip: scrape the stinger out fast, cool the spot, and if you can't breathe, call for help.", 0.3),
    ("e3", "Which sting should be next?", 0.7),
]
STAGES = [
    (1, "STINGER STUCK", "FIRST SECONDS", C_RED, ["tief", "gift"]),
    (2, "PAIN ALARM", "FIRST MINUTES", C_YEL, ["mast"]),
    (3, "RED + SWOLLEN", "HOURS", (255, 150, 60), ["schwell", "cut"]),
    (4, "HEALING", "1-2 DAYS", C_CYA, ["ruhe", "zu"]),
]
SUBS = {
    "tief": ("BARBED STINGER", "HOOKS IN AND STAYS"),
    "gift": ("THE VENOM SAC", "KEEPS PUMPING"),
    "mast": ("MELITTIN", "FIRES PAIN NERVES"),
    "schwell": ("HISTAMINE", "RED AND SWOLLEN"),
    "cut": ("PAIN SIGNAL", "IT BURNS!"),
    "ruhe": ("STINGER OUT", "VENOM CLEARED"),
    "zu": ("THE SWELLING", "GOES DOWN"),
}
HP = [("tief", 88), ("gift", 76), ("mast", 62), ("schwell", 56), ("cut", 52), ("ruhe", 74), ("zu", 92), ("heil", 100)]
MAST = [(CX - 250, 840), (CX + 240, 880), (CX - 150, 1180), (CX + 170, 1190), (CX - 320, 1060)]
LABELS = [
    ("tief", 0.15, None, (CX + 190, 780), "STINGER", "BARBED HOOKS"),
    ("gift", 0.1, None, (CX + 200, 700), "VENOM SAC", "STILL PUMPING"),
    ("gift", 0.55, (TIPP[0] - 60, TIPP[1] - 60), (CX - 300, 1190), "VENOM", "SPREADS"),
    ("mast", 0.05, MAST[1], (CX + 150, 760), "MAST CELL", "HIT"),
    ("mast", 0.5, (CX - 160, 960), (CX - 300, 800), "PAIN NERVES", "FIRE!"),
    ("schwell", 0.15, (CX + 120, 560), (CX + 170, 760), "SWELLING", "FLUID LEAKS"),
    ("ruhe", 0.15, None, (CX + 170, 1000), "IMMUNE CELLS", "CLEAR VENOM"),
    ("zu", 0.1, (CX, 640), (CX + 170, 780), "SWELLING", "GOES DOWN"),
]
ORDER = ["hook", "zoom", "tief", "gift", "mast", "schwell", "cut", "ruhe", "zu", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What A Bee Sting Does Inside Your Skin",
        "Why A Bee Stinger Keeps Pumping (Inside View)",
        "Stung By A Bee: What Your Body Does Next",
    ],
    "cover_top": "BEE STING",
    "cover_main": "STILL PUMPING",
    "badge": "INSIDE YOUR SKIN",
}
HOOK = {
    "pre": [("DON'T", 120, (255, 255, 255)), ("SWAT IT...", 150, C_YEL)],
    "act": "STING!",
    "q": [("WHY IS IT", 84, (255, 255, 255)), ("STILL", 150, C_PAIN), ("PUMPING?", 84, (255, 255, 255))],
}
TIP = ("FIRST AID TIP", [("GET IT OUT", "SCRAPE IT, FAST", C_YEL), ("COOL IT", "ICE PACK", C_GRN),
                          ("CAN'T BREATHE?", "CALL FOR HELP!", C_RED)], C_YEL)
ASK = ("WHICH STING", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1185.0)
BASE = (610.0, 1130.0, 1.55)
ZOOM_STYLE = "brackets"
ZOOM_COL = (255, 205, 60)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "PAIN ALARM", "OUCH!")
CUT_COL = (255, 200, 60)
CAM_KEYS = [("tief", (540, 880, 1.1)), ("gift", (540, 900, 1.12)), ("mast", (540, 980, 1.05)),
            ("schwell", (540, 820, 1.08)), ("ruhe", (540, 900, 1.1)), ("zu", (540, 780, 1.25)),
            ("heil", (540, 880, 1.1)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Sting")
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tief"] = c - 0.05
    c = put("s1", 3.2)
    T["gift"] = c - 0.1
    c = put("s2", 2.6)
    T["mast"] = c - 0.1
    c = put("s3", 2.6)
    T["schwell"] = c - 0.1
    c = put("s4", 2.8)
    T["cut"] = c - 0.1
    c = put("s5", 3.0)
    T["ruhe"] = c - 0.1
    c = put("s6", 3.6)
    T["zu"] = at("s6", "and the swelling") - 0.1
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "scrape"), at("e2", "cool"), at("e2", "breathe")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ KI-Sprites
def load_sprite(k):
    im = Image.open(os.path.join(A, f"bee_ki_{k}.png")).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    return im.crop(bb)


def sprite_tip(im):
    """Stachelspitze = unterster deckender Punkt im rechten Drittel (Hinterleib)."""
    a = np.asarray(im.getchannel("A")) > 60
    h, w = a.shape
    x0 = int(w * 0.7)
    ys, xs = np.nonzero(a[:, x0:])
    i = np.argmax(ys)
    return xs[i] + x0, ys[i]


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
        if t > V["question"] + 0.4:                       # Stachel + Giftblase bleiben stecken
            pul = 1 + 0.18 * math.sin(t * 14)
            d.line([(SP[0], SP[1]), (SP[0] + 16, SP[1] - 26)], fill=(30, 20, 12, 255), width=5)
            K.aa_poly(lay, oval(SP[0] + 22, SP[1] - 36, 11 * pul, 8 * pul, -1.0), (230, 220, 200, 240))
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
    out = ease(clamp((t - T["ruhe"] - 0.2) / 0.5))           # Stachel wird herausgezogen
    return ease_out(clamp(q / 0.55)) * (1 - out)


def needle_tip(t):
    dp = depth_at(t)
    surf = float(PS.surf(CX))
    x = CX
    return x, lerp(surf, TIPP[1], dp)


def sal_pos(v, t):
    t0, t1 = T["gift"], seg_end("gift")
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
            d.line(path, fill=C_PAIN + (int(170 * fl * fk),), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 245, 210, int(al * fl)))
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
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_SAL + (int(230 * a),), outline=(150, 170, 30, int(255 * a)))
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
    # Stachel mit Widerhaken + pumpende Giftblase
    dp = depth_at(t)
    if dp > 0.01:
        nx, ny = needle_tip(t)
        up = (1 - dp) * 400 if t > T["ruhe"] else 0.0
        y0, y1 = surf - 120 - up, ny - up * 0.2
        if t > T["ruhe"]:
            y1 = lerp(surf - 120, TIPP[1], dp) - up
        d.polygon([(CX - 9, y0), (CX + 9, y0), (CX + 2, y1), (CX - 2, y1)], fill=(40, 26, 16, 255))
        n = 9
        for k in range(1, n):
            yy = lerp(y0, y1, k / n)
            if yy < surf - 120:
                continue
            w_ = 9 - 7 * k / n
            d.polygon([(CX - w_, yy), (CX - w_ - 16, yy - 22), (CX - w_, yy - 12)], fill=(60, 40, 24, 255))
            d.polygon([(CX + w_, yy), (CX + w_ + 16, yy - 22), (CX + w_, yy - 12)], fill=(60, 40, 24, 255))
        pump = 0.0 if t > seg_end("mast") else 1.0
        pul = 1 + 0.16 * math.sin(t * 12) * pump
        shrink = 1 - 0.45 * clamp((t - T["gift"]) / 3.0)
        sx, sy = CX, y0 - 60
        rr = 62 * pul * shrink
        K.aa_poly(lay, oval(sx, sy, rr * 0.8, rr, 0, 32), (236, 226, 196, 235))
        K.aa_poly(lay, oval(sx, sy + 6, rr * 0.55, rr * 0.7, 0, 32), C_SAL + (220,))
        for k in range(5):
            yy = sy - rr * 0.7 + k * rr * 0.35
            d.arc([sx - rr * 0.8, yy - 8, sx + rr * 0.8, yy + 8], 0, 180, fill=(170, 140, 90, 200), width=3)
        if T["gift"] <= t < seg_end("mast"):                                          # Gift fließt runter
            for j in range(7):
                f = ((t * 1.5) + j / 7) % 1
                y = lerp(y0, y1, f)
                d.ellipse([CX - 6, y - 6, CX + 6, y + 6], fill=C_SAL + (255,))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def dyn_anchor(l1, t):
    if l1 == "STINGER":
        x, y = needle_tip(t)
        return (x, (y + float(PS.surf(CX))) / 2)
    if l1 == "VENOM SAC":
        return (CX, float(PS.surf(CX)) - 180)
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
    ev = [(0.0, "buzz", 1.0), (max(0.0, ts - 1.0), "buzz", 0.8), (ts - 0.08, "whoosh", 0.5), (ts, "hit", 0.8),
          (ts, "boom", 0.5), (ts + 0.05, "squish", 0.6), (tq + 0.3, "buzz", 0.9)]
    ev += [(S["tief"], "glitch", 0.6), (S["tief"] + 0.1, "stretch", 0.7), (S["tief"] + 0.12, "hit", 0.4)]
    ev += [(S["tief"] + D["tief"] * x, "wiggle", 0.4) for x in (0.15, 0.3)]
    ev += [(S["tief"] + D["tief"] * x, "creak", 0.5) for x in (0.4, 0.6)]
    ev += [(S["gift"] + x, "squish", 0.45) for x in np.arange(0.1, D["gift"] - 0.2, 0.52)]
    ev += [(S["gift"] + 0.2, "drip", 0.6), (S["gift"] + D["gift"] * 0.6, "drip", 0.5)]
    ev += [(S["mast"] + 0.35 + 0.18 * k, "pop", 0.8) for k in range(len(MAST))]
    ev += [(S["mast"] + 0.4, "crackle", 0.5)]
    ev += [(S["schwell"] + 0.1, "stretch", 0.7), (S["schwell"] + 0.6, "bubble", 0.5)]
    ev += [(S["ruhe"] + 0.2, "slice", 0.7), (S["ruhe"] + 0.3, "whoosh", 0.6), (S["ruhe"] + 0.1, "wiggle", 0.5), (S["ruhe"] + 0.9, "gulp", 0.5), (S["ruhe"] + 1.5, "gulp", 0.4)]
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
