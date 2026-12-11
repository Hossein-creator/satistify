"""Gänsehaut im Skorpion-v3-Look (12.12.2026), Körperreaktion, Sprecher Liam.

Fakten (Britannica „goose bumps“, Cleveland Clinic, Darwin 1872 „The Expression of the Emotions in Man and
Animals“): Kälte -> Kälte-Sensoren -> Gehirn -> sympathisches Nervensystem schickt Signal zurück; an den meisten
Haaren sitzt ein winziger Muskel (Arrector pili), der sich zusammenzieht -> Haar steht auf, Haut wölbt sich;
bei Fell hält das warme Luft fest; beim Menschen ein Überbleibsel; auch bei Angst (Adrenalin) oder Musik.
Ca. 5 Millionen Haarfollikel am Körper.

Neu (Stil-Log): Unterarm schräg im Schneetreiben, Wärmebild-Zoom, eisblauer Querschnitt mit Haaren und
Haarmuskeln (Code), Signal zum Gehirn UND zurück, Fell-Vergleich mit warmer Luft, warmer Farbumschlag am Ende,
Körper in Eisglas mit weißblauen Nerven.

Aufruf: python3 video-studio/koerper.py gaensehaut [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-12-goosebumps-en")
A = os.path.join(OUT_DIR, "assets")
C_ICE = (140, 200, 255)
C_MUS = (232, 96, 110)
HAIRS = (300.0, 560.0, 820.0)

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "It's minus 5 outside. Brrr! Why does your skin do this?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Cold air hits your skin, and tiny cold sensors fire.", 0.3),
    ("s2", "The alarm runs up to your brain, and your brain sends a signal straight back.", 0.3),
    ("s3", "You have about 5 million hairs, and most have a tiny muscle. In 1 second, they all pull tight.", 0.3),
    ("s4", "The hairs stand up and push the skin into little bumps.", 0.3),
    ("s5", "In 1872, Charles Darwin noticed furry animals do this to trap warm air.", 0.3),
    ("s6", "Warm up, and the muscles let go.", 0.4),
    ("e1", "Smooth skin again!", 0.5),
    ("e2", "Goosebumps also come from fear, or from a song you love!", 0.3),
    ("e3", "Which body reaction should be next?", 0.7),
]
STAGES = [
    (1, "COLD ALARM", "FIRST SECOND", C_ICE, ["kalt", "cut"]),
    (2, "MUSCLES PULL", "1 SECOND", C_YEL, ["zug"]),
    (3, "GOOSEBUMPS!", "WHILE COLD", (255, 150, 90), ["haare", "fell"]),
    (4, "RELAX", "WHEN WARM", C_GRN, ["warm"]),
]
SUBS = {
    "kalt": ("COLD AIR HITS", "COLD SENSORS FIRE"),
    "cut": ("TO THE BRAIN", "AND STRAIGHT BACK"),
    "zug": ("TINY HAIR MUSCLES", "PULL TIGHT"),
    "haare": ("HAIRS STAND UP", "SKIN MAKES BUMPS"),
    "fell": ("FUR WOULD TRAP", "WARM AIR"),
    "warm": ("WARM UP", "MUSCLES LET GO"),
}
HP = [("kalt", 80), ("cut", 72), ("zug", 70), ("haare", 74), ("fell", 78), ("warm", 95), ("heil", 100)]
LABELS = [
    ("kalt", 0.2, None, (220, 860), "COLD SENSOR", "FIRING"),
    ("zug", 0.1, None, (690, 1180), "HAIR MUSCLE", "ARRECTOR PILI"),
    ("haare", 0.15, None, (720, 380 + 300), "HAIR", "STANDS UP"),
    ("haare", 0.55, None, (180, 700), "GOOSEBUMP", ""),
    ("fell", 0.2, (560, 470), (180, 700), "FURRY ANIMALS", "TRAP WARM AIR"),
    ("warm", 0.15, None, (690, 1180), "MUSCLES", "LET GO"),
]
ORDER = ["hook", "zoom", "kalt", "cut", "zug", "haare", "fell", "warm", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why Your Skin Gets Goosebumps (Inside View)",
        "What Goosebumps Really Do Inside Your Skin",
        "Goosebumps: The Tiny Muscles You Never Noticed",
    ],
    "cover_top": "GOOSEBUMPS",
    "cover_main": "WHY? X500",
    "badge": "TINY HAIR MUSCLES",
}
HOOK = {
    "pre": [("IT'S MINUS 5", 110, (255, 255, 255)), ("OUTSIDE...", 150, C_ICE)],
    "act": "BRRR!",
    "act_col": (80, 170, 255),
    "q": [("WHY DOES YOUR", 84, (255, 255, 255)), ("SKIN", 150, C_ICE), ("DO THIS?", 84, (255, 255, 255))],
}
TIP = ("IT ALSO HAPPENS WITH", [("COLD", "BRRR", C_ICE), ("FEAR", "ADRENALINE", C_RED), ("MUSIC", "CHILLS", C_YEL)], C_ICE)
ASK = ("WHICH BODY REACTION", "SHOULD BE NEXT?")
HEAL_WORD = "WARM AGAIN!"
SP = (560.0, 1270.0)
BASE = (560.0, 1120.0, 1.2)
ZOOM_STYLE = "thermal"
ZOOM_COL = (150, 210, 255)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(290, 960), (340, 860), (400, 660), (470, 600), (540, 570), (545, 510), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "COLD ALARM", "BRRR!")
CUT_COL = (160, 220, 255)
CUT_BACK = True
CUT_BACK_COL = (255, 210, 90)
CUT_BACK_TEXT = ("SIGNAL BACK", "PULL THE HAIRS!")
CAM_KEYS = [("kalt", (540, 820, 1.05)), ("zug", (560, 880, 1.08)), ("haare", (560, 760, 1.05)),
            ("fell", (540, 720, 1.0)), ("warm", (560, 840, 1.05)), ("heil", (540, 880, 1.05)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Brrr")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["kalt"] = c - 0.05
    c = put("s1", 2.8)
    T["cut"] = c - 0.1
    c = put("s2", 4.0)
    T["zug"] = c - 0.1
    c = put("s3", 4.4)
    V["pull"] = at("s3", "In 1 second")
    T["haare"] = c - 0.1
    c = put("s4", 2.6)
    T["fell"] = c - 0.1
    c = put("s5", 3.4)
    T["warm"] = c - 0.1
    c = put("s6", 2.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.6)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [T["tip"] + 0.25, at("e2", "fear"), at("e2", "song")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    rng = np.random.default_rng(23)
    G["snow"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 7), rng.uniform(80, 220), rng.uniform(0, 6))
                 for _ in range(110)]
    # Gänsehaut-Pünktchen auf dem Arm (Hook): entlang der Armachse
    ang = math.atan2(-760, 1180)
    ux, uy = math.cos(ang), math.sin(ang)
    pts = []
    for _ in range(170):
        s = rng.uniform(-420, 420)
        n = rng.uniform(-95, 95)
        pts.append((SP[0] + ux * s - uy * n, SP[1] + uy * s + ux * n, rng.uniform(0, 0.5)))
    G["bumps"] = pts
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["frost"] = np.clip(200 * np.exp(-((ys - 600) / 160) ** 2), 0, 255)
    G["warmov"] = np.clip(120 + 0 * xs, 0, 255)


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.6))
        for (x, y, dl) in G["bumps"]:
            qq = ease_out(clamp((t - ts - dl * 0.6) / 0.3))
            if qq <= 0:
                continue
            r = 3.2 * qq
            d.ellipse([x - r + 1.5, y - r + 2, x + r + 1.5, y + r + 2], fill=(90, 60, 60, int(70 * qq)))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 225, 215, int(170 * qq)))
        K.aa_poly(lay, oval(SP[0], SP[1], 460, 120, math.atan2(-760, 1180)), (120, 170, 255, int(30 * q)))
    for (x0, y0, r, sp, ph) in G["snow"]:
        y = (y0 + sp * t) % H
        x = x0 + 30 * math.sin(t * 1.5 + ph) - 60 * t
        x %= W
        d.ellipse([x - r, y - r, x + r, y + r], fill=(245, 250, 255, 200))
    if not healed and t < ts + 0.6:            # Windlinien
        for k in range(4):
            ph = (t * 1.6 + k / 4) % 1
            y = 700 + k * 120
            x0 = W - ph * 1400
            d.line([(x0, y), (x0 + 220, y - 20)], fill=(230, 240, 255, int(140 * math.sin(math.pi * ph))), width=5)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


# ================================================================ Querschnitt
def pull_level(t):
    if "pull" not in V or t < V["pull"]:
        return 0.0
    up = ease(clamp((t - V["pull"]) / 0.5))
    down = ease(clamp((t - T["warm"] - 0.3) / 1.4))
    return up * (1 - down)


def cold_level(t):
    up = ease(clamp((t - T["kalt"]) / 0.8))
    down = ease(clamp((t - T["warm"]) / 1.6))
    return up * (1 - down)


def follicle(x, p):
    """Haarfollikel bei x: Öffnung O, Richtung nach innen d, Länge L; p = Muskelzug 0..1."""
    a = math.radians(lerp(40, 14, p))
    bump = 34 * p
    O = (x, float(PS.surf(x)) - bump)
    dvec = (-math.sin(a), math.cos(a))
    L = 470
    return O, dvec, L, a, bump


def muscle_pts(x, p):
    O, dv, L, a, _ = follicle(x, p)
    m1 = (O[0] + dv[0] * L * 0.62, O[1] + dv[1] * L * 0.62)
    m2 = (x + 95, float(PS.basal(x + 95)) - 6)
    return m1, m2


def draw_hair(lay, d, x, p, t):
    O, dv, L, a, bump = follicle(x, p)
    R = (O[0] + dv[0] * L, O[1] + dv[1] * L)
    nx, ny = dv[1], -dv[0]
    tube = [(O[0] + nx * 22, O[1] + ny * 22), (R[0] + nx * 30, R[1] + ny * 30),
            (R[0] - nx * 30, R[1] - ny * 30), (O[0] - nx * 22, O[1] - ny * 22)]
    K.aa_poly(lay, tube, (238, 206, 190, 235))
    d.line([tube[0], tube[1]], fill=(170, 120, 120, 255), width=4)
    d.line([tube[3], tube[2]], fill=(170, 120, 120, 255), width=4)
    K.aa_poly(lay, oval(R[0], R[1], 44, 34, a), (210, 140, 120, 255))
    K.aa_poly(lay, oval(R[0], R[1] - 6, 26, 18, a), (120, 70, 60, 255))
    # Muskel
    m1, m2 = muscle_pts(x, p)
    mw = 16 + 12 * p
    mx, my = m2[0] - m1[0], m2[1] - m1[1]
    ml = math.hypot(mx, my) or 1
    qx, qy = -my / ml, mx / ml
    mid = ((m1[0] + m2[0]) / 2 + qx * 6, (m1[1] + m2[1]) / 2 + qy * 6)
    band = [(m1[0] + qx * 4, m1[1] + qy * 4), (mid[0] + qx * mw, mid[1] + qy * mw), (m2[0] + qx * 5, m2[1] + qy * 5),
            (m2[0] - qx * 5, m2[1] - qy * 5), (mid[0] - qx * mw, mid[1] - qy * mw), (m1[0] - qx * 4, m1[1] - qy * 4)]
    glow = 0.5 + 0.5 * math.sin(t * 20) if p > 0.05 else 0
    K.aa_poly(lay, band, (C_MUS[0], int(C_MUS[1] + 60 * glow * p), C_MUS[2], 255))
    for k in range(1, 6):
        f = k / 6
        cx, cy = lerp(m1[0], m2[0], f), lerp(m1[1], m2[1], f)
        d.line([(cx + qx * mw * 0.7, cy + qy * mw * 0.7), (cx - qx * mw * 0.7, cy - qy * mw * 0.7)], fill=(160, 50, 70, 200), width=2)
    # Haar: innen + außen (biegt sich, liegt in Ruhe flach)
    d.line([R, O], fill=(60, 36, 26, 255), width=9)
    oa = math.radians(lerp(72, 12, p))
    hx, hy = math.sin(oa), -math.cos(oa)
    pts = [O]
    for k in range(1, 9):
        s = k / 8 * 300
        pts.append((O[0] + hx * s + 6 * math.sin(t * 3 + x) * k / 8, O[1] + hy * s))
    for k in range(len(pts) - 1):
        d.line([pts[k], pts[k + 1]], fill=(60, 36, 26, 255), width=max(3, 10 - k))
    return O


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cl = cold_level(t)
    for i in range(36):
        xx = (i * 31.7 + 160 * t * (1 - 0.5 * cl) + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3))
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    # Frost oben + kalte Partikel
    if cl > 0.01:
        a = (G["frost"] * cl).astype(np.uint8)
        fr = Image.new("RGBA", (W, H), C_ICE + (0,))
        fr.putalpha(Image.fromarray(a))
        img.alpha_composite(fr)
        for k in range(50):
            ph = (t * 0.5 + k * 0.137) % 1
            x = (k * 97.3 + 40 * math.sin(t + k)) % W
            y = 300 + ph * 330
            r = 4 + (k % 3) * 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 245, 255, int(220 * cl * math.sin(math.pi * ph))))
    # Wärme am Ende
    wl = ease(clamp((t - T["warm"]) / 1.2))
    if wl > 0.01:
        wv = Image.new("RGBA", (W, H), (255, 140, 60, int(60 * wl * (1 - clamp((t - T["heil"] - 1.0) / 1.0)))))
        img.alpha_composite(wv)
    # Kälte-Sensoren feuern (eisblau)
    fl = 0.0
    if t >= T["kalt"]:
        fl = clamp((t - T["kalt"] - 0.3) / 0.4) * (1 - clamp((t - T["zug"]) / 0.8))
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 29 + path[0][0])
            d.line(path, fill=C_ICE + (int(170 * fl * fk),), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(235, 248, 255, int(al * fl)))
        for (ex, ey) in PS.G["nerve_tips"]:
            fk = 0.5 + 0.5 * math.sin(t * 25 + ex)
            for j in range(6):
                ang = j * 1.047 + t * 3
                d.line([(ex + math.cos(ang) * 10, ey + math.sin(ang) * 10),
                        (ex + math.cos(ang) * (22 + 10 * fk), ey + math.sin(ang) * (22 + 10 * fk))],
                       fill=(220, 240, 255, int(230 * fl)), width=3)
    # Signal zu den Muskeln (gelb), kurz vor dem Zug
    if T["zug"] <= t < V.get("pull", T["zug"]) + 0.5:
        q = clamp((t - T["zug"]) / max(0.3, V["pull"] - T["zug"]))
        for x in HAIRS:
            m1, m2 = muscle_pts(x, pull_level(t))
            sx, sy = x - 260, 1240
            px, py = lerp(sx, m1[0], q), lerp(sy, m1[1], q)
            d.line([(sx, sy), (m1[0], m1[1])], fill=(255, 210, 90, 90), width=5)
            for rr, al in ((22, 60), (12, 140), (6, 255)):
                d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 230, 140, al))
    # Haut-Beulen + Haare
    p = pull_level(t)
    if p > 0.01:
        for x in HAIRS:
            top = [(x + u, float(PS.surf(x + u)) - 34 * p * math.exp(-(u / 70) ** 2)) for u in range(-150, 151, 8)]
            base = [(x + u, float(PS.surf(x + u)) + 4) for u in range(150, -151, -8)]
            K.aa_poly(lay, top + base, (234, 196, 186, 255))
            d.line(top, fill=(250, 226, 214, 255), width=5)
    for x in HAIRS:
        draw_hair(lay, d, x, p, t)
    # Fell-Vergleich (Darwin): dichte Fellhaare + warme Luft dazwischen
    if T["fell"] <= t < T["warm"] + 0.6:
        fa = ease_out(clamp((t - T["fell"]) / 0.5)) * (1 - clamp((t - T["warm"]) / 0.6))
        for k in range(46):
            x = 40 + k * 22
            y0 = float(PS.surf(x)) - 4
            sway = 8 * math.sin(t * 2 + k)
            d.line([(x, y0), (x + 30 + sway, y0 - 250)], fill=(150, 110, 70, int(200 * fa)), width=7)
        for k in range(18):
            ph = (t * 0.4 + k / 18) % 1
            x = 60 + (k * 53) % 960
            y = float(PS.surf(x)) - 40 - ph * 170
            r = 16 + 8 * math.sin(t * 3 + k)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 150, 70, int(120 * fa * math.sin(math.pi * ph))))
        K.text_stroke(d, (870, 330 + 300), "1872", font_big(), (255, 220, 150, int(255 * fa)), 6, "mm")
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def font_big():
    return K.font(K.ANTON, 70)


def dyn_anchor(l1, t):
    p = pull_level(t)
    if l1 == "COLD SENSOR":
        return PS.G["nerve_tips"][0]
    if l1 in ("HAIR MUSCLE", "MUSCLES"):
        m1, m2 = muscle_pts(HAIRS[1], p)
        return ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2)
    if l1 == "HAIR":
        O, *_r = follicle(HAIRS[2], p)
        oa = math.radians(lerp(72, 12, p))
        return (O[0] + math.sin(oa) * 160, O[1] - math.cos(oa) * 160)
    if l1 == "GOOSEBUMP":
        O, *_r = follicle(HAIRS[0], p)
        return (O[0] - 40, O[1] + 6)
    return (540, 800)


def shakes():
    ts = V["slice"]
    return ((ts, 18), (ts + 0.12, 14), (ts + 0.24, 10), (T["kalt"] + 0.1, 10))


def flashes():
    return ((V["slice"], 0.7, False), (T["kalt"], 0.6, True), (T["cut"], 0.6, True),
            (V["pull"], 0.4, False), (T["warm"], 0.4, False), (T["tip"], 0.5, False))


def sfx_topic(D):
    S = T
    ts = V["slice"]
    ev = [(0.0, "wind", 0.9), (max(0.0, ts - 0.9), "wind", 0.6), (ts, "hit", 0.6), (ts, "boom", 0.4),
          (ts + 0.02, "crackle", 0.6), (ts + 0.1, "wiggle", 0.6)]
    ev += [(S["kalt"], "glitch", 0.6), (S["kalt"] + 0.1, "wind", 0.7), (S["kalt"] + 0.3, "crackle", 0.5)]
    ev += [(S["kalt"] + x, "zap", 0.6 - 0.1 * (k % 2)) for k, x in enumerate(np.arange(0.4, D["kalt"] - 0.2, 0.45))]
    ev += [(S["zug"] + 0.1, "zap", 0.5), (V["pull"], "stretch", 0.9), (V["pull"] + 0.05, "boom", 0.5),
           (V["pull"] + 0.1, "pop", 0.7), (V["pull"] + 0.25, "pop", 0.6), (V["pull"] + 0.4, "pop", 0.6)]
    ev += [(S["haare"] + 0.1, "wiggle", 0.6), (S["haare"] + 0.8, "pop", 0.5)]
    ev += [(S["fell"] + 0.1, "whoosh", 0.6), (S["fell"] + 0.4, "bubble", 0.5), (S["fell"] + 1.4, "sparkle", 0.4)]
    ev += [(S["warm"] + 0.1, "sparkle", 0.6), (S["warm"] + 0.5, "stretch", 0.4)]
    return ev


def cover_time():
    return T["haare"] + (seg_end("haare") - T["haare"]) * 0.7


COVER_FOCUS = (560, 760, 1.6)


def cover_inset():
    img = frame_scene(V["slice"] + 1.2)
    return img.crop((int(SP[0] - 240), int(SP[1] - 240), int(SP[0] + 240), int(SP[1] + 240)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
