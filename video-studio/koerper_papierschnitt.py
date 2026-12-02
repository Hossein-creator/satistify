"""Testvideo: Was in deinem Finger nach einem Papierschnitt passiert (Format „Koerper von innen“)."""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, FPS, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import render as R

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-02-test-papercut-en")
BUILD = os.path.join(OUT_DIR, ".build")

# Szenen: (Name, Sprechtext, Mindestdauer)
SEGS = [  # (Name, Schritt-Text unten – ganz einfach, ohne Sprecher verstaendlich, Dauer s)
    ("hook", "", 2.8),
    ("tief", "THE CUT IS ONLY 1 MM DEEP", 2.3),
    ("nerv", "NERVES SCREAM: OUCH!", 2.5),
    ("blut", "A VESSEL TEARS. BLOOD FLOWS IN", 2.8),
    ("plaett", "PLATELETS PLUG THE HOLE", 2.8),
    ("fibrin", "A NET TRAPS THE BLOOD", 2.6),
    ("schorf", "THE TOP DRIES INTO A SCAB", 2.5),
    ("fress", "IMMUNE CELLS EAT BACTERIA", 3.2),
    ("neu", "NEW SKIN GROWS BACK", 2.8),
    ("heil", "THE SCAB FALLS OFF. HEALED!", 2.8),
    ("outro", "", 3.0),
]

CX = 540.0
YBOT = 1056.0           # Schnitt reicht bis in die Kapillare (Plexus bei ~1035)
HALF = 50.0
G = {}                  # globale Daten (vor dem Fork berechnet)


# ================================================================ statische Bilder
def surf(x):
    return 640 + 6 * np.sin(np.asarray(x, np.float32) / 90) + 3 * np.sin(np.asarray(x, np.float32) / 37 + 1)


def basal(x):
    return 905 + 26 * np.sin(2 * np.pi * np.asarray(x, np.float32) / 96 + 0.5)


def plexus_y(x):
    return 1035 + 10 * np.sin(np.asarray(x, np.float32) / 120)


def artery_y(x):
    return 1395 + 14 * np.sin(np.asarray(x, np.float32) / 170 + 2)


