"""Katzenkratzer im Skorpion-v3-Look (02.01.2027), Serie „Animal Stings & Bites“, Sprecher Liam.

Fakten:
- Katzenkratzkrankheit: Erreger Bartonella henselae. Katzen stecken sich über Flöhe an; Flohkot mit Bakterien sitzt unter
  den Krallen und gelangt beim Kratzen in die Haut (CDC „About Cat Scratch Disease“, „Clinical Overview of CSD“).
- 3 bis 10 Tage nach dem Kratzer kann an der Stelle eine kleine rote Beule/Pustel entstehen; 1 bis 3 Wochen später schwellen
  die nächstgelegenen Lymphknoten an (CDC). Bei Kratzern am Arm oft in der Achsel.
- Meist harmlos, heilt bei gesunden Menschen oft von selbst (CDC, Mayo Clinic „Cat scratch disease“).
- USA: ca. 12.000 ambulante Diagnosen und 500 Krankenhausaufnahmen pro Jahr (CDC „Clinical Overview of CSD“).
- Tipp: Kratzer sofort mit Seife und Wasser waschen, Katze keine offenen Wunden lecken lassen; geschwollener Lymphknoten,
  Fieber, Unwohlsein -> Arzt (CDC „Preventing CSD“).

Neu (Stil-Log): Wohnzimmer-Sofa mit Strickdecke (Winter), KI-Katzenpfote (rembg) ratscht über den Arm, 3 rote Linien,
neuer Zoom „claws“ (3 Krallen-Schnitte ratschen durch), Querschnitt selbst petrol/türkis eingefärbt, 3 gebogene Krallen
hängen an einer Fellpfote und schneiden 3 Rillen, Flohkot (braun) + Bartonella (grüne Stäbchen) rutschen in die Rillen,
weiße Abwehrzellen jagen die Keime, Zwischenschnitt Lymphknoten (Bohne) schwillt an + Wochen-Kalender.

Aufruf: python3 video-studio/koerper.py katze [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, lerp, font, MONO, ANTON
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2027-01-02-cat-scratch-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_BAC = (150, 255, 90)       # Bartonella (grün)
C_FLEA = (96, 62, 34)        # Flohkot (braun)
C_CAT = (255, 160, 70)       # Katzen-Orange
C_CLAW = (242, 234, 218)
C_WBC = (244, 240, 228)
C_LYM = (150, 110, 230)      # Lymphknoten / Lymphozyten
SITES = [CX - 190, CX + 10, CX + 200]   # 3 Krallen
HAIR_L = 190.0
DEPTH_IN = 120.0

SPEED = {}
VOICE = [
    ("hook", "Your cat scratches your arm. 3 red lines, and 2 weeks later, a lump pops up in your armpit. Why?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Cat claws are curved hooks. They slice 3 thin grooves into the top layer of your skin.", 0.15),
    ("s2", "Under the claws hides flea dirt with a germ called Bartonella. It rides right into the cuts.", 0.15),
    ("s3", "White blood cells rush in, and in 3 to 10 days, a small red bump can form.", 0.15),
    ("s4", "Then the germs reach the nearest lymph node. It swells up to fight them.", 0.15),
    ("e1", "About 12,000 Americans get it each year, and most get better on their own.", 0.15),
    ("e2", "Tip: wash it with soap and water right away, and don't let your cat lick it. Swollen lump or fever? See a doctor.", 0.2),
    ("e3", "Which animal should we zoom into next?", 0.15),
]
STAGES = [
    (1, "CLAWS CUT IN", "1 SECOND", C_RED, ["tief"]),
    (2, "GERMS RIDE IN", "SECONDS", C_YEL, ["gift"]),
    (3, "RED BUMP", "3-10 DAYS", (255, 110, 170), ["acid"]),
    (4, "LYMPH NODE SWELLS", "1-3 WEEKS", C_LYM, ["schwell"]),
]
SUBS = {
    "tief": ("3 CURVED CLAWS", "3 GROOVES"),
    "gift": ("FLEA DIRT +", "BARTONELLA GERMS"),
    "acid": ("WHITE CELLS", "RUSH IN"),
    "schwell": ("LYMPH NODE", "SWELLS UP"),
}
HP = [("tief", 86), ("gift", 72), ("acid", 64), ("schwell", 56), ("heil", 100)]
LABELS = [
    ("tief", 0.05, None, (CX + 250, 700), "CAT CLAW", "CURVED HOOK"),
    ("gift", 0.45, None, (CX + 250, 1240), "BARTONELLA", "GERM"),
    ("acid", 0.1, None, (CX + 250, 1240), "WHITE CELL", "HUNTS GERMS"),
    ("acid", 0.55, None, (CX + 250, 700), "RED BUMP", "AT THE SCRATCH"),
]
ORDER = ["hook", "zoom", "tief", "gift", "acid", "schwell", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why A Cat Scratch Can Make Your Armpit Swell",
        "What A Cat Scratch Does Inside Your Skin",
        "The Germ Hiding Under Your Cat's Claws",
    ],
    "cover_top": "CAT SCRATCH",
    "cover_main": "GERMS IN CLAWS",
    "badge": "INSIDE YOUR SKIN",
}
HOOK = {
    "pre": [("YOUR CAT", 130, (255, 255, 255)), ("SCRATCHES YOU", 96, C_CAT)],
    "act": "SCRATCH!",
    "q": [("2 WEEKS LATER:", 96, (255, 255, 255)), ("A LUMP.", 130, C_BAC), ("WHY?", 150, C_RED)],
}
TIP = ("CAT SCRATCH TIP", [("SOAP + WATER", "RIGHT AWAY", C_YEL), ("NO LICKING", "KEEP THE CAT OFF", C_GRN),
                           ("LUMP OR FEVER?", "SEE A DOCTOR", C_RED)], C_CAT)
ASK = ("WHICH ANIMAL", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1185.0)
BASE = (610.0, 1130.0, 1.55)
ZOOM_STYLE = "claws"
ZOOM_LEVELS = ("X1", "X80", "X400")
ZOOM_COL = C_CAT
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "schwell"
CUT_TEXT = ("LYMPH", "NODE", "WEEKS")
CAM_KEYS = [("tief", (540, 760, 1.08)), ("gift", (540, 820, 1.05)), ("acid", (540, 800, 1.06)),
            ("heil", (540, 880, 1.06)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "scratches") - 0.25
    V["bumps"] = at("hook", "3") - 0.05
    V["lump"] = at("hook", "lump") - 0.05
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.1)
    T["tief"] = c - 0.05
    c = put("s1", 4.0)
    V["touch"] = at("s1", "They") - 0.05
    V["snap"] = at("s1", "slice") - 0.05
    T["gift"] = c - 0.1
    c = put("s2", 3.2)
    V["flea"] = at("s2", "flea") - 0.05
    V["inject"] = at("s2", "rides") - 0.05
    T["acid"] = c - 0.1
    c = put("s3", 3.2)
    V["white"] = at("s3", "White") - 0.05
    V["red"] = at("s3", "red") - 0.05
    T["schwell"] = c - 0.1
    c = put("s4", 3.2)
    V["node"] = at("s4", "lymph") - 0.05
    V["swell"] = at("s4", "swells") - 0.05
    T["heil"] = c - 0.1
    c = put("e1", 2.2)
    T["tip"] = c - 0.1
    c = put("e2", 3.2)
    V["tip_words"] = [at("e2", "wash"), at("e2", "don't"), at("e2", "Swollen")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.3


# ================================================================ Vorbereitung
def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    im = Image.open(os.path.join(A, "paw_ki.png")).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    s = 450 / max(im.size)
    G["paw"] = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    rng = np.random.default_rng(202)
    G["bac"] = [dict(s=int(rng.integers(0, 3)), a=rng.uniform(0, 2 * math.pi), r=abs(rng.normal(0, 1)) * 60 + 12,
                     rot=rng.uniform(0, math.pi), ph=rng.uniform(0, 6), e=rng.uniform(0, 0.7),
                     flea=rng.uniform() < 0.35, u=rng.uniform(0.55, 0.95)) for _ in range(120)]
    G["drops"] = [dict(s=k % 3, dx=rng.uniform(-14, 14), v=rng.uniform(40, 90), ph=rng.uniform(0, 1)) for k in range(18)]
    G["immune"] = [((CX - 330, float(PS.artery_y(CX - 330))), (SITES[0] + 10, 860)),
                   ((CX - 100, float(PS.artery_y(CX - 100))), (SITES[0] + 40, 940)),
                   ((CX + 60, float(PS.artery_y(CX + 60))), (SITES[1] - 10, 880)),
                   ((CX + 240, float(PS.artery_y(CX + 240))), (SITES[1] + 40, 960)),
                   ((CX + 380, float(PS.artery_y(CX + 380))), (SITES[2] + 10, 870)),
                   ((CX + 150, float(PS.plexus_y(CX + 150))), (SITES[2] - 40, 950))]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(170 * np.exp(-(((xs - CX) / 430) ** 2 + ((ys - 760) / 240) ** 2)), 0, 255)
    # Lymphknoten-Mikroskop für den Zwischenschnitt
    bg = G["tissue"].convert("RGB").filter(ImageFilter.GaussianBlur(28))
    arr = np.asarray(bg, np.float32) * 0.32 + np.array((22, 10, 40), np.float32)
    G["micro"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    G["lym"] = [dict(a=rng.uniform(0, 2 * math.pi), r=math.sqrt(rng.uniform(0, 1)), d=rng.uniform(0, 1),
                     ph=rng.uniform(0, 6)) for _ in range(150)]
    G["inflow"] = [dict(ph=rng.uniform(0, 1), off=rng.uniform(-18, 18), rot=rng.uniform(0, math.pi)) for _ in range(26)]


# ================================================================ Hook-Szene
def paw_pos(t):
    """Pfote ratscht von rechts oben nach links unten über den Arm; bei V['slice'] genau über der Stelle."""
    ts = V["slice"]
    x = SP[0] + 30 - (t - ts) * 900
    y = SP[1] - 60 + (t - ts) * 380
    rot = -28
    al = clamp((x + 300) / 300) * clamp((1500 - x) / 300) * clamp((t - ts + 0.9) / 0.3)
    return x, y, rot, al


def draw_paw(lay, x, y, rot, al):
    sp = G["paw"].rotate(rot, resample=Image.BICUBIC, expand=True)
    if al < 0.99:
        sp.putalpha(sp.getchannel("A").point(lambda v: int(v * al)))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    sh.putalpha(sp.getchannel("A").point(lambda v: int(v * 0.35)))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(x - sp.size[0] / 2 + 20), int(y - sp.size[1] / 2 + 60)))
    lay.alpha_composite(sp, (int(x - sp.size[0] / 2), int(y - sp.size[1] / 2)))


def scratch_lines(lay, q, fade=1.0):
    """3 parallele rote Kratzlinien auf dem Arm, q = wie weit gezogen."""
    for k in range(3):
        ox = (k - 1) * 46
        x0, y0 = SP[0] + ox + 120, SP[1] - 70
        x1, y1 = lerp(x0, SP[0] + ox - 110, q), lerp(y0, SP[1] + 60, q)
        nx, ny = 0.5, 0.86
        for wdt, col in ((16, (210, 60, 70, int(90 * fade))), (7, (170, 20, 36, int(235 * fade)))):
            K.aa_poly(lay, [(x0 - nx * wdt / 2, y0 - ny * wdt / 2 * -1), (x1 - nx * wdt / 2, y1 + ny * wdt / 2),
                            (x1 + nx * wdt / 2, y1 - ny * wdt / 2), (x0 + nx * wdt / 2, y0 - ny * wdt / 2)], col)


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if not healed:
        if t > V["slice"]:
            q = ease_out(clamp((t - V["slice"]) / 0.3))
            K.aa_poly(lay, oval(SP[0], SP[1], 190 * q, 90 * q, -0.5), (230, 80, 80, int(50 * q)))
            scratch_lines(lay, q)
        x, y, rot, al = paw_pos(t)
        if al > 0.01:
            draw_paw(lay, x, y, rot, al)
        bp = clamp((t - V["slice"]) / 0.35)
        if 0 < bp < 1:
            for j in range(14):
                ang = j * 0.4488 + 0.2
                r0, r1 = 50 + 120 * bp, 90 + 200 * bp
                d.line([(SP[0] + math.cos(ang) * r0, SP[1] + math.sin(ang) * r0 * 0.7),
                        (SP[0] + math.cos(ang) * r1, SP[1] + math.sin(ang) * r1 * 0.7)],
                       fill=(255, 230, 200, int(255 * (1 - bp))), width=8)
    img.alpha_composite(lay)
    if not healed and V["bumps"] < t < T["zoom"]:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(ov)
        s = ease_out(clamp((t - V["bumps"]) / 0.2))
        K.text_stroke(dd, (SP[0] + 10, SP[1] + 190), "3 RED LINES", font(ANTON, int(70 + 20 * s)), (255, 255, 255, int(255 * s)),
                      8, "mm", sc=(40, 10, 10))
        if t > V["lump"]:                                  # Kalender: 2 Wochen später
            s2 = ease_out(clamp((t - V["lump"]) / 0.2))
            wk = min(14, int(clamp((t - V["lump"] + 0.6) / 0.8) * 14))
            K.text_stroke(dd, (SP[0] + 10, SP[1] + 290), f"DAY {wk}", font(MONO, int(50 + 14 * s2)), C_BAC + (int(255 * s2),), 6, "mm")
        img.alpha_composite(ov)
    return img


# ================================================================ Querschnitt
def paw_drop(t):
    """Pfote kommt runter (0 = Krallen über der Haut, 1 = Spitzen in der Haut)."""
    return ease(clamp((t - T["tief"]) / 0.6)) * 0.55 + 0.45 * ease(clamp((t - V["touch"]) / 0.35))


def pierce(t):
    return ease_out(clamp((t - V["snap"]) / 0.3))


def claw_vis(t):
    return ease(clamp((t - T["tief"]) / 0.3)) * (1 - ease(clamp((t - seg_end("gift") + 0.4) / 0.35)))


def groove(t):
    """0..1 wie tief die 3 Rillen offen sind (schließen sich beim Heilen)."""
    return ease_out(clamp((t - V["snap"]) / 0.3)) * (1 - ease(clamp((t - T["heil"] - 0.2) / 1.6)))


def germ_level(t):
    return ease_out(clamp((t - V["inject"]) / 0.9))


def germ_left(t):
    """Anteil der Keime, die noch leben (Abwehrzellen fressen sie ab V['white'])."""
    return 1 - 0.75 * ease(clamp((t - V.get("white", 1e9) - 0.6) / 2.5)) - 0.25 * ease(clamp((t - T["heil"]) / 1.2))


def red_level(t):
    up = ease(clamp((t - V.get("red", T["acid"]) + 0.6) / 1.0))
    down = ease(clamp((t - T["heil"] - 0.2) / 1.6))
    return up * (1 - down)


def bump_level(t):
    return red_level(t)


def claw_geom(k, t):
    x = SITES[k]
    surf = float(PS.surf(x))
    gap = 80 * (1 - paw_drop(t))
    tip_y = surf - gap + DEPTH_IN * pierce(t)
    return x, tip_y - HAIR_L, tip_y


def claw_poly(x, by, ty):
    L, R = [], []
    for i in range(17):
        u = i / 16
        cx = lerp(x + 50, x, u) + 38 * math.sin(math.pi * u * 0.9)
        cy = lerp(by, ty, u)
        w = 30 * (1 - u) ** 0.8 + 2
        L.append((cx - w / 2, cy))
        R.append((cx + w / 2, cy))
    return L + R[::-1]


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - V.get("white", 1e9) - 0.1 * k) / 1.2))
    return lerp(sx, tx, mv) + 8 * math.sin(t * 3 + k), lerp(sy, ty, mv) + 6 * math.cos(t * 2.4 + k), mv


def bac_pos(b, t):
    x0, _, ty = claw_geom(b["s"], min(t, seg_end("gift")))
    lv = germ_level(t - b["e"] * 0.4)
    if lv <= 0:                                  # sitzen noch an der Kralle
        _, by, ty_ = claw_geom(b["s"], t)
        u = b["u"]
        cx = lerp(x0 + 50, x0, u) + 38 * math.sin(math.pi * u * 0.9)
        return cx + 10 * math.cos(b["a"]), lerp(by, ty_, u) + 6 * math.sin(b["a"]), 0.0
    rr = b["r"] * (0.2 + 0.8 * lv) * (1 + 0.5 * clamp((t - T["acid"]) / 3))
    x = x0 + math.cos(b["a"]) * rr * 1.1 + 4 * math.sin(t * 3 + b["ph"])
    y = ty + 10 + abs(math.sin(b["a"])) * rr * 0.8 + 4 * math.cos(t * 2.6 + b["ph"])
    return x, y, lv


def draw_rod(d, x, y, ang, col, a, L=13, wd=9):
    c, s = math.cos(ang) * L, math.sin(ang) * L
    d.line([(x - c, y - s), (x + c, y + s)], fill=col + (a,), width=wd)
    for px, py in ((x - c, y - s), (x + c, y + s)):
        d.ellipse([px - wd / 2, py - wd / 2, px + wd / 2, py + wd / 2], fill=col + (a,))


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
    rl = red_level(t)
    if rl > 0.01:                                          # roter Hof
        a = (G["heat"] * rl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 50, 80, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
    bl = bump_level(t)
    if bl > 0.01:                                          # kleine rote Beule über der mittleren Rille
        top = [(x, float(PS.surf(x)) - 40 * bl * math.exp(-((x - SITES[1]) / 120) ** 2)) for x in range(-20, W + 21, 10)]
        base = [(x, float(PS.surf(x)) + 4) for x in range(W + 20, -21, -10)]
        K.aa_poly(lay, top + base, (226, 120, 130, int(230 * clamp(bl * 3))))
        d.line(top, fill=(255, 170, 170, 255), width=5)
    g = groove(t)
    if g > 0.01:                                           # 3 Rillen (Wunde) mit Blutstropfen
        for k, s in enumerate(SITES):
            sy = float(PS.surf(s)) - (40 * bl * math.exp(-((s - SITES[1]) / 120) ** 2))
            dep = 95 * g
            K.aa_poly(lay, [(s - 30 * g, sy - 2), (s + 4, sy + dep), (s + 30 * g, sy - 2)], (120, 14, 28, 255))
            d.line([(s - 30 * g, sy - 2), (s + 4, sy + dep), (s + 30 * g, sy - 2)], fill=(220, 60, 70, 255), width=5)
            for dr in G["drops"]:
                if dr["s"] != k:
                    continue
                ph = (t * 0.6 + dr["ph"]) % 1
                yy = sy + 10 + ph * dr["v"]
                al = int(220 * g * (1 - ph))
                d.ellipse([s + dr["dx"] - 6, yy - 8, s + dr["dx"] + 6, yy + 8], fill=(200, 20, 40, al))
    # Keime (grüne Stäbchen) + Flohkot (braun)
    alive = germ_left(t)
    for i, b in enumerate(G["bac"]):
        if t < T["tief"] + 0.3 or i / len(G["bac"]) > alive:
            continue
        x, y, lv = bac_pos(b, t)
        if lv <= 0 and claw_vis(t) < 0.05:
            continue
        a = int(240 * (claw_vis(t) if lv <= 0 else 1))
        if b["flea"]:
            d.ellipse([x - 7, y - 6, x + 7, y + 6], fill=C_FLEA + (a,))
        else:
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=C_BAC + (int(a * 0.18),))
            draw_rod(d, x, y, b["rot"] + 0.6 * math.sin(t * 4 + b["ph"]), C_BAC, a)
    # weiße Abwehrzellen jagen die Keime
    if t >= V.get("white", 1e9) - 0.1:
        for k in range(len(G["immune"])):
            x, y, mv = immune_pos(k, t)
            alpha = int(255 * clamp((t - V["white"] + 0.1) * 5) * (1 - clamp((t - T["heil"] - 1.2) / 1.0)))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 40 * (1 + 0.15 * math.sin(3 * ang + t * 4 + k) + 0.08 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, C_WBC + (alpha,))
            d.line(pts + [pts[0]], fill=(176, 160, 140, alpha), width=3)
            for j in range(3):
                d.ellipse([x - 16 + j * 10, y - 8 + (j % 2) * 8, x - 2 + j * 10, y + 6 + (j % 2) * 8], fill=(150, 120, 200, alpha))
    # Fell-Pfote + 3 gebogene Krallen
    cv = claw_vis(t)
    if cv > 0.01:
        al = int(255 * cv)
        _, b0, _ = claw_geom(0, t)
        ly = b0 - 4
        fur = [(x, ly - 60 + 14 * math.sin(x / 60 + 1.3)) for x in range(-20, W + 21, 20)]
        fur += [(x, ly + 10 + 16 * abs(math.sin((x - SITES[0] + 95) / 196 * math.pi))) for x in range(W + 20, -21, -20)]
        K.aa_poly(lay, fur, (214, 130, 60, al))
        for x in range(-10, W, 22):
            d.line([(x, ly - 50), (x + 12, ly - 8)], fill=(170, 92, 40, int(al * 0.7)), width=5)
        for k in range(3):
            x, by, ty = claw_geom(k, t)
            K.aa_poly(lay, claw_poly(x, by, ty), C_CLAW + (al,))
            d.line(claw_poly(x, by, ty)[:17], fill=(170, 150, 120, al), width=3)
            d.line([(x + 44, by + 20), (x + 30, (by + ty) / 2)], fill=(255, 255, 255, al), width=3)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_world(d, t, seg, cam):
    if seg == "tief" and t >= V["snap"]:
        s = ease_out(clamp((t - V["snap"]) / 0.15))
        K.text_stroke(d, (480, 1700), "RIP!", font(ANTON, int(110 + 40 * (1 - s))), C_CAT + (255,), 9, "mm", sc=(40, 20, 10))
        K.text_stroke(d, (480, 1590), "3 GROOVES IN YOUR SKIN", font(MONO, 40), (255, 255, 255, int(255 * s)), 5, "mm")
    if seg == "gift" and t >= V["flea"]:
        for k, (txt, col, w) in enumerate((("FLEA DIRT", C_FLEA, V["flea"]), ("BARTONELLA", C_BAC, V["flea"] + 0.5))):
            a = int(255 * ease_out(clamp((t - w) / 0.25)))
            y = 1600 + k * 90
            d.ellipse([170, y - 24, 218, y + 24], fill=col + (a,), outline=(255, 255, 255, a), width=4)
            K.text_stroke(d, (250, y), txt, font(ANTON, 64), (col if k else (230, 190, 150)) + (a,), 7, "lm", sc=(10, 12, 20))
    if seg == "acid" and t >= V["red"]:
        s = ease_out(clamp((t - V["red"]) / 0.15))
        K.text_stroke(d, (480, 1650), "RED BUMP: DAY 3-10", font(ANTON, int(70 + 24 * (1 - s))), (255, 110, 130, 255), 8, "mm",
                      sc=(20, 16, 20))


def dyn_anchor(l1, t):
    if l1 == "CAT CLAW":
        x, by, ty = claw_geom(2, t)
        return (x + 40, (by + ty) / 2)
    if l1 == "BARTONELLA":
        b = next(b for b in G["bac"] if b["s"] == 2 and not b["flea"])
        x, y, _ = bac_pos(b, t)
        return (x, y)
    if l1 == "WHITE CELL":
        x, y, _ = immune_pos(4, t)
        return (x, y)
    if l1 == "RED BUMP":
        x = SITES[1]
        return (x, float(PS.surf(x)) - 30 * bump_level(t))
    return (CX, 800)


# ================================================================ Zwischenschnitt: Lymphknoten schwillt an
NODE = (560.0, 1120.0)


def node_scale(t):
    q = Q(CUT_SEG, t)
    return 1 + 0.38 * ease(clamp((t - V["swell"]) / 1.2)) + 0.04 * math.sin(t * 6) * clamp(q * 4)


def bean(cx, cy, rx, ry, n=64):
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        dent = 0.22 * math.exp(-((math.atan2(math.sin(a - math.pi / 2), math.cos(a - math.pi / 2))) / 0.5) ** 2)
        pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry * (1 - dent)))
    return pts


def frame_cut(t):
    img = G["micro"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q(CUT_SEG, t)
    sc = node_scale(t)
    cx, cy = NODE
    rx, ry = 300 * sc, 210 * sc
    # Lymphgefäß bringt Keime von links oben
    vessel = [(-40, 640), (120, 720), (260, 830), (cx - rx * 0.7, cy - ry * 0.5)]
    d.line(vessel, fill=(120, 90, 170, 255), width=74, joint="curve")
    d.line(vessel, fill=(190, 160, 240, 255), width=52, joint="curve")
    out = [(cx + rx * 0.9, cy + ry * 0.2), (900, 1400), (1000, 1620), (1120, 1760)]
    d.line(out, fill=(120, 90, 170, 255), width=60, joint="curve")
    d.line(out, fill=(190, 160, 240, 255), width=40, joint="curve")
    K.aa_poly(lay, bean(cx + 10, cy + 14, rx + 26, ry + 26), (70, 40, 110, 200))
    K.aa_poly(lay, bean(cx, cy, rx, ry), (176, 130, 236, 255))
    K.aa_poly(lay, bean(cx, cy, rx * 0.72, ry * 0.66), (140, 96, 210, 255))
    for k in range(7):                                     # Follikel
        a = k / 7 * 2 * math.pi
        fx, fy = cx + math.cos(a) * rx * 0.78, cy + math.sin(a) * ry * 0.74
        d.ellipse([fx - 46 * sc, fy - 40 * sc, fx + 46 * sc, fy + 40 * sc], fill=(200, 170, 250, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for f in G["inflow"]:                                  # Keime strömen ein
        ph = (t * 0.55 + f["ph"]) % 1
        x, y = B.path_point(vessel, ph)
        if ph > 0.96:
            continue
        draw_rod(d, x + f["off"] * 0.3, y + f["off"], f["rot"] + t * 2, C_BAC, 255, L=12, wd=9)
    grow = ease(clamp((q - 0.15) / 0.7))                   # Lymphozyten vermehren sich
    n = int(40 + 110 * grow)
    for L_ in G["lym"][:n]:
        r = L_["r"]
        x = cx + math.cos(L_["a"]) * r * rx * 0.85 + 4 * math.sin(t * 3 + L_["ph"])
        y = cy + math.sin(L_["a"]) * r * ry * 0.8 + 4 * math.cos(t * 2.5 + L_["ph"])
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(245, 240, 255, 255), outline=(120, 90, 170, 255), width=2)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(110, 70, 170, 255))
    if t >= V["swell"]:                                    # Druckringe beim Anschwellen
        for k in range(3):
            ph = ((t - V["swell"]) * 0.9 + k / 3) % 1
            rr = 1 + 0.35 * ph
            d.line(bean(cx, cy, rx * rr, ry * rr) + [bean(cx, cy, rx * rr, ry * rr)[0]],
                   fill=(255, 255, 255, int(160 * (1 - ph))), width=5)
    # Wochen-Kalender
    kx, ky = 860, 700
    d.rounded_rectangle([kx - 100, ky - 90, kx + 100, ky + 100], 18, fill=(250, 250, 250, 235), outline=(20, 20, 30, 255), width=6)
    d.rectangle([kx - 100, ky - 90, kx + 100, ky - 40], fill=C_RED + (255,))
    for j in (-55, 55):
        d.rounded_rectangle([kx + j - 8, ky - 110, kx + j + 8, ky - 70], 6, fill=(40, 40, 50, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.5)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    wk = 3 * ease(clamp((q - 0.1) / 0.75))
    K.text_stroke(od, (kx, ky + 30), f"{int(wk)}", font(ANTON, 110), (20, 20, 30, 255), 0, "mm")
    K.text_stroke(od, (kx, ky - 64), "WEEK", font(MONO, 34), (255, 255, 255, 255), 0, "mm")
    img.alpha_composite(ov)
    return img


def overlay_cut(d, t):
    q = Q(CUT_SEG, t)
    sc = node_scale(t)
    K.draw_label(d, NODE[0] - 120 * sc, NODE[1] + 150 * sc, 150, 1560, "LYMPH NODE", "IN YOUR ARMPIT", clamp((q - 0.02) / 0.15))
    if q > 0.15:
        K.draw_label(d, 150, 735, 430, 650, "BARTONELLA", "GERMS ARRIVE", clamp((q - 0.15) / 0.15))
    if q > 0.3:
        K.draw_label(d, NODE[0] + 150, NODE[1] - 40, min(NODE[0] + 280, K.SAFE_RIGHT - 180), 1610, "WHITE CELLS", "MULTIPLY",
                     clamp((q - 0.3) / 0.15))
    if t > V["swell"]:
        s = ease_out(clamp((t - V["swell"]) / 0.12))
        K.text_stroke(d, (NODE[0], NODE[1]), "SWELLS UP!", font(ANTON, int(80 + 30 * s)), C_LYM + (255,), 8, "mm", sc=(20, 10, 30))
    K.text_stroke(d, (K.SAFE_RIGHT - 120, 560), "X50", font(MONO, 44), C_CAT + (255,), 5, "mm")


def shakes():
    return ((V["slice"], 22), (V["bumps"], 8), (V["snap"] + 0.05, 18), (V["inject"], 10), (V.get("swell", T["heil"]), 12))


def flashes():
    return ((V["slice"], 0.85, False), (T["tief"], 0.6, True), (V["snap"], 0.45, False), (T["gift"], 0.3, False),
            (T["acid"], 0.4, False), (T["schwell"], 0.6, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.0, "whoosh", 0.5), (max(0.0, ts - 0.4), "whoosh", 0.7), (ts, "slice", 0.8), (ts + 0.08, "slice", 0.6),
          (ts + 0.16, "slice", 0.6), (ts + 0.05, "hit", 0.5), (V["bumps"], "ding", 0.4), (V["lump"], "tick", 0.5),
          (V["lump"] + 0.3, "tick", 0.5), (V["lump"] + 0.6, "tick", 0.5), (tq + 0.2, "whoosh", 0.5)]
    ev += [(S["tief"], "glitch", 0.6), (V["touch"], "tick", 0.5), (V["snap"], "slice", 0.9), (V["snap"] + 0.1, "slice", 0.7),
           (V["snap"] + 0.2, "slice", 0.7), (V["snap"] + 0.3, "squish", 0.6), (V["snap"] + 0.5, "drip", 0.5)]
    ev += [(V["flea"], "pop", 0.5), (V["flea"] + 0.5, "wiggle", 0.6), (V["inject"], "whoosh", 0.5)]
    ev += [(V["inject"] + 0.15 * k, "squish", 0.35) for k in range(4)]
    ev += [(S["acid"], "whoosh", 0.5), (V["white"], "bubble", 0.6)]
    ev += [(V["white"] + 0.6 + 0.35 * k, "gulp", 0.45) for k in range(5)]
    ev += [(V["red"], "rise", 0.6), (V["red"] + 0.1, "stretch", 0.5)]
    ev += [(S["schwell"], "glitch", 0.5), (S["schwell"] + 0.1, "whoosh", 0.6)]
    ev += [(S["schwell"] + D["schwell"] * (0.15 + 0.12 * k), "wiggle", 0.35) for k in range(5)]
    ev += [(V["node"], "pop", 0.5), (V["swell"], "stretch", 0.8), (V["swell"] + 0.2, "boom", 0.5)]
    ev += [(S["schwell"] + D["schwell"] * (0.2 + 0.2 * k), "tick", 0.4) for k in range(4)]
    ev += [(S["heil"] + 0.2, "sparkle", 0.5), (S["heil"] + 0.7, "gulp", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["ask"] + D["ask"] * 0.7, "pop", 0.4)]
    return ev


def cover_time():
    return T["gift"] + (seg_end("gift") - T["gift"]) * 0.85


COVER_FOCUS = (540, 760, 1.8)


def cover_inset():
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    K.aa_poly(lay, oval(SP[0], SP[1], 190, 90, -0.5), (230, 80, 80, 50))
    scratch_lines(lay, 1.0)
    draw_paw(lay, SP[0] + 170, SP[1] - 230, -28, 1.0)
    img.alpha_composite(lay)
    return img.crop((int(SP[0] - 240), int(SP[1] - 330), int(SP[0] + 240), int(SP[1] + 150)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
