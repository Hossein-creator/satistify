"""Schluckauf (Hiccups) im Skorpion-v3-Look (15.12.2026), Körperreaktion, Sprecher Liam.

Fakten:
- Schluckauf = plötzliches, unwillkürliches Zusammenziehen des Zwerchfells (und der Zwischenrippenmuskeln);
  ca. 35 ms danach schließt sich die Stimmritze (Glottis), daher das „hic“ (Kahrilas & Shi 1997, Gastroenterology
  „Why do we hiccup?“; Chang & Lu 2012, J Neurogastroenterol Motil 18:123).
- Reflexbogen: Vagus-/Zwerchfellnerv und ein Zentrum im Hirnstamm; Auslöser u. a. zu schnelles/zu viel Essen,
  Kohlensäure, Alkohol, Aufregung (NHS „Hiccups“, Cleveland Clinic „Hiccups“).
- Luft anhalten erhöht CO2 im Blut, das den Reflex dämpfen kann (Chang & Lu 2012).
- Meist nach Minuten vorbei; länger als 48 Stunden -> zum Arzt (NHS).
- Charles Osborne (USA) hatte 68 Jahre Schluckauf, 1922-1990 (Guinness World Records).
- Alvarez et al. 2021, JAMA Netw Open 4(6):e2113933: Umfrage, 249 Nutzer eines Saug-Strohhalms (FISST),
  ca. 92 % berichteten, dass er half (selbst berichtet, keine Kontrollgruppe -> „survey“).

Neu (Stil-Log): gläserner KI-Oberkörper in Bernstein auf Weinrot, neuer Zoom „pulse“ (Monitor-Kurve mit Zacke),
Brustraum-Schema per Code: Lunge bläht sich, Zwerchfell-Kuppel zuckt nach unten, Luft rauscht die Luftröhre
runter, Stimmbänder klappen zu mit „HIC!“-Schriftzug, Zeitleiste 0 -> 35 ms, CO2-Bläschen füllen die Lunge und
die Zuckungen werden kleiner. Zwischenschnitt mit Rückweg (Hirnstamm -> Zwerchfell).

Aufruf: python3 video-studio/koerper.py schluckauf [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-15-hiccups-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_AMB = (255, 196, 90)
C_LUNG = (255, 150, 170)
C_DIA = (225, 50, 60)
C_CO2 = (150, 220, 255)
DOME_Y = 1200.0          # Scheitel des Zwerchfells (Welt)
GLOTTIS_Y = 560.0        # Stimmbänder (Welt)

SPEED = {"hook": 1.05}
VOICE = [
    ("hook", "You just ate. Hic! Why can't you stop?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Under your lungs sits a big dome muscle, your diaphragm.", 0.3),
    ("s2", "Eat too fast, and a nerve gets irritated and makes it twitch.", 0.3),
    ("s3", "You suck in air, and 35 milliseconds later your vocal cords snap shut. Hic!", 0.3),
    ("s4", "Holding your breath builds up carbon dioxide, and that can calm the reflex.", 0.4),
    ("e1", "Most stop in minutes. One man hiccuped for 68 years!", 0.6),
    ("e2", "Tip: in a 2021 survey of 249 people, sucking hard through a special straw worked for 92 percent.", 0.3),
    ("e3", "Which body reaction should we zoom into next?", 0.7),
]
STAGES = [
    (1, "NERVE ALARM", "EAT TOO FAST", C_YEL, ["muskel", "cut"]),
    (2, "AIR RUSHES IN", "SUDDEN JERK", C_RED, ["zucken"]),
    (3, "SNAP SHUT", "35 MS LATER", C_AMB, ["kehle"]),
    (4, "CALM DOWN", "MORE CO2", C_CYA, ["luft"]),
]
SUBS = {
    "muskel": ("DIAPHRAGM", "DOME MUSCLE"),
    "cut": ("NERVE IRRITATED", "REFLEX FIRES"),
    "zucken": ("DIAPHRAGM JERKS", "AIR RUSHES IN"),
    "kehle": ("VOCAL CORDS", "SNAP SHUT: HIC!"),
    "luft": ("HOLD YOUR BREATH", "CO2 CALMS IT"),
}
HP = [("muskel", 90), ("cut", 78), ("zucken", 66), ("kehle", 58), ("luft", 80), ("heil", 100)]
LABELS = [
    ("muskel", 0.2, None, (CX + 260, 1130), "DIAPHRAGM", "DOME MUSCLE"),
    ("muskel", 0.5, None, (CX - 330, 640), "LUNGS", "SIT ON TOP"),
    ("zucken", 0.25, None, (CX + 240, 700), "AIR", "SUCKED IN"),
    ("kehle", 0.1, None, (CX - 320, 700), "VOCAL CORDS", "SNAP SHUT"),
    ("luft", 0.25, None, (CX + 230, 1000), "CO2", "BUILDS UP"),
]
ORDER = ["hook", "zoom", "muskel", "cut", "zucken", "kehle", "luft", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why You Get Hiccups (Inside View)",
        "What A Hiccup Really Is",
        "Why This Hiccup Trick Might Work",
    ],
    "cover_top": "HICCUPS",
    "cover_main": "WHY HIC?",
    "badge": "INSIDE YOUR CHEST",
}
HOOK = {
    "pre": [("YOU JUST", 120, (255, 255, 255)), ("ATE...", 150, C_AMB)],
    "act": "HIC!",
    "q": [("WHY CAN'T", 90, (255, 255, 255)), ("YOU", 120, (255, 255, 255)), ("STOP?", 160, C_AMB)],
}
TIP = ("HICCUP TRICKS", [("SUCK HARD", "THROUGH A STRAW", C_CYA), ("HOLD YOUR BREATH", "CO2 GOES UP", C_GRN),
                          ("OVER 48 HOURS?", "SEE A DOCTOR", C_RED)], C_AMB)
ASK = ("WHICH BODY REACTION", "SHOULD BE NEXT?")
HEAL_WORD = "STOPPED!"
SP = (540.0, 1130.0)
BASE = (540.0, 900.0, 1.1)
ZOOM_STYLE = "pulse"
ZOOM_LEVELS = ("X1", "X5", "X20")
ZOOM_COL = (255, 196, 90)
KI_BODY = os.path.join(A, "scene_ki.png")
BODY_START = [(600, 1200), (560, 1000), (540, 760), (540, 600), (545, 520), (545, 450)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAINSTEM", "HICCUP REFLEX", "TWITCH!")
CUT_MID = ("NERVE", "IRRITATED")
CUT_BACK = True
CUT_BACK_TEXT = ("DIAPHRAGM", "JERKS DOWN")
CUT_BACK_COL = (255, 120, 90)
CUT_COL = (255, 220, 90)
CAM_KEYS = [("muskel", (540, 880, 1.0)), ("zucken", (540, 860, 1.0)), ("kehle", (540, 820, 1.05)),
            ("luft", (540, 870, 1.0)), ("heil", (540, 880, 1.0)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Hic")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["muskel"] = c - 0.05
    c = put("s1", 3.0)
    T["cut"] = c - 0.1
    c = put("s2", 3.2)
    T["zucken"] = c - 0.1
    c = put("s3", 4.2)
    T["kehle"] = at("s3", "35") - 0.1
    V["hic"] = at("s3", "Hic") - 0.05
    T["luft"] = c - 0.1
    c = put("s4", 3.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.8)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "sucking"), at("e2", "straw"), at("e2", "92")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


def hic_times():
    """Zeitpunkte der Schluckauf-Zuckungen in der Welt-Ansicht (werden in 'luft' seltener)."""
    ts = [T["zucken"] + 0.5, V["hic"]]
    x = T["luft"] + 0.6
    gap = 1.1
    while x < seg_end("luft") - 0.4:
        ts.append(x)
        gap *= 1.5
        x += gap
    return ts


def prepare():
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    rng = np.random.default_rng(21)
    G["co2"] = [(rng.choice([-1, 1]) * rng.uniform(140, 330), rng.uniform(720, 1080), rng.uniform(0, 1), rng.uniform(0, 6))
                for _ in range(26)]
    G["air"] = [(rng.uniform(-12, 12), rng.uniform(0, 1)) for _ in range(18)]


def jerk(t):
    """0..1 Ausschlag der letzten Zuckung (schnell runter, langsam zurück), kleiner bei viel CO2."""
    best = 0.0
    for k, th in enumerate(hic_times()):
        dt = t - th
        if 0 <= dt < 0.9:
            amp = 1.0 if th < T["luft"] else max(0.35, 1 - 0.25 * (k - 1))
            v = (ease_out(dt / 0.12) if dt < 0.12 else 1 - ease((dt - 0.12) / 0.7)) * amp
            best = max(best, v)
    return best


def closed(t):
    """Stimmbänder: 0 offen, 1 zu. Schließen 35 ms (im Video gedehnt: 0,25 s) nach jeder Zuckung."""
    best = 0.0
    for th in hic_times():
        dt = t - th - 0.25
        if 0 <= dt < 0.7:
            best = max(best, ease_out(dt / 0.06) if dt < 0.06 else 1 - ease((dt - 0.35) / 0.35) if dt > 0.35 else 1.0)
    return best


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    hic = [ts, ts + 1.1, ts + 2.2] if not healed else []
    j = 0.0
    for th in hic:
        dt = t - th
        if 0 <= dt < 0.6:
            j = max(j, ease_out(dt / 0.1) if dt < 0.1 else 1 - ease((dt - 0.1) / 0.5))
    dome = [(x, 1180 - 120 * math.cos((x - 540) / 380 * math.pi / 2) + 60 * j) for x in range(170, 911, 10)]
    d.line(dome, fill=lerpc((200, 50, 60), (255, 90, 90), j) + (235,), width=26, joint="curve")
    for th in hic:
        dt = t - th
        if 0 <= dt < 0.6:
            for k in range(8):                           # Ruck-Striche am Hals
                ang = k * 0.785
                r0, r1 = 40 + 60 * j, 80 + 110 * j
                d.line([(540 + math.cos(ang) * r0, 470 + math.sin(ang) * r0),
                        (540 + math.cos(ang) * r1, 470 + math.sin(ang) * r1)], fill=(255, 240, 200, int(255 * j)), width=7)
    for k in range(10):                                  # Bläschen (Limo im Magen)
        ph = (t * 0.4 + k / 10) % 1
        x = 500 + 90 * math.sin(k * 2.3)
        y = 1360 - 120 * ph
        d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=(255, 240, 210, int(160 * math.sin(math.pi * ph))), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img


# ================================================================ Brustraum-Schema
def lung_scale(t):
    j = jerk(t)
    hold = 0.06 * ease(clamp((t - T["luft"]) / 1.0)) * (1 - clamp((t - T["heil"]) / 1.0))
    return 1.0 + 0.035 * math.sin(t * 2.2) + 0.14 * j + hold


def dome_pts(t, y_off=0.0):
    j = jerk(t)
    return [(x, DOME_Y + 70 * j + y_off + 190 * (1 - math.cos((x - CX) / 440 * math.pi / 2)) - 40 * j * math.cos((x - CX) / 440 * math.pi / 2))
            for x in range(80, 1001, 10)]


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    s = lung_scale(t)
    # Lungenflügel
    for side in (-1, 1):
        cx, cy = CX + side * 225, 900
        K.aa_poly(lay, oval(cx, cy, 175 * s, 300 * s, side * -0.08, 40), C_LUNG + (200,))
        K.aa_poly(lay, oval(cx - side * 30, cy - 60, 110 * s, 200 * s, side * -0.08, 30), (255, 190, 205, 120))
        for k in range(6):                                # Bronchien-Äste
            a = math.radians(90 + side * (25 + k * 12))
            d.line([(CX + side * 60, 690), (CX + side * 60 + math.cos(a) * -side * 0 + side * (80 + 20 * k), 700 + 60 * k)],
                   fill=(240, 210, 210, 160), width=8)
    # Luftröhre + Stimmbänder
    d.rectangle([CX - 34, 380, CX + 34, 700], fill=(240, 220, 210, 235))
    for k in range(8):
        d.line([(CX - 34, 400 + k * 38), (CX + 34, 400 + k * 38)], fill=(200, 170, 165, 235), width=5)
    for side in (-1, 1):
        d.line([(CX, 690), (CX + side * 120, 760)], fill=(240, 220, 210, 235), width=30)
    c = closed(t)
    for side in (-1, 1):                                  # zwei Stimmband-Lappen
        x_in = CX + side * lerp(28, 2, c)
        d.polygon([(CX + side * 60, GLOTTIS_Y - 30), (x_in, GLOTTIS_Y), (CX + side * 60, GLOTTIS_Y + 30)],
                  fill=(255, 120, 130, 255))
    # Luft rauscht rein (bei jeder Zuckung)
    j = jerk(t)
    if j > 0.05:
        for dx, ph in G["air"]:
            f = (ph + t * 3) % 1
            y = 300 + f * 420
            if c > 0.5 and y < GLOTTIS_Y:
                continue
            d.ellipse([CX + dx - 6, y - 10, CX + dx + 6, y + 10], fill=(220, 245, 255, int(220 * j)))
    # CO2-Bläschen
    if t >= T["luft"]:
        cq = ease(clamp((t - T["luft"] - 0.2) / 1.8)) * (1 - clamp((t - T["heil"] - 0.5) / 1.0))
        f = font(MONO, 22)
        for k, (dx, y, d0, ph) in enumerate(G["co2"]):
            if d0 > cq:
                continue
            x = CX + dx * s + 6 * math.sin(t * 2 + ph)
            yy = y + 8 * math.sin(t * 1.5 + ph)
            d.ellipse([x - 20, yy - 20, x + 20, yy + 20], fill=C_CO2 + (150,), outline=(255, 255, 255, 220), width=3)
            if k % 3 == 0:
                K.text_stroke(d, (x, yy), "CO2", f, (255, 255, 255, 255), 3, "mm")
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # Zwerchfell
    pts = dome_pts(t)
    under = pts + [(1000, 1920), (80, 1920)]
    K.aa_poly(lay, under, (120, 30, 40, 90))
    d.line(pts, fill=C_DIA + (255,), width=46, joint="curve")
    for k in range(0, len(pts) - 1, 4):                   # Muskelfasern
        x, y = pts[k]
        d.line([(x, y - 16), (x + 6, y + 16)], fill=(255, 140, 140, 200), width=3)
    if j > 0.05:                                          # Ruck-Pfeile nach unten
        for k in (-1, 0, 1):
            x = CX + k * 200
            y = DOME_Y + 140 + abs(k) * 50
            d.polygon([(x - 30, y), (x + 30, y), (x, y + 60 * j)], fill=(255, 240, 200, int(255 * j)))
    # Nerv (gelb) läuft seitlich zum Zwerchfell und feuert
    npath = [(CX + 120, 260), (CX + 150, 600), (CX + 200, 900), (CX + 230, DOME_Y + 30 + 70 * j)]
    act = 1.0 if T["zucken"] <= t < T["heil"] else 0.3
    d.line(npath, fill=(255, 220, 90, int(200 * act)), width=8, joint="curve")
    if act > 0.5:
        for pulse in range(3):
            pos = (t * 1.4 + pulse / 3) % 1
            x, y = B.path_point(npath, pos)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 250, 210, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def overlay_world(d, t, seg, cam):
    # HIC!-Schriftzug bei jedem Zuklappen
    c = closed(t)
    if c > 0.6 and t >= T["zucken"]:
        k = clamp((c - 0.6) / 0.4)
        K.text_stroke(d, (790, 560), "HIC!", font(ANTON, int(110 + 30 * k)), C_AMB + (int(255 * k),), 8, "mm", sc=(40, 10, 10))
    # Zeitleiste 0 -> 35 ms während 'kehle'
    if seg == "kehle":
        a = clamp((t - T["kehle"]) / 0.3)
        q = ease(clamp((t - T["kehle"] - 0.2) / 1.0))
        x0, x1, y = 190, 890, 1180
        d.rounded_rectangle([x0 - 30, y - 70, x1 + 30, y + 90], 20, fill=(20, 8, 12, int(220 * a)), outline=C_AMB + (int(255 * a),), width=4)
        d.rectangle([x0, y - 8, x0 + (x1 - x0) * q, y + 8], fill=C_AMB + (int(255 * a),))
        f = font(MONO, 32)
        K.text_stroke(d, (x0, y + 45), "0 MS: AIR IN", f, (255, 255, 255, int(255 * a)), 4, "lm")
        K.text_stroke(d, (x1, y + 45), "35 MS: SHUT", f, (C_AMB if q > 0.95 else (255, 255, 255)) + (int(255 * a),), 4, "rm")
        K.text_stroke(d, (540, y - 40), f"{int(round(35 * q))} MS", font(ANTON, 54), (255, 255, 255, int(255 * a)), 5, "mm")


def dyn_anchor(l1, t):
    if l1 == "DIAPHRAGM":
        return (CX + 200, dome_pts(t)[52][1])
    if l1 == "LUNGS":
        return (CX - 225, 850)
    if l1 == "AIR":
        return (CX + 10, 480)
    if l1 == "VOCAL CORDS":
        return (CX - 20, GLOTTIS_Y)
    if l1 == "CO2":
        dx, y, _, _ = G["co2"][3]
        return (CX + dx * lung_scale(t), y)
    return (CX, 800)


def shakes():
    return tuple((th, 14) for th in hic_times()) + ((V["slice"], 26),)


def flashes():
    return ((V["slice"], 0.9, False), (T["muskel"], 0.4, False), (T["cut"], 0.6, True),
            (V["hic"] + 0.25, 0.5, False), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "bubble", 0.4), (ts, "hit", 0.8), (ts + 0.05, "gulp", 0.7), (tq + 0.1, "wiggle", 0.5)]
    ev += [(S["muskel"], "whoosh", 0.5), (S["muskel"] + 0.4, "stretch", 0.5), (S["muskel"] + 1.6, "heartbeat", 0.5)]
    for th in hic_times():
        ev += [(th, "whoosh", 0.6), (th + 0.02, "squish", 0.6), (th + 0.25, "pop", 0.9), (th + 0.26, "hit", 0.5)]
    ev += [(S["kehle"] + x, "tick", 0.5) for x in np.arange(0.2, 1.2, 0.2)]
    ev += [(S["luft"] + 0.3, "rise", 0.5), (S["luft"] + 0.8, "bubble", 0.5), (S["luft"] + 1.6, "bubble", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    ev += [(S["ask"] + D["ask"] * 0.65, "sparkle", 0.45), (S["ask"] + D["ask"] * 0.85, "pop", 0.4)]
    return ev


def cover_time():
    return V["hic"] + 0.32


COVER_FOCUS = (540, 900, 1.15)


def cover_inset():
    img = frame_scene(V["slice"] + 0.05)
    return img.crop((int(540 - 260), int(380), int(540 + 260), int(900)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
