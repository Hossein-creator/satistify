"""Zeckenbiss im Skorpion-v3-Look (15.12.2026), Tier-Biss, Sprecher Liam.

Fakten:
- Die Zecke schneidet mit 2 Mundklauen (Cheliceren) die Haut auf und schiebt den Stechrüssel (Hypostom) mit
  rückwärts gerichteten Zähnchen hinein (CDC „Tick bites“, Richter et al. 2013, Arthropod Struct Dev 42:281).
- Speichel enthält betäubende und entzündungshemmende Stoffe, deshalb merkt man den Biss meist nicht
  (Kazimirova & Stibraniova 2013, Front Cell Infect Microbiol 3:43).
- Zement aus dem Speichel klebt den Rüssel fest (Suppan et al. 2018, Front Cell Infect Microbiol).
- Erwachsene Weibchen saugen bis zu ca. 10 Tage und werden etwa 100-mal schwerer (Sonenshine, Biology of Ticks).
- Lyme-Borrelien brauchen meist 36-48 Stunden Saugzeit (CDC „Lyme disease transmission“; CDC-Prophylaxe-Regel ab 36 h).
- Entfernen (CDC): feine Pinzette, möglichst nah an der Haut greifen, mit gleichmäßigem Zug gerade nach oben
  ziehen, nicht drehen, danach reinigen.

Neu (Stil-Log): Unterschenkel im hohen Gras (KI), neuer Zoom „crosshair“ (Zielkreis + Entfernungs-Zahlen),
Zecke als großer Code-Körper auf der Hautoberfläche, Mundklauen sägen, Widerhaken-Rüssel bohrt sich rein,
Zement-Kegel wächst, Zecke schwillt an (Gewichts-Zähler x1 -> x100), Borrelien-Spiralen wandern nach der
Uhr 36-48 h, Pinzette zieht die Zecke gerade raus. Zwischenschnitt: Signal wird blockiert, Gehirn „NUMB“.
Querschnitt waldgrün/rost, Körper Rauchglas mit limettengrünen Nerven.

Aufruf: python3 video-studio/koerper.py zecke [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-15-tick-bite-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_LIME = (170, 255, 80)
C_RUST = (230, 120, 50)
C_TICK = (92, 42, 26)
C_SHIELD = (34, 18, 12)

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "A deer tick on your leg. Bite! Why didn't you feel a thing?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "It saws into your skin with 2 tiny blades, then pushes in a barbed tube.", 0.3),
    ("s2", "Its spit numbs the spot, so you don't feel it.", 0.3),
    ("s3", "Then it glues itself in with its own cement.", 0.3),
    ("s4", "It can drink for up to 10 days and get 100 times heavier.", 0.3),
    ("s5", "The CDC says Lyme germs usually need 36 to 48 hours to get in.", 0.4),
    ("e1", "So take it off fast!", 0.6),
    ("e2", "Tip: grab it close to the skin with fine tweezers and pull straight up.", 0.3),
    ("e3", "Which bite should we zoom into next?", 0.7),
]
STAGES = [
    (1, "BITE", "SECONDS", C_RED, ["saegen", "cut"]),
    (2, "GLUED IN", "MINUTES", C_YEL, ["kleber"]),
    (3, "DRINKING", "UP TO 10 DAYS", C_RUST, ["saugen"]),
    (4, "GERM RISK", "36-48 HOURS", C_LIME, ["keime"]),
]
SUBS = {
    "saegen": ("2 BLADES SAW", "BARBED TUBE IN"),
    "cut": ("NUMBING SPIT", "YOU FEEL NOTHING"),
    "kleber": ("TICK CEMENT", "GLUED IN"),
    "saugen": ("DRINKS BLOOD", "100X HEAVIER"),
    "keime": ("LYME GERMS", "AFTER 36-48 H"),
}
HP = [("saegen", 84), ("cut", 80), ("kleber", 72), ("saugen", 58), ("keime", 46), ("heil", 100)]
LABELS = [
    ("saegen", 0.1, None, (CX + 260, 600), "DEER TICK", "8 LEGS"),
    ("saegen", 0.45, None, (CX - 330, 900), "BARBED TUBE", "HOOKS IN"),
    ("kleber", 0.15, None, (CX + 240, 820), "CEMENT", "HARDENS"),
    ("saugen", 0.2, None, (CX - 320, 1060), "BLOOD POOL", "SUCKED UP"),
    ("keime", 0.25, None, (CX - 330, 1000), "LYME GERMS", "SPIRAL SHAPED"),
]
ORDER = ["hook", "zoom", "saegen", "cut", "kleber", "saugen", "keime", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What A Tick Bite Does Inside Your Skin",
        "Why You Don't Feel A Tick Bite (Inside View)",
        "How A Tick Glues Itself Into You",
    ],
    "cover_top": "TICK BITE",
    "cover_main": "GLUED IN",
    "badge": "WHY YOU FEEL NOTHING",
}
HOOK = {
    "pre": [("A DEER TICK", 120, (255, 255, 255)), ("ON YOUR LEG", 120, C_LIME)],
    "act": "BITE!",
    "q": [("WHY DIDN'T YOU", 84, (255, 255, 255)), ("FEEL A", 120, (255, 255, 255)), ("THING?", 150, C_LIME)],
}
TIP = ("TICK OFF", [("FINE TWEEZERS", "CLOSE TO SKIN", C_CYA), ("PULL STRAIGHT UP", "NO TWISTING", C_GRN),
                     ("RASH OR FEVER?", "SEE A DOCTOR", C_RED)], C_LIME)
ASK = ("WHICH BITE", "SHOULD BE NEXT?")
HEAL_WORD = "REMOVED!"
SP = (560.0, 1150.0)
BASE = (600.0, 1000.0, 1.3)
ZOOM_STYLE = "crosshair"
ZOOM_LEVELS = ("X1", "X50", "X300")
ZOOM_COL = (170, 255, 80)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(470, 1500), (466, 1440), (496, 1110), (540, 1030), (540, 560), (545, 450)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "FEELS NOTHING", "NUMB")
CUT_COL = (170, 255, 80)
CAM_KEYS = [("saegen", (540, 850, 1.0)), ("kleber", (540, 820, 1.06)), ("saugen", (540, 860, 1.0)),
            ("keime", (540, 860, 1.0)), ("heil", (540, 850, 1.0)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Bite")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["saegen"] = c - 0.05
    c = put("s1", 3.4)
    V["tube"] = at("s1", "pushes") - 0.05
    T["cut"] = c - 0.1
    c = put("s2", 2.8)
    T["kleber"] = c - 0.1
    c = put("s3", 2.6)
    T["saugen"] = c - 0.1
    c = put("s4", 3.2)
    T["keime"] = c - 0.1
    c = put("s5", 3.4)
    T["heil"] = c - 0.1
    c = put("e1", 2.6)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "grab"), at("e2", "tweezers"), at("e2", "pull")]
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
    rng = np.random.default_rng(15)
    G["germs"] = [dict(a=rng.uniform(0, 2 * math.pi), r=rng.uniform(0.2, 1.0), d=rng.uniform(0, 1), ph=rng.uniform(0, 6))
                  for _ in range(14)]
    G["blood"] = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6)) for _ in range(26)]


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    for k in range(7):                                  # Grashalme wiegen sich im Vordergrund
        x0 = 60 + k * 160
        sw = 30 * math.sin(t * 1.6 + k)
        d.line([(x0, H + 20), (x0 + sw * 0.4, H - 200), (x0 + sw, H - 420)], fill=(40, 110, 30, 150), width=10, joint="curve")
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.5))
        sx, sy = SP
        for rr, al in ((80, 40), (50, 70)):             # roter Ring um die Bissstelle
            r = rr * q
            d.ellipse([sx - r, sy - r * 0.8, sx + r, sy + r * 0.8], outline=(255, 70, 70, int(al * 2 * q)), width=5)
        if t > tq - 0.1:                                # Fragezeichen-Puls: nichts gespürt
            pq = clamp((t - tq + 0.1) / 0.4)
            rq = (t * 1.5) % 1
            r = 90 + 120 * rq
            d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=C_LIME + (int(200 * (1 - rq) * pq),), width=6)
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 120 * bp, 90 + 220 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 255, 255, int(255 * (1 - bp))), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img


# ================================================================ Querschnitt
def tube_depth(t):
    """Wie tief der Widerhaken-Rüssel unter der Hautoberfläche steckt (px)."""
    if t < V["tube"]:
        return 40 * ease(clamp((t - T["saegen"] - 0.3) / 0.8))
    return lerp(40, 260, ease(clamp((t - V["tube"]) / 1.2)))


def swell(t):
    return 1.0 + 0.6 * ease(clamp((t - T["saugen"] - 0.2) / max(1.0, seg_end("saugen") - T["saugen"] - 0.3)))


def lift(t):
    """Pinzette zieht die Zecke im Heil-Abschnitt gerade nach oben."""
    return 1100 * ease_in(clamp((t - T["heil"] - 0.45) / 0.9))


def tick_center(t):
    s0 = float(G["surf"][int(CX)])
    s = swell(t)
    return CX, s0 - 30 - 110 * s - lift(t)


def draw_tick(lay, d, t):
    s = swell(t)
    cx, cy = tick_center(t)
    s0 = float(G["surf"][int(CX)]) - lift(t)
    for k in range(4):                                  # 8 Beine (wackeln, beim Saugen ruhig)
        for side in (-1, 1):
            a = math.radians(-70 + k * 42)
            wig = 6 * math.sin(t * 9 + k + side) * (1 - clamp((t - T["kleber"]) / 0.5))
            x1, y1 = cx + side * (90 * s) * math.cos(a), cy + 55 * s * math.sin(a) + 30
            x2 = cx + side * (170 + 24 * k) * math.cos(a * 0.6)
            y2 = min(s0 - 6, cy + 120 * s * math.sin(a) + 110 + wig)
            d.line([(cx + side * 40, cy + 30), (x1, y1), (x2, y2)], fill=C_SHIELD + (255,), width=14, joint="curve")
    body = oval(cx, cy - 15 * s, 110 * s, 125 * s, 0, 40)
    col = lerpc(C_TICK, (120, 96, 110), clamp((s - 1) / 0.9))
    K.aa_poly(lay, body, col + (255,))
    K.aa_poly(lay, oval(cx - 30 * s, cy - 52 * s, 36 * s, 44 * s, 0.3), (255, 255, 255, 40))   # Glanz
    K.aa_poly(lay, oval(cx, cy + 30, 72, 60, 0), C_SHIELD + (255,))                            # Rückenschild
    d.rectangle([cx - 20, cy + 70, cx + 20, s0 - 2], fill=C_SHIELD + (255,))                  # Kopf
    if s > 1.3:                                         # Haut-Falten beim Anschwellen
        for j in range(5):
            d.arc([cx - 90 * s + j * 10, cy - 120 * s, cx + 90 * s - j * 10, cy + 90 * s], 200, 340,
                  fill=(90, 70, 80, 120), width=3)


def draw_mouth(lay, d, t):
    s0 = float(G["surf"][int(CX)]) - lift(t)
    dep = tube_depth(t)
    tip = s0 + dep
    # Mundklauen (2 Klingen) sägen
    saw = math.sin(t * 22) * 18 * (1 - clamp((t - T["cut"]) / 0.3))
    for side in (-1, 1):
        x = CX + side * (34 + side * saw)
        d.polygon([(x - 12, s0 - 10), (x + 12, s0 - 10), (x + side * 4, s0 + min(dep, 60) + 20)],
                  fill=(200, 190, 170, 255))
    # Widerhaken-Rüssel
    if dep > 2:
        d.rectangle([CX - 16, s0 - 6, CX + 16, tip], fill=(150, 110, 80, 255))
        for k in range(int(dep // 26)):
            y = s0 + 14 + k * 26
            for side in (-1, 1):
                d.polygon([(CX + side * 16, y), (CX + side * 40, y - 18), (CX + side * 16, y + 10)], fill=(120, 80, 56, 255))
        d.polygon([(CX - 16, tip), (CX + 16, tip), (CX, tip + 24)], fill=(150, 110, 80, 255))
    return tip


def frame_world(t):
    img = G["tissue"].copy()
    for i in range(36):
        xx = (i * 31.7 + 160 * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3))
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    s0 = float(G["surf"][int(CX)])
    tip_y = s0 + 260
    gone = clamp((t - T["heil"] - 0.6) / 1.5)
    # Blut-Pfütze an der Rüsselspitze (wird ausgesaugt)
    if t >= T["kleber"]:
        pq = ease_out(clamp((t - T["kleber"] - 0.4) / 1.0)) * (1 - 0.6 * gone)
        K.aa_poly(lay, oval(CX, tip_y + 30, 150 * pq, 80 * pq, 0), (170, 20, 40, int(200 * pq)))
        for bx, by, ph in G["blood"]:
            x = CX + bx * 130 * pq
            y = tip_y + 30 + by * 60 * pq
            if t >= T["saugen"]:                      # Blutkörperchen wandern in den Rüssel
                f = ((t - T["saugen"]) * 0.8 + ph / 6) % 1
                x, y = lerp(x, CX, f), lerp(y, tip_y - 300 * f, f)
            if gone < 1:
                d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(220, 40, 60, int(230 * pq)))
    # betäubender Speichel (grüner Nebel) ab dem Zwischenschnitt
    if t >= T["cut"] and gone < 1:
        sq = ease_out(clamp((t - T["kleber"] + 0.2) / 1.0)) * (1 - gone)
        for k in range(10):
            ang = k * 0.628 + t * 0.4
            r = 120 + 40 * math.sin(t * 2 + k)
            x, y = CX + math.cos(ang) * r, s0 + 200 + math.sin(ang) * r * 0.6
            d.ellipse([x - 40, y - 30, x + 40, y + 30], fill=C_LIME + (int(55 * sq),))
    # Zement-Kegel
    if t >= T["kleber"] + 0.2:
        cq = ease_out(clamp((t - T["kleber"] - 0.2) / 1.4)) * (1 - ease(clamp((t - T["heil"] - 0.45) / 0.4)))
        if cq > 0.01:
            pts = [(CX - 120 * cq, s0 - 4), (CX - 50, s0 - 50 * cq), (CX + 50, s0 - 50 * cq), (CX + 120 * cq, s0 - 4),
                   (CX + 40, s0 + 180 * cq), (CX - 40, s0 + 180 * cq)]
            K.aa_poly(lay, pts, (245, 236, 200, int(235 * cq)))
            d.line(pts + [pts[0]], fill=(255, 255, 240, int(255 * cq)), width=4)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if lift(t) < 1000:
        draw_tick(lay, d, t)
        draw_mouth(lay, d, t)
    # Borrelien-Spiralen: im Zecken-Darm, nach der Uhr in die Haut
    if t >= T["keime"]:
        gq = clamp((t - T["keime"]) / 0.4) * (1 - gone)
        cx, cy = tick_center(t)
        go = ease(clamp((t - T["keime"] - 1.4) / 1.8))
        for g in G["germs"]:
            x0 = cx + math.cos(g["a"]) * 90 * g["r"]
            y0 = cy - 20 + math.sin(g["a"]) * 90 * g["r"]
            f = clamp(go * 1.6 - g["d"] * 0.6)
            x1 = CX + math.cos(g["a"]) * 160 * g["r"]
            y1 = tip_y + 20 + math.sin(g["a"]) * 70 * g["r"]
            x, y = (lerp(x0, CX, clamp(f * 2)), lerp(y0, s0, clamp(f * 2))) if f < 0.5 else \
                (lerp(CX, x1, (f - 0.5) * 2), lerp(s0, y1, (f - 0.5) * 2))
            pts = [(x - 30 + j * 6, y + 7 * math.sin(j * 1.3 + t * 10 + g["ph"])) for j in range(11)]
            d.line(pts, fill=C_LIME + (int(255 * gq),), width=5, joint="curve")
    # Pinzette
    if t >= T["heil"]:
        pq = ease_out(clamp((t - T["heil"]) / 0.45))
        cx, cy = tick_center(t)
        y_tip = s0 - 10 - lift(t)
        for side in (-1, 1):
            xo = side * lerp(120, 30, ease(clamp((t - T["heil"] - 0.3) / 0.15)))
            d.polygon([(CX + side * 200, y_tip - 900 + 700 * (1 - pq) * 0), (CX + side * 170, y_tip - 900),
                       (CX + xo, y_tip - 20), (CX + xo + side * 14, y_tip - 20)], fill=(200, 210, 220, int(255 * pq)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def overlay_world(d, t, seg, cam):
    """Zähler oben im Bild: Gewicht x1 -> x100 beim Saugen, Uhr 0 -> 48 h bei den Keimen."""
    if seg == "saugen":
        a = clamp((t - T["saugen"]) / 0.3)
        q = ease(clamp((t - T["saugen"] - 0.2) / max(1.0, seg_end("saugen") - T["saugen"] - 0.3)))
        val = int(round(1 + 99 * q ** 1.6))
        d.rounded_rectangle([440, 1150, 1000, 1270], 24, fill=(14, 22, 12, int(220 * a)), outline=C_RUST + (int(255 * a),), width=4)
        K.text_stroke(d, (580, 1210), "WEIGHT", font(MONO, 40), (255, 255, 255, int(255 * a)), 4, "mm")
        K.text_stroke(d, (850, 1210), f"X{val}", font(ANTON, 86), C_RUST + (int(255 * a),), 6, "mm")
        days = int(round(10 * q))
        K.text_stroke(d, (720, 1300), f"DAY {max(1, days)}", font(MONO, 34), (255, 255, 255, int(255 * a)), 4, "mm")
    elif seg == "keime":
        a = clamp((t - T["keime"]) / 0.3)
        q = ease(clamp((t - T["keime"] - 0.2) / 1.6))
        h = int(round(48 * q))
        cx, cy, r = 880, 1180, 80
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(14, 22, 12, int(220 * a)), outline=(255, 255, 255, int(255 * a)), width=5)
        if q > 0:
            d.pieslice([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], -90, -90 + 360 * q,
                       fill=(C_LIME if h >= 36 else C_YEL) + (int(200 * a),))
        K.text_stroke(d, (cx - 230, cy), f"{h} H", font(ANTON, 90), (C_LIME if h >= 36 else (255, 255, 255)) + (int(255 * a),), 6, "mm")


# ================================================================ Zwischenschnitt: Signal blockiert
def frame_cut(t):
    img = G["body"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q("cut", t)
    path = G["path"]
    hx, hy = path[0]
    nq = ease_out(clamp(q / 0.3))
    for rr, al in ((110, 50), (70, 90), (40, 140)):          # grüner Betäubungs-Nebel am Bein
        r = rr * nq
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=C_LIME + (al,))
    f = 0.22 * ease_in(clamp((q - 0.1) / 0.25))               # Signal startet, kommt aber nicht weit
    fade = 1 - clamp((q - 0.4) / 0.2)
    if f > 0 and fade > 0:
        for k in range(20):
            x, y = B.path_point(path, f * k / 20)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 236, 120, int(200 * k / 20 * fade)))
    xq = clamp((q - 0.38) / 0.12)
    if xq > 0:                                             # X: blockiert
        x, y = B.path_point(path, 0.22)
        L = 46 * ease_out(xq)
        d.line([(x - L, y - L), (x + L, y + L)], fill=C_RED + (255,), width=14)
        d.line([(x - L, y + L), (x + L, y - L)], fill=C_RED + (255,), width=14)
    Bx, By = G["brain"]
    calm = clamp((q - 0.5) / 0.2)
    if calm > 0:
        rq = (t * 0.8) % 1
        r = 70 + 50 * rq
        d.ellipse([Bx - r, By - r * 0.8, Bx + r, By + r * 0.8], outline=(140, 220, 255, int(160 * (1 - rq) * calm)), width=5)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


def overlay_cut(d, t):
    q = Q("cut", t)
    path = G["path"]
    x, y = B.path_point(path, 0.22)
    K.draw_label(d, x, y, x + 180, y - 260, "PAIN SIGNAL", "BLOCKED", clamp((q - 0.4) / 0.2))
    Bx, By = G["brain"]
    if q > 0.5:
        K.draw_label(d, Bx, By, 130, By + 160, CUT_TEXT[0], CUT_TEXT[1], clamp((q - 0.5) / 0.25))
        s = ease_out(clamp((q - 0.55) / 0.12))
        if s > 0:
            K.text_stroke(d, (Bx + 205, By + 60), CUT_TEXT[2], font(ANTON, int(70 + 60 * s)), C_LIME + (255,), 8, "mm",
                          sc=(20, 30, 10))


def dyn_anchor(l1, t):
    s0 = float(G["surf"][int(CX)])
    if l1 == "DEER TICK":
        cx, cy = tick_center(t)
        return (cx + 60, cy - 40)
    if l1 == "BARBED TUBE":
        return (CX - 20, s0 + tube_depth(t) * 0.6)
    if l1 == "CEMENT":
        return (CX + 60, s0 + 20)
    if l1 == "BLOOD POOL":
        return (CX - 60, s0 + 290)
    if l1 == "LYME GERMS":
        return (CX + 80, s0 + 270)
    return (CX, 800)


def shakes():
    return ((V["slice"], 26), (V["tube"] + 0.2, 16), (T["heil"] + 0.6, 18))


def flashes():
    return ((V["slice"], 0.9, False), (T["saegen"], 0.5, True), (T["cut"], 0.6, True),
            (T["keime"], 0.4, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "wind", 0.4), (max(0.0, ts - 0.3), "creak", 0.4), (ts, "hit", 0.8), (ts + 0.05, "squish", 0.6),
          (tq + 0.1, "wiggle", 0.5)]
    ev += [(S["saegen"], "glitch", 0.5)]
    ev += [(S["saegen"] + 0.3 + k * 0.22, "creak", 0.45) for k in range(int(max(1, (V["tube"] - S["saegen"] - 0.3) / 0.22)))]
    ev += [(V["tube"], "stretch", 0.7), (V["tube"] + 0.3, "squish", 0.7), (V["tube"] + 0.8, "hit", 0.5)]
    c = S["cut"]
    ev += [(c, "glitch", 0.5), (c + 0.05, "bubble", 0.6), (c + D["cut"] * 0.12, "zap", 0.5),
           (c + D["cut"] * 0.4, "hit", 0.7), (c + D["cut"] * 0.42, "boom", 0.4), (c + D["cut"] * 0.58, "pop", 0.7)]
    ev += [(S["kleber"] + 0.2, "squish", 0.6), (S["kleber"] + 0.9, "bubble", 0.5), (S["kleber"] + 1.6, "creak", 0.5),
           (S["kleber"] + 2.0, "bubble", 0.5), (S["kleber"] + 2.3, "squish", 0.45)]
    ev += [(S["ask"] + D["ask"] * 0.65, "sparkle", 0.45), (S["ask"] + D["ask"] * 0.85, "pop", 0.4)]
    ev += [(S["saugen"] + x, "gulp", 0.55) for x in (0.2, 0.8, 1.4, 2.0, 2.6)]
    ev += [(S["saugen"] + 0.3, "rise", 0.5)]
    ev += [(S["keime"] + x, "tick", 0.5) for x in np.arange(0.2, 1.8, 0.2)]
    ev += [(S["keime"] + 1.6, "wiggle", 0.6), (S["keime"] + 2.2, "zap", 0.5)]
    ev += [(S["heil"] + 0.3, "pop", 0.6), (S["heil"] + 0.5, "stretch", 0.7), (S["heil"] + 0.9, "whoosh", 0.7)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return seg_end("saugen") - 0.2


COVER_FOCUS = (540, 760, 1.3)


def cover_inset():
    img = frame_scene(V["slice"] + 0.8)
    return img.crop((int(SP[0] - 240), int(SP[1] - 240), int(SP[0] + 240), int(SP[1] + 240)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