def build_tissue():
    rng = np.random.default_rng(7)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    x = np.arange(W, dtype=np.float32)
    S = surf(x)[None, :]
    B = basal(x)[None, :]
    U = (1500 + 18 * np.sin(x / 150))[None, :]
    n1 = K.vnoise(W, H, 70, 1)
    n2 = K.vnoise(W, H, 10, 2, 3)
    img = K.grid_bg()

    # Hornschicht
    sc = np.zeros((H, W, 3), np.float32) + (238, 208, 182)
    flake = 0.5 + 0.5 * np.sin((ys - S) * 0.85 + n1 * 9)
    sc *= (1 - 0.13 * smooth(0.75, 0.95, flake))[..., None]
    sc *= (0.94 + 0.12 * n2)[..., None]

    # Oberhaut (Zellen)
    pts = []
    for row in range(14):
        yy = 680 + row * 20 + row * row * 0.75
        sp = 30 - row * 0.4
        for col in range(int(W / sp) + 2):
            pts.append((col * sp + rng.uniform(-8, 8) + (row % 2) * sp / 2, yy + rng.uniform(-6, 6)))
    y0, y1 = 600, 980
    d1, d2, idx = K.voronoi(W, y1 - y0, [(px, py - y0) for px, py in pts])
    tone = rng.uniform(0.93, 1.06, len(pts)).astype(np.float32)[idx]
    yy = ys[y0:y1]
    depth = np.clip((yy - S) / (B - S), 0, 1)
    top_c, bot_c = np.array((240, 172, 165), np.float32), np.array((204, 112, 132), np.float32)
    ep = (top_c + (bot_c - top_c) * depth[..., None]) * tone[..., None]
    ep *= (1 + 0.12 * np.clip(1 - d1 / 16, 0, 1))[..., None]
    border = smooth(2.6, 0.8, d2 - d1)
    ep = ep * (1 - border[..., None]) + np.array((160, 82, 100), np.float32) * border[..., None]
    nuc = smooth(7.5, 5.5, d1)
    nuc_c = np.array((122, 58, 108), np.float32) * (1 + 0.25 * np.clip(1 - d1 / 6, 0, 1))[..., None]
    ep = ep * (1 - nuc[..., None]) + nuc_c * nuc[..., None]
    ep_full = np.zeros((H, W, 3), np.float32)
    ep_full[y0:y1] = ep

    # Lederhaut mit Kollagenfasern
    dz = np.clip((ys - B) / 500, 0, 1)
    de = np.array((230, 146, 146), np.float32) * (1 - dz[..., None]) + np.array((198, 108, 118), np.float32) * dz[..., None]
    fib = 0.5 + 0.5 * np.sin(ys / 6.5 + n1 * 16 + xs / 160)
    de += 24 * smooth(0.78, 0.97, fib)[..., None]
    fib2 = 0.5 + 0.5 * np.sin(ys / 3.2 + n1 * 22 - xs / 90)
    de -= 14 * smooth(0.85, 1.0, fib2)[..., None]
    de *= (0.95 + 0.1 * n2)[..., None]

    # Unterhaut: Fettzellen
    fp = []
    for row in range(8):
        for col in range(14):
            fp.append((col * 80 + rng.uniform(-22, 22) + (row % 2) * 40, 1480 + row * 62 + rng.uniform(-15, 15)))
    f0 = 1450
    fd1, fd2, fidx = K.voronoi(W, H - f0, [(px, py - f0) for px, py in fp])
    ft = rng.uniform(0.95, 1.05, len(fp)).astype(np.float32)[fidx]
    fat = (np.array((246, 210, 136), np.float32) + 34 * np.clip(1 - fd1 / 40, 0, 1)[..., None]) * ft[..., None]
    sep = smooth(6, 2, fd2 - fd1)
    fat = fat * (1 - sep[..., None]) + np.array((206, 128, 112), np.float32) * sep[..., None]
    fat_full = np.zeros((H, W, 3), np.float32)
    fat_full[f0:] = fat

    def band(a, b):  # weicher Uebergang
        return np.clip((ys - a) / 2 + 0.5, 0, 1) * np.clip((b - ys) / 2 + 0.5, 0, 1)

    m_sc = band(S, S + 36)
    m_ep = band(S + 36, B)
    m_de = band(B, U)
    m_ft = np.clip((ys - U) / 2 + 0.5, 0, 1)
    m_bg = 1 - np.clip((ys - S) / 1.5 + 0.5, 0, 1)
    out = img * m_bg[..., None] + sc * m_sc[..., None] + ep_full * m_ep[..., None] + de * m_de[..., None] + fat_full * m_ft[..., None]
    bm = smooth(2.5, 0.5, np.abs(ys - B))
    out = out * (1 - 0.35 * bm[..., None])
    # Schatten unter der Oberflaeche (Tiefe)
    out *= (1 - 0.12 * np.clip((ys - S) / 1300, 0, 1))[..., None]
    base = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")

    # Gefaesse + Nerv (auf eigener Ebene, leicht weichgezeichnet)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lrng = np.random.default_rng(5)
    for xm in np.arange(64.4, W, 96):
        top = float(basal(xm)) + 20 + lrng.uniform(0, 25)
        bot = float(plexus_y(xm))
        ph = lrng.uniform(0, 6)
        for (wd, col) in [(12, (150, 28, 44, 255)), (6, (112, 12, 28, 255))]:
            for side in (-1, 1):
                pts = []
                for yy in np.linspace(bot, top + 9, 14):
                    pts.append((xm + side * 8 + 5 * math.sin(yy / 22 + ph), yy))
                d.line(pts, fill=col, width=wd, joint="curve")
            d.arc([xm - 8 + 5 * math.sin((top + 9) / 22 + ph), top, xm + 8 + 5 * math.sin((top + 9) / 22 + ph), top + 18],
                  180, 360, fill=col, width=wd)
    xs1 = np.arange(-20, W + 21, 6)
    for (wd, col) in [(44, (138, 24, 40, 255)), (34, (92, 8, 22, 255))]:
        d.line([(float(xx), float(plexus_y(xx))) for xx in xs1], fill=col, width=wd, joint="curve")
        d.line([(float(xx), float(artery_y(xx))) for xx in xs1], fill=col, width=wd + 18, joint="curve")
    d.line([(float(xx), float(plexus_y(xx)) - 15) for xx in xs1], fill=(200, 70, 80, 160), width=3)
    d.line([(float(xx), float(artery_y(xx)) - 23) for xx in xs1], fill=(210, 80, 90, 160), width=4)
    # Nerv: von unten links bis knapp an den Schnitt
    nerve = [(60, 1560), (170, 1470), (300, 1330), (380, 1200), (430, 1080), (470, 960)]
    br1 = [(470, 960), (492, 880), (500, 800), (494, 735)]
    br2 = [(470, 960), (520, 905), (585, 860), (600, 770), (596, 720)]
    br3 = [(430, 1060), (390, 960), (402, 860), (410, 780)]
    for pts_, w0 in [(nerve, 12), (br1, 7), (br2, 7), (br3, 6)]:
        d.line(pts_, fill=(150, 116, 50, 255), width=w0 + 5, joint="curve")
        d.line(pts_, fill=(240, 210, 118, 255), width=w0, joint="curve")
        d.line([(x_ - 2, y_ - 2) for x_, y_ in pts_], fill=(255, 240, 180, 200), width=max(2, w0 // 4))
    for (ex, ey) in [br1[-1], br2[-1], br3[-1]]:
        d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(250, 220, 120, 255), outline=(150, 116, 50, 255), width=2)
    G["nerve_tips"] = [br1[-1], br2[-1], br3[-1]]
    G["nerve_paths"] = [nerve, br1, br2, br3]
    lay = lay.filter(ImageFilter.GaussianBlur(0.8))
    base.alpha_composite(lay)
    return base


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def build_finger(cut=True):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    bg = K.grid_bg()
    tipy = 700.0
    hw = 250 + np.clip(ys - tipy, 0, None) * 0.06
    dx = xs - 540
    dy = ys - tipy
    inside_cap = np.where(ys < tipy, np.sqrt(dx ** 2 + (dy * 1.05) ** 2) - 250, np.abs(dx) - hw)
    a = np.clip(-inside_cap / 1.5 + 0.5, 0, 1)
    nx = np.clip(np.where(ys < tipy, dx / 250, dx / hw), -1, 1)
    ny = np.where(ys < tipy, np.clip(dy / 250, -1, 0), 0)
    nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1))
    lam = np.clip(0.55 * nz - 0.35 * nx - 0.3 * ny + 0.25, 0, 1.2)
    skin = np.array((232, 168, 140), np.float32)
    rim = np.array((176, 92, 84), np.float32)
    col = skin * (0.55 + 0.55 * lam)[..., None]
    rimf = np.clip(1 - nz, 0, 1) ** 2
    col = col * (1 - 0.5 * rimf[..., None]) + rim * 0.5 * rimf[..., None]
    # Fingerabdruck-Linien
    rr = np.sqrt((dx * 1.05) ** 2 + ((ys - 820) * 1.3) ** 2)
    n1 = K.vnoise(W, H, 50, 9)
    ridge = 0.5 + 0.5 * np.sin(rr / 6.2 + n1 * 3)
    fade = np.clip(1 - rr / 420, 0, 1) * nz
    col *= (1 - 0.075 * smooth(0.55, 0.9, ridge) * fade)[..., None]
    spec = np.exp(-((nx + 0.38) ** 2) / 0.02 - (np.clip(ys - 760, 0, None) / 900) ** 2) * (ys > 520)
    col += (36 * spec)[..., None]
    # Gelenkfalten
    for cy0 in (1300, 1330):
        c = np.exp(-((ys - cy0 - 0.0006 * dx ** 2) ** 2) / 6) * (np.abs(dx) < hw - 30)
        col *= (1 - 0.28 * c)[..., None]
    col *= (0.96 + 0.08 * K.vnoise(W, H, 6, 10, 2))[..., None]
    out = bg * (1 - a[..., None]) + col * a[..., None]
    # Schatten des Fingers auf dem Raster
    sh = np.clip(-(inside_cap - 40) / 60, 0, 1) * (1 - a)
    out *= (1 - 0.4 * sh)[..., None]
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    return img


CUT_A, CUT_B = (452.0, 760.0), (640.0, 836.0)


