"""Heiße Pfanne angefasst: Verbrennung im Querschnitt, Skorpion-v3-Look (13.12.2026), Alltagsverletzung, Sprecher Liam.

Fakten:
- Moritz & Henriques 1947 (Am J Pathol 23:695): bei 70 °C wird die Oberhaut in etwa 1 Sekunde zerstört.
- Bratpfanne beim Braten oft 200 °C und mehr.
- Rückzieh-Reflex läuft über das Rückenmark, bevor das Gehirn den Schmerz fühlt.
- Hitze macht kleine Gefäße durchlässig, Plasma tritt aus, hebt die Oberhaut an: Blase (oberflächliche
  Verbrennung 2. Grades).
- Heilung meist in 2 bis 3 Wochen (NHS „Burns and scalds“).
- Erste Hilfe (NHS, British Red Cross): 20 Minuten unter kühlem fließendem Wasser kühlen, kein Eis, keine
  Butter, Blasen nicht aufstechen. Arzt bei großen, tiefen Verbrennungen oder Gesicht/Händen bei Kindern.

Neu (Stil-Log): Zoom-Stil „heat“ (Hitze-Ringe + °C-Zähler), Pfannenboden drückt von oben auf die Haut,
Hitze-Front wandert in die Haut, Plasma-Tropfen steigen aus den Gefäßen, die Oberhaut wird echt angehoben
(Spalten-Verschiebung im KI-Bild) und darunter wächst neue Haut. Querschnitt rot-glühend, Körper in Weißgold.

Aufruf: python3 video-studio/koerper.py verbrennung [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-13-hot-pan-burn-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_HEAT = (255, 120, 40)
C_FLUID = (250, 228, 150)
BX, BR, BH = CX + 30, 270, 150          # Blase: Mitte, Halbbreite, max. Höhe

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Don't grab that pan. Ouch! What just happened in your skin?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "A hot pan can pass 200 degrees. At just 70, skin burns in about 1 second.", 0.3),
    ("s2", "Pain nerves fire, and your spinal cord yanks your hand back before you even feel it.", 0.3),
    ("s3", "The heat makes tiny blood vessels leaky, and fluid seeps out.", 0.3),
    ("s4", "Within hours, that fluid lifts the top layer into a blister.", 0.3),
    ("s5", "Under that roof, new skin grows back.", 0.4),
    ("e1", "Healed in about 2 to 3 weeks!", 0.6),
    ("e2", "Tip: cool it under running water for 20 minutes, no ice or butter, and don't pop the blister.", 0.3),
    ("e3", "Which injury should we zoom into next?", 0.7),
]
STAGES = [
    (1, "HEAT HITS", "1 SECOND", C_RED, ["hitze"]),
    (2, "PAIN REFLEX", "INSTANT", C_YEL, ["nerv", "cut"]),
    (3, "BLISTER", "HOURS", C_CYA, ["leck", "blase"]),
    (4, "NEW SKIN", "2-3 WEEKS", C_GRN, ["neu"]),
]
SUBS = {
    "hitze": ("200 °C PAN", "SKIN BURNS IN 1 SEC"),
    "nerv": ("PAIN NERVES FIRE", "HAND JERKS BACK"),
    "cut": ("REFLEX FIRST", "PAIN SECOND"),
    "leck": ("VESSELS GET LEAKY", "FLUID SEEPS OUT"),
    "blase": ("FLUID LIFTS THE SKIN", "= BLISTER"),
    "neu": ("NEW SKIN GROWS", "UNDER THE ROOF"),
}
HP = [("hitze", 78), ("nerv", 70), ("cut", 64), ("leck", 60), ("blase", 66), ("neu", 86), ("heil", 100)]
LABELS = [
    ("hitze", 0.1, None, (CX + 230, 520), "PAN", "200 °C+"),
    ("hitze", 0.55, None, (CX - 330, 900), "TOP LAYER", "COOKED IN 1 SEC"),
    ("nerv", 0.1, (494, 735), (220, 880), "PAIN NERVE", "FIRING"),
    ("leck", 0.2, None, (CX + 200, 1150), "LEAKY VESSEL", "FLUID SEEPS OUT"),
    ("blase", 0.35, None, (CX - 330, 1000), "BLISTER", "FLUID CUSHION"),
    ("neu", 0.2, None, (CX + 220, 1060), "NEW SKIN", "GROWS UNDER IT"),
]
ORDER = ["hook", "zoom", "hitze", "nerv", "cut", "leck", "blase", "neu", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What A Hot Pan Does To Your Skin (Inside View)",
        "Why A Burn Turns Into A Blister",
        "You Touched A Hot Pan: The 4 Stages Inside",
    ],
    "cover_top": "HOT PAN",
    "cover_main": "BURN INSIDE",
    "badge": "4 STAGES  >  BLISTER",
}
HOOK = {
    "pre": [("DON'T GRAB", 120, (255, 255, 255)), ("THAT PAN...", 150, (255, 150, 60))],
    "act": "OUCH!",
    "q": [("WHAT JUST", 84, (255, 255, 255)), ("HAPPENED", 150, (255, 150, 60)), ("IN YOUR SKIN?", 84, (255, 255, 255))],
    "zoom": "LET'S ZOOM IN!",
}
TIP = ("FIRST AID TIP", [("COOL WATER", "20 MINUTES", C_CYA), ("NO ICE", "NO BUTTER", C_RED),
                         ("BLISTER?", "DON'T POP IT", C_YEL)], C_CYA)
ASK = ("WHICH INJURY", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (742.0, 1238.0)
BASE = (640.0, 1180.0, 1.35)
ZOOM_STYLE = "heat"
ZOOM_LEVELS = ("X1", "X100", "X400")
ZOOM_COL = (255, 140, 60)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(205, 1185), (250, 1060), (340, 860), (400, 660), (470, 600), (540, 570), (545, 510), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "FEELS IT LATER", "OUCH!")
CUT_COL = (255, 150, 60)
CAM_KEYS = [("hitze", (540, 760, 1.1)), ("nerv", (520, 820, 1.1)), ("leck", (540, 900, 1.05)),
            ("blase", (560, 800, 1.15)), ("neu", (560, 840, 1.2)), ("heil", (540, 860, 1.05)),
            ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Ouch")
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["hitze"] = c - 0.05
    c = put("s1", 3.0)
    T["nerv"] = c - 0.1
    c = put("s2", 3.6)
    T["cut"] = max(T["nerv"] + 1.3, at("s2", "spinal") - 0.1)
    T["leck"] = c - 0.1
    c = put("s3", 2.6)
    T["blase"] = c - 0.1
    c = put("s4", 2.8)
    T["neu"] = c - 0.1
    c = put("s5", 2.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.6)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "cool"), at("e2", "ice"), at("e2", "pop")]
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
    k = np.ones(161, np.float32) / 161
    G["basal_s"] = np.convolve(np.pad(G["basal"], 80, mode="edge"), k, mode="valid")
    ys, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["depth"] = ys - G["surf"][None, :]                 # Abstand unter der Hautoberfläche
    G["xmask"] = np.clip(1 - np.abs(xx - CX) / 470, 0, 1) ** 0.6
    G["heat"] = np.clip(150 * np.exp(-(((xx - BX) / 330) ** 2 + ((ys - 900) / 260) ** 2)), 0, 255)
    rng = np.random.default_rng(23)
    G["drops"] = [dict(x=rng.uniform(BX - BR * 0.8, BX + BR * 0.8), d=rng.uniform(0, 1), s=rng.uniform(5, 10),
                       w=rng.uniform(0, 6)) for _ in range(34)]
    G["cells"] = [dict(x=rng.uniform(BX - BR * 0.75, BX + BR * 0.75), d=rng.uniform(0, 0.8), r=rng.uniform(13, 19))
                  for _ in range(22)]
    G["sparks"] = [(rng.uniform(-1, 1), rng.uniform(0.4, 1.0), rng.uniform(0, 1)) for _ in range(18)]


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    for k in range(7):                             # Dampf steigt aus der Pfanne
        ph = (t * 0.45 + k / 7) % 1
        x0 = 620 + k * 85
        y0 = 1300 - 520 * ph
        pts = [(x0 + 26 * math.sin(j * 0.6 + t * 2 + k), y0 - j * 18) for j in range(10)]
        d.line(pts, fill=(255, 255, 255, int(90 * math.sin(math.pi * ph))), width=14, joint="curve")
    if not healed and t < ts:                      # Finger nähert sich: Hitze-Flimmern am Rand
        q = clamp(t / max(0.1, ts))
        for k in range(4):
            yy = SP[1] - 30 - k * 22
            d.line([(SP[0] - 70 + 8 * math.sin(t * 20 + k), yy), (SP[0] + 70, yy)],
                   fill=(255, 160, 80, int(120 * q)), width=4)
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.6))
        K.aa_poly(lay, oval(SP[0] - 10, SP[1] - 6, 60 * q, 28 * q, 0), (255, 80, 50, int(150 * q)))
        K.aa_poly(lay, oval(SP[0] - 10, SP[1] - 6, 30 * q, 14 * q, 0), (255, 200, 120, int(120 * q)))
        for (dx, sp_, ph) in G["sparks"]:          # Zisch-Funken
            u = clamp((t - ts - ph * 0.3) / 0.6)
            if 0 < u < 1:
                x = SP[0] + dx * 160 * u
                y = SP[1] - 220 * sp_ * u + 160 * u * u
                d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 220, 120, int(255 * (1 - u))))
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 50 + 160 * bp, 120 + 240 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 220, 160, int(255 * (1 - bp))), width=10)
    img.alpha_composite(lay)
    return img


# ================================================================ Querschnitt
def pan_y(t):
    """Unterkante des Pfannenbodens über der Haut (Abstand). 0 = liegt auf, groß = weg."""
    if t < T["hitze"]:
        return 0.0
    lift = ease_in(clamp((t - T["nerv"] - 0.2) / 0.5))
    drop = 1 - ease_out(clamp((t - T["hitze"]) / 0.25))
    return 260 * drop + 700 * lift


def heat_front(t):
    if t < T["hitze"]:
        return 0.0
    return 330 * ease_out(clamp((t - T["hitze"]) / 1.6))


def heat_alpha(t):
    return 1 - ease(clamp((t - T["leck"]) / 2.0))


def blister(t):
    up = ease(clamp((t - T["blase"]) / 1.5))
    down = ease(clamp((t - T["neu"] - 0.3) / max(0.8, seg_end("neu") - T["neu"])))
    return up * (1 - 0.9 * down)


def blister_h(x, b):
    u = (x - BX) / BR
    return np.where(np.abs(u) < 1, BH * b * np.maximum(np.cos(np.clip(u, -1, 1) * math.pi / 2), 0) ** 1.6, 0.0)


def lift_skin(img, b):
    """Oberhaut über der Blase echt anheben: Spalten nach oben schieben, Lücke mit Blasenflüssigkeit füllen."""
    arr = np.asarray(img).copy()
    x0, x1 = int(BX - BR), int(BX + BR)
    xs = np.arange(x0, x1)
    hs = blister_h(xs.astype(np.float32), b).astype(int)
    for x, h in zip(xs, hs):
        if h < 1:
            continue
        bs = int(G["basal_s"][x]) - 40
        col = arr[:, x].copy()
        arr[0:bs - h, x] = col[h:bs]
        gap = col[bs - h:bs].astype(np.float32)
        yy = np.arange(h, dtype=np.float32) / max(1, h)
        shine = (0.75 + 0.25 * np.sin(yy * math.pi))[:, None]
        fl = np.array(C_FLUID + (255,), np.float32)
        arr[bs - h:bs, x] = np.clip(gap * 0.2 + fl * 0.8 * shine, 0, 255).astype(np.uint8)
        e = min(4, h)
        arr[bs - h:bs - h + e, x] = (255, 250, 220, 255)
    return Image.fromarray(arr)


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
    # Hitze-Front von oben + gekochte Oberhaut
    hf, ha = heat_front(t), heat_alpha(t)
    if hf > 1 and ha > 0.01:
        dep = G["depth"]
        a = np.clip(1 - dep / max(1.0, hf), 0, 1) * (dep > -6) * G["xmask"]
        a = (a ** 0.8 * 200 * ha * (0.9 + 0.1 * math.sin(t * 12))).astype(np.uint8)
        hot = Image.new("RGBA", (W, H), C_HEAT + (0,))
        hot.putalpha(Image.fromarray(a))
        img.alpha_composite(hot)
    cook = ease(clamp((t - T["hitze"] - 0.6) / 0.8)) * (1 - ease(clamp((t - T["neu"] - 0.5) / 1.5))) if t >= T["hitze"] else 0
    if cook > 0.01:
        dep = G["depth"]
        a = ((dep > 0) & (dep < 120)) * G["xmask"] * 110 * cook
        brn = Image.new("RGBA", (W, H), (90, 30, 18, 0))
        brn.putalpha(Image.fromarray(a.astype(np.uint8)))
        img.alpha_composite(brn)
    # Entzündung (warm), solange die Blase entsteht
    hl = ease(clamp((t - T["leck"]) / 1.0)) * (1 - ease(clamp((t - T["neu"]) / 2.0))) if t >= T["leck"] else 0
    if hl > 0.01:
        a = (G["heat"] * hl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 70, 40, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
    # Blase: Oberhaut anheben
    b = blister(t) if t >= T["blase"] else 0.0
    if b > 0.01:
        img = lift_skin(img, b)
    # Pfannenboden
    py = pan_y(t)
    if t >= T["hitze"] and py < 600:
        x0, x1 = CX - 430, CX + 430
        top = float(np.min(G["surf"][int(x0):int(x1)]))
        yb = top - 4 - py
        d.rectangle([x0, yb - 120, x1, yb], fill=(28, 28, 32, 255))
        d.rectangle([x0, yb - 120, x1, yb - 104], fill=(70, 70, 78, 255))
        glow = ha
        for k, (wd, al) in enumerate(((26, 70), (14, 140), (6, 255))):
            d.rectangle([x0, yb - wd, x1, yb], fill=(255, 140 + 40 * k, 60, int(al * glow)))
    # Nerven feuern
    fl = fire_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 31 + path[0][0])
            d.line(path, fill=(255, 170, 60, int(170 * fl * fk)), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.4 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 245, 190, int(al * fl)))
    # Plasma-Tropfen steigen aus den Gefäßen zur Blase
    if T["leck"] <= t < seg_end("blase") + 0.4:
        for g in G["drops"]:
            u = ((t - T["leck"]) * 0.55 + g["d"]) % 1
            fade = clamp((t - T["leck"] - g["d"] * 0.6) / 0.3) * (1 - clamp((t - seg_end("blase")) / 0.4))
            if fade <= 0:
                continue
            y0 = float(PS.plexus_y(g["x"]))
            y1 = float(G["basal_s"][int(g["x"])]) - 45
            y = lerp(y0, y1, u)
            x = g["x"] + 8 * math.sin(u * 9 + g["w"])
            s = g["s"]
            al = int(230 * fade * math.sin(math.pi * u) ** 0.5)
            d.ellipse([x - s, y - s * 1.3, x + s, y + s], fill=C_FLUID + (al,), outline=(255, 255, 230, al))
        if t < seg_end("leck"):                    # Gefäßwand leuchtet (undicht)
            gq = clamp((t - T["leck"]) / 0.4)
            for x in range(int(BX - BR), int(BX + BR), 46):
                y = float(PS.plexus_y(x))
                rr = 10 + 6 * math.sin(t * 8 + x)
                d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(255, 240, 170, int(200 * gq)), width=4)
    # Neue Haut wächst unter der Blase
    if t >= T["neu"]:
        for c in G["cells"]:
            gq = ease_out(clamp((t - T["neu"] - c["d"]) / 0.5))
            if gq <= 0:
                continue
            x = c["x"]
            y = float(G["basal_s"][int(x)]) - 50 - 30 * c["d"]
            rr = c["r"] * gq
            fade = 1 - clamp((t - seg_end("neu") - 0.2) / 0.5)
            d.ellipse([x - rr, y - rr * 0.8, x + rr, y + rr * 0.8], fill=(255, 190, 175, int(235 * fade)),
                      outline=(210, 110, 100, int(255 * fade)), width=3)
            d.ellipse([x - rr * 0.35, y - rr * 0.3, x + rr * 0.35, y + rr * 0.3], fill=(170, 80, 110, int(220 * fade)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def fire_level(t):
    if t < T["hitze"]:
        return 0.0
    if t < T["nerv"]:
        return 0.4 * clamp((t - T["hitze"] - 0.4) / 0.5)
    if t < T["leck"]:
        return 1.0
    return lerp(0.6, 0.15, clamp((t - T["leck"]) / 2.5)) * (1 - clamp((t - T["neu"]) / 1.0))


def dyn_anchor(l1, t):
    if l1 == "PAN":
        return (CX + 180, float(G["surf"][int(CX + 180)]) - 40 - pan_y(t))
    if l1 == "TOP LAYER":
        return (CX - 160, float(G["surf"][int(CX - 160)]) + 50)
    if l1 == "LEAKY VESSEL":
        return (BX + 92, float(PS.plexus_y(BX + 92)))
    if l1 == "BLISTER":
        b = blister(t)
        return (BX - 40, float(G["basal_s"][int(BX - 40)]) - 40 - float(blister_h(np.float32(BX - 40), b)) / 2)
    if l1 == "NEW SKIN":
        return (BX + 60, float(G["basal"][int(BX + 60)]) - 40)
    return (CX, 800)


def shakes():
    return ((V["slice"], 30), (T["hitze"] + 0.1, 20))


def flashes():
    return ((V["slice"], 0.9, False), (T["hitze"], 0.8, True), (T["cut"], 0.6, True),
            (T["blase"], 0.4, False), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts = V["slice"]
    ev = [(x, "drip", 0.25) for x in np.arange(0.2, ts - 0.2, 0.5)]
    ev += [(ts - 0.1, "whoosh", 0.7), (ts, "hit", 0.9), (ts, "crackle", 0.9), (ts + 0.08, "crackle", 0.6),
           (ts + 0.1, "boom", 0.5)]
    ev += [(S["hitze"], "glitch", 0.7), (S["hitze"] + 0.05, "boom", 0.6), (S["hitze"] + 0.1, "crackle", 0.8),
           (S["hitze"] + 0.6, "crackle", 0.5), (S["hitze"] + 1.2, "crackle", 0.4), (S["hitze"] + 1.6, "rise", 0.5)]
    ev += [(S["nerv"] + x, "zap", 0.7 - 0.1 * (k % 2)) for k, x in enumerate(np.arange(0.05, D["nerv"] - 0.2, 0.4))]
    ev += [(S["nerv"] + 0.25, "whoosh", 0.7), (S["nerv"] + 0.5, "heartbeat", 0.7)]
    ev += [(S["leck"] + x, "drip", 0.55) for x in (0.15, 0.6, 1.05, 1.5, 1.95)]
    ev += [(S["blase"] + 0.1, "stretch", 0.7), (S["blase"] + 0.8, "bubble", 0.6), (S["blase"] + 1.5, "squish", 0.5)]
    ev += [(S["neu"] + x, "pop", 0.4) for x in (0.05, 0.25, 0.45, 0.65, 0.85)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return T["blase"] + (seg_end("blase") - T["blase"]) * 0.85


COVER_FOCUS = (560, 760, 1.7)


def cover_inset():
    img = frame_scene(V["slice"] + 1.0)
    return img.crop((int(SP[0] - 260), int(SP[1] - 280), int(SP[0] + 220), int(SP[1] + 200)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
