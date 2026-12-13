"""Quallenstich im Skorpion-v3-Look (14.12.2026), Serie „Animal Stings & Bites“, Sprecher Liam.

Fakten:
- Nesselzellen (Nematozysten) sitzen zu Tausenden auf den Tentakeln; bei Berührung schießt ein Schlauch mit
  Widerhaken heraus und spritzt Gift (Fautin 2009, Toxicon „Structural diversity, systematics, and evolution of cnidae“).
- Nüchter, Benoit, Engel, Özbek, Holstein 2006 (Current Biology 16:R316, Universität Heidelberg): Entladung in ca.
  700 Nanosekunden, Beschleunigung über 5 Millionen g (an Hydra-Nesselkapseln gemessen, gleiche Bauart).
- Gift + Mastzellen/Histamin -> rote Striemen in Linien, wo der Tentakel lag; brennender Schmerz.
- Erste Hilfe (NHS „Jellyfish and other sea creature stings“): mit Meerwasser abspülen (kein Süßwasser), Tentakel
  mit Pinzette entfernen, in sehr warmes Wasser legen (so heiß wie erträglich) mindestens 30 Minuten;
  ca. 45 °C (Wilcox & Yanagihara 2016, Toxins 8:97). Atemnot = Notruf.
- Meist klingen Schmerz und Striemen in Stunden bis wenigen Tagen ab (NHS).

Neu (Stil-Log): Arm im flachen Meer von oben, KI-Qualle, Code-Tentakel legt sich über den Arm; neuer Zoom
„sonar“; Querschnitt tiefblau mit Neon-Pink; Tentakel liegt AUF der Haut, Nesselkapseln mit aufgerolltem Faden
feuern nacheinander Harpunen in die Haut; Gift-Tropfen laufen den Faden hinab; Striemen-Wülste in Reihe;
Tentakel wird abgehoben. Körper tiefblaues Glas mit pinken Nerven.

Aufruf: python3 video-studio/koerper.py qualle [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-14-jellyfish-sting-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_TEN = (255, 120, 210)       # Tentakel neon-pink
C_VEN = (170, 255, 120)       # Gift
C_PAIN = (255, 170, 230)
C_HIS = (255, 90, 120)
CAPS = [CX + dx for dx in (-360, -240, -120, 0, 120, 240, 360)]
FIRE_ORDER = [3, 2, 4, 1, 5, 0, 6]
DEPTH = 230                   # wie tief die Harpune geht

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Something brushed your arm in the sea. Sting! Why does it burn like fire?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "1 tentacle can hold thousands of tiny stinging cells, each one a loaded capsule.", 0.3),
    ("s2", "Touch one, and it fires a harpoon in 700 nanoseconds. A 2006 study in Germany measured 5 million g.", 0.3),
    ("s3", "The harpoon pierces your skin and pumps in venom.", 0.3),
    ("s4", "Pain nerves fire up to your brain: it burns!", 0.3),
    ("s5", "Mast cells dump histamine, so red welts pop up in lines, right where the tentacle touched.", 0.3),
    ("s6", "Over hours to days, your body breaks down the venom, and the welts fade.", 0.4),
    ("e1", "Most stings fade within days!", 0.6),
    ("e2", "Tip: rinse with sea water, pick off tentacles, then soak it in 45 degree water for 30 minutes.", 0.3),
    ("e3", "Which sea creature should be next?", 0.7),
]
STAGES = [
    (1, "TENTACLE TOUCH", "FIRST SECOND", C_RED, ["tentakel"]),
    (2, "HARPOONS FIRE", "700 NANOSECONDS", C_YEL, ["feuer", "gift"]),
    (3, "BURNING WELTS", "MINUTES", (255, 120, 200), ["cut", "quaddel"]),
    (4, "HEALING", "HOURS TO DAYS", C_CYA, ["ruhe"]),
]
SUBS = {
    "tentakel": ("STINGING CELLS", "LOADED CAPSULES"),
    "feuer": ("HARPOON FIRES", "5 MILLION G"),
    "gift": ("VENOM", "PUMPED INTO YOU"),
    "cut": ("PAIN SIGNAL", "IT BURNS!"),
    "quaddel": ("HISTAMINE", "RED WELTS IN LINES"),
    "ruhe": ("VENOM BROKEN DOWN", "WELTS FADE"),
}
HP = [("tentakel", 92), ("feuer", 76), ("gift", 62), ("cut", 54), ("quaddel", 50), ("ruhe", 80), ("heil", 100)]
MAST = [(CX - 300, 900), (CX + 280, 930), (CX - 120, 1150), (CX + 180, 1170), (CX - 380, 1080)]
LABELS = [
    ("tentakel", 0.1, None, (CX + 190, 600), "TENTACLE", "ON YOUR SKIN"),
    ("tentakel", 0.5, None, (CX - 240, 590), "STING CELL", "LOADED"),
    ("feuer", 0.35, None, (CX + 230, 1050), "HARPOON", "700 NS"),
    ("gift", 0.2, None, (CX - 250, 1150), "VENOM", "SPREADS"),
    ("quaddel", 0.15, MAST[1], (CX + 170, 1080), "MAST CELL", "HISTAMINE"),
    ("quaddel", 0.55, None, (CX - 230, 540), "WELT", "RED + RAISED"),
    ("ruhe", 0.2, None, (CX + 170, 1060), "IMMUNE CELLS", "CLEAR VENOM"),
]
ORDER = ["hook", "zoom", "tentakel", "feuer", "gift", "cut", "quaddel", "ruhe", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What A Jellyfish Sting Does Inside Your Skin",
        "Why A Jellyfish Sting Burns (Inside View)",
        "The Fastest Harpoon In Nature Is In A Jellyfish",
    ],
    "cover_top": "JELLYFISH",
    "cover_main": "700 NS HARPOON",
    "badge": "INSIDE YOUR SKIN",
}
HOOK = {
    "pre": [("SOMETHING", 120, (255, 255, 255)), ("BRUSHED YOU...", 130, C_TEN)],
    "act": "STING!",
    "q": [("WHY DOES IT", 84, (255, 255, 255)), ("BURN", 150, C_TEN), ("LIKE FIRE?", 84, (255, 255, 255))],
}
TIP = ("FIRST AID TIP", [("SEA WATER", "NOT FRESH WATER", C_CYA), ("TENTACLES", "PICK THEM OFF", C_YEL),
                          ("HOT SOAK", "45 °C, 30 MIN", C_RED)], C_CYA)
ASK = ("WHICH SEA CREATURE", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1150.0)
BASE = (600.0, 1000.0, 1.3)
ZOOM_STYLE = "sonar"
ZOOM_COL = (255, 120, 210)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "BURNING PAIN", "OUCH!")
CUT_COL = (255, 120, 210)
CAM_KEYS = [("tentakel", (540, 760, 1.08)), ("feuer", (540, 860, 1.0)), ("gift", (540, 900, 1.02)),
            ("quaddel", (540, 820, 1.05)), ("ruhe", (540, 880, 1.05)), ("heil", (540, 860, 1.05)),
            ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Sting")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tentakel"] = c - 0.05
    c = put("s1", 3.2)
    T["feuer"] = c - 0.1
    c = put("s2", 3.4)
    T["gift"] = c - 0.1
    c = put("s3", 2.6)
    T["cut"] = c - 0.1
    c = put("s4", 2.6)
    T["quaddel"] = c - 0.1
    c = put("s5", 3.4)
    T["ruhe"] = c - 0.1
    c = put("s6", 3.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "rinse"), at("e2", "pick"), at("e2", "soak")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    xs = np.arange(W)
    G["surf"] = np.array([float(PS.surf(x)) for x in xs], np.float32)
    rng = np.random.default_rng(41)
    G["ven"] = [dict(c=int(rng.integers(0, len(CAPS))), a=rng.uniform(0, 2 * math.pi), r=abs(rng.normal(0, 1)) * 70 + 15,
                     s=rng.uniform(3.5, 6), d=rng.uniform(0, 0.8), go=rng.uniform(0, 0.9), ph=rng.uniform(0, 6))
                for _ in range(150)]
    G["his"] = [dict(m=int(rng.integers(0, len(MAST))), a=rng.uniform(0, 2 * math.pi), r=rng.uniform(40, 220),
                     d=rng.uniform(0, 0.4), ph=rng.uniform(0, 6)) for _ in range(140)]
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX - 150, 950)),
                   ((CX + 290, float(PS.plexus_y(CX + 290))), (CX + 130, 960)),
                   ((CX - 60, float(PS.artery_y(CX - 60))), (CX - 20, 1040)),
                   ((CX + 120, float(PS.artery_y(CX + 120))), (CX + 260, 880))]
    ys, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(150 * np.exp(-(((ys - 760) / 240) ** 2)) * np.clip(1 - np.abs(xx - CX) / 560, 0, 1), 0, 255)


# ================================================================ Hook-Szene
def tentacle_pts(t):
    """Code-Tentakel von der Qualle (KI) zum Bein. Vor dem Stich schwingt er heran, danach liegt er quer, am Ende treibt er weg."""
    ts, tq = V["slice"], V["question"]
    land = ease_out(clamp((t - max(0.0, ts - 1.2)) / 1.2))
    away = ease_in(clamp((t - tq - 0.4) / 1.2))
    pts = []
    for j in range(26):
        u = j / 25
        x0, y0 = 790 - 40 * u, 760 + 300 * u                    # frei hängend
        x1, y1 = 960 - 620 * u, 1050 + 120 * u                            # quer über dem Arm
        x = lerp(x0, x1, land) + 22 * math.sin(u * 7 + t * 2.4) * (1 - 0.7 * land)
        y = lerp(y0, y1, land) + 10 * math.sin(u * 5 + t * 3)
        x += 260 * away * u
        y -= 380 * away * u
        pts.append((x, y))
    return pts, 1 - clamp((away - 0.7) / 0.3)


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed and t >= ts:                         # Striemen bleiben
        q = ease_out(clamp((t - ts) / 1.0))
        pts, _ = tentacle_pts(ts + 0.01)
        pts = [p for p in pts if 1080 < p[1] < 1320 and p[0] < 860]
        if len(pts) > 1:
            d.line(pts, fill=(230, 60, 80, int(170 * q)), width=int(4 + 18 * q), joint="curve")
            for p in pts[::2]:
                d.ellipse([p[0] - 9 * q, p[1] - 9 * q, p[0] + 9 * q, p[1] + 9 * q], fill=(250, 110, 120, int(150 * q)))
    if not healed:
        pts, al = tentacle_pts(t)
        if al > 0.01:
            glow = 0.7 + 0.3 * math.sin(t * 7)
            d.line(pts, fill=C_TEN + (int(70 * al * glow),), width=26, joint="curve")
            d.line(pts, fill=C_TEN + (int(220 * al),), width=9, joint="curve")
            d.line(pts, fill=(255, 230, 245, int(230 * al)), width=3, joint="curve")
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 140 * bp, 100 + 230 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 220, 245, int(255 * (1 - bp))), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


# ================================================================ Querschnitt
def lift(t):
    """Tentakel wird am Ende hochgehoben (Pinzette)."""
    return 520 * ease_in(clamp((t - T["ruhe"] - 0.1) / 0.9)) if t >= T["ruhe"] else 0.0


def fire_q(k, t):
    """0 = Kapsel geladen, 1 = Harpune ganz in der Haut."""
    i = FIRE_ORDER.index(k)
    t0 = T["feuer"] + 0.35 + 0.22 * i
    return ease_out(clamp((t - t0) / 0.12))


def bump_level(t):
    up = ease(clamp((t - T["quaddel"] - 0.2) / 1.2))
    down = ease(clamp((t - T["ruhe"] - 0.6) / max(0.5, T["heil"] - T["ruhe"] - 0.6)))
    return up * (1 - down)


def pain_level(t):
    if t < T["gift"] + 0.4:
        return 0.0
    if t < T["ruhe"]:
        return clamp((t - T["gift"] - 0.4) / 0.8)
    return 1 - clamp((t - T["ruhe"]) / 2.0)


def welt_h(x, bl):
    return 70 * bl * sum(math.exp(-((x - cx) / 70) ** 2) for cx in CAPS)


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["ruhe"] - 0.1 * k) / 1.2))
    leave = ease(clamp((t - T["heil"] + 0.6) / 1.0))
    return lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k), lerp(sy, ty, mv) + 380 * leave, 1 - leave


def ven_pos(v, t):
    if t < T["gift"]:
        return None
    te = T["gift"] + v["d"] * 1.4
    if t < te:
        return None
    s = ease_out(clamp((t - te) / 2.0))
    cx = CAPS[v["c"]]
    tipy = float(G["surf"][int(cx)]) + DEPTH
    rr = v["r"] * (0.2 + 0.8 * s) * (1 + 0.4 * ease(clamp((t - T["quaddel"]) / 2.0)))
    x = cx + math.cos(v["a"]) * rr * 1.2 + 3 * math.sin(t * 2 + v["ph"])
    y = tipy - 30 + math.sin(v["a"]) * rr * 0.8 + 3 * math.cos(t * 2.3 + v["ph"])
    a = 1.0
    if t >= T["ruhe"]:
        te2 = T["ruhe"] + (seg_end("ruhe") - T["ruhe"]) * (0.2 + 0.7 * v["go"])
        a *= 1 - clamp((t - te2) / 0.3)
    return (x, y, a) if a > 0.02 else None


def burst(k, t):
    return ease(clamp((t - T["quaddel"] - 0.15 - 0.16 * k) / 0.3))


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
    bl = bump_level(t)
    if bl > 0.01:                                       # Rötung + Striemen-Wülste
        a = (G["heat"] * bl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 50, 90, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
        top = [(x, float(G["surf"][min(W - 1, max(0, x))]) - welt_h(x, bl)) for x in range(-20, W + 21, 10)]
        base = [(x, float(G["surf"][min(W - 1, max(0, x))]) + 4) for x in range(W + 20, -21, -10)]
        K.aa_poly(lay, top + base, (236, 150, 160, 255))
        d.line(top, fill=(255, 200, 205, 255), width=6)
    # Schmerznerven feuern
    fl = pain_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 27 + path[0][0])
            d.line(path, fill=C_PAIN + (int(170 * fl * fk),), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 240, 250, int(al * fl)))
    # Mastzellen + Histamin
    for k, (mx, my) in enumerate(MAST):
        b = burst(k, t)
        reform = ease(clamp((t - T["ruhe"] - 0.8) / 1.0))
        if b < 1 or reform > 0:
            al = int(255 * max(1 - b, reform))
            r = 44
            K.aa_poly(lay, oval(mx, my, r, r * 0.86, 0.3 * k, 32), (186, 120, 210, al))
            d.ellipse([mx - 16, my - 14, mx + 16, my + 14], fill=(120, 60, 150, al))
            for g in range(16):
                ga = g * 2.4 + k
                gr = r * 0.62 * ((g * 37 % 10) / 10 * 0.6 + 0.35)
                gx, gy = mx + math.cos(ga) * gr, my + math.sin(ga) * gr * 0.86
                d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=C_HIS + (al,))
    if t >= T["quaddel"]:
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
    # Gift
    for v in G["ven"]:
        p = ven_pos(v, t)
        if p is None:
            continue
        x, y, a = p
        r = v["s"]
        d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=C_VEN + (int(45 * a),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (int(230 * a),), outline=(90, 190, 60, int(255 * a)))
    # Abwehrzellen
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
    # Tentakel auf der Haut mit Nesselkapseln + Harpunen
    if t >= T["tentakel"]:
        up = lift(t)
        land = ease_out(clamp((t - T["tentakel"]) / 0.5))
        yoff = -260 * (1 - land) - up
        tub = [(x, float(G["surf"][min(W - 1, max(0, x))]) - 46 - welt_h(x, bl) + yoff + 6 * math.sin(x / 60 + t * 2))
               for x in range(-30, W + 31, 12)]
        d.line(tub, fill=C_TEN + (70,), width=110, joint="curve")
        d.line(tub, fill=(255, 170, 225, 190), width=78, joint="curve")
        d.line([(x, y - 30) for x, y in tub], fill=(255, 230, 245, 200), width=6, joint="curve")
        for k, cx in enumerate(CAPS):
            cy = float(G["surf"][int(cx)]) - 46 - welt_h(cx, bl) + yoff
            fq = fire_q(k, t)
            K.aa_poly(lay, oval(cx, cy, 30, 22, 0, 28), (250, 245, 255, 240))
            d.ellipse([cx - 30, cy - 22, cx + 30, cy + 22], outline=(200, 90, 170, 255), width=3)
            if fq < 0.05:                              # aufgerollter Faden
                for r_ in (15, 10, 5):
                    d.arc([cx - r_, cy - r_ * 0.7, cx + r_, cy + r_ * 0.7], 0, 330, fill=(220, 70, 160, 255), width=3)
            else:
                d.ellipse([cx - 9, cy + 14, cx + 9, cy + 26], fill=(255, 255, 255, int(255 * clamp(1 - (t - T["feuer"]) / 3))))
                if up < 1:
                    tipy = cy + 22 + (DEPTH + 46) * fq
                    d.line([(cx, cy + 20), (cx, tipy)], fill=(255, 240, 250, 255), width=5)
                    for j in range(1, 7):
                        yy = lerp(cy + 40, tipy, j / 7)
                        if yy < tipy - 8:
                            d.line([(cx, yy), (cx - 12, yy - 16)], fill=(255, 200, 235, 255), width=3)
                            d.line([(cx, yy), (cx + 12, yy - 16)], fill=(255, 200, 235, 255), width=3)
                    if T["gift"] <= t < seg_end("gift"):      # Gift läuft den Faden runter
                        for j in range(4):
                            f = ((t * 1.6) + j / 4 + k * 0.13) % 1
                            yy = lerp(cy + 24, tipy, f)
                            d.ellipse([cx - 6, yy - 6, cx + 6, yy + 6], fill=C_VEN + (255,))
                ff = clamp(1 - abs(fq - 0.5) * 2)
                if ff > 0:
                    for rr, al in ((46, 70), (26, 150)):
                        d.ellipse([cx - rr, cy + 20 - rr, cx + rr, cy + 20 + rr], fill=(255, 255, 255, int(al * ff)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def dyn_anchor(l1, t):
    if l1 == "TENTACLE":
        return (CX + 60, float(G["surf"][int(CX + 60)]) - 70 - lift(t))
    if l1 == "STING CELL":
        return (CAPS[1], float(G["surf"][int(CAPS[1])]) - 50)
    if l1 == "HARPOON":
        return (CAPS[4], float(G["surf"][int(CAPS[4])]) + 140)
    if l1 == "VENOM":
        return (CAPS[2], float(G["surf"][int(CAPS[2])]) + DEPTH)
    if l1 == "WELT":
        return (CAPS[1], float(G["surf"][int(CAPS[1])]) - welt_h(CAPS[1], bump_level(t)) * 0.5)
    if l1 == "IMMUNE CELLS":
        x, y, _ = immune_pos(1, t)
        return (x, y)
    return (CX, 800)


def shakes():
    return ((V["slice"], 22), (T["feuer"] + 0.35, 16))


def flashes():
    return ((V["slice"], 0.85, False), (T["tentakel"], 0.6, True), (T["feuer"] + 0.35, 0.5, False),
            (T["cut"], 0.6, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(x, "bubble", 0.35) for x in np.arange(0.1, ts - 0.2, 0.55)]
    ev += [(ts - 0.1, "whoosh", 0.6), (ts, "zap", 0.9), (ts, "hit", 0.6), (ts + 0.05, "crackle", 0.6), (tq + 0.4, "bubble", 0.5)]
    ev += [(S["tentakel"], "glitch", 0.6), (S["tentakel"] + 0.1, "squish", 0.6), (S["tentakel"] + 0.5, "wiggle", 0.5),
           (S["tentakel"] + D["tentakel"] * 0.6, "bubble", 0.4)]
    ev += [(S["feuer"] + 0.35 + 0.22 * i, "zap", 0.75) for i in range(len(CAPS))]
    ev += [(S["feuer"] + 0.3, "whoosh", 0.6), (S["feuer"] + D["feuer"] * 0.7, "rise", 0.5)]
    ev += [(S["gift"] + x, "drip", 0.55) for x in (0.1, 0.55, 1.0, 1.45)]
    ev += [(S["quaddel"] + 0.15 + 0.16 * k, "pop", 0.75) for k in range(len(MAST))]
    ev += [(S["quaddel"] + 0.3, "stretch", 0.7), (S["quaddel"] + 1.2, "bubble", 0.5)]
    ev += [(S["ruhe"] + 0.1, "slice", 0.6), (S["ruhe"] + 0.2, "whoosh", 0.6), (S["ruhe"] + 1.0, "gulp", 0.5),
           (S["ruhe"] + 1.6, "gulp", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return T["gift"] + (seg_end("gift") - T["gift"]) * 0.7


COVER_FOCUS = (540, 820, 1.7)


def cover_inset():
    img = frame_scene(V["slice"] + 0.6)
    return img.crop((int(SP[0] - 240), int(SP[1] - 320), int(SP[0] + 240), int(SP[1] + 160)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