def draw_cut(layer, p, heal=0.0, beads=0.0):
    d = ImageDraw.Draw(layer)
    if p <= 0:
        return
    ex, ey = lerp(CUT_A[0], CUT_B[0], p), lerp(CUT_A[1], CUT_B[1], p)
    if heal < 1:
        a = int(255 * (1 - heal))
        d.line([CUT_A, (ex, ey)], fill=(120, 20, 28, a), width=7)
        d.line([(CUT_A[0], CUT_A[1] - 2), (ex, ey - 2)], fill=(200, 60, 66, a), width=2)
    else:
        d.line([CUT_A, (ex, ey)], fill=(214, 140, 128, 255), width=4)
    if beads > 0:
        for k, f in enumerate((0.3, 0.55, 0.78)):
            r = 13 * ease_out(clamp(beads * 1.6 - k * 0.3))
            if r < 1:
                continue
            bx, by = lerp(CUT_A[0], CUT_B[0], f), lerp(CUT_A[1], CUT_B[1], f) + r * 0.6
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=(150, 10, 26, 255))
            d.ellipse([bx - r * 0.45, by - r * 0.6, bx - r * 0.05, by - r * 0.2], fill=(255, 150, 150, 200))


# ================================================================ Wunde (Querschnitt)
def wedge(k, heal_up=0.0, n=24):
    """Polygon der Schnittwunde; k = Oeffnung (0..1), heal_up = Heilung von unten (0..1)."""
    jl, jr = G["jit"]
    ytop = float(surf(CX)) - 2
    ybot = lerp(YBOT, ytop + 6, heal_up)
    left, right = [], []
    for i in range(n + 1):
        f = i / n
        y = lerp(ytop, ybot, f)
        hw = HALF * (1 - f) ** 0.9 * k
        c = CX + 7 * f * k
        left.append((c - hw - jl[i] * k, y))
        right.append((c + hw + jr[i] * k, y))
    return left + right[::-1], ytop, ybot


def in_wedge(x, y, k, heal_up):
    ytop = float(surf(CX)) - 2
    ybot = lerp(YBOT, ytop + 6, heal_up)
    if not (ytop <= y <= ybot) or k <= 0.02:
        return False
    f = (y - ytop) / (ybot - ytop)
    hw = HALF * (1 - f) ** 0.9 * k + 2
    return abs(x - (CX + 7 * f * k)) < hw


def prepare():
    rng = np.random.default_rng(11)
    G["jit"] = (rng.uniform(0, 7, 25), rng.uniform(0, 7, 25))
    G["tissue"] = build_tissue()
    G["finger"] = build_finger()
    G["vig"] = K.vignette_mask()
    # rote Blutkoerperchen im Spalt (Zielpositionen)
    cells = []
    ytop = float(surf(CX))
    for y in np.arange(YBOT - 8, ytop - 30, -11):
        f = (y - ytop) / (YBOT - ytop)
        hw = HALF * (1 - clamp(f)) ** 0.9 if f >= 0 else HALF
        for xx in np.arange(-hw + 6, hw - 5, 13):
            cells.append((CX + 7 * clamp(f) + xx + rng.uniform(-3, 3), y + rng.uniform(-3, 3), int(rng.integers(0, 16))))
    G["cells"] = cells
    # Blutplaettchen-Ziele an den Raendern
    pl = []
    for i in range(26):
        f = rng.uniform(0.15, 0.98)
        side = -1 if i % 2 else 1
        pl.append((f, side, rng.uniform(0, 0.7)))
    for i in range(8):
        pl.append((rng.uniform(0.9, 1.0), rng.uniform(-1, 1), rng.uniform(0, 0.4)))
    G["plates"] = pl
    # Fibrinfaeden (in normierten Koordinaten f, s)
    fib = []
    for i in range(46):
        f1, s1 = rng.uniform(0.05, 0.97), rng.uniform(-1, 1)
        f2, s2 = clamp(f1 + rng.uniform(-0.25, 0.25), 0.03, 0.98), rng.uniform(-1, 1)
        fib.append((f1, s1, f2, s2, rng.uniform(0, 0.6)))
    G["fibrin"] = fib
    # Bakterien
    G["bact"] = [(CX + rng.uniform(-30, 30), ytop + rng.uniform(40, 120), rng.uniform(0, 6.28)) for _ in range(7)]


def wpos(f, s, k, heal_up):
    ytop = float(surf(CX)) - 2
    ybot = lerp(YBOT, ytop + 6, heal_up)
    y = lerp(ytop, ybot, f)
    hw = HALF * (1 - f) ** 0.9 * k
    return CX + 7 * f * k + s * hw * 0.9, y


# ================================================================ Timeline
def timeline():
    os.makedirs(BUILD, exist_ok=True)
    starts, durs, t = {}, {}, 0.0
    for name, _txt, dur in SEGS:
        starts[name], durs[name] = t, dur
        t += dur
    return starts, durs, [], t


def P(name, t, a=0.0, b=1.0):
    """Fortschritt im Segment `name` (0..1), optional nur Teilbereich a..b."""
    s, d = G["starts"][name], G["durs"][name]
    p = (t - s) / d
    return clamp((p - a) / (b - a))


def seg_at(t):
    cur = SEGS[0][0]
    for name, _, _ in SEGS:
        if t >= G["starts"][name]:
            cur = name
    return cur


# Zeitraffer-Zaehler: (Segment, Anteil, Sekunden)
COUNTER = [("blut", 0.0, 0), ("blut", 1.0, 20), ("plaett", 1.0, 180), ("fibrin", 1.0, 600),
           ("schorf", 1.0, 6 * 3600), ("fress", 1.0, 2 * 86400 + 10), ("neu", 1.0, 5 * 86400 + 10),
           ("heil", 0.85, 7 * 86400 + 10)]


def counter_value(t):
    pts = [(G["starts"][s] + G["durs"][s] * p, v) for s, p, v in COUNTER]
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1:
            q = (t - t0) / (t1 - t0)
            return math.exp(lerp(math.log(v0 + 1), math.log(v1 + 1), q)) - 1
    return pts[-1][1]


# Beschriftungen: (Segment, Start-Anteil, Ende-Segment, Ziel (Welt), Textposition (Welt), Zeile1, Zeile2)
LABELS = [
    ("tief", 0.15, "tief", (CX + 52, 645), (CX + 170, 790), "CUT", "1 MM"),
    ("nerv", 0.1, "nerv", (494, 740), (250, 860), "NERVE", "PAIN!"),
    ("blut", 0.12, "blut", (CX + 6, 1040), (CX + 140, 1180), "VESSEL", "TORN"),
    ("plaett", 0.15, "plaett", None, (CX + 170, 820), "PLATELETS", "STICK"),
    ("fibrin", 0.2, "fibrin", None, (CX + 170, 840), "FIBRIN NET", "TRAPS CELLS"),
    ("schorf", 0.25, "schorf", (CX + 40, 625), (CX + 170, 770), "SCAB", "= BANDAGE"),
    ("fress", 0.12, "fress", None, (CX - 180, 800), "BACTERIA", ""),
    ("fress", 0.5, "fress", None, (CX + 170, 980), "MACROPHAGE", "NOM NOM"),
    ("neu", 0.15, "neu", None, (CX + 170, 980), "NEW SKIN", ""),
    ("heil", 0.55, "heil", (CX, 640), (CX + 170, 780), "HEALED", ""),
]


