"""Blutegel-Biss im Skorpion-v3-Look (18.12.2026), Tier-Biss, Sprecher Liam.

Fakten:
- Der Medizinische Blutegel (Hirudo medicinalis) saugt sich mit dem vorderen Saugnapf fest. Im Mund sitzen
  3 Kiefer mit je etwa 100 Zähnchen; sie sägen einen Y-förmigen Schnitt („Mercedes-Stern“) in die Haut
  (Whitaker et al. 2004, Br J Oral Maxillofac Surg 42:133 „Historical article: Hirudo medicinalis“; Britannica „Leech“).
- Im Speichel sind betäubende Stoffe, darum merkt man den Biss oft nicht (Whitaker et al. 2004; Healthdirect „Leech bites“).
- Ein Egel trinkt in etwa 20-45 Minuten bis zum 10-fachen seines Körpergewichts an Blut (Whitaker et al. 2004;
  Abdualkader et al. 2013, Altern Med Rev / „Leech therapeutic applications“, Indian J Pharm Sci 75:127).
- Hirudin im Speichel hemmt das Thrombin, das Blut gerinnt nicht; die Bisswunde kann bis zu 10 Stunden
  nachbluten (Whitaker et al. 2004; Abdualkader et al. 2013).
- Entfernen: mit dem Fingernagel den Saugnapf seitlich lösen; nicht abreißen, kein Salz, kein Feuer, sonst kann
  der Egel Mageninhalt in die Wunde abgeben (Healthdirect „Leech bites“; Wilderness Medical Society).
- Chirurgen setzen Egel ein, um angenähte Finger/Ohren zu retten (FDA-Zulassung 2004).

Neu (Stil-Log): Unterschenkel im flachen Seewasser mit Schilf (KI), Code-Egel kriecht als Spannerraupe aus dem
Wasser das Bein hoch, neuer Zoom „jaws3“ (3 Kiefer im Y + Zahnreihen), Querschnitt: Egel liegt als Bogen auf der
Haut (2 Saugnäpfe), Kiefer sägen rein, Blut strömt in den Egel, der Egel schwillt an und wird dunkelrot, fällt ab,
Hirudin-Teilchen zerschneiden Fibrin-Fäden, Blut quillt weiter aus dem Y. Zwischenschnitt: nasse Haut von oben
(KI), Saugnapf mit 3 sägenden Kiefern, Y-Schnitt wächst, blaue Betäubungs-Ringe. Querschnitt oliv/pflaume.

Aufruf: python3 video-studio/koerper.py blutegel [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, oval, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-18-leech-bite-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_LE = (58, 52, 30)           # Egel oliv-braun
C_LE2 = (34, 30, 18)
C_STR = (214, 120, 40)        # orange Längsstreifen
C_BLD = (190, 16, 30)
C_PLUM = (190, 90, 200)       # Hirudin / Akzent
C_NUMB = (110, 200, 255)

SPEED = {"hook": 1.1, "s4": 1.1, "e2": 1.1}
VOICE = [
    ("hook", "A leech, about 5 centimeters long, grabs your leg. Bite! Why won't it stop bleeding?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Its sucker grabs your skin. Then 3 tiny jaws saw through it, with about 100 teeth each.", 0.15),
    ("s2", "From above, the cut looks like the letter Y. And its spit numbs the spot. You often don't feel a thing.", 0.15),
    ("s3", "Then it drinks up to 10 times its own weight in blood, in about 30 minutes.", 0.15),
    ("s4", "Its spit also has hirudin, which stops clotting. So the bite can bleed for up to 10 hours.", 0.2),
    ("e1", "Then a clot finally forms, and the little Y heals.", 0.15),
    ("e2", "Tip: slide a fingernail under the sucker to pop it off. Never pull it, burn it or salt it.", 0.2),
    ("e3", "Which bite should we zoom into next?", 0.35),
]
STAGES = [
    (1, "JAWS SAW IN", "SECONDS", C_RED, ["latch"]),
    (2, "Y-SHAPED CUT", "SECONDS", C_YEL, ["ycut"]),
    (3, "DRINKING", "30 MINUTES", C_PLUM, ["drink"]),
    (4, "STILL BLEEDING", "10 HOURS", C_RED, ["bleed"]),
]
SUBS = {
    "latch": ("SUCKER GRABS", "3 JAWS SAW"),
    "ycut": ("Y-SHAPED CUT", "SPIT NUMBS IT"),
    "drink": ("UP TO 10X", "ITS WEIGHT"),
    "bleed": ("HIRUDIN", "NO CLOTTING"),
}
HP = [("latch", 88), ("ycut", 82), ("drink", 60), ("bleed", 48), ("heil", 100)]
LABELS = [
    ("latch", 0.1, None, (CX - 330, 720), "SUCKER", "HOLDS ON"),
    ("latch", 0.55, None, (CX + 220, 1180), "3 JAWS", "100 TEETH EACH"),
    ("drink", 0.15, None, (CX - 330, 1560), "BLOOD", "FLOWS UP"),
    ("drink", 0.5, None, (CX + 200, 720), "LEECH", "SWELLS UP"),
    ("bleed", 0.25, None, (CX + 220, 1200), "HIRUDIN", "BLOCKS CLOTS"),
    ("bleed", 0.6, None, (CX - 330, 720), "STILL", "BLEEDING"),
]
ORDER = ["hook", "zoom", "latch", "ycut", "drink", "bleed", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why A Leech Bite Won't Stop Bleeding",
        "What A Leech Does Inside Your Skin",
        "Never Pull Off A Leech, Here's Why",
    ],
    "cover_top": "LEECH BITE",
    "cover_main": "WHY IT BLEEDS",
    "badge": "UP TO 10 HOURS",
}
HOOK = {
    "pre": [("A LEECH", 120, (255, 255, 255)), ("ON YOUR LEG", 110, C_RED)],
    "act": "BITE!",
    "q": [("WHY WON'T", 100, (255, 255, 255)), ("IT STOP", 120, (255, 255, 255)), ("BLEEDING?", 130, C_RED)],
}
TIP = ("LEECH ON YOU", [("FINGERNAIL", "UNDER THE SUCKER", C_GRN), ("NEVER PULL", "NO SALT, NO FIRE", C_RED),
                        ("WASH + PRESS", "CLEAN CLOTH", C_CYA)], C_PLUM)
ASK = ("WHICH BITE", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (552.0, 1000.0)
BASE = (552.0, 1000.0, 1.3)
ZOOM_STYLE = "jaws3"
ZOOM_LEVELS = ("X1", "X40", "X200")
ZOOM_COL = C_PLUM
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(470, 1500), (468, 1380), (470, 1250), (480, 1110), (505, 1040), (540, 900)]
CUT_SEG = "ycut"
CUT_TEXT = ("Y-SHAPED CUT", "3 JAWS", "NUMB")
CAM_KEYS = [("latch", (540, 760, 1.0)), ("drink", (540, 820, 1.02)), ("bleed", (540, 860, 1.04)),
            ("heil", (540, 950, 1.0)), ("tip", (540, 950, 1.0))]

FRONT = CX - 150              # vorderer Saugnapf (Biss)
REAR = CX + 330               # hinterer Saugnapf


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Bite") - 0.05
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["latch"] = c - 0.05
    c = put("s1", 3.8)
    V["saw"] = at("s1", "Then") - 0.05
    T["ycut"] = c - 0.1
    c = put("s2", 4.2)
    V["numb"] = at("s2", "And") - 0.05
    T["drink"] = c - 0.1
    c = put("s3", 3.2)
    T["bleed"] = c - 0.1
    c = put("s4", 4.2)
    V["bleed10"] = at("s4", "So") - 0.05
    T["heil"] = c - 0.1
    c = put("e1", 2.2)
    T["tip"] = c - 0.1
    c = put("e2", 3.2)
    V["tip_words"] = [at("e2", "slide"), at("e2", "Never"), at("e2", "Never") + 0.9]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    G["skin"] = Image.open(os.path.join(A, "skin_ki.png")).convert("RGBA").resize((W, H))
    xs = np.arange(W)
    G["surf"] = np.array([float(PS.surf(x)) for x in xs], np.float32)
    rng = np.random.default_rng(18)
    G["hir"] = [dict(a=rng.uniform(0, 2 * math.pi), r=rng.uniform(0.2, 1.0), ph=rng.uniform(0, 6)) for _ in range(30)]
    G["fib"] = [(rng.uniform(-160, 160), rng.uniform(40, 260), rng.uniform(0, math.pi), rng.uniform(0, 1)) for _ in range(14)]
    G["drops"] = [rng.uniform(0, 1) for _ in range(10)]


def s0():
    return float(G["surf"][int(FRONT)])


def cut_pt():
    return FRONT, s0() + 70


# ================================================================ Egel zeichnen
def leech_shape(pts, width, swell=0.0):
    """Liste von Kreisen entlang eines Pfads: (x, y, r)."""
    n = len(pts)
    out = []
    for i, (x, y) in enumerate(pts):
        u = i / max(1, n - 1)
        r = width * (0.55 + 0.45 * math.sin(math.pi * (0.15 + 0.75 * u))) * (1 + 0.8 * swell * math.sin(math.pi * u))
        out.append((x, y, r))
    return out


def draw_leech(lay, d, circles, a=255, red=0.0, stripes=True):
    body = lerpc(C_LE, (110, 20, 30), red)
    dark = lerpc(C_LE2, (70, 10, 18), red)
    for (x, y, r) in circles:
        d.ellipse([x - r - 4, y - r - 4, x + r + 4, y + r + 4], fill=dark + (a,))
    for (x, y, r) in circles:
        d.ellipse([x - r, y - r, x + r, y + r], fill=body + (a,))
    if stripes:
        for side in (-0.45, 0.45):
            pts = []
            for i in range(1, len(circles) - 1):
                x0, y0, _ = circles[i - 1]
                x1, y1, r = circles[i + 1]
                nx, ny = -(y1 - y0), (x1 - x0)
                L = math.hypot(nx, ny) or 1
                x, y, r = circles[i]
                pts.append((x + nx / L * r * side, y + ny / L * r * side))
            if len(pts) > 1:
                d.line(pts, fill=lerpc(C_STR, (230, 90, 70), red) + (int(a * 0.85),), width=6, joint="curve")
    for i in range(2, len(circles) - 2, 2):            # Ringe (Segmente)
        x, y, r = circles[i]
        d.arc([x - r, y - r, x + r, y + r], 200, 340, fill=dark + (int(a * 0.5),), width=3)


def crawl_path(t, x0, y_head, length, vertical=True, sc=1.0):
    """Spannerraupe: Körper staucht und streckt sich."""
    k = 0.75 + 0.25 * math.sin(t * 5)
    L = length * k
    hump = (1 - k) * 160 * sc
    pts = []
    for i in range(16):
        u = i / 15
        if vertical:
            pts.append((x0 + hump * math.sin(math.pi * u), y_head + u * L))
        else:
            pts.append((x0 + u * L, y_head - hump * math.sin(math.pi * u)))
    return pts


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    sx, sy = SP
    if not healed:
        arr = ease_out(clamp(t / max(0.5, ts - 0.2)))
        yh = lerp(1480, sy, arr)                         # Egel kriecht aus dem Wasser hoch
        pts = crawl_path(t if t < ts else ts, sx - 10, yh, 230, True)
        if t >= ts:                                      # festgesaugt: Kopf unten an SP, liegt still
            pts = [(sx - 10 + 14 * math.sin(i * 0.4 + t * 2) * 0.3, sy + i * 15) for i in range(16)]
        draw_leech(lay, d, leech_shape(pts, 26), 250, 0.3 * clamp((t - tq) / 2.0) if t > tq else 0.0)
    if not healed and t >= tq - 0.2:                     # Blut-Rinnsal läuft nach unten
        q = clamp((t - tq + 0.2) / 2.2)
        y1 = sy + 40 + 420 * q
        d.line([(sx + 30, sy + 10), (sx + 36, (sy + y1) / 2), (sx + 28, y1)], fill=C_BLD + (235,), width=12, joint="curve")
        d.ellipse([sx + 16, y1 - 12, sx + 42, y1 + 16], fill=C_BLD + (235,))
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 40 + 120 * bp, 90 + 230 * bp
            d.line([(sx + math.cos(ang) * r0, sy + math.sin(ang) * r0),
                    (sx + math.cos(ang) * r1, sy + math.sin(ang) * r1)], fill=(255, 255, 255, int(255 * (1 - bp))), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


# ================================================================ Querschnitt
def leech_on(t):
    if t < T["latch"] or t >= T["bleed"] + 0.9:
        return 0.0
    a = ease_out(clamp((t - T["latch"]) / 0.4))
    off = ease_in(clamp((t - T["bleed"]) / 0.9))
    return a * (1 - off)


def jaw_q(t):
    return ease_out(clamp((t - V["saw"]) / 0.8)) if t >= V.get("saw", 1e9) else 0.0


def swell_q(t):
    if t < T["drink"]:
        return 0.0
    return ease(clamp((t - T["drink"] - 0.3) / max(1.0, (T["bleed"] - T["drink"]) - 0.6)))


def bleed_q(t):
    if t < T["bleed"]:
        return 0.0
    q = ease_out(clamp((t - T["bleed"] - 0.3) / 0.8))
    heal = ease(clamp((t - T["heil"] - 0.3) / 1.8)) if t >= T["heil"] else 0.0
    return q * (1 - heal)


def frame_world(t):
    img = G["tissue"].copy()
    for i in range(34):
        xx = (i * 31.7 + 150 * t + (i % 3) * 7) % (W + 80) - 40
        K.paste_c(img, K.rbc(10, i), xx, float(PS.plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3))
    for i in range(28):
        xx = W + 40 - ((i * 37.3 + 220 * t) % (W + 80))
        K.paste_c(img, K.rbc(13, i + 3), xx, float(PS.artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cx, cy = cut_pt()
    jq = jaw_q(t)
    sq = swell_q(t)
    bq = bleed_q(t)
    heal = ease(clamp((t - T["heil"] - 0.3) / 1.8)) if t >= T["heil"] else 0.0
    # Schnitt: Keil in die Haut (Y im Querschnitt als Kerbe)
    cut = max(jq, 1.0 if t >= T["drink"] else 0.0) * (1 - heal)
    if cut > 0:
        dep = 110 * cut
        K.aa_poly(lay, [(cx - 34, s0() - 2), (cx + 34, s0() - 2), (cx + 8, s0() + dep), (cx - 8, s0() + dep)], (120, 8, 20, 240))
    # Blut strömt aus dem Kapillarnetz zur Wunde (drink: in den Egel; bleed: nach oben raus)
    flow = 1.0 if (T["drink"] <= t < T["bleed"] + 0.6) else 0.0
    if bq > 0:
        flow = bq
    if flow > 0:
        py = float(PS.plexus_y(cx))
        path = [(cx - 220, py + 10), (cx - 110, py - 40), (cx - 20, cy + 120), (cx, cy + 20), (cx, s0() - 30)]
        path2 = [(cx + 230, py + 20), (cx + 120, py - 30), (cx + 20, cy + 120), (cx, cy + 20), (cx, s0() - 30)]
        for pth in (path, path2):
            d.line(pth, fill=(150, 10, 25, int(150 * flow)), width=14, joint="curve")
            for k in range(6):
                f = ((t * 1.4 + k / 6) % 1)
                x, y = B.path_point(pth, f)
                d.ellipse([x - 12, y - 9, x + 12, y + 9], fill=(220, 30, 45, int(255 * flow)))
    # Nachbluten: Blut quillt aus dem Schnitt und läuft über die Haut
    if bq > 0:
        for i, ph in enumerate(G["drops"]):
            f = ((t * 0.5 + ph) % 1)
            side = -1 if i % 2 else 1
            x = cx + side * (20 + 300 * f)
            y = float(G["surf"][int(clamp(x, 0, W - 1))]) - 16 + 6 * math.sin(f * 9)
            r = 18 * (1 - 0.5 * f)
            d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=C_BLD + (int(240 * bq),))
        d.ellipse([cx - 46, s0() - 40, cx + 46, s0() + 10], fill=C_BLD + (int(250 * bq),))
        # Hirudin (lila) zerschneidet die gelben Fibrin-Fäden
        for (dx, dy, ang, ph) in G["fib"]:
            x, y = cx + dx, s0() + dy
            life = ((t * 0.7 + ph) % 1)
            L = 70 * (1 - life)
            d.line([(x - L * math.cos(ang), y - L * math.sin(ang)), (x + L * math.cos(ang), y + L * math.sin(ang))],
                   fill=(255, 220, 90, int(230 * bq * (1 - life))), width=6)
        for g in G["hir"]:
            sp = 60 + 220 * g["r"]
            x = cx + math.cos(g["a"] + t * 0.6) * sp
            y = s0() + 140 + math.sin(g["a"] + t * 0.6) * sp * 0.5
            r = 9 + 3 * math.sin(t * 6 + g["ph"])
            d.ellipse([x - r, y - r, x + r, y + r], fill=C_PLUM + (int(235 * bq),))
    # Heilung: Fibrin-Netz (Gerinnsel) verschließt den Schnitt
    if heal > 0 and t < T["tip"] + 0.5:
        for k in range(8):
            ang = k * 0.4
            d.line([(cx - 50 * math.cos(ang), s0() + 30 - 50 * math.sin(ang)), (cx + 50 * math.cos(ang), s0() + 30 + 50 * math.sin(ang))],
                   fill=(255, 220, 90, int(220 * heal * (1 - clamp((t - T["heil"] - 2.2) / 1.0)))), width=5)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.9)))
    # Egel: Bogen über der Haut zwischen 2 Saugnäpfen
    lq = leech_on(t)
    if lq > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        lift = 0.0
        if t >= T["bleed"]:
            lift = ease_in(clamp((t - T["bleed"]) / 0.9))
        arch = 120 + 50 * sq + 8 * math.sin(t * 3)
        pts = []
        for i in range(22):
            u = i / 21
            x = lerp(FRONT, REAR, u)
            y = s0() - 26 - arch * math.sin(math.pi * u) ** 0.8 - 500 * lift
            pts.append((x, y))
        circ = leech_shape(pts, 58, sq)
        draw_leech(lay, d, circ, int(255 * lq), 0.85 * sq)
        for (x, r) in ((FRONT, 52), (REAR, 46)):          # Saugnäpfe
            y = s0() - 18 - 500 * lift
            d.ellipse([x - r, y - 22, x + r, y + 22], fill=lerpc(C_LE2, (80, 12, 20), sq) + (int(255 * lq),))
        if jq > 0 and lift < 0.1:                         # 3 Kiefer mit Zähnchen sägen nach unten
            for k, dx in enumerate((-28, 0, 28)):
                ph = math.sin(t * 22 + k * 2) * 8
                jx, jy = FRONT + dx + ph, s0() + 10 + 50 * jq
                d.pieslice([jx - 22, jy - 26, jx + 22, jy + 18], 0, 180, fill=(245, 236, 220, int(255 * lq)))
                for z in range(5):
                    zx = jx - 18 + z * 9
                    d.polygon([(zx, jy + 16), (zx + 4, jy + 26), (zx + 8, jy + 16)], fill=(255, 255, 255, int(255 * lq)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.7)))
    return img


# ================================================================ Zwischenschnitt: Saugnapf von oben, Y-Schnitt
def frame_cut(t):
    img = G["skin"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q(CUT_SEG, t)
    cx, cy = 540, 1000
    g = ease_out(clamp((q - 0.05) / 0.45))
    nq = ease_out(clamp((t - V["numb"]) / 1.2)) if t >= V.get("numb", 1e9) else 0.0
    lift = ease(clamp((q - 0.45) / 0.2))
    for k in range(3):                                   # Y-Schnitt wächst
        ang = -math.pi / 2 + k * 2 * math.pi / 3
        L = 150 * g
        d.line([(cx, cy), (cx + L * math.cos(ang), cy + L * math.sin(ang))], fill=(150, 10, 25, 255), width=22)
        d.line([(cx, cy), (cx + L * math.cos(ang), cy + L * math.sin(ang))], fill=(220, 40, 50, 255), width=8)
    if nq > 0:                                           # blaue Betäubungs-Ringe
        for k in range(3):
            rq = ((t * 0.9 + k / 3) % 1)
            r = 120 + 300 * rq
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=C_NUMB + (int(200 * (1 - rq) * nq),), width=10)
        for rr, al in ((340, 40), (240, 60)):
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=C_NUMB + (int(al * nq),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.4)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = int(255 * (1 - lift * 0.75))
    R = 250
    d.ellipse([cx - R - 30, cy - R - 30, cx + R + 30, cy + R + 30], outline=C_LE2 + (a,), width=46)   # Saugnapf-Rand
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=C_STR + (int(a * 0.6),), width=6)
    for k in range(3):                                   # 3 Kiefer sägen hin und her
        ang = -math.pi / 2 + k * 2 * math.pi / 3
        wob = 0.12 * math.sin(t * 20 + k * 2) * (1 - lift)
        jx, jy = cx + 150 * math.cos(ang), cy + 150 * math.sin(ang)
        a0 = math.degrees(ang + wob) - 90
        box = [jx - 56, jy - 56, jx + 56, jy + 56]
        d.pieslice(box, a0, a0 + 180, fill=(240, 230, 210, a))
        for z in range(9):
            za = math.radians(a0 + 10 + z * 20)
            zx, zy = jx + 56 * math.cos(za), jy + 56 * math.sin(za)
            d.ellipse([zx - 6, zy - 6, zx + 6, zy + 6], fill=(255, 255, 255, a))
    if lift > 0:                                         # Saugnapf hebt ab: Y-Schnitt liegt frei
        for k in range(3):
            ang = -math.pi / 2 + k * 2 * math.pi / 3
            L = 150 * g
            d.line([(cx, cy), (cx + L * math.cos(ang), cy + L * math.sin(ang))], fill=(150, 10, 25, int(255 * lift)), width=24)
            d.line([(cx, cy), (cx + L * math.cos(ang), cy + L * math.sin(ang))], fill=(225, 40, 50, int(255 * lift)), width=9)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def overlay_cut(d, t):
    q = Q(CUT_SEG, t)
    K.draw_label(d, 540 + 80, 1000 - 80, 820, 620, "3 JAWS", "SAW BACK + FORTH", clamp((q - 0.05) / 0.2))
    if q > 0.35:
        K.draw_label(d, 540, 1000 + 150, 250, 1260, "Y-SHAPED", "CUT", clamp((q - 0.35) / 0.2))
    if t >= V.get("numb", 1e9):
        s = ease_out(clamp((t - V["numb"] - 0.3) / 0.3))
        K.text_stroke(d, (540, 1650), "YOU DON'T FEEL IT!", font(ANTON, int(58 + 24 * s)), C_NUMB + (255,), 8, "mm",
                      sc=(10, 20, 40))


def dyn_anchor(l1, t):
    cx, cy = cut_pt()
    if l1 == "SUCKER":
        return (FRONT - 30, s0() - 20)
    if l1 == "3 JAWS":
        return (FRONT + 20, s0() + 50)
    if l1 == "BLOOD":
        return B.path_point([(cx - 220, float(PS.plexus_y(cx)) + 10), (cx - 110, float(PS.plexus_y(cx)) - 40), (cx - 20, cy + 120)], (t * 1.4) % 1)
    if l1 == "LEECH":
        return (CX + 100, s0() - 200 - 60 * swell_q(t))
    if l1 == "HIRUDIN":
        g = G["hir"][2]
        sp = 60 + 220 * g["r"]
        return (cx + math.cos(g["a"] + t * 0.6) * sp, s0() + 140 + math.sin(g["a"] + t * 0.6) * sp * 0.5)
    if l1 == "STILL":
        return (cx, s0() - 20)
    return (CX, 800)


def shakes():
    return ((V["slice"], 30), (V["saw"], 14), (T["bleed"] + 0.2, 12))


def flashes():
    return ((V["slice"], 0.9, False), (T["latch"], 0.5, True), (T["drink"], 0.5, True),
            (T["bleed"], 0.4, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "wind", 0.35), (0.2, "squish", 0.35), (0.9, "squish", 0.35), (max(0.0, ts - 0.15), "whoosh", 0.6),
          (ts, "hit", 0.9), (ts + 0.05, "squish", 0.7), (tq + 0.1, "drip", 0.6), (tq + 0.9, "drip", 0.5)]
    ev += [(S["latch"], "glitch", 0.5), (S["latch"] + 0.3, "squish", 0.7)]
    ev += [(V["saw"] + k * 0.22, "slice", 0.45) for k in range(5)]
    c = S["ycut"]
    ev += [(c, "glitch", 0.5)] + [(c + D["ycut"] * (0.08 + 0.1 * k), "slice", 0.5) for k in range(4)]
    ev += [(V["numb"], "sparkle", 0.5), (V["numb"] + 0.4, "wind", 0.4)]
    ev += [(S["drink"], "gulp", 0.6), (S["drink"] + 0.8, "gulp", 0.5), (S["drink"] + 1.6, "gulp", 0.5),
           (S["drink"] + 1.0, "rise", 0.5), (S["drink"] + 2.4, "bubble", 0.5)]
    ev += [(S["bleed"], "whoosh", 0.6), (S["bleed"] + 0.4, "drip", 0.6), (V["bleed10"], "drip", 0.6),
           (V["bleed10"] + 0.6, "drip", 0.5), (S["bleed"] + 1.0, "zap", 0.4)]
    ev += [(S["heil"] + 0.2, "whoosh", 0.6)] + [(S["heil"] + 0.4 + k * 0.15, "sparkle", 0.35) for k in range(4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    ev += [(S["ask"] + D["ask"] * 0.65, "sparkle", 0.45), (S["ask"] + D["ask"] * 0.85, "pop", 0.4)]
    return ev


def cover_time():
    return T["drink"] + 2.0


COVER_FOCUS = (540, 560, 1.3)


def cover_inset():
    img = frame_scene(V["question"] + 1.5)
    return img.crop((int(SP[0] - 240), int(SP[1] - 200), int(SP[0] + 240), int(SP[1] + 280)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
