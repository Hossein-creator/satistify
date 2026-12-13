"""Hirnfrost (Brain Freeze) im Skorpion-v3-Look (14.12.2026), Körperreaktion, Sprecher Liam.

Fakten:
- Kälte am Gaumen kühlt die Blutgefäße dort; sie ziehen sich zusammen und weiten sich dann schnell wieder
  (Hulihan 1997, BMJ 314:1364 „Ice cream headache“).
- Serrador et al. 2012 (FASEB J 26:685.4, 13 Erwachsene, Eiswasser per Strohhalm an den Gaumen): Blutfluss in der
  vorderen Hirnarterie stieg genau mit dem Schmerz und fiel, als er nachließ.
- Schmerz wird über den Trigeminusnerv (5. Hirnnerv) gemeldet; der versorgt auch die Stirn, daher „übertragener
  Schmerz“ in der Stirn (Hulihan 1997; International Headache Society ICHD-3 4.5.1).
- Kaczorowski & Kaczorowski 2002 (BMJ 325:1445, 145 Schüler): schnelles Essen etwa doppelt so oft Hirnfrost wie
  langsames.
- Dauert meist Sekunden, unter 1 Minute (ICHD-3: verschwindet innerhalb von 10 Minuten nach Ende des Reizes;
  typisch 20-30 s). Tipp: Zunge an den Gaumen, etwas Warmes trinken, langsamer essen.

Neu (Stil-Log): gläserner KI-Kopf im Profil mit Eiswaffel, neuer Zoom „frost“ (Eiskristall wächst), Querschnitt
Gaumen mint/rosa mit Eis-Schicht oben, Gefäß wird eng (blau) und dann weit (pulsierend rot), Schmerzfühler am
Gefäß, Zwischenschnitt im selben Glas-Kopf: Nerv 5 läuft zum Gehirn, Stirn leuchtet rot (übertragener Schmerz),
Balken „FAST vs SLOW“.

Aufruf: python3 video-studio/koerper.py hirnfrost [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-14-brain-freeze-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_ICE = (200, 245, 255)
C_COLD = (90, 170, 255)
C_PAIN = (255, 220, 90)
FOREHEAD = (400, 560)          # in KI-Kopf-Koordinaten

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "One big bite. Freeze! Why does your forehead hurt?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Ice cream hits the roof of your mouth and chills the blood vessels there.", 0.3),
    ("s2", "They squeeze tight, then swell wide to warm things up. One 2012 study of 13 adults saw a brain artery widen right as the pain hit.", 0.3),
    ("s3", "Pain sensors around them fire, and nerve number 5, the trigeminal, carries the alarm.", 0.3),
    ("s4", "That same nerve also serves your forehead, so your brain thinks the pain is there.", 0.3),
    ("s5", "In a 2002 study of 145 students, fast eaters got brain freeze about twice as often.", 0.4),
    ("e1", "Usually gone in under 1 minute!", 0.6),
    ("e2", "Tip: press your tongue to the roof of your mouth, sip something warm, and eat slower.", 0.3),
    ("e3", "Which body reaction should we zoom into next?", 0.7),
]
STAGES = [
    (1, "COLD HIT", "1 SECOND", C_CYA, ["kalt"]),
    (2, "VESSELS SWELL", "SECONDS", C_RED, ["weit"]),
    (3, "NERVE ALARM", "INSTANT", C_YEL, ["nerv", "cut"]),
    (4, "WARMS UP", "UNDER 1 MIN", C_GRN, ["studie"]),
]
SUBS = {
    "kalt": ("ROOF OF YOUR MOUTH", "ICE COLD"),
    "weit": ("VESSELS", "SQUEEZE, THEN SWELL"),
    "nerv": ("PAIN SENSORS FIRE", "NERVE 5 REPORTS"),
    "cut": ("WRONG ADDRESS", "FOREHEAD PAIN"),
    "studie": ("EAT FAST", "2X THE FREEZE"),
}
HP = [("kalt", 86), ("weit", 72), ("nerv", 62), ("cut", 56), ("studie", 84), ("heil", 100)]
LABELS = [
    ("kalt", 0.1, None, (CX + 250, 640), "ICE CREAM", "ICE COLD"),
    ("kalt", 0.5, None, (CX - 330, 1000), "BLOOD VESSEL", "CHILLED"),
    ("weit", 0.15, None, (CX + 230, 1000), "SQUEEZE", "TIGHT"),
    ("weit", 0.5, None, (CX - 320, 1000), "SWELL", "WIDE"),
    ("nerv", 0.15, None, (CX + 220, 640), "PAIN SENSOR", "FIRES"),
    ("nerv", 0.5, (494, 735), (220, 600), "NERVE 5", "TRIGEMINAL"),
]
ORDER = ["hook", "zoom", "kalt", "weit", "nerv", "cut", "studie", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why Ice Cream Gives You Brain Freeze (Inside View)",
        "What Brain Freeze Really Is",
        "Why Your Forehead Hurts When You Eat Ice Cream",
    ],
    "cover_top": "BRAIN FREEZE",
    "cover_main": "WRONG ADDRESS",
    "badge": "INSIDE YOUR HEAD",
}
HOOK = {
    "pre": [("ONE BIG", 120, (255, 255, 255)), ("BITE...", 150, C_ICE)],
    "act": "FREEZE!",
    "q": [("WHY DOES YOUR", 80, (255, 255, 255)), ("FOREHEAD", 140, C_ICE), ("HURT?", 84, (255, 255, 255))],
}
TIP = ("STOP IT FAST", [("TONGUE UP", "WARM THE ROOF", C_RED), ("SIP SOMETHING", "WARM", C_YEL),
                         ("EAT SLOWER", "SMALL BITES", C_GRN)], C_CYA)
ASK = ("WHICH BODY REACTION", "SHOULD BE NEXT?")
HEAL_WORD = "THAWED!"
SP = (430.0, 1050.0)
BASE = (520.0, 900.0, 1.15)
ZOOM_STYLE = "frost"
ZOOM_COL = (180, 240, 255)
KI_BODY = os.path.join(A, "scene_ki.png")
BODY_START = [(420, 1050), (520, 1060), (600, 1040), (615, 900), (640, 740), (660, 650)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "BLAMES THE FOREHEAD", "OUCH!")
CUT_MID = ("NERVE 5", "TRIGEMINAL")
CUT_COL = (255, 220, 90)
CAM_KEYS = [("kalt", (540, 760, 1.08)), ("weit", (540, 900, 1.08)), ("nerv", (540, 820, 1.02)),
            ("studie", (540, 860, 1.0)), ("heil", (540, 860, 1.05)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Freeze")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["kalt"] = c - 0.05
    c = put("s1", 3.0)
    T["weit"] = c - 0.1
    c = put("s2", 4.0)
    V["swell"] = at("s2", "swell") - 0.05
    T["nerv"] = c - 0.1
    c = put("s3", 3.0)
    T["cut"] = c - 0.1
    c = put("s4", 3.2)
    T["studie"] = c - 0.1
    c = put("s5", 3.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "tongue"), at("e2", "sip"), at("e2", "slower")]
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
    ys, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["depth"] = ys - G["surf"][None, :]
    rng = np.random.default_rng(55)
    G["flakes"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(0, 6)) for _ in range(70)]
    G["sens"] = [CX + dx for dx in (-330, -200, -70, 60, 190, 320)]


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    for k in range(6):                                  # kalter Nebel von der Eiskugel
        ph = (t * 0.5 + k / 6) % 1
        x0, y0 = 250 + 18 * math.sin(k * 2.1), 980 - 260 * ph
        pts = [(x0 + 20 * math.sin(j * 0.7 + t * 2 + k), y0 - j * 14) for j in range(8)]
        d.line(pts, fill=(230, 250, 255, int(80 * math.sin(math.pi * ph))), width=12, joint="curve")
    for (x, y, r, ph) in G["flakes"]:                   # Schneeflocken
        yy = (y + t * 60) % H
        d.ellipse([x - r / 2, yy - r / 2, x + r / 2, yy + r / 2], fill=(235, 250, 255, int(120 + 80 * math.sin(t * 3 + ph))))
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.8))
        sx, sy = SP
        for j in range(8):                              # Eis breitet sich am Gaumen aus
            ang = j * 0.785 + 0.3
            L = 120 * q
            d.line([(sx, sy), (sx + L * math.cos(ang), sy + L * math.sin(ang) * 0.6)], fill=C_ICE + (int(220 * q),), width=6)
        f = ease_in(clamp((t - ts - 0.2) / 0.8))        # Signal läuft zur Stirn
        path = [(430, 1050), (520, 1060), (600, 1040), (615, 900), (560, 700), FOREHEAD]
        if f > 0:
            for k in range(30):
                x, y = B.path_point(path, f * k / 30)
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=C_PAIN + (int(200 * k / 30),))
        if t > tq - 0.1:                                # Stirn leuchtet rot
            pq = clamp((t - tq + 0.1) / 0.4)
            pul = 0.75 + 0.25 * math.sin(t * 14)
            fx, fy = FOREHEAD
            for rr, al in ((150, 50), (100, 90), (55, 170)):
                d.ellipse([fx - rr, fy - rr * 0.8, fx + rr, fy + rr * 0.8], fill=(255, 60, 70, int(al * pq * pul)))
            for j in range(9):
                ang = math.pi * 0.6 + j * 0.25
                d.line([(fx + math.cos(ang) * 90, fy + math.sin(ang) * 70), (fx + math.cos(ang) * 160, fy + math.sin(ang) * 120)],
                       fill=(255, 240, 160, int(230 * pq)), width=6)
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 140 * bp, 100 + 230 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(230, 250, 255, int(255 * (1 - bp))), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


# ================================================================ Querschnitt
def cold_front(t):
    if t < T["kalt"]:
        return 0.0
    return 280 * ease_out(clamp((t - T["kalt"] - 0.3) / 1.8)) * (1 - ease(clamp((t - T["studie"]) / 2.0)))


def vessel_w(t):
    """Breite-Faktor des Gefäßes: 1 normal, eng bei Kälte, weit + pulsierend danach."""
    if t < T["kalt"] + 0.6:
        return 1.0
    sq = ease(clamp((t - T["kalt"] - 0.6) / 1.0))
    sw = ease(clamp((t - V["swell"]) / 0.6))
    back = ease(clamp((t - T["studie"] - 0.5) / 2.0))
    w = lerp(lerp(1.0, 0.45, sq), 1.7 + 0.12 * math.sin(t * 9), sw)
    return lerp(w, 1.0, back)


def pain_level(t):
    if t < T["nerv"]:
        return 0.25 * clamp((t - V["swell"] - 0.4) / 0.6) if t > V.get("swell", 1e9) else 0.0
    if t < T["studie"]:
        return 1.0
    return 1 - clamp((t - T["studie"] - 0.4) / 2.0)


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    vw = vessel_w(t)
    sp = lerp(0.35, 1.3, clamp((vw - 0.45) / 1.25))
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    # Gefäß am Gaumen (Plexus): Breite ändert sich
    pts = [(x, float(PS.plexus_y(x))) for x in range(-20, W + 21, 14)]
    cold = clamp(1 - abs(vw - 0.45) / 0.55) if vw < 1 else 0.0
    wall = lerpc((200, 50, 70), (120, 150, 230), cold)
    d.line(pts, fill=wall + (255,), width=int(18 + 40 * vw), joint="curve")
    d.line(pts, fill=lerpc((150, 20, 40), (70, 90, 170), cold) + (255,), width=int(8 + 34 * vw), joint="curve")
    if vw > 1.2:                                       # weit: pulsierender Schein
        for rr, al in ((70, 40), (46, 70)):
            d.line(pts, fill=(255, 80, 90, int(al * (vw - 1.2) / 0.6)), width=int(rr * vw), joint="curve")
    lay2 = lay.filter(ImageFilter.GaussianBlur(1.0))
    img.alpha_composite(lay2)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(26):                                # Blutkörperchen im Gefäß, Tempo je nach Breite
        xx = (i * 43.7 + 160 * sp * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 4 * vw * math.sin(i * 2.1 + t * 3))
    # Kälte-Front von oben
    cf = cold_front(t)
    if cf > 1:
        dep = G["depth"]
        a = np.clip(1 - dep / max(1.0, cf), 0, 1) * (dep > -8)
        a = (a ** 0.8 * 150).astype(np.uint8)
        ic = Image.new("RGBA", (W, H), C_COLD + (0,))
        ic.putalpha(Image.fromarray(a))
        img.alpha_composite(ic)
    # Eiscreme liegt oben auf dem Gaumen
    if t >= T["kalt"] - 0.05:
        melt = ease(clamp((t - T["studie"]) / 2.5))
        land = ease_out(clamp((t - T["kalt"]) / 0.4))
        top = [(x, float(G["surf"][min(W - 1, max(0, x))]) - 4 - (180 * (1 - melt) + 30) * math.exp(-((x - CX) / 330) ** 4)
                - 300 * (1 - land)) for x in range(-20, W + 21, 12)]
        base = [(x, float(G["surf"][min(W - 1, max(0, x))]) - 2 - 300 * (1 - land)) for x in range(W + 20, -21, -12)]
        K.aa_poly(lay, top + base, (248, 240, 232, 255))
        d.line(top, fill=(255, 255, 255, 255), width=6)
        for j in range(12):                            # Eiskristalle
            x = 120 + j * 75
            y = float(G["surf"][x]) - 60 * (1 - melt) - 300 * (1 - land)
            r = 16 * (1 - melt)
            for k in range(3):
                ang = k * math.pi / 3 + j
                d.line([(x - r * math.cos(ang), y - r * math.sin(ang)), (x + r * math.cos(ang), y + r * math.sin(ang))],
                       fill=(150, 210, 255, 230), width=3)
    # Schmerzfühler am Gefäß + Nerv feuert
    pl = pain_level(t)
    for k, sx in enumerate(G["sens"]):
        sy = float(PS.plexus_y(sx)) - 22 * vw - 16
        on = pl > 0.05 and math.sin(t * 20 + k * 1.3) > -0.2
        col = C_PAIN if on else (240, 220, 160)
        al = 255 if t >= T["weit"] else int(255 * clamp((t - T["kalt"] - 0.8) / 0.5))
        for rr, a2 in ((22, 0.35), (12, 1.0)):
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=col + (int(al * a2 * (1 if on or rr == 12 else 0.4)),))
    if pl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 29 + path[0][0])
            d.line(path, fill=C_PAIN + (int(170 * pl * fk),), width=10, joint="curve")
            pp = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * pl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * pl)) % 1)
                x, y = B.path_point(pp, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 210, int(al * pl)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_world(d, t, seg, cam):
    """Balken FAST vs SLOW (Kaczorowski 2002, BMJ, 145 Schüler) während s5, fest im Bild über der Untertitel-Box."""
    if t < T["studie"] + 0.2:
        return
    a = clamp((t - T["studie"] - 0.2) / 0.4) * (1 - clamp((t - T["heil"] - 0.2) / 0.4))
    if a <= 0:
        return
    y0 = 1150
    d.rounded_rectangle([170, y0 - 470, 910, y0 + 90], 26, fill=(10, 30, 40, int(215 * a)), outline=(180, 240, 255, int(255 * a)), width=4)
    K.text_stroke(d, (540, y0 - 425), "2002 STUDY, 145 STUDENTS", font(MONO, 34), (255, 255, 255, int(255 * a)), 4, "mm")
    g = ease_out(clamp((t - T["studie"] - 0.5) / 0.8))
    for k, (lab, h, col) in enumerate((("FAST", 300, C_RED), ("SLOW", 150, C_CYA))):
        x = 380 + k * 320
        hh = h * g
        d.rectangle([x - 70, y0 - hh, x + 70, y0], fill=col + (int(255 * a),))
        K.text_stroke(d, (x, y0 + 45), lab, font(ANTON, 52), (255, 255, 255, int(255 * a)), 5, "mm")
    if g > 0.9:
        K.text_stroke(d, (380, y0 - 345), "2X", font(ANTON, 70), C_YEL + (int(255 * a),), 6, "mm")


def frame_cut(t):
    img = B.frame_cut(t)
    q = Q("cut", t)
    hq = clamp((q - 0.55) / 0.2)
    if hq > 0:                                         # Stirn leuchtet (falsche Adresse)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        fx, fy = B.ki_pt(*FOREHEAD)
        pul = 0.75 + 0.25 * math.sin(t * 14)
        for rr, al in ((130, 50), (85, 100), (45, 190)):
            d.ellipse([fx - rr, fy - rr * 0.8, fx + rr, fy + rr * 0.8], fill=(255, 60, 70, int(al * hq * pul)))
        bx, by = G["brain"]
        d.line([(bx, by), (fx, fy)], fill=(255, 220, 90, int(220 * hq)), width=6)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))
    return img


def overlay_cut(d, t):
    B.overlay_cut(d, t)
    q = Q("cut", t)
    hq = clamp((q - 0.6) / 0.2)
    if hq > 0:
        fx, fy = B.ki_pt(*FOREHEAD)
        K.draw_label(d, fx, fy, 130, fy - 40, "FOREHEAD", "FEELS IT", hq)


def dyn_anchor(l1, t):
    if l1 == "ICE CREAM":
        return (CX + 80, float(G["surf"][int(CX + 80)]) - 100)
    if l1 in ("BLOOD VESSEL", "SQUEEZE", "SWELL"):
        x = {"BLOOD VESSEL": CX - 200, "SQUEEZE": CX + 150, "SWELL": CX - 150}[l1]
        return (x, float(PS.plexus_y(x)))
    if l1 == "PAIN SENSOR":
        sx = G["sens"][4]
        return (sx, float(PS.plexus_y(sx)) - 22 * vessel_w(t) - 16)
    return (CX, 800)


def shakes():
    return ((V["slice"], 24), (T["kalt"] + 0.1, 12), (T["cut"] + 0.5, 14))


def flashes():
    return ((V["slice"], 0.9, False), (T["kalt"], 0.6, True), (V["swell"], 0.35, False),
            (T["cut"], 0.6, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "wind", 0.5), (max(0.0, ts - 0.3), "squish", 0.6), (ts, "freeze", 0.9) , (ts, "hit", 0.6),
          (ts + 0.3, "zap", 0.6), (tq + 0.1, "heartbeat", 0.7)]
    ev += [(S["kalt"], "glitch", 0.6), (S["kalt"] + 0.1, "squish", 0.6), (S["kalt"] + 0.5, "freeze", 0.6),
           (S["kalt"] + 1.4, "creak", 0.5)]
    ev += [(S["weit"] + 0.2, "stretch", 0.6), (V["swell"], "boom", 0.5), (V["swell"] + 0.05, "heartbeat", 0.7),
           (V["swell"] + 0.8, "heartbeat", 0.7), (V["swell"] + 1.6, "heartbeat", 0.6)]
    ev += [(S["nerv"] + x, "zap", 0.7 - 0.1 * (k % 2)) for k, x in enumerate(np.arange(0.05, D["nerv"] - 0.2, 0.4))]
    ev += [(S["studie"] + 0.5, "rise", 0.5), (S["studie"] + 1.3, "pop", 0.6), (S["studie"] + 2.0, "sparkle", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return V["swell"] + 0.9


COVER_FOCUS = (540, 860, 1.6)


def cover_inset():
    img = frame_scene(V["question"] + 0.8)
    return img.crop((int(SP[0] - 230), int(SP[1] - 420), int(SP[0] + 250), int(SP[1] + 60)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