# ================================================================ Frame
def state(t):
    st = {}
    st["open"] = ease_out(P("tief", t, 0.0, 0.35)) if t >= G["starts"]["tief"] else 0
    st["heal_up"] = 0.55 * ease(P("neu", t, 0.1, 1.0)) + 0.45 * ease(P("heil", t, 0.0, 0.6))
    st["k"] = st["open"] * (1 - 0.75 * ease(P("neu", t, 0.1, 1.0)) - 0.25 * ease(P("heil", t, 0.0, 0.6)))
    st["level"] = ease_out(P("blut", t, 0.1, 0.95))
    st["clot"] = ease(P("fibrin", t, 0.0, 1.0))
    st["scab"] = ease(P("schorf", t, 0.0, 0.8))
    st["scaboff"] = ease_in(P("heil", t, 0.45, 1.0))
    return st


def frame_section(t):
    st = state(t)
    img = G["tissue"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    k, hu = st["k"], st["heal_up"]
    sealed = P("plaett", t) > 0.6

    # Blutfluss in den Gefaessen
    for i in range(36):
        xx = (i * 31.7 + 160 * t + (i % 3) * 7) % (W + 80) - 40
        if k > 0.05 and not sealed and abs(xx - CX) < 70:
            continue
        yy = float(plexus_y(xx)) + 6 * math.sin(i * 2.1 + t * 3)
        K.paste_c(img, K.rbc(10, i), xx, yy)
    for i in range(30):
        xx = W + 40 - ((i * 37.3 + 230 * t) % (W + 80))
        yy = float(artery_y(xx)) + 11 * math.sin(i * 1.7 + t * 2)
        K.paste_c(img, K.rbc(13, i + 3), xx, yy)

    if k > 0.01:
        poly, ytop, ybot = wedge(k, hu)
        # Luft im Spalt
        K.aa_poly(img, poly, (18, 12, 14, 255))
        # Wundraender leicht dunkler
        d.line(poly[: len(poly) // 2], fill=(120, 30, 40, 180), width=4)
        d.line(poly[len(poly) // 2:], fill=(120, 30, 40, 180), width=4)
        # Blutspiegel
        lv = st["level"]
        if lv > 0:
            lvl_y = lerp(ybot, ytop - 4, lv)
            clipped = [(x, max(y, lvl_y)) for x, y in poly]
            scab_col = lerpc((128, 14, 28), (84, 30, 22), st["scab"])
            K.aa_poly(img, clipped, scab_col + (255,))
            t_bl = G["starts"]["blut"]
            for j, (x, y, v) in enumerate(G["cells"]):
                if y < lvl_y - 6 or not in_wedge(x, y, k, hu):
                    continue
                ta = t_bl + G["durs"]["blut"] * (0.1 + 0.85 * (ybot - y) / (ybot - ytop + 1)) - 0.5
                q = ease_out((t - ta) / 0.6)
                frozen = st["clot"]
                wob = (1 - frozen) * 2.5
                px = lerp(CX + 5, x, q) + wob * math.sin(t * 4 + j)
                py = lerp(YBOT - 10, y, q) + wob * math.cos(t * 3.3 + j)
                spr = K.rbc(9, v)
                if st["scab"] > 0 and y < ytop + 110:
                    a = 1 - 0.75 * st["scab"] * clamp((ytop + 110 - y) / 80)
                else:
                    a = 1
                K.paste_c(img, spr, px, py, a)
        # Blutstropfen auf der Oberflaeche / Kruste
        drop = ease_out(P("blut", t, 0.6, 1.0)) * (1 - st["scab"])
        if drop > 0.02:
            r = 40 * drop
            sy = float(surf(CX)) - r * 0.7
            d.ellipse([CX - r * 1.2, sy - r, CX + r * 1.2, sy + r], fill=(150, 12, 28, 255))
            d.ellipse([CX - r * 0.7, sy - r * 0.75, CX - r * 0.1, sy - r * 0.35], fill=(255, 160, 160, 170))
        if st["scab"] > 0 and st["scaboff"] < 1:
            off = st["scaboff"]
            sy = float(surf(CX)) - 8 - 160 * off
            wv = 78 * st["scab"] + 18
            crust = []
            for a_ in np.linspace(0, math.pi, 22):
                rr = 1 + 0.12 * math.sin(a_ * 7)
                crust.append((CX + math.cos(a_) * wv * rr, sy - math.sin(a_) * 26 * st["scab"] * rr))
            crust += [(CX - wv, sy + 14), (CX - wv * 0.3, sy + 40 * (1 - st["scaboff"] * 0.6) * st["scab"]),
                      (CX + wv * 0.3, sy + 40 * (1 - st["scaboff"] * 0.6) * st["scab"]), (CX + wv, sy + 14)]
            K.aa_poly(lay, crust, (92, 40, 26, int(255 * (1 - off) * min(1, st["scab"] * 1.5))))
            for j in range(9):
                sx = CX - wv * 0.7 + j * wv * 0.17
                d.ellipse([sx - 5, sy - 12 + (j % 3) * 6, sx + 5, sy - 4 + (j % 3) * 6],
                          fill=(140, 72, 44, int(200 * (1 - off) * st["scab"])))

        # Blutplaettchen
        pp = P("plaett", t)
        if pp > 0:
            for (f, s, dl) in G["plates"]:
                q = ease_out((pp - dl * 0.6) / 0.35)
                if q <= 0:
                    continue
                tx, ty = wpos(f, s, k, hu) if abs(s) == 1 else wpos(f, s, k, hu)
                if not in_wedge(tx, ty, max(k, 0.05) + 0.1, hu):
                    continue
                px, py = lerp(CX + 5, tx, q), lerp(YBOT - 8, ty, q)
                act = clamp((q - 0.9) * 10)
                r0 = 7 + 3 * act
                spikes = []
                for a_ in range(14):
                    ang = a_ / 14 * 2 * math.pi + f * 5
                    rr = r0 * (1 + act * 0.45 * (a_ % 2))
                    spikes.append((px + math.cos(ang) * rr, py + math.sin(ang) * rr))
                d.polygon(spikes, fill=(214, 186, 240, 255), outline=(140, 100, 190, 255))
                d.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5], fill=(160, 120, 210, 255))
        # Fibrin-Netz
        pf = P("fibrin", t)
        if pf > 0 and k > 0.05:
            for (f1, s1, f2, s2, dl) in G["fibrin"]:
                q = ease_out((pf - dl) / 0.4)
                if q <= 0:
                    continue
                x1, y1 = wpos(f1, s1, k, hu)
                x2, y2 = wpos(f2, s2, k, hu)
                if y1 > ybot or y2 > ybot:
                    continue
                ex, ey = lerp(x1, x2, q), lerp(y1, y2, q)
                fa = int(230 * (1 - st["scab"] * 0.6))
                d.line([(x1, y1), (ex, ey)], fill=(250, 232, 170, fa), width=3)
                d.ellipse([x1 - 3, y1 - 3, x1 + 3, y1 + 3], fill=(255, 240, 190, fa))

    # Nerv-Signal (Zeitlupe)
    pn = P("nerv", t)
    if 0 < pn < 1:
        for path in G["nerve_paths"][1:]:
            pts = list(reversed(path)) + list(reversed(G["nerve_paths"][0]))
            segs = list(zip(pts, pts[1:]))
            L = sum(math.dist(a, b) for a, b in segs)
            for pulse in range(3):
                pos = ((pn * 2.2 + pulse * 0.33) % 1) * L
                acc = 0
                for a, b in segs:
                    sl = math.dist(a, b)
                    if acc + sl >= pos:
                        q = (pos - acc) / sl
                        x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q)
                        for rr, al in ((20, 60), (12, 120), (6, 255)):
                            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 200, al))
                        break
                    acc += sl
        for (ex, ey) in G["nerve_tips"]:
            fl = 0.5 + 0.5 * math.sin(t * 25 + ex)
            for j in range(6):
                ang = j * 1.047 + t * 3
                d.line([(ex + math.cos(ang) * 10, ey + math.sin(ang) * 10),
                        (ex + math.cos(ang) * (22 + 10 * fl), ey + math.sin(ang) * (22 + 10 * fl))],
                       fill=(255, 245, 160, 230), width=3)

    # Bakterien + Fresszellen
    pfr = P("fress", t)
    if pfr > 0 or P("neu", t) > 0:
        macs = [((CX - 260, float(plexus_y(CX - 260))), 0), ((CX + 230, float(plexus_y(CX + 230))), 1),
                ((CX - 60, float(artery_y(CX - 60))), 2)]
        eaten_t = [0.55, 0.62, 0.7, 0.76, 0.82, 0.88, 0.93]
        for j, (bx, by, ang) in enumerate(G["bact"]):
            appear = ease_out(P("fress", t, 0.0, 0.15))
            gone = clamp((pfr - eaten_t[j]) / 0.06)
            sc = appear * (1 - gone)
            if sc <= 0.02:
                continue
            a_ = ang + 0.3 * math.sin(t * 5 + j)
            L = 15 * sc
            x1, y1 = bx - math.cos(a_) * L, by - math.sin(a_) * L
            x2, y2 = bx + math.cos(a_) * L, by + math.sin(a_) * L
            d.line([(x1, y1), (x2, y2)], fill=(40, 90, 40, 255), width=int(14 * sc) + 1)
            d.line([(x1, y1), (x2, y2)], fill=(120, 200, 90, 255), width=int(9 * sc) + 1)
        for (sx, sy), m in macs:
            mv = ease((pfr - 0.15 - m * 0.06) / 0.45) if pfr < 1 else 1.0
            if pfr <= 0.15:
                continue
            tgt = G["bact"][m * 2 + 1]
            tx, ty = tgt[0] + (m - 1) * 28, tgt[1] + 34
            x = lerp(sx, tx, mv)
            y = lerp(sy, ty, mv)
            leave = ease(P("neu", t, 0.3, 1.0))
            y += leave * 380
            x += (m - 1) * leave * 120
            alpha = int(255 * (1 - leave) * clamp((pfr - 0.15) * 8))
            if alpha <= 5:
                continue
            rr = 36
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = rr * (1 + 0.13 * math.sin(3 * ang + t * 4 + m) + 0.07 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (240, 222, 182, alpha))
            d.line(pts + [pts[0]], fill=(176, 146, 110, alpha), width=3)
            d.ellipse([x - 14, y - 10, x + 12, y + 12], fill=(170, 120, 175, alpha))
            d.ellipse([x - 4, y - 6, x + 10, y + 6], fill=(240, 222, 182, alpha))
            n_in = sum(1 for e in [0.55, 0.62, 0.7, 0.76, 0.82, 0.88, 0.93][m * 2:m * 2 + 3] if pfr > e)
            for q in range(n_in):
                d.ellipse([x + 8 - q * 9, y + 14, x + 16 - q * 9, y + 22], fill=(110, 170, 80, alpha))

    # Neue Hautzellen an den Raendern
    pnu = P("neu", t) if P("heil", t) < 0.6 else 1 - P("heil", t, 0.6, 1.0)
    if pnu > 0 and k > 0.03:
        for j in range(12):
            f = 0.08 + j * 0.075
            for s in (-1, 1):
                x, y = wpos(f, s * 1.05, k, hu)
                if y > lerp(YBOT, float(surf(CX)), hu):
                    continue
                r = 9 + 2 * math.sin(t * 6 + j)
                gl = int(150 * pnu)
                d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=(255, 210, 210, gl // 3))
                d.ellipse([x - r, y - r, x + r, y + r], fill=(246, 178, 178, int(255 * pnu)), outline=(190, 110, 120, int(255 * pnu)))
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(140, 70, 110, int(255 * pnu)))

    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def cam_section(t):
    """Kamera fuer den Querschnitt: (cx, cy, zoom)."""
    keys = [
        (G["starts"]["tief"], (540, 960, 1.0)),
        (G["starts"]["nerv"], (540, 900, 1.12)),
        (G["starts"]["blut"], (560, 930, 1.3)),
        (G["starts"]["plaett"], (560, 980, 1.55)),
        (G["starts"]["fibrin"], (560, 960, 1.5)),
        (G["starts"]["schorf"], (540, 840, 1.35)),
        (G["starts"]["fress"], (540, 900, 1.2)),
        (G["starts"]["neu"], (540, 900, 1.3)),
        (G["starts"]["heil"], (540, 860, 1.15)),
        (G["starts"]["outro"], (540, 900, 1.0)),
    ]
    for (t0, c0), (t1, c1) in zip(keys, keys[1:]):
        if t < t1:
            q = ease(clamp((t - t0) / max(0.01, (t1 - t0) * 0.6)))
            return tuple(lerp(a, b, q) for a, b in zip(c0, c1))
    return keys[-1][1]


