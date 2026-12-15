"""Schlangenbiss (Klapperschlange) im Skorpion-v3-Look (16.12.2026), Tier-Biss, Sprecher Liam.

Fakten:
- Grubenottern (Klapperschlangen, z. B. Western diamondback) spritzen Gift durch 2 hohle Giftzähne wie durch
  Kanülen ins Gewebe (Kardong 2002, „Colubrid snakes and Duvernoy's venom glands“; Mayo Clinic „Snakebites“).
- Etwa 20-25 % der Grubenotter-Bisse sind „trockene Bisse“ ohne Gift (Gold et al. 2002, NEJM 347:347;
  Kanaan et al. 2015). Im Text: „about 1 in 4“.
- Metalloproteinasen im Gift greifen die Wände kleiner Blutgefäße an: Schwellung, Blutungen ins Gewebe
  (Gutiérrez et al. 2016, Toxins 8:93).
- Das Gift stört die Blutgerinnung (venom-induced consumptive coagulopathy), blaue Flecken und Blutungen
  (Gold et al. 2002; Isbister 2010, Semin Thromb Hemost).
- Gift wird vor allem über die Lymphbahnen aus der Bissstelle abtransportiert (Barnes & Trueta 1941;
  Paniagua et al. 2017, PLoS Negl Trop Dis 11:e0005521).
- Antivenom (CroFab/Anavip) bindet das Gift und neutralisiert es.
- USA: ca. 7.000-8.000 Giftschlangenbisse pro Jahr, ca. 5 Todesfälle (CDC/NIOSH „Venomous Snakes“).
- Erste Hilfe (CDC/NIOSH): Notruf, ruhig und still bleiben; NICHT einschneiden, NICHT aussaugen, kein Abbinden, kein Eis.

Neu (Stil-Log): Knöchel auf sandigem Wüstenpfad mit beißender Klapperschlange (KI), neuer Zoom „fangs“
(2 Bissmarken + Gift-Ringe), riesige Code-Giftzähne stechen von oben in den Querschnitt, gelbes Gift spritzt
aus den Zahnspitzen, Anzeige „1 IN 4 DRY“ (4 Tropfen, einer leer), Enzym-Punkte fressen Löcher in die Gefäßwand,
Gewebe schwillt nach oben, Fibrin-Fäden reißen, lila Bluterguss breitet sich aus, Antivenom-Y-Antikörper
docken an Gift-Teilchen. Zwischenschnitt: Gift kriecht durch die Lymphbahn das Bein hoch zu den Lymphknoten.
Querschnitt anthrazit/karmin mit Säuregelb, Körper tiefes Petrol-Glas mit gelben Lymphbahnen.

Aufruf: python3 video-studio/koerper.py schlangenbiss [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-16-snake-bite-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_VEN = (226, 255, 60)        # Säuregelb: Gift
C_BRUISE = (120, 50, 150)
C_ANTI = (90, 200, 255)       # Antivenom
C_FANG = (246, 244, 232)

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "A Western diamondback on the trail. Strike! What does its venom do to you?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Its 2 hollow fangs inject venom like needles, deep under your skin.", 0.3),
    ("s2", "But about 1 in 4 bites are dry, with no venom at all.", 0.3),
    ("s3", "The venom's enzymes eat at your blood vessel walls, so your ankle swells up.", 0.3),
    ("s4", "It also stops your blood from clotting, so you bruise and bleed inside.", 0.3),
    ("s5", "Then it creeps up your leg through your lymph vessels.", 0.4),
    ("e1", "Antivenom locks onto it. Only about 5 of 7,000 US bites a year turn deadly.", 0.5),
    ("e2", "Tip: call 911, stay still, and never cut it or suck it out.", 0.3),
    ("e3", "Which bite should we zoom into next?", 0.7),
]
STAGES = [
    (1, "FANGS IN", "1 SECOND", C_RED, ["fangs", "dry"]),
    (2, "SWELLING", "MINUTES", C_YEL, ["melt"]),
    (3, "BLEEDING", "HOURS", C_BRUISE, ["clot"]),
    (4, "SPREADING", "HOURS", C_VEN, ["lymph"]),
]
SUBS = {
    "fangs": ("HOLLOW FANGS", "VENOM INJECTED"),
    "dry": ("1 IN 4 BITES", "NO VENOM"),
    "melt": ("ENZYMES EAT", "VESSEL WALLS"),
    "clot": ("NO CLOTTING", "BRUISE + BLEED"),
    "lymph": ("VIA LYMPH", "UP THE LEG"),
}
HP = [("fangs", 82), ("dry", 82), ("melt", 64), ("clot", 50), ("lymph", 40), ("heil", 100)]
LABELS = [
    ("fangs", 0.1, None, (CX + 260, 760), "HOLLOW FANG", "LIKE A NEEDLE"),
    ("fangs", 0.5, None, (CX - 330, 1250), "VENOM", "ENZYMES"),
    ("melt", 0.15, None, (CX + 250, 1180), "VESSEL WALL", "EATEN AWAY"),
    ("melt", 0.55, None, (CX - 330, 560), "SWELLING", "FLUID LEAKS"),
    ("clot", 0.15, None, (CX + 260, 1640), "FIBRIN NET", "TORN APART"),
    ("clot", 0.55, None, (CX - 330, 1640), "BRUISE", "BLOOD LEAKS"),
]
ORDER = ["hook", "zoom", "fangs", "dry", "melt", "clot", "lymph", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What Snake Venom Does Inside Your Ankle",
        "Why A Rattlesnake Bite Swells So Fast (Inside View)",
        "Never Suck Out Snake Venom, Here's Why",
    ],
    "cover_top": "SNAKE BITE",
    "cover_main": "VENOM INSIDE",
    "badge": "1 IN 4 IS DRY",
}
HOOK = {
    "pre": [("A RATTLESNAKE", 110, (255, 255, 255)), ("ON THE TRAIL", 110, C_VEN)],
    "act": "STRIKE!",
    "q": [("WHAT DOES", 96, (255, 255, 255)), ("ITS VENOM", 120, (255, 255, 255)), ("DO TO YOU?", 130, C_VEN)],
}
TIP = ("SNAKE BITE", [("CALL 911", "RIGHT AWAY", C_RED), ("STAY STILL", "KEEP CALM", C_GRN),
                       ("NEVER CUT", "OR SUCK IT OUT", C_YEL)], C_VEN)
ASK = ("WHICH BITE", "SHOULD BE NEXT?")
HEAL_WORD = "ANTIVENOM!"
SP = (540.0, 1060.0)
BASE = (560.0, 1050.0, 1.3)
ZOOM_STYLE = "fangs"
ZOOM_LEVELS = ("X1", "X40", "X250")
ZOOM_COL = C_VEN
KI_BODY = os.path.join(A, "body_ki.png")
# Knöchel -> Wade -> Knie -> Oberschenkel -> Leiste (Lymphknoten) -> Bauch
BODY_START = [(470, 1500), (468, 1380), (470, 1250), (480, 1110), (505, 1040), (540, 900)]
CUT_SEG = "lymph"
CUT_TEXT = ("LYMPH NODES", "VENOM ARRIVES", "SLOW")
CAM_KEYS = [("fangs", (540, 860, 1.0)), ("dry", (540, 880, 1.0)), ("melt", (540, 960, 1.04)),
            ("clot", (540, 1120, 1.04)), ("heil", (540, 950, 1.0)), ("tip", (540, 950, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Strike") - 0.05
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["fangs"] = c - 0.05
    c = put("s1", 3.4)
    V["inject"] = at("s1", "inject") - 0.05
    T["dry"] = c - 0.1
    c = put("s2", 2.8)
    T["melt"] = c - 0.1
    c = put("s3", 3.4)
    V["swell"] = at("s3", "swells") - 0.1
    T["clot"] = c - 0.1
    c = put("s4", 3.2)
    T["lymph"] = c - 0.1
    c = put("s5", 2.8)
    T["heil"] = c - 0.1
    c = put("e1", 3.6)
    T["tip"] = c - 0.1
    c = put("e2", 3.0)
    V["tip_words"] = [at("e2", "call"), at("e2", "stay"), at("e2", "never")]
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
    rng = np.random.default_rng(16)
    G["venom"] = [dict(a=rng.uniform(0, 2 * math.pi), r=rng.uniform(0.15, 1.0), ph=rng.uniform(0, 6),
                       side=int(rng.integers(0, 2)) * 2 - 1) for _ in range(46)]
    G["holes"] = sorted(rng.uniform(120, 960, 7))
    G["leak"] = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0, 6)) for _ in range(40)]
    G["fib"] = [(rng.uniform(260, 820), rng.uniform(1330, 1470), rng.uniform(-0.6, 0.6), rng.uniform(120, 220))
                for _ in range(14)]


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    for k in range(9):                                  # Hitze-Flimmern über dem Sand
        y = 260 + k * 110 + 20 * math.sin(t * 2 + k)
        d.line([(0, y), (W, y + 10 * math.sin(t * 3 + k))], fill=(255, 240, 200, 18), width=14)
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.5))
        sx, sy = SP
        for side in (-1, 1):                            # 2 Bissmarken
            px = sx + side * 34
            d.ellipse([px - 10 * q, sy - 10 * q, px + 10 * q, sy + 10 * q], fill=(150, 10, 20, int(255 * q)))
        if t > tq - 0.1:                                # gelber Gift-Puls
            pq = clamp((t - tq + 0.1) / 0.4)
            rq = (t * 1.5) % 1
            r = 80 + 140 * rq
            d.ellipse([sx - r, sy - r * 0.8, sx + r, sy + r * 0.8], outline=C_VEN + (int(220 * (1 - rq) * pq),), width=7)
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 120 * bp, 90 + 230 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 255, 255, int(255 * (1 - bp))), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.0)))
    return img


# ================================================================ Querschnitt
def fang_depth(t):
    """Wie tief die Giftzähne unter der Hautoberfläche stecken (px); im Heil-Abschnitt schon raus."""
    if t < T["fangs"]:
        return 0.0
    q = ease_in(clamp((t - T["fangs"] - 0.15) / 0.35))
    out = ease(clamp((t - T["fangs"] - 2.6) / 0.6)) if t < T["dry"] else 1.0
    return 560 * q * (1 - out)


def swell(t):
    """Schwellung: Hautoberfläche hebt sich (px)."""
    up = ease(clamp((t - V["swell"]) / 1.2)) if t >= V["swell"] else 0.0
    down = ease(clamp((t - T["heil"] - 0.6) / 2.0)) if t >= T["heil"] else 0.0
    return 110 * up * (1 - down)


def surf_at(x, t):
    s = float(G["surf"][int(clamp(x, 0, W - 1))])
    return s - swell(t) * math.exp(-((x - CX) / 380) ** 2)


def venom_amount(t):
    if t < V["inject"]:
        return 0.0
    a = ease_out(clamp((t - V["inject"]) / 1.6))
    gone = ease(clamp((t - T["heil"] - 0.5) / 1.8)) if t >= T["heil"] else 0.0
    return a * (1 - gone)


def draw_fang(d, x, top, tip, side, a=255):
    """Gebogener hohler Giftzahn von oben, Kanal (dunkle Linie) in der Mitte."""
    n = 14
    left, right, mid = [], [], []
    for i in range(n + 1):
        f = i / n
        y = lerp(top, tip, f)
        cx = x + side * 60 * (f ** 2)
        w = lerp(62, 4, f)
        left.append((cx - w, y))
        right.append((cx + w, y))
        mid.append((cx, y))
    d.polygon(left + right[::-1], fill=C_FANG + (a,))
    d.line(left, fill=(180, 170, 150, a), width=3)
    d.line(mid[:-1], fill=(150, 120, 40, a), width=6)        # Giftkanal


def frame_world(t):
    img = G["tissue"].copy()
    hole_q = ease(clamp((t - T["melt"] - 0.3) / 1.4)) if t >= T["melt"] else 0.0
    heal = ease(clamp((t - T["heil"] - 0.6) / 2.0)) if t >= T["heil"] else 0.0
    hole_q *= (1 - heal)
    for i in range(36):
        xx = (i * 31.7 + 160 * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3))
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # Schwellung: helle Flüssigkeit über der alten Oberfläche
    sw = swell(t)
    if sw > 1:
        pts = [(x, surf_at(x, t)) for x in range(0, W + 1, 20)] + [(x, float(G["surf"][min(x, W - 1)]) + 4) for x in range(W, -1, -20)]
        K.aa_poly(lay, pts, (236, 190, 170, int(200 * clamp(sw / 40))))
        for k in range(18):                             # Flüssigkeits-Tropfen steigen
            f = ((t * 0.5 + k / 18) % 1)
            x = CX - 360 + k * 42
            y = lerp(1000, surf_at(x, t) + 30, f)
            d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(180, 230, 255, int(150 * (1 - f) * clamp(sw / 40))))
    # Löcher in der Gefäßwand (Enzyme), Blut tritt aus
    if hole_q > 0:
        for hx in G["holes"]:
            for yfun, rr in ((PS.plexus_y, 26), (PS.artery_y, 40)):
                hy = float(yfun(hx))
                r = rr * hole_q
                d.ellipse([hx - r, hy - r * 0.8, hx + r, hy + r * 0.8], fill=(40, 8, 12, int(230 * hole_q)))
                d.ellipse([hx - r, hy - r * 0.8, hx + r, hy + r * 0.8], outline=C_VEN + (int(200 * hole_q),), width=4)
        for bx, by, ph in G["leak"]:
            hx = G["holes"][int(abs(bx) * 6.99)]
            f = ((t * 0.4 + ph / 6) % 1)
            x = hx + bx * 90 * f
            y = float(PS.artery_y(hx)) - 30 - 260 * f * by
            d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(220, 40, 60, int(220 * hole_q * (1 - f * 0.5))))
    # Bluterguss (lila Wolke) ab "clot"
    if t >= T["clot"]:
        bq = ease_out(clamp((t - T["clot"] - 0.4) / 2.0)) * (1 - heal)
        for k in range(9):
            ang = k * 0.7
            x = CX + math.cos(ang) * 220 * bq
            y = 1400 + math.sin(ang) * 120 * bq
            d.ellipse([x - 150 * bq, y - 90 * bq, x + 150 * bq, y + 90 * bq], fill=C_BRUISE + (int(130 * bq),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # Fibrin-Fäden: bilden sich kurz, reißen dann (keine Gerinnung)
    if t >= T["clot"]:
        fq = clamp((t - T["clot"]) / 0.5) * (1 - heal)
        rip = ease(clamp((t - T["clot"] - 0.9) / 0.8))
        for (x, y, ang, L) in G["fib"]:
            dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
            gap = 30 * rip
            d.line([(x - dx, y - dy), (x - gap * math.cos(ang), y - gap * math.sin(ang))], fill=(250, 240, 200, int(220 * fq)), width=5)
            d.line([(x + gap * math.cos(ang), y + gap * math.sin(ang)), (x + dx, y + dy)], fill=(250, 240, 200, int(220 * fq)), width=5)
            if rip > 0.2:
                d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=C_VEN + (int(220 * fq),))
    # Gift-Wolke aus den Zahnspitzen
    va = venom_amount(t)
    s0 = float(G["surf"][int(CX)])
    if va > 0:
        for g in G["venom"]:
            fx = CX + g["side"] * 110
            fy = s0 + 520
            spread = 60 + 260 * va + (120 * hole_q)
            x = fx + math.cos(g["a"] + t * 0.3) * spread * g["r"]
            y = fy + math.sin(g["a"] + t * 0.3) * spread * 0.6 * g["r"]
            r = 10 + 4 * math.sin(t * 4 + g["ph"])
            d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (int(230 * va),))
    # Antivenom: blaue Y-Antikörper docken an Gift-Teilchen
    if t >= T["heil"]:
        aq = ease_out(clamp((t - T["heil"]) / 0.8))
        for i, g in enumerate(G["venom"][::2]):
            fx = CX + g["side"] * 110
            spread = 60 + 260 * 1.0
            x1 = fx + math.cos(g["a"] + t * 0.3) * spread * g["r"]
            y1 = s0 + 520 + math.sin(g["a"] + t * 0.3) * spread * 0.6 * g["r"]
            x0, y0 = x1 + 400 * math.cos(i), y1 - 500
            x, y = lerp(x0, x1, aq), lerp(y0, y1 - 22, aq)
            d.line([(x, y), (x, y - 26)], fill=C_ANTI + (255,), width=6)
            d.line([(x, y - 26), (x - 16, y - 44)], fill=C_ANTI + (255,), width=6)
            d.line([(x, y - 26), (x + 16, y - 44)], fill=C_ANTI + (255,), width=6)
    # Giftzähne
    dep = fang_depth(t)
    if dep > 1:
        for side in (-1, 1):
            x = CX + side * 110
            draw_fang(d, x - side * 60, s0 - 330 + dep * 0.1, s0 - 60 + dep, side)
        jaw_y = s0 - 350 + dep * 0.1
        K.aa_poly(lay, oval(CX, jaw_y - 60, 340, 120, 0), (120, 92, 52, 255))     # Oberkiefer
        for k in range(-5, 6):
            d.polygon([(CX + k * 56 - 24, jaw_y + 20), (CX + k * 56, jaw_y - 18), (CX + k * 56 + 24, jaw_y + 20)],
                      fill=(70, 50, 28, 255))
        if t >= V["inject"] and t < T["dry"]:            # Gift spritzt aus den Spitzen
            for side in (-1, 1):
                tx_, ty_ = CX + side * 110, s0 - 60 + dep
                for k in range(6):
                    f = ((t * 2.2 + k / 6) % 1)
                    d.ellipse([tx_ - 12 + side * 30 * f, ty_ + 40 * f - 12, tx_ + 12 + side * 30 * f, ty_ + 40 * f + 12],
                              fill=C_VEN + (int(255 * (1 - f)),))
    elif t >= T["fangs"]:
        for side in (-1, 1):                             # Stichkanäle bleiben
            x = CX + side * 110
            d.line([(x, s0), (x + side * 40, s0 + 470)], fill=(90, 10, 20, 200), width=10)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


def overlay_world(d, t, seg, cam):
    """Anzeige „1 IN 4 DRY“: 4 Tropfen, einer bleibt leer."""
    if seg != "dry":
        return
    a = clamp((t - T["dry"]) / 0.3)
    d.rounded_rectangle([170, 1120, 910, 1330], 28, fill=(18, 18, 22, int(225 * a)), outline=C_VEN + (int(255 * a),), width=4)
    for k in range(4):
        q = ease_out(clamp((t - T["dry"] - 0.2 - k * 0.25) / 0.3))
        x, y = 290 + k * 165, 1200
        dry = (k == 3)
        col = (120, 120, 120) if dry else C_VEN
        pts = [(x, y - 60 * q), (x + 40 * q, y + 10), (x, y + 50 * q), (x - 40 * q, y + 10)]
        if q > 0:
            if dry:
                d.polygon(pts, outline=col + (int(255 * a),))
                d.line(pts + [pts[0]], fill=col + (int(255 * a),), width=5)
            else:
                d.polygon(pts, fill=col + (int(255 * a),))
    tq = clamp((t - T["dry"] - 1.3) / 0.3)
    if tq > 0:
        K.text_stroke(d, (785, 1295), "DRY", font(ANTON, int(46 + 10 * tq)), (255, 255, 255, int(255 * tq)), 5, "mm")
        K.text_stroke(d, (540, 1395), "1 IN 4 BITES: NO VENOM", font(MONO, 40), C_VEN + (int(255 * tq),), 4, "mm")


# ================================================================ Zwischenschnitt: Gift in der Lymphbahn
def frame_cut(t):
    img = G["body"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q("lymph", t)
    path = G["path"]
    hx, hy = path[0]
    nq = ease_out(clamp(q / 0.25))
    for rr, al in ((110, 50), (70, 90), (40, 150)):      # Bissstelle am Knöchel
        r = rr * nq
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=C_VEN + (al,))
    f = 0.82 * ease(clamp((q - 0.1) / 0.7))              # Gift kriecht die Lymphbahn hoch (langsam)
    for k in range(40):
        p = f * k / 40
        x, y = B.path_point(path, p)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=C_VEN + (int(90 + 160 * k / 40),))
    lx, ly = B.path_point(path, 0.8)
    nodes = clamp((q - 0.65) / 0.2)
    for k in range(4):                                   # Lymphknoten in der Leiste glühen
        x, y = lx - 50 + k * 34, ly - 10 + 16 * math.sin(k)
        r = 14 + 6 * math.sin(t * 6 + k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (int(230 * nodes),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


def overlay_cut(d, t):
    q = Q("lymph", t)
    path = G["path"]
    x, y = B.path_point(path, 0.35)
    K.draw_label(d, x, y, x + 220, y - 160, "LYMPH VESSEL", "SLOW ROAD", clamp((q - 0.2) / 0.2))
    lx, ly = B.path_point(path, 0.8)
    if q > 0.62:
        K.draw_label(d, lx, ly, 330, ly - 220, CUT_TEXT[0], CUT_TEXT[1], clamp((q - 0.62) / 0.2))
        s = ease_out(clamp((q - 0.7) / 0.12))
        if s > 0:
            K.text_stroke(d, (lx + 210, ly - 90), "STAY STILL!", font(ANTON, int(60 + 30 * s)), C_VEN + (255,), 8, "mm",
                          sc=(20, 30, 10))


def dyn_anchor(l1, t):
    s0 = float(G["surf"][int(CX)])
    if l1 == "HOLLOW FANG":
        return (CX + 110, s0 - 120 + fang_depth(t) * 0.5)
    if l1 == "VENOM":
        return (CX - 110, s0 + 520)
    if l1 == "VESSEL WALL":
        hx = G["holes"][4]
        return (hx, float(PS.artery_y(hx)))
    if l1 == "SWELLING":
        return (CX - 160, surf_at(CX - 160, t) + 20)
    if l1 == "FIBRIN NET":
        x, y, *_ = G["fib"][0]
        return (x, y)
    if l1 == "BRUISE":
        return (CX - 120, 1420)
    return (CX, 800)


def shakes():
    return ((V["slice"], 30), (V["inject"], 14), (V["swell"] + 0.3, 12))


def flashes():
    return ((V["slice"], 0.9, False), (T["fangs"], 0.5, True), (T["melt"], 0.4, True),
            (T["lymph"], 0.5, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "wind", 0.4), (max(0.0, ts - 0.5), "wiggle", 0.5), (max(0.0, ts - 0.15), "whoosh", 0.6),
          (ts, "hit", 0.9), (ts + 0.05, "squish", 0.6), (tq + 0.1, "bubble", 0.5)]
    ev += [(S["fangs"], "glitch", 0.5), (S["fangs"] + 0.4, "stretch", 0.7), (S["fangs"] + 0.5, "hit", 0.7)]
    ev += [(V["inject"] + k * 0.25, "bubble", 0.55) for k in range(5)]
    ev += [(S["dry"] + 0.2 + k * 0.25, "pop", 0.5) for k in range(4)]
    ev += [(S["dry"] + 1.3, "zap", 0.45)]
    ev += [(S["melt"], "glitch", 0.4), (S["melt"] + 0.4, "squish", 0.6), (S["melt"] + 0.9, "bubble", 0.5),
           (S["melt"] + 1.4, "squish", 0.5), (V["swell"], "rise", 0.6)]
    ev += [(S["clot"] + 0.2, "stretch", 0.5), (S["clot"] + 0.9, "creak", 0.5), (S["clot"] + 1.1, "hit", 0.5),
           (S["clot"] + 1.6, "squish", 0.45)]
    c = S["lymph"]
    ev += [(c, "glitch", 0.5), (c + 0.1, "bubble", 0.5)]
    ev += [(c + D["lymph"] * x, "tick", 0.45) for x in (0.2, 0.35, 0.5, 0.65)]
    ev += [(c + D["lymph"] * 0.7, "zap", 0.5), (c + D["lymph"] * 0.75, "pop", 0.6)]
    ev += [(S["heil"] + 0.2, "whoosh", 0.6)] + [(S["heil"] + 0.4 + k * 0.15, "pop", 0.4) for k in range(6)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    ev += [(S["ask"] + D["ask"] * 0.65, "sparkle", 0.45), (S["ask"] + D["ask"] * 0.85, "pop", 0.4)]
    return ev


def cover_time():
    return seg_end("fangs") - 0.4


COVER_FOCUS = (540, 760, 1.3)


def cover_inset():
    img = frame_scene(V["slice"] + 0.8)
    return img.crop((int(SP[0] - 240), int(SP[1] - 240), int(SP[0] + 240), int(SP[1] + 240)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
