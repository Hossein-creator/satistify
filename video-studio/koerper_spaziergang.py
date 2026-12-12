"""Food Inside You #1 (13.12.2026): Spaziergang nach dem Essen -> Blutzucker. Skorpion-v3-Look, Sprecher Liam.

Fakten / Quellen (stehen auch in upload.md):
- Nach einer kohlenhydratreichen Mahlzeit steigt der Blutzucker, Spitze meist ca. 30-60 min (bis 1-2 h) nach Beginn
  (American Diabetes Association; Harvard Health).
- Bauchspeicheldrüse schüttet Insulin aus; Insulin bringt GLUT4-Transporter an die Muskelzell-Oberfläche -> Zucker rein.
- Arbeitende Muskeln holen GLUT4 auch OHNE Insulin an die Oberfläche und nehmen mehr Glukose auf
  (Richter & Hargreaves 2013, Physiological Reviews 93:993, „Exercise, GLUT4, and skeletal muscle glucose uptake“).
- Skelettmuskel = größter Glukose-Abnehmer nach dem Essen (DeFronzo et al. 1981, Diabetes 30:1000).
- Buffey et al. 2022, Sports Medicine 52:1765: Meta-Analyse, 7 Studien: kurze leichte Geh-Pausen (2-5 min) statt
  durchgehend Sitzen senken den Blutzucker nach dem Essen deutlich; Stehen allein kaum.
- DiPietro et al. 2013, Diabetes Care 36:3262: 15-min-Spaziergänge nach den Mahlzeiten senken den Zucker nach dem Essen.
- ca. 100 Schritte pro Minute = zügiges Gehen (Tudor-Locke et al. 2018) -> 10 min ~ 1.000 Schritte (nur Bildschirm, „~“).
Kurven im Diagramm sind Beispielkurven (so beschriftet), keine Messwerte.

Neu (Stil-Log): Teller Pasta (KI), Zucker-Spitze als rote Kurve im Hook, Glukose-Sechseck-Zoom, Querschnitt
Blutgefäß über Muskel (purpur/rot mit Türkis), Insulin-Schlüssel docken an, GLUT4-Türen öffnen sich, Körper in grünem
Glas mit leuchtenden Beinmuskeln im Geh-Takt, Schritt-Zähler, Vergleichsdiagramm Sitzen vs. Gehen, Blutzucker-Anzeige
statt HP-Balken.

Aufruf: python3 video-studio/koerper.py spaziergang [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-13-walk-after-eating-en")
A = os.path.join(OUT_DIR, "assets")
C_GLU = (255, 200, 60)
C_INS = (110, 235, 130)
C_DOOR = (80, 230, 230)
LUMEN = (612.0, 808.0)
MEMB = 930.0
DOORS = (150.0, 300.0, 450.0, 600.0, 750.0, 900.0)
INS_DOORS = (300.0, 750.0)         # Türen, die schon mit Insulin langsam aufgehen

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "A big plate of pasta. Spike! What if you walk for 10 minutes?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "In about 30 minutes, the pasta turns into sugar, and it floods your blood.", 0.3),
    ("s2", "Your pancreas sends insulin. It's the key that lets sugar into your cells.", 0.3),
    ("s3", "Now you walk. Your leg muscles go to work with every step.", 0.3),
    ("s4", "Working muscles open extra sugar doors, even without the key, and pull sugar out of your blood.", 0.3),
    ("s5", "In 2022, scientists pooled 7 studies. Even 2 to 5 minute walks lowered the spike, compared to sitting.", 0.4),
    ("e1", "Spike cut!", 0.5),
    ("e2", "So after a big meal, take a walk. Even a few minutes helps. Diabetes? Ask your doctor.", 0.3),
    ("e3", "Which food should we follow next?", 0.7),
]
STAGES = [
    (1, "SUGAR FLOOD", "0-30 MIN", C_RED, ["zucker"]),
    (2, "INSULIN KEY", "30-60 MIN", C_YEL, ["insulin"]),
    (3, "YOU WALK", "10 MIN WALK", C_CYA, ["cut", "tueren"]),
    (4, "SPIKE CUT", "AFTER", C_GRN, ["studie"]),
]
SUBS = {
    "zucker": ("PASTA BECOMES SUGAR", "SUGAR FLOODS YOUR BLOOD"),
    "insulin": ("PANCREAS SENDS INSULIN", "THE KEY FOR YOUR CELLS"),
    "cut": ("YOU WALK", "LEG MUSCLES GO TO WORK"),
    "tueren": ("MUSCLES OPEN DOORS", "NO KEY NEEDED"),
    "studie": ("2022: 7 STUDIES", "EVEN 2-5 MIN HELPS"),
}
# „HP“ = wie gut es dir geht (fällt beim Anstieg, steigt beim Senken) -> Anzeige: Zucker = 90 + (100 - HP) * 1.5
HP = [("zucker", 60), ("insulin", 64), ("cut", 74), ("tueren", 84), ("studie", 90), ("heil", 95)]
LABELS = [
    ("zucker", 0.3, None, (640, 1080), "GLUCOSE", "= SUGAR"),
    ("insulin", 0.25, None, (170, 1080), "INSULIN", "THE KEY"),
    ("tueren", 0.12, None, (600, 1110), "SUGAR DOOR", "GLUT4"),
    ("tueren", 0.5, (330, 1170), (120, 1250), "MUSCLE", "BURNS SUGAR"),
]
ORDER = ["hook", "zoom", "zucker", "insulin", "cut", "tueren", "studie", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Walk After You Eat And Watch Your Blood Sugar",
        "What A Short Walk Does Inside You After Pasta",
        "Why You Should Walk After A Big Meal",
    ],
    "cover_top": "PASTA?",
    "cover_main": "WALK 10 MIN",
    "badge": "BLOOD SUGAR",
}
HOOK = {
    "pre": [("BIG PLATE OF", 110, (255, 255, 255)), ("PASTA...", 150, C_GLU)],
    "act": "SPIKE!",
    "act_col": C_RED,
    "q": [("WHAT IF YOU", 84, (255, 255, 255)), ("WALK", 150, C_CYA), ("10 MINUTES?", 84, (255, 255, 255))],
}
TIP = ("AFTER A BIG MEAL", [("WALK", "RIGHT AFTER", C_CYA), ("A FEW MIN", "ALREADY HELP", C_YEL),
                            ("DIABETES?", "ASK YOUR DOCTOR", C_RED)], C_CYA)
ASK = ("WHICH FOOD SHOULD", "WE FOLLOW NEXT?")
HEAL_WORD = "SPIKE CUT!"
SP = (540.0, 1150.0)
BASE = (540.0, 1020.0, 1.1)
ZOOM_STYLE = "hex"
ZOOM_COL = C_GLU
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(590, 900), (560, 1000), (520, 1100), (480, 1250)]
CUT_SEG = "cut"
CUT_TEXT = ("", "", "")
CAM_KEYS = [("zucker", (540, 900, 1.08)), ("insulin", (540, 960, 1.0)), ("tueren", (540, 990, 1.02)),
            ("studie", (540, 960, 1.0)), ("heil", (540, 960, 1.0)), ("tip", (540, 960, 1.0))]
# Körper-Ausschnitt im Zwischenschnitt (Bauch oben, Knie unten)
CUT_CAM = (540.0, 1150.0, 1.35)
STOMACH = (595.0, 905.0)
THIGHS = ((468.0, 1250.0), (618.0, 1250.0))
KNEES = ((470.0, 1430.0), (612.0, 1430.0))


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Spike") - 0.03
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["zucker"] = c - 0.05
    c = put("s1", 3.4)
    T["insulin"] = c - 0.1
    c = put("s2", 3.4)
    V["key"] = at("s2", "key")
    T["cut"] = c - 0.1
    c = put("s3", 3.0)
    T["tueren"] = c - 0.1
    c = put("s4", 4.4)
    V["doors"] = at("s4", "extra")
    V["pull"] = at("s4", "pull")
    T["studie"] = c - 0.1
    c = put("s5", 5.0)
    V["sit"] = at("s5", "Even")
    T["heil"] = c - 0.1
    c = put("e1", 2.05)
    T["tip"] = c - 0.1
    c = put("e2", 2.8)
    V["tip_words"] = [at("e2", "walk"), at("e2", "Even"), at("e2", "Diabetes")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


def prepare():
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    body = Image.open(KI_BODY).convert("RGBA").resize((W, H))
    G["cutbg"] = K.camera(body, *CUT_CAM)
    rng = np.random.default_rng(13)
    G["glu"] = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.6, 1.4), rng.uniform(0, 6.28)) for _ in range(90)]
    G["spike"] = [(0.0, 0.0), (0.12, 0.05), (0.22, 0.02), (0.34, 0.25), (0.46, 0.55), (0.56, 0.9), (0.62, 1.0)]


def sugar_at(t):
    return 90 + (100 - B.hp_at(t)) * 1.5


# ================================================================ Hook-Szene
def hexagon(d, x, y, r, col, a=255, ang=0.0, outline=True):
    pts = [(x + r * math.cos(ang + j * math.pi / 3), y + r * math.sin(ang + j * math.pi / 3)) for j in range(6)]
    d.polygon(pts, fill=col + (int(a * 0.85),))
    if outline:
        d.line(pts + [pts[0]], fill=(255, 245, 210, a), width=max(2, int(r / 5)))


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    if healed or t < V["slice"]:
        return img
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = ease_out(clamp((t - V["slice"]) / 0.45))
    x0, y0, x1, y1 = 150, 1380, 930, 760
    pts = []
    for (fx, fy) in G["spike"]:
        pts.append((lerp(x0, x1, fx), lerp(y0, y1, fy)))
    n = 60
    path = [B.path_point(pts, q * k / n) for k in range(n + 1)]
    for wd, col in ((30, (120, 0, 10, 120)), (16, C_RED + (255,)), (6, (255, 200, 200, 255))):
        d.line(path, fill=col, width=wd, joint="curve")
    hx, hy = path[-1]
    rr = 22 + 10 * math.sin(t * 18)
    d.ellipse([hx - rr, hy - rr, hx + rr, hy + rr], fill=(255, 255, 255, 255), outline=C_RED + (255,), width=6)
    for k in range(10):                        # Zucker-Sechsecke steigen vom Teller auf
        ph = (t * 0.9 + k / 10) % 1
        x = SP[0] - 200 + (k * 47) % 400
        y = SP[1] - 60 - ph * 420
        hexagon(d, x, y, 14 + 4 * math.sin(k), C_GLU, int(230 * q * math.sin(math.pi * ph)), t + k)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.7)))
    return img


def cover_inset():
    img = frame_scene(0.0, healed=True)
    return img.crop((int(SP[0] - 300), int(SP[1] - 300), int(SP[0] + 300), int(SP[1] + 300)))


# ================================================================ Querschnitt Blutgefäß + Muskel
def door_open(x, t):
    o = 0.0
    if x in INS_DOORS and "key" in V:
        o = 0.45 * ease(clamp((t - V["key"] - 0.6) / 0.8))
    if "doors" in V:
        k = DOORS.index(x)
        o = max(o, ease_out(clamp((t - V["doors"] - 0.12 * k) / 0.3)))
    return o


def key_pos(k, t):
    """Insulin-Schlüssel k: schwimmt im Blut von links ein und dockt über Tür INS_DOORS[k % 2] an."""
    t0 = T["insulin"] + 0.3 + 0.35 * k
    tx = INS_DOORS[k % 2] + (k // 2 - 0.5) * 70
    f = clamp((t - t0) / 1.6)
    if f <= 0:
        return None
    sx, sy = -60 + 60 * k, LUMEN[0] + 40 + 30 * (k % 3)
    if f < 0.6:
        g = ease(f / 0.6)
        return lerp(sx, tx, g), lerp(sy, LUMEN[1] - 30, g) + 10 * math.sin(t * 4 + k)
    g = ease((f - 0.6) / 0.4)
    return tx, lerp(LUMEN[1] - 30, MEMB - 38, g)


def draw_key(d, x, y, a=255, ang=0.6):
    c, s = math.cos(ang), math.sin(ang)

    def R(px, py):
        return x + px * c - py * s, y + px * s + py * c
    hx, hy = R(-20, 0)
    d.ellipse([hx - 16, hy - 16, hx + 16, hy + 16], outline=C_INS + (a,), width=8)
    d.line([R(-4, 0), R(30, 0)], fill=C_INS + (a,), width=8)
    for u in (16, 26):
        d.line([R(u, 0), R(u, 12)], fill=C_INS + (a,), width=6)


def walk_level(t):
    if t < T["cut"]:
        return 0.0
    return 1.0 - ease(clamp((t - T["heil"] - 0.5) / 1.0))


def frame_world(t):
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    sug = sugar_at(t)
    lvl = clamp((sug - 85) / 65)              # 0..1 wie voll das Blut mit Zucker ist
    wl = walk_level(t)
    # rote Blutkörperchen im Gefäß
    for i in range(26):
        xx = (i * 47.3 + 190 * t) % (W + 80) - 40
        yy = lerp(LUMEN[0] + 30, LUMEN[1] - 30, (i * 0.37) % 1) + 8 * math.sin(i + t * 2)
        K.paste_c(img, K.rbc(15, i), xx, yy)
    # Glukose im Blut (Menge folgt der Anzeige)
    n_vis = int(len(G["glu"]) * lvl)
    for k, (fx, fy, sp, ph) in enumerate(G["glu"][:n_vis]):
        x = (fx * (W + 80) + 150 * sp * t) % (W + 80) - 40
        y = lerp(LUMEN[0] + 25, LUMEN[1] - 25, fy) + 10 * math.sin(t * 3 * sp + ph)
        a = 255 if t >= T["zucker"] + 0.3 * fy else 0
        if a:
            hexagon(d, x, y, 11, C_GLU, a, t * sp + ph)
    # Muskel arbeitet: Querstreifen ziehen sich im Geh-Takt zusammen + Glühen
    if wl > 0.01:
        beat = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 1.7)
        for k in range(40):
            x = (k * 28 + 10 * beat * math.sin(k)) % W
            d.line([(x, MEMB + 30), (x + 6 * beat, 1520)], fill=(255, 120, 110, int(60 * wl * beat)), width=4)
        gl = Image.new("RGBA", (W, H), (255, 70, 60, 0))
        ImageDraw.Draw(gl).rectangle([0, MEMB + 20, W, H], fill=(255, 60, 50, int(40 * wl * beat)))
        lay.alpha_composite(gl)
    # Türen (GLUT4) in der Membran
    for x in DOORS:
        o = door_open(x, t)
        gap = 6 + 30 * o
        col = lerpc((60, 120, 130), C_DOOR, o)
        for sgn in (-1, 1):
            cx = x + sgn * (gap / 2 + 7)
            d.rounded_rectangle([cx - 7, MEMB - 34, cx + 7, MEMB + 34], radius=6, fill=col + (255,))
        if o > 0.3:
            rr = 30 + 14 * math.sin(t * 10 + x)
            d.ellipse([x - rr, MEMB - rr, x + rr, MEMB + rr], outline=C_DOOR + (int(150 * o),), width=4)
    # Insulin-Schlüssel
    if t >= T["insulin"]:
        fade = 1 - clamp((t - T["studie"]) / 0.8)
        for k in range(4):
            p = key_pos(k, t)
            if p:
                draw_key(d, p[0], p[1], int(255 * fade))
    # Zucker fließt durch offene Türen in den Muskel und verbrennt
    for x in DOORS:
        o = door_open(x, t)
        if o < 0.2:
            continue
        rate = 1.6 if o > 0.5 else 0.6
        for j in range(5 if o > 0.5 else 2):
            ph = (t * rate + j / 5 + x / 300) % 1
            y = lerp(LUMEN[1] - 10, MEMB + 260, ph)
            xx = x + 18 * math.sin(ph * 6 + j)
            if y < MEMB + 200:
                hexagon(d, xx, y, 10, C_GLU, int(255 * o), t * 2 + j)
            else:                               # verbrennt: Funken
                q = (y - MEMB - 200) / 60
                for s_ in range(6):
                    ang = s_ * 1.05 + j
                    r0, r1 = 6 + 20 * q, 12 + 34 * q
                    d.line([(xx + math.cos(ang) * r0, y + math.sin(ang) * r0),
                            (xx + math.cos(ang) * r1, y + math.sin(ang) * r1)],
                           fill=(255, 170, 60, int(255 * (1 - q) * o)), width=4)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def dyn_anchor(l1, t):
    if l1 == "GLUCOSE":
        fx, fy, sp, ph = G["glu"][3]
        x = (fx * (W + 80) + 150 * sp * t) % (W + 80) - 40
        if not 120 < x < 960:
            x = 560
        return x, lerp(LUMEN[0] + 25, LUMEN[1] - 25, fy) + 10 * math.sin(t * 3 * sp + ph)
    if l1 == "INSULIN":
        p = key_pos(0, t)
        return p if p else (300, LUMEN[1])
    if l1 == "SUGAR DOOR":
        return DOORS[3], MEMB
    return 540, 900


# ================================================================ Zwischenschnitt: Körper geht
def cut_screen(x, y):
    return K.to_screen(x, y, CUT_CAM)


def frame_cut(t):
    img = G["cutbg"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q("cut", t)
    beat = t * 1.7
    sx, sy = cut_screen(*STOMACH)
    pr = 60 + 12 * math.sin(t * 6)
    d.ellipse([sx - pr, sy - pr * 0.8, sx + pr, sy + pr * 0.8], fill=C_GLU + (90,))
    for side in (0, 1):                        # Beinmuskeln leuchten abwechselnd (Gehen)
        act = 0.5 + 0.5 * math.sin(2 * math.pi * beat + side * math.pi)
        on = ease(clamp((q - 0.15) / 0.2))
        tx, ty = cut_screen(*THIGHS[side])
        kx, ky = cut_screen(*KNEES[side])
        for rr, al in ((1.25, 50), (1.0, 110), (0.7, 200)):
            d.ellipse([tx - 52 * rr, ty - 150 * rr, tx + 52 * rr, ty + 150 * rr],
                      fill=(255, 80, 70, int(al * on * (0.35 + 0.65 * act))))
        d.ellipse([kx - 28, ky - 28, kx + 28, ky + 28], outline=C_CYA + (int(200 * on),), width=5)
        # Zucker-Strom vom Bauch in das Bein
        path = [(sx, sy + 40), (lerp(sx, tx, 0.5), lerp(sy, ty, 0.35)), (tx, ty - 120), (tx, ty)]
        for k in range(8):
            f = (t * 0.9 + k / 8 + side * 0.06) % 1
            if f > ease(clamp((q - 0.1) / 0.3)):
                continue
            px, py = B.path_point(path, f)
            hexagon(d, px, py, 12, C_GLU, 240, t * 3 + k)
    # Schritt-Abdrücke unten, Zeit + Schritte oben rechts
    lay2 = lay.filter(ImageFilter.GaussianBlur(0.8))
    img.alpha_composite(lay2)
    return img


def overlay_cut(d, t):
    q = Q("cut", t)
    tx, ty = cut_screen(*THIGHS[0])
    K.draw_label(d, tx - 40, ty - 40, 110, ty - 260, "LEG MUSCLES", "SUGAR SPONGE", clamp((q - 0.2) / 0.3))
    sx, sy = cut_screen(*STOMACH)
    K.draw_label(d, sx + 30, sy, 700, sy + 130, "PASTA SUGAR", "IN YOUR BLOOD", clamp((q - 0.05) / 0.3))
    walk_hud(d, t)


def walk_hud(d, t):
    """Uhr und Schritt-Zähler (10 Minuten Gehen im Zeitraffer)."""
    if t < T["cut"] or t >= T["studie"]:
        return
    f = clamp((t - T["cut"] - 0.2) / (T["studie"] - T["cut"] - 0.6))
    a = int(255 * ease_out(clamp((t - T["cut"]) / 0.25)))
    mins = 10 * f
    x0, y0 = 600, 560
    d.rounded_rectangle([x0, y0, 880, y0 + 150], radius=16, fill=(10, 12, 16, int(a * 0.85)), outline=C_CYA + (a,), width=4)
    K.text_stroke(d, (x0 + 24, y0 + 46), f"{int(mins):02d}:{int((mins % 1) * 60):02d} MIN", font(MONO, 40), C_CYA + (a,), 0, "lm")
    K.text_stroke(d, (x0 + 24, y0 + 108), f"~{int(1000 * f):,} STEPS", font(MONO, 36), (255, 255, 255, a), 0, "lm")


def overlay_world(d, t, seg, cam):
    if seg == "tueren":
        walk_hud(d, t)
    if seg == "studie":
        chart(d, t)


def chart(d, t):
    q = clamp((t - T["studie"] - 0.2) / 2.2)
    a = int(255 * ease_out(clamp((t - T["studie"]) / 0.25)) * clamp((seg_end("studie") - t) / 0.15))
    if a <= 0:
        return
    x0, y0, x1, y1 = 70, 570, 870, 1300
    d.rounded_rectangle([x0, y0, x1, y1], radius=22, fill=(10, 12, 16, int(a * 0.9)), outline=C_GRN + (a,), width=4)
    K.text_stroke(d, (x0 + 30, y0 + 44), "2022 REVIEW · 7 STUDIES", font(MONO, 34), C_GRN + (a,), 0, "lm")
    gx0, gy0, gx1, gy1 = x0 + 90, y0 + 110, x1 - 40, y1 - 90
    d.line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], fill=(200, 200, 200, a), width=4)
    K.text_stroke(d, (gx0 - 20, gy0 + 10), "SUGAR", font(MONO, 26), (200, 200, 200, a), 0, "rm")
    for lab, fx in (("MEAL", 0.0), ("+1 H", 0.45), ("+2 H", 0.9)):
        K.text_stroke(d, (lerp(gx0, gx1, fx), gy1 + 34), lab, font(MONO, 28), (200, 200, 200, a), 0, "mm")

    def curve(peak, at, back):
        pts = []
        for k in range(61):
            f = k / 60
            v = peak * math.exp(-((f - at) / (0.16 if f < at else back)) ** 2)
            pts.append((lerp(gx0, gx1, f), lerp(gy1 - 40, gy0 + 20, v)))
        return pts
    sit = curve(1.0, 0.42, 0.36)
    walk = curve(0.62, 0.35, 0.2)
    n = max(2, int(61 * q))
    for pts, col, lab, ly in ((sit, C_RED, "SITTING", 0), (walk, C_CYA, "WALKING", 1)):
        d.line(pts[:n], fill=col + (a,), width=10, joint="curve")
        if q > 0.55:
            la = int(a * clamp((q - 0.55) / 0.2))
            px, py = pts[36 if ly == 0 else 40]
            K.text_stroke(d, (px + 30, py - 20 + 30 * ly), lab, font(ANTON, 58), col + (la,), 5, "lm")
    K.text_stroke(d, (x1 - 30, y0 + 44), "EXAMPLE CURVES", font(MONO, 24), (160, 160, 160, a), 0, "rm")


# ================================================================ Blutzucker-Anzeige statt HP
def draw_meter(d, t, y=492):
    v = sugar_at(t)
    x0, x1 = 230, 700
    K.text_stroke(d, (66, y), "SUGAR", font(MONO, 34), (255, 255, 255, 255), 4, "lm")
    d.rounded_rectangle([x0 - 4, y - 21, x1 + 4, y + 21], radius=14, fill=(0, 0, 0, 230), outline=(255, 255, 255, 255), width=3)
    d.rounded_rectangle([x0, y - 17, x1, y + 17], radius=11, fill=(48, 50, 56, 255))
    f = clamp((v - 70) / 100)
    c = lerpc(C_GRN, C_RED, clamp((v - 100) / 45))
    w = (x1 - x0) * f
    if w > 6:
        d.rounded_rectangle([x0, y - 17, x0 + w, y + 17], radius=11, fill=c + (255,))
        d.rounded_rectangle([x0 + 6, y - 13, x0 + w - 6, y - 6], radius=3, fill=(255, 255, 255, 90))
    mx = lerp(x0, x1, (140 - 70) / 100)        # Markierung 140 mg/dL
    d.line([(mx, y - 26), (mx, y + 26)], fill=(255, 255, 255, 200), width=3)
    K.text_stroke(d, (x1 + 16, y - 2), f"{int(round(v))}", font(MONO, 40), c + (255,), 4, "lm")
    K.text_stroke(d, (x1 + 16 + font(MONO, 40).getlength(f"{int(round(v))}") + 8, y + 4), "mg/dL",
                  font(MONO, 22), (220, 220, 220, 255), 3, "lm")


def shakes():
    ts = V["slice"]
    return ((ts, 18), (ts + 0.12, 13), (ts + 0.24, 9), (T["zucker"] + 0.1, 8))


def flashes():
    return ((V["slice"], 0.7, False), (T["zucker"], 0.6, True), (T["cut"], 0.5, False),
            (V["doors"], 0.4, False), (T["studie"], 0.4, False), (T["tip"], 0.5, False))


def sfx_topic(D):
    S = T
    ts = V["slice"]
    ev = [(0.0, "type", 0.2), (ts - 0.05, "rise", 0.9), (ts, "hit", 0.6), (ts, "boom", 0.5), (ts + 0.1, "wiggle", 0.5)]
    ev += [(S["zucker"], "glitch", 0.5), (S["zucker"] + 0.1, "bubble", 0.6)]
    ev += [(S["zucker"] + 0.3 + k * 0.4, "pop", 0.35 + 0.05 * (k % 3)) for k in range(int((D["zucker"] - 0.6) / 0.4))]
    ev += [(S["insulin"] + 0.3 + 0.35 * k + 1.6, "ding", 0.45) for k in range(4)]
    ev += [(V["key"] + 0.8, "stretch", 0.4)]
    st = S["cut"] + 0.3
    k = 0
    while st < S["studie"] - 0.2:              # Schritte im Geh-Takt (Zwischenschnitt + Türen)
        ev.append((st, "step", 0.55 if k % 2 else 0.45))
        st += 1 / 1.7
        k += 1
    ev += [(S["cut"], "whoosh", 0.6), (S["cut"] + 0.15, "zap", 0.5)]
    ev += [(V["doors"] + 0.12 * j, "pop", 0.7) for j in range(len(DOORS))]
    ev += [(V["pull"] + 0.1 * j, "gulp", 0.5) for j in range(4)]
    ev += [(V["pull"] + 0.6, "crackle", 0.5)]
    ev += [(S["studie"] + 0.2 + 0.2 * j, "tick", 0.4) for j in range(10)]
    ev += [(S["studie"] + 1.6, "pop", 0.6), (V["sit"], "sparkle", 0.5)]
    return ev


def cover_time():
    return V["pull"] + 0.6


COVER_FOCUS = (540, 860, 1.5)


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