def frame_macro(t, outro=False):
    img = G["finger"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if not outro:
        ph = P("hook", t)
        tl = t - G["starts"]["hook"]
        # Papier gleitet ueber die Fingerkuppe
        pp = clamp((tl + 0.2) / 0.55)
        if pp < 1:
            ang = math.radians(22)
            ox = lerp(1250, 120, ease_in(pp) * 0.4 + pp * 0.6)
            oy = lerp(640, 900, pp)
            c, s = math.cos(ang), math.sin(ang)
            rect = [(-40, -900), (40, -900), (40, 30), (-40, 30)]
            # Papierblatt von der Seite (duenne Kante) + Flaeche
            sheet = [(ox + x * c - y * s * 0.2 + y * 0.35, oy + x * s + y * c * 0.25) for x, y in
                     [(-700, -40), (500, -40), (500, 0), (-700, 0)]]
            K.aa_poly(lay, [(x + 18, y + 28) for x, y in sheet], (0, 0, 0, 90))
            K.aa_poly(lay, sheet, (246, 244, 236, 255))
            d.line(sheet[2:4], fill=(190, 186, 176, 255), width=3)
        cutp = clamp((tl - 0.35) / 0.35)
        draw_cut(lay, cutp, beads=clamp((tl - 0.9) / 1.2))
        # Aufprall-Strahlen
        bp = clamp((tl - 0.45) / 0.35)
        if 0 < bp < 1:
            mx, my = (CUT_A[0] + CUT_B[0]) / 2, (CUT_A[1] + CUT_B[1]) / 2
            for j in range(10):
                ang = j * 0.628 + 0.2
                r0, r1 = 60 + 150 * bp, 120 + 220 * bp
                d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                        (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)],
                       fill=(255, 250, 230, int(255 * (1 - bp))), width=9)
            rr = 90 + 120 * bp
            for j in range(28):
                ang = j / 28 * 6.283
                x, y = mx + math.cos(ang) * rr, my + math.sin(ang) * rr
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 240, 200, int(220 * (1 - bp))))
        lay = lay.filter(ImageFilter.GaussianBlur(0.5))
        img.alpha_composite(lay)
        # Zielrahmen + Zoom
        mx, my = (CUT_A[0] + CUT_B[0]) / 2, (CUT_A[1] + CUT_B[1]) / 2
        zq = ease_in(P("hook", t, 0.78, 1.0))
        z = 1 + 7 * zq
        img = K.camera(img, lerp(540, mx, ease(zq * 3)), lerp(960, my, ease(zq * 3)), z)
        return img, (mx, my, ph, z)
    # Outro: gleicher Finger, Schnitt verheilt
    draw_cut(lay, 1.0, heal=1.0)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    zq = 1 - ease_out(P("outro", t, 0.0, 0.25))
    mx, my = (CUT_A[0] + CUT_B[0]) / 2, (CUT_A[1] + CUT_B[1]) / 2
    img = K.camera(img, lerp(540, mx, zq), lerp(960, my, zq), 1 + 5 * zq)
    return img, (mx, my, 0, 1 + 5 * zq)


