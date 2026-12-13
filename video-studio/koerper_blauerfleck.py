"""Blauer Fleck (Schienbein gegen Tischkante) im Skorpion-v3-Look (14.12.2026), Alltagsverletzung, Sprecher Liam.

Fakten:
- Stoß zerdrückt kleine Blutgefäße (Kapillaren) unter der Haut, Blut tritt ins Gewebe aus (NHS „Bruises“).
- Farbwechsel durch Abbau des Hämoglobins: rot/dunkelrot -> blau/violett (sauerstoffarmes Blut, Tag 1-2)
  -> grün (Biliverdin, ca. Tag 5) -> gelb (Bilirubin, ca. Tag 7-10); Fresszellen (Makrophagen) räumen ab
  (Cleveland Clinic „Bruise colors“; Langlois & Gresham 1991, Forensic Sci Int 50:227: Farben sind nur grobe
  Zeitangaben). Verschwindet meist in ca. 2 Wochen (NHS).
- Erste Hilfe (NHS): Kühlpack in ein Tuch gewickelt, 20 Minuten, mehrmals täglich; hochlegen.

Neu (Stil-Log): Schienbein trifft Couchtisch-Ecke (KI), neuer Zoom „impact“ (Risse + Druckwelle), Tischkante
drückt eine Delle in die Haut, Kapillaren platzen mit Blitz, Blut-Pfütze wächst als weiche Form im Gewebe und
wechselt die Farbe rot -> blauviolett -> grün -> gelb, Farbleiste „BRUISE COLORS“ mit Tag-Marken, Fresszellen
schlucken rote Blutkörperchen. Querschnitt pfirsich/stahlgrau, Körper weißes Porzellan-Glas mit lila Nerven.

Aufruf: python3 video-studio/koerper.py blauerfleck [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-14-bruise-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_R = (200, 20, 40)
C_P = (86, 44, 130)
C_G = (110, 160, 60)
C_Y = (225, 195, 70)
C_PU = (190, 110, 255)

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Ow, the table! Bonk! Why does it turn purple, then green?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "The hit crushes tiny blood vessels under your skin, and they burst.", 0.3),
    ("s2", "Pain nerves shout up to your brain: ouch!", 0.3),
    ("s3", "Blood leaks out and pools in the tissue. That's the dark red spot.", 0.3),
    ("s4", "Within 1 or 2 days, it loses its oxygen and looks blue and purple.", 0.3),
    ("s5", "Cleanup cells eat the old blood and turn it into green biliverdin, around day 5.", 0.3),
    ("s6", "Then it becomes yellow bilirubin, around day 7 to 10.", 0.4),
    ("e1", "Gone in about 2 weeks!", 0.6),
    ("e2", "Tip: cool it with ice wrapped in a cloth for 20 minutes, and raise it up.", 0.3),
    ("e3", "Which injury should we zoom into next?", 0.7),
]
STAGES = [
    (1, "IMPACT", "1 SECOND", C_RED, ["platzt", "cut"]),
    (2, "RED SPOT", "FIRST HOURS", (230, 60, 70), ["blut"]),
    (3, "BLUE + PURPLE", "DAY 1-2", C_PU, ["blau"]),
    (4, "GREEN + YELLOW", "DAY 5-10", C_GRN, ["gruen", "gelb"]),
]
SUBS = {
    "platzt": ("TINY VESSELS", "BURST"),
    "cut": ("PAIN SIGNAL", "OUCH!"),
    "blut": ("BLOOD POOLS", "UNDER THE SKIN"),
    "blau": ("OXYGEN GONE", "BLUE + PURPLE"),
    "gruen": ("CLEANUP CELLS", "MAKE IT GREEN"),
    "gelb": ("BILIRUBIN", "YELLOW, THEN GONE"),
}
HP = [("platzt", 78), ("cut", 70), ("blut", 64), ("blau", 70), ("gruen", 82), ("gelb", 92), ("heil", 100)]
LABELS = [
    ("platzt", 0.15, None, (CX + 200, 560), "TABLE CORNER", "HITS HARD"),
    ("platzt", 0.5, None, (CX - 330, 820), "CAPILLARY", "BURSTS"),
    ("blut", 0.15, None, (CX + 220, 1150), "LEAKED BLOOD", "POOLS"),
    ("blau", 0.2, None, (CX - 320, 1150), "HEMOGLOBIN", "NO OXYGEN"),
    ("gruen", 0.15, None, (CX + 220, 1150), "CLEANUP CELL", "EATS BLOOD"),
    ("gruen", 0.55, None, (CX - 330, 1170), "BILIVERDIN", "GREEN"),
    ("gelb", 0.2, None, (CX + 210, 1150), "BILIRUBIN", "YELLOW"),
]
ORDER = ["hook", "zoom", "platzt", "cut", "blut", "blau", "gruen", "gelb", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why A Bruise Changes Color (Inside View)",
        "What A Bruise Does Inside Your Skin",
        "Purple, Green, Yellow: Your Bruise Explained",
    ],
    "cover_top": "BRUISE",
    "cover_main": "WHY GREEN?",
    "badge": "4 COLORS  >  HEALED",
}
HOOK = {
    "pre": [("OW,", 120, (255, 255, 255)), ("THE TABLE!", 150, C_PU)],
    "act": "BONK!",
    "q": [("WHY DOES IT", 84, (255, 255, 255)), ("TURN GREEN", 140, C_GRN), ("LATER?", 84, (255, 255, 255))],
}
TIP = ("FIRST AID TIP", [("ICE IN A CLOTH", "20 MINUTES", C_CYA), ("RAISE IT", "LEG UP", C_GRN),
                          ("HUGE OR NO REASON?", "SEE A DOCTOR", C_RED)], C_CYA)
ASK = ("WHICH INJURY", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1160.0)
BASE = (540.0, 1060.0, 1.25)
ZOOM_STYLE = "impact"
ZOOM_LEVELS = ("X1", "X100", "X400")
ZOOM_COL = (200, 140, 255)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(470, 1500), (466, 1440), (496, 1110), (540, 1030), (540, 560), (545, 450)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "PAIN ALARM", "OUCH!")
CUT_COL = (200, 140, 255)
CAM_KEYS = [("platzt", (540, 780, 1.08)), ("blut", (540, 900, 1.05)), ("blau", (540, 900, 1.08)),
            ("gruen", (540, 900, 1.05)), ("gelb", (540, 900, 1.08)), ("heil", (540, 860, 1.05)),
            ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Bonk")
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["platzt"] = c - 0.05
    c = put("s1", 3.0)
    T["cut"] = c - 0.1
    c = put("s2", 2.6)
    T["blut"] = c - 0.1
    c = put("s3", 3.0)
    T["blau"] = c - 0.1
    c = put("s4", 3.0)
    T["gruen"] = c - 0.1
    c = put("s5", 3.4)
    T["gelb"] = c - 0.1
    c = put("s6", 3.0)
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "ice"), at("e2", "raise"), at("e2", "raise") + 0.6]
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
    rng = np.random.default_rng(77)
    ys, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.zeros((H, W), np.float32)
    G["blobs"] = []
    for k in range(9):                                 # weiche Pfütze aus Blasen um das Gefäßgeflecht
        bx = CX + rng.uniform(-300, 300)
        by = float(PS.plexus_y(bx)) + rng.uniform(-90, 60)
        r = rng.uniform(90, 150)
        G["blobs"].append((bx, by, r))
        f += np.exp(-(((xx - bx) / r) ** 2 + ((ys - by) / (r * 0.7)) ** 2))
    G["pool"] = np.clip(f, 0, 1.6)
    G["caps"] = [CX + dx for dx in (-300, -180, -60, 60, 180, 300)]
    G["rbc"] = [dict(b=int(rng.integers(0, 9)), a=rng.uniform(0, 2 * math.pi), r=rng.uniform(0.1, 0.9),
                     d=rng.uniform(0, 0.8), ph=rng.uniform(0, 6), eat=rng.uniform(0, 1)) for _ in range(70)]
    G["mac"] = [((CX - 380, float(PS.artery_y(CX - 380))), (CX - 190, 1000)),
                ((CX + 380, float(PS.artery_y(CX + 380))), (CX + 190, 990)),
                ((CX - 40, float(PS.artery_y(CX - 40))), (CX + 10, 1080))]


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed:
        shift = -70 * (1 - ease_in(clamp(t / max(0.2, ts)))) if t < ts else 6 * math.exp(-(t - ts) * 8) * math.sin((t - ts) * 50)
        if t < ts:                                   # Bewegungslinien: Bein schwingt zur Tischecke
            for k in range(5):
                y = SP[1] - 120 + k * 60
                d.line([(SP[0] - 220 + shift, y), (SP[0] - 90 + shift, y)], fill=(255, 255, 255, int(120 * clamp(t / ts))), width=6)
    if not healed and t >= ts:                       # Fleck erscheint auf dem Schienbein
        q = ease_out(clamp((t - ts) / 1.4))
        cx, cy = SP[0] - 60, SP[1] - 10
        K.aa_poly(lay, oval(cx, cy, 70 * q, 90 * q, 0.2), (150, 40, 60, int(110 * q)))
        K.aa_poly(lay, oval(cx + 6, cy, 44 * q, 60 * q, 0.2), (100, 40, 110, int(120 * q)))
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 140 * bp, 100 + 240 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 255, 255, int(255 * (1 - bp))), width=10)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    return img


# ================================================================ Querschnitt
def corner_y(t):
    """Abstand der Tischkante über der Haut: kommt runter, drückt eine Delle, geht wieder hoch."""
    if t < T["platzt"]:
        return 600.0
    down = ease_in(clamp((t - T["platzt"]) / 0.25))
    up = ease(clamp((t - T["platzt"] - 0.7) / 0.6))
    return lerp(600, -60, down) + 700 * up


def dent(x, t):
    cy = corner_y(t)
    if cy >= 0:
        return 0.0
    return -cy * math.exp(-((x - CX) / 120) ** 2)


def pool_level(t):
    if t < T["platzt"] + 0.3:
        return 0.0
    grow = ease_out(clamp((t - T["platzt"] - 0.3) / max(1.0, T["blau"] - T["platzt"] - 0.3)))
    shrink = ease(clamp((t - T["gruen"]) / max(1.0, T["heil"] + 0.8 - T["gruen"])))
    return grow * (1 - 0.92 * shrink)


def pool_color(t):
    if t < T["blau"]:
        return C_R
    if t < T["gruen"]:
        return lerpc(C_R, C_P, ease(clamp((t - T["blau"]) / 1.2)))
    if t < T["gelb"]:
        return lerpc(C_P, C_G, ease(clamp((t - T["gruen"] - 0.3) / 1.4)))
    return lerpc(C_G, C_Y, ease(clamp((t - T["gelb"]) / 1.2)))


def mac_pos(k, t):
    (sx, sy), (tx, ty) = G["mac"][k]
    mv = ease(clamp((t - T["gruen"] - 0.1 * k) / 1.0))
    leave = ease(clamp((t - T["heil"] + 0.3) / 1.0))
    return lerp(sx, tx, mv) + 8 * math.sin(t * 3 + k), lerp(sy, ty, mv) + 400 * leave, 1 - leave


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
    # Blut-Pfütze mit Farbwechsel
    pl = pool_level(t)
    if pl > 0.01:
        a = np.clip((G["pool"] - (1.25 - pl * 1.05)) * 3.0, 0, 1) * 215 * min(1.0, pl * 2.5)
        col = pool_color(t)
        pim = Image.new("RGBA", (W, H), col + (0,))
        pim.putalpha(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)))
        img.alpha_composite(pim)
        # Farbe scheint durch die Haut (Oberhaut-Band)
        band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        top = [(x, float(G["surf"][x]) - 4) for x in range(0, W, 12)]
        bot = [(x, float(G["surf"][x]) + 70) for x in range(W - 1, -1, -12)]
        bd.polygon(top + bot, fill=col + (int(90 * min(1.0, pl * 2)),))
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).ellipse([CX - 380, 0, CX + 380, H], fill=255)
        band.putalpha(Image.fromarray((np.asarray(band.getchannel("A"), np.float32) * np.asarray(m.filter(ImageFilter.GaussianBlur(80)), np.float32) / 255).astype(np.uint8)))
        img.alpha_composite(band)
    # ausgetretene rote Blutkörperchen
    if t >= T["platzt"] + 0.3:
        for c in G["rbc"]:
            bx, by, r = G["blobs"][c["b"]]
            out = ease_out(clamp((t - T["platzt"] - 0.3 - c["d"] * 1.5) / 1.0))
            eaten = t > T["gruen"] + 0.4 + c["eat"] * max(0.5, seg_end("gelb") - T["gruen"] - 0.8)
            if out <= 0 or eaten:
                continue
            x = lerp(CX, bx + math.cos(c["a"]) * r * c["r"], out) + 3 * math.sin(t * 2 + c["ph"])
            y = lerp(float(PS.plexus_y(CX)), by + math.sin(c["a"]) * r * 0.6 * c["r"], out)
            K.paste_c(img, K.rbc(11, int(c["ph"] * 10)), x, y)
    # Kapillaren (dünne Gefäße) + Platzen
    for k, cx in enumerate(G["caps"]):
        y0 = float(PS.plexus_y(cx))
        tb = T["platzt"] + 0.3 + 0.08 * abs(k - 2.5)
        br = t >= tb
        col = (220, 60, 70, 255)
        if not br:
            d.line([(cx - 50, y0 - 120), (cx, y0 - 60), (cx + 40, y0)], fill=col, width=9, joint="curve")
        else:
            heal = ease(clamp((t - T["gelb"]) / 1.5))
            d.line([(cx - 50, y0 - 120), (cx - 18, y0 - 82)], fill=col, width=9)
            d.line([(cx + 6, y0 - 48), (cx + 40, y0)], fill=col, width=9)
            if heal > 0:
                d.line([(cx - 18, y0 - 82), (cx + 6, y0 - 48)], fill=(220, 60, 70, int(255 * heal)), width=9)
            fq = clamp(1 - (t - tb) / 0.35)
            if fq > 0:
                for rr, al in ((40, 80), (20, 180)):
                    d.ellipse([cx - 6 - rr, y0 - 65 - rr, cx - 6 + rr, y0 - 65 + rr], fill=(255, 240, 240, int(al * fq)))
    # Fresszellen
    if t >= T["gruen"]:
        for k in range(len(G["mac"])):
            x, y, al = mac_pos(k, t)
            alpha = int(255 * al * clamp((t - T["gruen"]) * 5))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 44 * (1 + 0.15 * math.sin(3 * ang + t * 4 + k) + 0.08 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (238, 232, 214, alpha))
            d.line(pts + [pts[0]], fill=(170, 150, 120, alpha), width=3)
            d.ellipse([x - 15, y - 11, x + 13, y + 13], fill=(140, 110, 190, alpha))
            col = pool_color(t)
            for q in range(3):
                d.ellipse([x + 8 - q * 12, y + 14, x + 18 - q * 12, y + 24], fill=col + (alpha,))
    # Tischkante drückt
    cy = corner_y(t)
    if cy < 560:
        tip_y = float(G["surf"][int(CX)]) - cy
        d.polygon([(CX - 380, tip_y - 360), (CX + 380, tip_y - 360), (CX + 60, tip_y), (CX - 60, tip_y)],
                  fill=(110, 68, 38, 255))
        d.polygon([(CX - 380, tip_y - 360), (CX - 330, tip_y - 360), (CX - 40, tip_y), (CX - 60, tip_y)],
                  fill=(150, 98, 58, 255))
        if cy < 0:
            for j in range(8):
                ang = math.pi + j * math.pi / 7
                d.line([(CX + math.cos(ang) * 90, tip_y + math.sin(ang) * 30),
                        (CX + math.cos(ang) * 170, tip_y + math.sin(ang) * 60)], fill=(255, 255, 255, 200), width=6)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    # Delle in der Haut (Spalten nach unten)
    dmax = dent(CX, t)
    if dmax > 1:
        arr = np.asarray(img).copy()
        for x in range(int(CX - 300), int(CX + 300)):
            h = int(dent(x, t))
            if h > 0:
                arr[h:, x] = arr[:-h, x]
        img = Image.fromarray(arr)
    return img


def overlay_world(d, t, seg, cam):
    """Farbleiste mit Tag-Marken (fest im Bild unter der Untertitel-Box), Zeiger wandert mit."""
    if t < T["blut"]:
        return
    a = clamp((t - T["blut"]) / 0.4) * (1 - clamp((t - T["heil"] - 0.3) / 0.4))
    if a <= 0:
        return
    x0, x1, y = 190, 890, 575
    cols = [C_R, C_P, C_G, C_Y, (236, 190, 170)]
    n = 60
    for i in range(n):
        u = i / n
        seg = min(3, int(u * 4))
        c = lerpc(cols[seg], cols[seg + 1], u * 4 - seg)
        d.rectangle([x0 + (x1 - x0) * u, y, x0 + (x1 - x0) * (u + 1 / n) + 1, y + 40], fill=c + (int(255 * a),))
    d.rectangle([x0 - 4, y - 4, x1 + 4, y + 44], outline=(255, 255, 255, int(255 * a)), width=4)
    f = font(MONO, 28)
    for u, txt in ((0.0, "DAY 0"), (0.25, "DAY 1-2"), (0.5, "DAY 5"), (0.75, "DAY 7-10"), (1.0, "2 WEEKS")):
        K.text_stroke(d, (x0 + (x1 - x0) * u, y + 62), txt, f, (255, 255, 255, int(255 * a)), 4, "mm")
    if t < T["blau"]:
        u = 0.05
    elif t < T["gruen"]:
        u = lerp(0.05, 0.25, ease(clamp((t - T["blau"]) / 1.2)))
    elif t < T["gelb"]:
        u = lerp(0.25, 0.5, ease(clamp((t - T["gruen"] - 0.3) / 1.4)))
    elif t < T["heil"]:
        u = lerp(0.5, 0.75, ease(clamp((t - T["gelb"]) / 1.2)))
    else:
        u = lerp(0.75, 1.0, ease(clamp((t - T["heil"]) / 0.6)))
    px = x0 + (x1 - x0) * u
    d.polygon([(px - 18, y - 22), (px + 18, y - 22), (px, y - 2)], fill=(255, 255, 255, int(255 * a)))


def dyn_anchor(l1, t):
    if l1 == "TABLE CORNER":
        return (CX + 60, float(G["surf"][int(CX)]) - corner_y(t) - 120)
    if l1 == "CAPILLARY":
        cx = G["caps"][1]
        return (cx - 6, float(PS.plexus_y(cx)) - 65)
    if l1 in ("LEAKED BLOOD", "HEMOGLOBIN", "BILIVERDIN", "BILIRUBIN"):
        bx, by, _ = G["blobs"][0 if l1 in ("LEAKED BLOOD", "BILIRUBIN") else 1]
        return (bx, by)
    if l1 == "CLEANUP CELL":
        x, y, _ = mac_pos(1, t)
        return (x, y)
    return (CX, 800)


def shakes():
    return ((V["slice"], 34), (T["platzt"] + 0.22, 26))


def flashes():
    return ((V["slice"], 0.9, False), (T["platzt"] + 0.22, 0.8, True), (T["cut"], 0.6, True),
            (T["gruen"], 0.3, False), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(max(0.0, ts - 0.35), "whoosh", 0.7), (ts, "hit", 1.0), (ts, "boom", 0.8), (ts + 0.04, "creak", 0.6),
          (tq, "wiggle", 0.4)]
    ev += [(S["platzt"], "glitch", 0.6), (S["platzt"] + 0.15, "whoosh", 0.6), (S["platzt"] + 0.22, "hit", 0.9),
           (S["platzt"] + 0.25, "boom", 0.6)]
    ev += [(S["platzt"] + 0.3 + 0.08 * abs(k - 2.5), "pop", 0.7) for k in range(6)]
    ev += [(S["platzt"] + D["platzt"] * 0.75, "squish", 0.5)]
    ev += [(S["blut"] + x, "drip", 0.55) for x in (0.1, 0.6, 1.1, 1.6, 2.1)]
    ev += [(S["blau"] + 0.1, "rise", 0.5), (S["blau"] + 0.8, "bubble", 0.4), (S["blau"] + 1.6, "heartbeat", 0.5)]
    ev += [(S["gruen"] + 0.1, "wiggle", 0.5), (S["gruen"] + 0.7, "gulp", 0.6), (S["gruen"] + 1.4, "gulp", 0.5),
           (S["gruen"] + 2.1, "gulp", 0.5)]
    ev += [(S["gelb"] + 0.1, "sparkle", 0.4), (S["gelb"] + 0.8, "gulp", 0.4), (S["gelb"] + 1.6, "pop", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    return ev


def cover_time():
    return T["blau"] + (seg_end("blau") - T["blau"]) * 0.8


COVER_FOCUS = (540, 900, 1.6)


def cover_inset():
    img = frame_scene(V["slice"] + 1.5)
    return img.crop((int(SP[0] - 240), int(SP[1] - 260), int(SP[0] + 240), int(SP[1] + 220)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
