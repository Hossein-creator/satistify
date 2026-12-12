"""Schrumpelfinger im Badewasser, Skorpion-v3-Look (13.12.2026), Körperreaktion, Sprecher Liam.

Fakten:
- Nach etwa 5 Minuten in warmem Wasser beginnen Fingerkuppen zu schrumpeln (Wilder-Smith & Chow 2003,
  Br J Dermatol 148:1059; Maximum nach ca. 30 Minuten).
- Es ist eine Nervenreaktion: Das sympathische Nervensystem verengt die kleinen Blutgefäße in der Kuppe,
  das Volumen sinkt, die Haut legt sich in Falten (Wilder-Smith 2003).
- Lewis & Pickering 1935 (Clinical Science 2:149): Finger mit durchtrenntem Nerv schrumpeln nicht.
- Kareklas et al. 2013 (Biology Letters 9:20120999): schrumpelige Finger greifen nasse Dinge schneller
  (Erklärung: Rillen leiten Wasser ab wie Reifenprofil; Folgestudien uneinheitlich, daher „one study“).
- Ärzte nutzen den Wasser-Schrumpel-Test als Test für Nervenfunktion (Wilder-Smith 2004).

Neu (Stil-Log): Zoom-Stil „ripple“ (Wasserringe + Tropfen), türkiser Querschnitt mit Wasserschicht und
Schweißkanälen, Gefäße werden enger (Klammer-Ringe, weniger Blutkörperchen), Haut wird echt in Falten gezogen
(Spalten-Verschiebung), 1935-Nervenschnitt-Beweis, Reifenprofil-Pfeile, Körper in Aqua mit Signal hin und zurück.

Aufruf: python3 video-studio/koerper.py schrumpelfinger [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-13-pruney-fingers-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_AQUA = (80, 220, 240)
C_WATER = (60, 170, 220)
DUCTS = (250.0, 520.0, 800.0)
LAM = 170.0                                   # Abstand der Falten

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "5 minutes in the bath. Pruney! Why do your fingers do this?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Water seeps into the tiny sweat pores on your 10 fingertips.", 0.3),
    ("s2", "Your nerves notice, and a signal runs up to your brain and straight back.", 0.3),
    ("s3", "The order: squeeze the tiny blood vessels in your fingertips.", 0.3),
    ("s4", "Less blood means less volume, so the skin folds into wrinkles. They peak at around 30 minutes.", 0.3),
    ("s5", "In 1935, 2 doctors, Lewis and Pickering, saw that fingers with a cut nerve don't wrinkle at all.", 0.3),
    ("s6", "One 2013 study found pruney fingers grip wet things faster, like tire treads.", 0.4),
    ("e1", "Dry off, and they smooth out again!", 0.6),
    ("e2", "Water plus working nerves makes wrinkles, so doctors even use this as a nerve test.", 0.3),
    ("e3", "Which body reaction should be next?", 0.7),
]
STAGES = [
    (1, "WATER IN", "5 MINUTES", C_AQUA, ["wasser", "cut"]),
    (2, "SQUEEZE", "SECONDS", C_YEL, ["eng"]),
    (3, "WRINKLES!", "WHILE WET", (255, 150, 90), ["falten", "beweis"]),
    (4, "BETTER GRIP", "WET THINGS", C_GRN, ["grip"]),
]
SUBS = {
    "wasser": ("WATER SEEPS INTO", "YOUR SWEAT PORES"),
    "cut": ("TO THE BRAIN", "AND STRAIGHT BACK"),
    "eng": ("BLOOD VESSELS", "SQUEEZE TIGHT"),
    "falten": ("LESS VOLUME", "SKIN FOLDS UP"),
    "beweis": ("1935: CUT NERVE", "= NO WRINKLES"),
    "grip": ("GROOVES DRAIN WATER", "LIKE TIRE TREADS"),
}
HP = [("wasser", 92), ("cut", 86), ("eng", 78), ("falten", 70), ("beweis", 72), ("grip", 84), ("heil", 100)]
LABELS = [
    ("wasser", 0.15, None, (CX + 220, 470 + 150), "BATH WATER", ""),
    ("wasser", 0.5, None, (180, 980), "SWEAT PORE", "WATER GETS IN"),
    ("eng", 0.15, None, (CX + 200, 1060), "BLOOD VESSEL", "SQUEEZED"),
    ("falten", 0.3, None, (CX + 230, 520 + 140), "WRINKLE", "SKIN FOLDS"),
    ("beweis", 0.25, None, (200, 1000), "CUT NERVE", "NO SIGNAL"),
    ("grip", 0.25, None, (CX + 230, 520 + 150), "GROOVES", "WATER DRAINS"),
]
ORDER = ["hook", "zoom", "wasser", "cut", "eng", "falten", "beweis", "grip", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why Your Fingers Get Pruney In Water (Inside View)",
        "Pruney Fingers Are Not Water Damage",
        "What Really Wrinkles Your Fingers In The Bath",
    ],
    "cover_top": "PRUNEY FINGERS",
    "cover_main": "IT'S NERVES",
    "badge": "NOT THE WATER",
}
HOOK = {
    "pre": [("5 MINUTES", 120, (255, 255, 255)), ("IN THE BATH...", 130, C_AQUA)],
    "act": "PRUNEY!",
    "act_col": (40, 190, 230),
    "q": [("WHY DO YOUR", 84, (255, 255, 255)), ("FINGERS", 150, C_AQUA), ("DO THIS?", 84, (255, 255, 255))],
}
TIP = ("WRINKLES NEED", [("WATER", "5+ MINUTES", C_AQUA), ("NERVES", "MUST WORK", C_YEL),
                         ("DOCTORS", "NERVE TEST", C_GRN)], C_AQUA)
ASK = ("WHICH BODY REACTION", "SHOULD BE NEXT?")
HEAL_WORD = "SMOOTH AGAIN!"
SP = (470.0, 1110.0)
BASE = (500.0, 1040.0, 1.2)
ZOOM_STYLE = "ripple"
ZOOM_COL = (110, 230, 250)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(205, 1185), (250, 1060), (340, 860), (400, 660), (470, 600), (540, 570), (545, 510), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "WET FINGERS", "SQUEEZE!")
CUT_COL = (110, 230, 250)
CUT_BACK = True
CUT_BACK_COL = (255, 210, 90)
CUT_BACK_TEXT = ("SIGNAL BACK", "SQUEEZE VESSELS!")
CAM_KEYS = [("wasser", (540, 800, 1.05)), ("eng", (540, 960, 1.05)), ("falten", (540, 780, 1.1)),
            ("beweis", (470, 800, 1.0)), ("grip", (470, 780, 1.05)), ("heil", (540, 860, 1.05)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Pruney")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["wasser"] = c - 0.05
    c = put("s1", 2.8)
    T["cut"] = c - 0.1
    c = put("s2", 4.0)
    T["eng"] = c - 0.1
    c = put("s3", 3.0)
    T["falten"] = c - 0.1
    c = put("s4", 4.2)
    T["beweis"] = c - 0.1
    c = put("s5", 3.6)
    T["grip"] = c - 0.1
    c = put("s6", 3.6)
    T["heil"] = c - 0.1
    c = put("e1", 2.2)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [T["tip"] + 0.25, at("e2", "nerves"), at("e2", "doctors")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ Vorbereitung
def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    xs = np.arange(W)
    G["surf"] = np.array([float(PS.surf(x)) for x in xs], np.float32)
    G["basal"] = np.array([float(PS.basal(x)) for x in xs], np.float32)
    ys, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["above"] = ys < G["surf"][None, :] - 4
    G["caus"] = (0.5 + 0.5 * np.sin(xx / 38 + np.sin(ys / 50) * 3) * np.sin(ys / 44 + np.sin(xx / 57) * 3))
    rng = np.random.default_rng(31)
    G["bubbles"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 14), rng.uniform(60, 160)) for _ in range(50)]
    G["drops"] = [(k, rng.uniform(0, 1)) for k in range(len(DUCTS)) for _ in range(7)]
    G["duct"] = []
    for x0 in DUCTS:
        top = float(PS.surf(x0))
        bot = float(PS.plexus_y(x0)) - 20
        G["duct"].append([(x0 + 18 * math.sin(j * 0.9), lerp(top, bot, j / 30)) for j in range(31)])


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (x0, y0, r, sp) in G["bubbles"]:              # Blasen steigen
        y = (y0 - sp * t) % H
        x = x0 + 10 * math.sin(t * 2 + y0)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(225, 250, 255, 170), width=3)
    ts = V["slice"]
    if not healed and t >= ts:                         # Falten leuchten auf
        fade = 1 - 0.6 * clamp((t - ts - 0.8) / 0.5)
        for k in range(8):
            qq = ease_out(clamp((t - ts - k * 0.05) / 0.3)) * fade
            if qq <= 0:
                continue
            y = 1045 + k * 26
            d.arc([395, y - 16, 545, y + 16], 200, 340, fill=(255, 255, 255, int(190 * qq)), width=4)
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 50 + 160 * bp, 120 + 240 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(220, 250, 255, int(255 * (1 - bp))), width=10)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.7)))
    return img


# ================================================================ Querschnitt
def squeeze(t):
    if t < T["eng"]:
        return 0.0
    return ease(clamp((t - T["eng"]) / 1.2)) * (1 - ease(clamp((t - T["heil"]) / 1.2)))


def wrinkle(t):
    if t < T["falten"]:
        return 0.0
    return ease(clamp((t - T["falten"]) / 1.4)) * (1 - ease(clamp((t - T["heil"]) / 1.2)))


def proof(t):
    """1935-Beweis: links (Nerv durchtrennt) keine Falten."""
    if t < T["beweis"]:
        return 0.0
    return ease(clamp((t - T["beweis"] - 0.4) / 0.6)) * (1 - ease(clamp((t - T["grip"]) / 0.6)))


def groove(x, t):
    """Wie tief die Haut an Stelle x nach unten gezogen ist (px)."""
    w = wrinkle(t)
    s = 0.5 - 0.5 * np.cos(2 * math.pi * (x - CX) / LAM)
    amp = 70 * w * (s ** 2.2)
    pr = proof(t)
    if pr > 0:
        amp = amp * (1 - pr * np.clip((CX - 40 - x) / 60, 0, 1))
    return amp


def fold_skin(img, t):
    arr = np.asarray(img).copy()
    xs = np.arange(W, dtype=np.float32)
    gs = groove(xs, t).astype(int)
    water = np.array(C_WATER + (255,), np.float32)
    for x in range(W):
        g = gs[x]
        if g < 1:
            continue
        bs = int(G["basal"][x]) + 30
        col = arr[:, x].copy()
        arr[g:bs, x] = col[0:bs - g]
        top = int(G["surf"][x]) - 30
        arr[top:top + g, x] = np.clip(col[top:top + g].astype(np.float32) * 0.3 + water * 0.7, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    sq = squeeze(t)
    n_rbc = int(36 - 22 * sq)
    for i in range(n_rbc):
        xx = (i * 31.7 + 160 * (1 - 0.6 * sq) * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * (1 - sq) * math.sin(i * 2.1 + t * 3))
    for i in range(int(30 - 14 * sq)):
        xx = W + 40 - ((i * 37.3 + 230 * (1 - 0.6 * sq) * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * (1 - sq) * math.sin(i * 1.7 + t * 2))
    # Wasserschicht über der Haut
    wa = ease(clamp((t - T["wasser"]) / 0.6)) if t >= T["wasser"] else 0.0
    wa *= 1 - ease(clamp((t - T["heil"] - 0.4) / 1.0))
    if wa > 0.01:
        a = (G["above"] * (90 + 70 * G["caus"]) * wa).astype(np.uint8)
        wl = Image.new("RGBA", (W, H), C_WATER + (0,))
        wl.putalpha(Image.fromarray(a))
        img.alpha_composite(wl)
    # Haut in Falten ziehen
    if wrinkle(t) > 0.01:
        img = fold_skin(img, t)
    # Schweißkanäle + Wassertropfen hinein
    da = ease(clamp((t - T["wasser"]) / 0.4)) * (1 - ease(clamp((t - T["falten"]) / 0.8))) if t >= T["wasser"] else 0.0
    if da > 0.01:
        for path in G["duct"]:
            d.line(path, fill=(200, 240, 255, int(150 * da)), width=12, joint="curve")
            d.line(path, fill=(30, 90, 130, int(200 * da)), width=5, joint="curve")
        for k, ph in G["drops"]:
            u = ((t - T["wasser"]) * 0.5 + ph) % 1
            x, y = B.path_point(G["duct"][k], u * 0.9)
            al = int(240 * da * math.sin(math.pi * u))
            d.ellipse([x - 9, y - 12, x + 9, y + 9], fill=C_AQUA + (al,), outline=(230, 255, 255, al))
    # Nerven: Signal (wasser) und Befehl (eng)
    fl = 0.0
    if t >= T["wasser"]:
        fl = 0.7 * clamp((t - T["wasser"] - 0.8) / 0.5) * (1 - clamp((t - T["eng"] - 1.5) / 0.6))
    if fl > 0.02:
        col = (110, 230, 250) if t < T["eng"] else (255, 210, 90)
        for path in PS.G["nerve_paths"][1:]:
            d.line(path, fill=col + (int(150 * fl),), width=9, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            if t >= T["eng"]:
                pts = list(reversed(pts))
            for pulse in range(3):
                x, y = B.path_point(pts, (t * 1.2 + pulse / 3) % 1)
                for rr, al in ((18, 60), (10, 130), (5, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 220, int(al * fl)))
    # Gefäße werden eng: Klammer-Ringe
    if sq > 0.01:
        for x in range(120, W - 80, 150):
            for yf in (PS.plexus_y, PS.artery_y):
                y = float(yf(x))
                r = 34 - 14 * sq
                pulse = 0.7 + 0.3 * math.sin(t * 7 + x)
                al = int(230 * sq * pulse)
                d.arc([x - r, y - r, x + r, y + r], 200, 340, fill=C_YEL + (al,), width=6)
                d.arc([x - r, y - r, x + r, y + r], 20, 160, fill=C_YEL + (al,), width=6)
                for s_ in (-1, 1):
                    d.polygon([(x + s_ * (r + 22), y), (x + s_ * (r + 6), y - 9), (x + s_ * (r + 6), y + 9)],
                              fill=C_YEL + (al,))
    # 1935: Nerv durchtrennt (links)
    pr = proof(t) if t >= T["beweis"] else 0.0
    gq = clamp((t - T["beweis"]) / 0.3) * (1 - clamp((t - T["grip"]) / 0.5)) if t >= T["beweis"] else 0.0
    if gq > 0.01:
        path = PS.G["nerve_paths"][0]
        d.line(path, fill=(255, 200, 120, int(200 * gq)), width=10, joint="curve")
        gx, gy = 200.0, float(PS.plexus_y(200)) + 120
        d.ellipse([gx - 40, gy - 40, gx + 40, gy + 40], fill=(20, 20, 24, int(230 * gq)))
        for s_ in (-1, 1):
            d.line([(gx - 30, gy - 30 * s_), (gx + 30, gy + 30 * s_)], fill=C_RED + (int(255 * gq),), width=10)
        if pr > 0.05:
            K.text_stroke(d, (CX - 190, 540), "NO WRINKLES", K.font(K.ANTON, 56), C_RED + (int(255 * pr),), 6, "mm")
    # Reifenprofil: Wasser fließt aus den Rillen
    gr = ease(clamp((t - T["grip"]) / 0.5)) * (1 - clamp((t - T["heil"]) / 0.4)) if t >= T["grip"] else 0.0
    if gr > 0.01:
        k0 = math.ceil((60 - CX) / LAM)
        while CX + k0 * LAM < W - 40:
            xg = CX + (k0 + 0.5) * LAM
            if 60 < xg < W - 60:
                yg = float(G["surf"][int(xg)]) + float(groove(np.float32(xg), t)) - 30
                for j in range(3):
                    u = ((t * 1.4 + j / 3) % 1)
                    y = yg - 140 * u
                    x = xg + 40 * math.sin(u * 3 + j)
                    d.polygon([(x, y - 22), (x - 13, y + 4), (x + 13, y + 4)], fill=(230, 255, 255, int(230 * gr * (1 - u))))
            k0 += 1
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def dyn_anchor(l1, t):
    if l1 == "BATH WATER":
        return (CX + 120, float(G["surf"][int(CX + 120)]) - 90)
    if l1 == "SWEAT PORE":
        x, y = B.path_point(G["duct"][0], 0.3)
        return (x, y)
    if l1 == "BLOOD VESSEL":
        return (CX + 90, float(PS.artery_y(CX + 90)))
    if l1 in ("WRINKLE", "GROOVES"):
        x = CX + 0.0
        return (x, float(G["surf"][int(x)]) + float(groove(np.float32(x), t)) - 20)
    if l1 == "CUT NERVE":
        return (200.0, float(PS.plexus_y(200)) + 120)
    return (CX, 800)


def shakes():
    return ((V["slice"], 24), (T["wasser"] + 0.1, 14))


def flashes():
    return ((V["slice"], 0.8, False), (T["wasser"], 0.7, True), (T["cut"], 0.6, True),
            (T["falten"], 0.4, False), (T["beweis"], 0.5, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts = V["slice"]
    ev = [(x, "bubble", 0.3) for x in np.arange(0.2, ts - 0.2, 0.55)]
    ev += [(ts - 0.1, "whoosh", 0.6), (ts, "hit", 0.8), (ts, "squish", 0.7), (ts + 0.15, "stretch", 0.5)]
    ev += [(S["wasser"], "glitch", 0.7), (S["wasser"] + 0.05, "boom", 0.5), (S["wasser"] + 0.1, "bubble", 0.7)]
    ev += [(S["wasser"] + x, "drip", 0.5) for x in (0.5, 1.0, 1.5, 2.0)]
    ev += [(S["eng"] + 0.1, "creak", 0.7), (S["eng"] + 0.6, "stretch", 0.6), (S["eng"] + 1.2, "creak", 0.5)]
    ev += [(S["falten"] + x, "squish", 0.5) for x in (0.1, 0.5, 0.9)]
    ev += [(S["falten"] + 0.3, "stretch", 0.6)]
    ev += [(S["beweis"] + 0.1, "slice", 0.8), (S["beweis"] + 0.4, "hit", 0.5)]
    ev += [(S["grip"] + x, "drip", 0.5) for x in (0.1, 0.45, 0.8, 1.15)]
    ev += [(S["grip"] + 0.2, "whoosh", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return T["falten"] + (seg_end("falten") - T["falten"]) * 0.9


COVER_FOCUS = (540, 760, 1.6)


def cover_inset():
    img = frame_scene(V["slice"] + 1.0)
    return img.crop((int(SP[0] - 240), int(SP[1] - 260), int(SP[0] + 240), int(SP[1] + 220)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