def headline(d, t):
    """Grosser Schritt-Text unten (ersetzt den Sprecher): Nummer + einfacher Satz."""
    steps = [x for x in SEGS if x[1]]
    for n_, (name, txt, dur) in enumerate(steps, 1):
        s0 = G["starts"][name]
        if s0 <= t < s0 + dur:
            q = ease_out((t - s0) / 0.25)
            out = clamp((s0 + dur - t) / 0.15)
            a = int(255 * min(q, out))
            f = font(MONO, 50)
            words = txt.split()
            lines, cur = [], ""
            for w_ in words:
                if f.getlength((cur + " " + w_).strip()) > K.SAFE_RIGHT - K.SAFE_LEFT - 60:
                    lines.append(cur)
                    cur = w_
                else:
                    cur = (cur + " " + w_).strip()
            lines.append(cur)
            y = 440 + (1 - q) * -30
            tw = max(f.getlength(l_) for l_ in lines)
            cxh = (K.SAFE_LEFT + K.SAFE_RIGHT) / 2 + 40
            bx0, bx1 = cxh - tw / 2 - 34, cxh + tw / 2 + 34
            by0, by1 = y - 54, y + 68 * (len(lines) - 1) + 46
            d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, fill=(10, 12, 16, int(a * 0.78)),
                                outline=(255, 206, 70, a), width=4)
            badge = f"{n_}"
            d.ellipse([bx0 - 30, by0 - 30, bx0 + 30, by0 + 30], fill=(255, 206, 70, a))
            K.text_stroke(d, (bx0, by0), badge, font(MONO, 40), (10, 12, 16, a), 0, "mm")
            for li, l_ in enumerate(lines):
                K.text_stroke(d, (cxh, y + li * 68), l_, f, (255, 255, 255, a), 0, "mm")
            # Fortschrittspunkte
            for k_ in range(len(steps)):
                cx_ = cxh + (k_ - (len(steps) - 1) / 2) * 34
                r_ = 8 if k_ + 1 == n_ else 6
                col = (255, 206, 70, a) if k_ + 1 <= n_ else (120, 120, 120, a)
                d.ellipse([cx_ - r_, by1 + 34 - r_, cx_ + r_, by1 + 34 + r_], fill=col)
            return


def hook_title(d, a):
    """Hook in 2. Person (Recherche: 'you/your' haelt besser als 'I'), max. 4 Woerter."""
    if a <= 0:
        return
    K.text_stroke(d, (W / 2, 390), "INSIDE YOUR", font(ANTON, 96), (255, 255, 255, a), 7, "mm")
    K.text_stroke(d, (W / 2, 520), "PAPER CUT", font(ANTON, 150), (255, 206, 70, a), 9, "mm")


def render_frame(i):
    t = i / FPS
    seg = seg_at(t)
    macro = seg == "hook" or seg == "outro"
    if macro:
        img, info = frame_macro(t, outro=(seg == "outro"))
        cam = None
    else:
        world = frame_section(t)
        cam = cam_section(t)
        img = K.camera(world, *cam)
    img = img.convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    if seg == "hook":
        mx, my, ph, z = info
        tl = t - G["starts"]["hook"]
        if z < 1.4:
            # Hook-Titel
            a = int(255 * clamp((1.4 - z) / 0.3))
            f = font(ANTON, 120)
            hook_title(d, a)
            bq = clamp((tl - 1.3) / 0.5)
            if bq > 0 and z < 1.2:
                bw, bh = lerp(520, 260, ease_out(bq)), lerp(340, 150, ease_out(bq))
                col = (90, 230, 205, int(255 * (0.7 + 0.3 * math.sin(tl * 20))))
                K.draw_brackets(d, mx, my, bw, bh, col)
    elif seg == "outro":
        po = P("outro", t)
        a = int(255 * ease_out(clamp((po - 0.2) / 0.1)))
        back = ease(P("outro", t, 0.68, 0.9))       # letzte Sekunden: zurueck zum Anfangsbild -> nahtlose Schleife
        a2 = int(a * (1 - back))
        K.text_stroke(d, (W / 2, 400), "WHICH INJURY", font(ANTON, 96), (255, 255, 255, a2), 7, "mm")
        K.text_stroke(d, (W / 2, 510), "SHOULD BE NEXT?", font(ANTON, 96), (255, 206, 70, a2), 7, "mm")
        hook_title(d, int(255 * back))
        K.draw_label(d, (CUT_A[0] + CUT_B[0]) / 2, (CUT_A[1] + CUT_B[1]) / 2 + 4, 640, 1080, "HEALED", "AFTER 7 DAYS",
                     clamp((po - 0.15) / 0.35), int(255 * (1 - ease(P("outro", t, 0.6, 0.8)))))
    else:
        # Zaehler
        if seg in ("tief", "nerv"):
            K.draw_counter(d, "slow", None)
        else:
            K.draw_counter(d, "fast", fmt_counter(counter_value(t)))
        # Beschriftungen
        for (s, a0, s_end, anchor, txt, l1, l2) in LABELS:
            if s != seg:
                continue
            p = (P(s, t) - a0) / 0.45
            if p <= 0:
                continue
            end_fade = clamp((1 - P(s_end, t)) / 0.06)
            anc = anchor or dyn_anchor(l1, t)
            ax, ay = K.to_screen(*anc, cam)
            tx, ty = K.to_screen(*txt, cam)
            tx = clamp(tx, K.SAFE_LEFT, K.SAFE_RIGHT)
            K.draw_label(d, ax, ay, tx, ty, l1, l2, clamp(p), int(255 * end_fade))
            rq = (t * 1.6) % 1
            rr = 14 + 40 * rq
            d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], outline=(255, 206, 70, int(220 * (1 - rq) * end_fade)), width=4)
    headline(d, t)
    img.alpha_composite(ov)
    arr = np.asarray(img.convert("RGB"), np.float32)
    arr *= G["vig"]
    # Uebergaenge: Blitz + Glitch
    for name in ("tief", "outro"):
        dt = t - G["starts"][name]
        if -0.05 <= dt < 0.3:
            fl = clamp(1 - abs(dt - 0.0) / 0.25)
            arr = arr * (1 - fl * 0.8) + 255 * fl * 0.8
            if 0 <= dt < 0.2:
                rng = np.random.default_rng(i)
                for _ in range(8):
                    y0 = int(rng.integers(0, H - 60))
                    h_ = int(rng.integers(8, 60))
                    arr[y0:y0 + h_] = np.roll(arr[y0:y0 + h_], int(rng.integers(-60, 60)), axis=1)
                arr[..., 0] = np.roll(arr[..., 0], 6, axis=1)
    return np.clip(arr, 0, 255).astype(np.uint8).tobytes()


def fmt_counter(v):
    return K.fmt_time(v)


def dyn_anchor(l1, t):
    st = state(t)
    k, hu = st["k"], st["heal_up"]
    if l1 == "PLATELETS":
        return wpos(0.7, 1.0, k, hu)
    if l1 == "FIBRIN NET":
        return wpos(0.6, 0.2, k, hu)
    if l1 == "BACTERIA":
        b = G["bact"][0]
        return (b[0], b[1])
    if l1 == "MACROPHAGE":
        b = G["bact"][3]
        return (b[0] + 0, b[1] + 34)
    if l1 == "NEW SKIN":
        return wpos(0.45, 1.05, k, hu)
    return (CX, 800)


# ================================================================ Ablauf
def sfx_events():
    """Fuer JEDES sichtbare Ereignis ein Soundeffekt."""
    S, D = G["starts"], G["durs"]
    ev = []
    hs = S["hook"]
    ev += [(hs + 0.1, "whoosh", 0.6), (hs + 0.42, "slice", 1.0), (hs + 0.5, "hit", 0.6),
           (hs + 0.95, "drip", 0.5), (hs + 1.2, "drip", 0.5), (hs + 1.45, "drip", 0.5),
           (hs + 1.3, "tick", 0.6), (hs + 1.5, "tick", 0.6), (S["hook"] + D["hook"] * 0.78, "whoosh", 1.0)]
    ev += [(S["tief"], "glitch", 0.7), (S["tief"], "boom", 0.5), (S["tief"] + 0.1, "slice", 0.6)]
    ev += [(S["nerv"] + 0.05, "zap", 0.7), (S["nerv"] + 0.5, "heartbeat", 0.8), (S["nerv"] + 0.9, "zap", 0.5),
           (S["nerv"] + 1.4, "heartbeat", 0.8), (S["nerv"] + 1.8, "zap", 0.5)]
    ev += [(S["blut"] + 0.25, "squish", 0.8), (S["blut"] + 0.5, "bubble", 0.7), (S["blut"] + 1.4, "bubble", 0.7),
           (S["blut"] + D["blut"] * 0.62, "drip", 0.8)]
    for (f, s_, dl) in G["plates"][::3]:
        ev.append((S["plaett"] + D["plaett"] * (dl * 0.6 + 0.3), "pop", 0.45))
    ev += [(S["fibrin"] + D["fibrin"] * x, "stretch", 0.5) for x in (0.05, 0.3, 0.55)]
    ev += [(S["schorf"] + 0.2, "crackle", 0.8), (S["schorf"] + 1.0, "crackle", 0.6)]
    ev += [(S["fress"] + 0.05, "wiggle", 0.6), (S["fress"] + D["fress"] * 0.2, "squish", 0.5)]
    for e in [0.55, 0.62, 0.7, 0.76, 0.82, 0.88, 0.93]:
        ev.append((S["fress"] + D["fress"] * e, "gulp", 0.7))
    ev += [(S["neu"] + D["neu"] * x, "sparkle", 0.4) for x in (0.1, 0.45, 0.8)]
    ev += [(S["heil"] + D["heil"] * 0.45, "pop", 0.7), (S["heil"] + D["heil"] * 0.5, "whoosh", 0.7),
           (S["heil"] + D["heil"] * 0.62, "ding", 0.9)]
    ev += [(S["outro"], "whoosh", 0.9), (S["outro"], "glitch", 0.5), (S["outro"] + D["outro"] * 0.2, "ding", 0.6)]
    for (s_, a0, *_rest) in LABELS:
        ev.append((S[s_] + D[s_] * a0, "type", 0.4))
    for name, txt, _ in SEGS:
        if txt:
            ev.append((S[name] + 0.02, "pop", 0.5))
    last = None
    for i in range(int(S["blut"] * FPS), int((S["heil"] + D["heil"]) * FPS), 3):
        v = K.fmt_time(counter_value(i / FPS))
        if v != last:
            ev.append((i / FPS, "tick", 0.22))
            last = v
    return ev


def main(preview=False):
    prepare()
    G["starts"], G["durs"], G["voices"], total = timeline()
    print(f"Dauer: {total:.1f} s")
    os.makedirs(os.path.join(OUT_DIR, "output"), exist_ok=True)
    n = int(total * FPS)
    if preview:
        make_covers()
        ts = [G["starts"][s] + G["durs"][s] * 0.6 for s, _, _ in SEGS]
        ims = [Image.frombytes("RGB", (W, H), render_frame(int(x * FPS))).resize((270, 480)) for x in ts]
        sheet = Image.new("RGB", (270 * 6, 480 * 2))
        for j, im in enumerate(ims):
            sheet.paste(im, ((j % 6) * 270, (j // 6) * 480))
        p = os.path.join(BUILD, "preview.jpg")
        sheet.save(p, quality=88)
        print(p)
        return
    wav = os.path.join(BUILD, "mix.wav")
    K.build_audio(total, [], sfx_events(), wav, music=True)
    out = os.path.join(OUT_DIR, "output", "video.mp4")
    K.encode(render_frame, n, out, wav, procs=os.cpu_count() or 4)
    make_covers()
    print(out)


# ================================================================ Thumbnail / Cover (nach Recherche 02.12.2026)
def make_covers():
    """Cover 9:16 (Shorts/Reels/TikTok) + Thumbnail 16:9 (lange Videos).
    Regeln: 1 Motiv, max. 4 Woerter, starker Kontrast, Neugier ('was passiert als Naechstes?'),
    Text in der 4:5-Mitte (Instagram-Raster schneidet oben/unten ab), Glance-Test in klein."""
    t = G["starts"]["fibrin"] + G["durs"]["fibrin"] * 0.5
    world = frame_section(t).convert("RGB")
    sec = K.camera(world, CX, 900, 2.1)                  # Wunde gross: Blut, Plaettchen, Netz
    arr = np.asarray(sec, np.float32)
    ys = np.arange(H, dtype=np.float32)[:, None, None]
    arr *= np.clip(0.35 + (ys - 300) / 700, 0.35, 1.0)    # oben dunkler fuer Text
    arr = np.clip((arr - 128) * 1.12 + 128 + 6, 0, 255)  # mehr Kontrast/Saettigung
    cov = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(cov)
    # Lupe: Finger mit Schnitt (Aussenansicht) -> Pfeil in den Querschnitt
    fin = G["finger"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_cut(lay, 1.0, beads=1.0)
    fin.alpha_composite(lay)
    mx, my = (CUT_A[0] + CUT_B[0]) / 2, (CUT_A[1] + CUT_B[1]) / 2
    crop = fin.crop((int(mx - 210), int(my - 210), int(mx + 210), int(my + 210))).resize((330, 330), Image.LANCZOS)
    m = Image.new("L", (330, 330), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 329, 329], fill=255)
    ox, oy = 90, 1130
    d.ellipse([ox - 12, oy - 12, ox + 342, oy + 342], fill=(255, 206, 70, 255))
    cov.paste(crop, (ox, oy), m)
    d.line([(ox + 300, oy + 60), (520, 980)], fill=(255, 206, 70, 255), width=12)
    d.polygon([(500, 960), (548, 952), (530, 1000)], fill=(255, 206, 70, 255))
    # Text (max. 4 Woerter): kurz, gross, hoher Kontrast
    K.text_stroke(d, (W / 2, 420), "INSIDE YOUR", font(ANTON, 110), (255, 255, 255, 255), 9, "mm")
    K.text_stroke(d, (W / 2, 590), "PAPER CUT", font(ANTON, 190), (255, 206, 70, 255), 12, "mm")
    # Zeit-Versprechen als Badge
    bt = "0 SEC  >  7 DAYS"
    f = font(MONO, 50)
    tw = f.getlength(bt)
    d.rounded_rectangle([W / 2 - tw / 2 - 30, 720, W / 2 + tw / 2 + 30, 800], radius=40, fill=(10, 12, 16, 230),
                        outline=(255, 255, 255, 255), width=4)
    K.text_stroke(d, (W / 2, 760), bt, f, (255, 255, 255, 255), 0, "mm")
    cov = cov.convert("RGB")
    out = os.path.join(OUT_DIR, "output")
    os.makedirs(out, exist_ok=True)
    cov.save(os.path.join(out, "cover_9x16.jpg"), quality=92)
    # 16:9: Text links, Motiv rechts
    th = Image.new("RGB", (1280, 720), (11, 13, 17))
    right = K.camera(world, CX, 880, 2.4).convert("RGB").crop((0, 560, 1080, 1360)).resize((810, 600))
    th.paste(right, (470, 60))
    g = Image.new("L", (300, 720), 0)
    for x in range(300):
        ImageDraw.Draw(g).line([(x, 0), (x, 720)], fill=int(255 * (1 - x / 300)))
    th.paste(Image.new("RGB", (300, 720), (11, 13, 17)), (470, 0), g)
    dt = ImageDraw.Draw(th)
    K.text_stroke(dt, (60, 200), "INSIDE", font(ANTON, 120), (255, 255, 255), 8, "lm")
    K.text_stroke(dt, (60, 330), "YOUR", font(ANTON, 120), (255, 255, 255), 8, "lm")
    K.text_stroke(dt, (60, 480), "PAPER CUT", font(ANTON, 140), (255, 206, 70), 10, "lm")
    th.save(os.path.join(out, "thumbnail_16x9.jpg"), quality=92)
    # Glance-Test: wie es klein im Feed aussieht
    small = Image.new("RGB", (2 * 180 + 30 + 320, 320), (30, 30, 30))
    small.paste(cov.resize((180, 320)), (0, 0))
    small.paste(cov.crop((0, 285, 1080, 1635)).resize((180, 225)), (195, 0))
    small.paste(th.resize((320, 180)), (390, 0))
    small.save(os.path.join(BUILD, "glance_test.jpg"), quality=90)
