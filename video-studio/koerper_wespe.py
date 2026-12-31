"""Wespenstich im Skorpion-v3-Look (31.12.2026), Serie „Animal Stings & Bites“, Sprecher Liam.

Fakten:
- Bienen (Honigbiene) haben einen Stachel mit Widerhaken, er bleibt stecken; Wespen (z. B. Yellowjacket, Vespula)
  haben einen glatten Stachel und können mehrmals stechen (Mayo Clinic „Bee stings“; Britannica „Yellow jacket“;
  NHS „Insect bites and stings“). Ca. 10 Widerhaken pro Lanzette bei der Biene (wie im Bienen-Video, Schumacher 1994).
- Wespengift enthält Phospholipase A1 (zerstört Zellmembranen, Hauptallergen) und Hyaluronidase („Spreading factor“,
  baut Hyaluronsäure zwischen den Zellen ab, Gift verteilt sich), dazu Antigen 5 und Kinine
  (King & Spangfort 2000, Int Arch Allergy Immunol 123:99 „Structure and biology of stinging insect venom allergens“).
- Mastzellen schütten Histamin aus -> Rötung, Schwellung; normale örtliche Reaktion klingt in Stunden bis etwa 2 Tagen ab
  (NHS „Insect bites and stings“; Mayo Clinic).
- Nicht schlagen: eine zerdrückte Wespe gibt einen Alarmstoff ab, der andere Wespen anlockt (Penn State Extension
  „Yellowjackets and Hornets“). Waschen mit Seife + Wasser, mindestens 10 Minuten kühlen (NHS). Atemnot = Notruf.

Neu (Stil-Log): Unterarm auf rot-weiß karierter Picknickdecke mit Limo-Dose (KI), KI-Wespe sticht 3-mal an 3 Stellen,
neuer Zoom „hazard“ (Warnband gelb-schwarz dreht sich + 3 Stichpunkte), Querschnitt schiefer/kobalt,
glatter Stachel sticht 3-mal rein und raus + Zähler STING x1/x2/x3, Hautzellen mit Kernen platzen (Phospholipase),
Zwischenschnitt Zell-Mikroskop: Hyaluronsäure-„Kleber“ zwischen den Zellen wird zerschnitten, Gift strömt durch die Lücken.

Aufruf: python3 video-studio/koerper.py wespe [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-31-wasp-sting-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_VEN = (255, 150, 30)       # Gift (bernstein)
C_PAIN = (255, 210, 70)
C_HIS = (255, 90, 220)       # Histamin
C_GLUE = (250, 225, 90)      # Hyaluronsäure
C_WASP = (250, 206, 30)
DEPTH = 980.0                # Stachelspitze tief
SITES = [CX - 150, CX, CX + 150]   # 3 Einstiche im Querschnitt

SPEED = {}
VOICE = [
    ("hook", "A yellowjacket lands on your arm. Sting! Then 2 more stings. How?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "A bee's stinger has about 10 barbs and gets stuck. A wasp's stinger is smooth, so it slides out and stabs again.", 0.15),
    ("s2", "Its venom has phospholipase. It breaks open your cells, and that hurts.", 0.15),
    ("s3", "Hyaluronidase dissolves the glue between cells, so the venom spreads.", 0.15),
    ("s4", "Mast cells dump histamine. The spot turns red and swells.", 0.15),
    ("e1", "In a few hours to 2 days, it fades.", 0.15),
    ("e2", "Tip: don't swat it. Wash it, then cool it for 10 minutes. Can't breathe? Call 911.", 0.2),
    ("e3", "Which sting should we zoom into next?", 0.35),
]
STAGES = [
    (1, "SMOOTH STINGER", "SECONDS", C_RED, ["tief"]),
    (2, "CELLS BREAK", "SECONDS", C_YEL, ["gift"]),
    (3, "VENOM SPREADS", "MINUTES", C_VEN, ["glue"]),
    (4, "RED + SWOLLEN", "HOURS", (255, 110, 170), ["schwell"]),
]
SUBS = {
    "tief": ("SMOOTH STINGER", "STABS AGAIN"),
    "gift": ("PHOSPHOLIPASE", "BREAKS CELLS"),
    "glue": ("HYALURONIDASE", "CUTS THE GLUE"),
    "schwell": ("HISTAMINE", "RED AND SWOLLEN"),
}
HP = [("tief", 82), ("gift", 66), ("glue", 58), ("schwell", 52), ("heil", 100)]
MAST = [(CX - 300, 860), (CX + 300, 880), (CX - 180, 1180), (CX + 200, 1190), (CX + 20, 1240)]
LABELS = [
    ("tief", 0.05, None, (CX + 230, 760), "STINGER", "NO BARBS"),
    ("gift", 0.1, None, (CX - 300, 760), "SKIN CELLS", "BREAK OPEN"),
    ("gift", 0.5, None, (CX + 250, 1240), "PAIN NERVE", "FIRES"),
    ("schwell", 0.1, MAST[1], (CX + 230, 1080), "MAST CELL", "HISTAMINE"),
    ("schwell", 0.45, (CX + 150, 560), (CX + 220, 760), "SWELLING", "FLUID LEAKS"),
]
ORDER = ["hook", "zoom", "tief", "gift", "glue", "schwell", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why A Wasp Can Sting You Again And Again",
        "What A Wasp Sting Does Inside Your Skin",
        "Bee vs Wasp: Why Only One Stings Twice",
    ],
    "cover_top": "WASP STING",
    "cover_main": "STINGS AGAIN",
    "badge": "INSIDE YOUR SKIN",
}
HOOK = {
    "pre": [("A WASP", 130, (255, 255, 255)), ("ON YOUR ARM", 110, C_WASP)],
    "act": "STING!",
    "q": [("AGAIN", 120, (255, 255, 255)), ("AND AGAIN.", 120, C_WASP), ("HOW?", 150, C_RED)],
}
TIP = ("WASP STING TIP", [("DON'T SWAT", "WALK AWAY", C_YEL), ("WASH + COOL", "10 MINUTES", C_GRN),
                          ("CAN'T BREATHE?", "CALL 911!", C_RED)], C_WASP)
ASK = ("WHICH STING", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1185.0)
BASE = (610.0, 1130.0, 1.55)
ZOOM_STYLE = "hazard"
ZOOM_LEVELS = ("X1", "X60", "X300")
ZOOM_COL = C_WASP
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "glue"
CUT_TEXT = ("GLUE", "CUT", "SPREADS")
CAM_KEYS = [("tief", (540, 800, 1.06)), ("gift", (540, 820, 1.05)), ("schwell", (540, 800, 1.08)),
            ("heil", (540, 880, 1.06)), ("tip", (540, 900, 1.0))]
HOOK_STINGS = [(0, 0), (40, -12), (-34, 10)]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Sting") - 0.05
    V["more"] = at("hook", "Then") - 0.05
    V["question"] = at("hook", "How") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tief"] = c - 0.05
    c = put("s1", 4.0)
    V["smooth"] = at("s1", "A wasp") - 0.05
    T["gift"] = c - 0.1
    c = put("s2", 3.2)
    V["break"] = at("s2", "It breaks") - 0.05
    T["glue"] = c - 0.1
    c = put("s3", 3.2)
    T["schwell"] = c - 0.1
    c = put("s4", 3.0)
    T["heil"] = c - 0.1
    c = put("e1", 2.2)
    T["tip"] = c - 0.1
    c = put("e2", 3.2)
    V["tip_words"] = [at("e2", "don't"), at("e2", "Wash"), at("e2", "Can't")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ KI-Sprites
def load_sprite(k):
    im = Image.open(os.path.join(A, f"wasp_ki_{k}.png")).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    return im.crop(bb)


def sprite_tip(im):
    """Stachelspitze = unterster deckender Punkt im rechten Drittel (Hinterleib)."""
    a = np.asarray(im.getchannel("A")) > 60
    h, w = a.shape
    x0 = int(w * 0.66)
    ys, xs = np.nonzero(a[:, x0:])
    i = np.argmax(ys)
    return xs[i] + x0, ys[i]


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    sc = 470 / 1024
    sp = []
    for k in (0, 1):
        im = load_sprite(k)
        im = im.resize((max(1, int(im.size[0] * sc * 1024 / 760)), max(1, int(im.size[1] * sc * 1024 / 760))), Image.LANCZOS)
        sp.append(im)
    G["mos"] = sp
    G["mos_tip"] = [sprite_tip(s) for s in sp]
    rng = np.random.default_rng(3112)
    G["ven"] = [dict(s=int(rng.integers(0, 3)), a=rng.uniform(0, 2 * math.pi), r=abs(rng.normal(0, 1)) * 90 + 20,
                     z=rng.uniform(3.5, 6.5), ph=rng.uniform(0, 6), e=rng.uniform(0, 0.6)) for _ in range(150)]
    G["his"] = [dict(m=int(rng.integers(0, len(MAST))), a=rng.uniform(0, 2 * math.pi), r=rng.uniform(40, 220),
                     d=rng.uniform(0, 0.4), ph=rng.uniform(0, 6)) for _ in range(140)]
    # Hautzellen (2 Reihen unter der Oberfläche)
    cells = []
    for row, dy in enumerate((48, 112)):
        for x in np.arange(70 + row * 30, W - 40, 62):
            y = float(PS.surf(x)) + dy
            dist = min(abs(x - s) for s in SITES)
            cells.append(dict(x=float(x), y=y, r=27 + rng.uniform(-3, 3), d=dist, ph=rng.uniform(0, 6)))
    G["cells"] = cells
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX - 160, 900)),
                   ((CX + 290, float(PS.plexus_y(CX + 290))), (CX + 150, 930)),
                   ((CX - 80, float(PS.artery_y(CX - 80))), (CX - 10, 1010)),
                   ((CX + 120, float(PS.artery_y(CX + 120))), (CX + 40, 860))]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(170 * np.exp(-(((xs - CX) / 360) ** 2 + ((ys - 780) / 260) ** 2)), 0, 255)
    # Zell-Mikroskop für den Zwischenschnitt
    bg = G["tissue"].convert("RGB").filter(ImageFilter.GaussianBlur(22))
    arr = np.asarray(bg, np.float32) * 0.45 + np.array((10, 20, 60), np.float32)
    G["micro"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    mc = []
    for j in range(9):
        for i in range(6):
            x = 120 + i * 170 + (85 if j % 2 else 0) + rng.uniform(-14, 14)
            y = 520 + j * 150 + rng.uniform(-12, 12)
            if x > W - 60:
                continue
            mc.append((x, y, rng.uniform(58, 66), rng.uniform(0, 6)))
    G["mcells"] = mc
    strands = []
    for a_ in range(len(mc)):
        for b_ in range(a_ + 1, len(mc)):
            x1, y1, *_ = mc[a_]
            x2, y2, *_ = mc[b_]
            if math.hypot(x2 - x1, y2 - y1) < 200:
                strands.append(((x1 + x2) / 2, (y1 + y2) / 2, math.atan2(y2 - y1, x2 - x1) + math.pi / 2, rng.uniform(0, 6)))
    G["strands"] = strands
    G["enz"] = [dict(y=rng.uniform(520, 1750), sp=rng.uniform(0.8, 1.2), ph=rng.uniform(0, 6)) for _ in range(16)]
    G["mven"] = [dict(y=rng.uniform(480, 1800), sp=rng.uniform(0.7, 1.3), ph=rng.uniform(0, 1), r=rng.uniform(5, 10))
                 for _ in range(120)]


# ================================================================ Hook-Szene
def hook_site(t):
    """Index des aktuellen Stichs (0..2) in der Hook-Szene."""
    ts, tm = V["slice"], V["more"]
    if t < tm:
        return 0
    span = max(0.6, V["question"] - tm)
    return 1 if t < tm + span * 0.5 else 2


def fly_pos(t):
    ts, tq, tm = V["slice"], V["question"], V["more"]
    land = max(0.5, ts - 0.9)
    if t < land:
        q = ease_out(t / land)
        x = lerp(860, SP[0] + 10, q) + 50 * math.sin(t * 9) * (1 - q)
        y = lerp(900, SP[1] - 6, q) + 36 * math.sin(t * 13) * (1 - q)
        return x, y, 0.0, 1.0
    if t < tq + 0.3:
        k = hook_site(t)
        dx, dy = HOOK_STINGS[k]
        if k == 0:
            t0 = ts - 0.25
        elif k == 1:
            t0 = tm
        else:
            t0 = tm + max(0.6, tq - tm) * 0.5
        pose = ease(clamp((t - t0) / 0.15)) * (1 - ease(clamp((t - t0 - 0.35) / 0.15)))
        if k == 0:
            pose = ease(clamp((t - t0) / 0.25)) * (1 - ease(clamp((t - tm + 0.1) / 0.15)))
        hop = math.sin(math.pi * clamp((t - t0 + 0.12) / 0.12)) * 30 if k > 0 and t < t0 else 0.0
        return SP[0] + dx + (10 - 10 * pose), SP[1] + dy - 6 + 6 * pose - hop, pose, 1.0
    q = ease_in(clamp((t - tq - 0.3) / 0.9))
    return SP[0] + 600 * q, SP[1] - 700 * q + 20 * math.sin(t * 12), 0.0, 1 - clamp((q - 0.8) / 0.2)


def draw_wasp(lay, x, y, pose, alpha=1.0):
    K.aa_poly(lay, oval(x + 70, SP[1] + 26, 110, 10, 0), (0, 0, 0, int(70 * alpha * clamp(1 - abs(y - SP[1]) / 300))))
    for k, a in ((0, 1 - pose), (1, pose)):
        if a * alpha <= 0.01:
            continue
        sp = G["mos"][k]
        if a * alpha < 0.99:
            sp = sp.copy()
            sp.putalpha(sp.getchannel("A").point(lambda v: int(v * a * alpha)))
        tx, ty = G["mos_tip"][k]
        tmp = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        tmp.paste(sp, (int(round(x - tx)), int(round(y - ty))), sp)
        lay.alpha_composite(tmp)


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tm, tq = V["slice"], V["more"], V["question"]
    times = [ts, tm, tm + max(0.6, tq - tm) * 0.5]
    if not healed:
        for k, (dx, dy) in enumerate(HOOK_STINGS):
            if t < times[k]:
                continue
            q = ease_out(clamp((t - times[k]) / 1.0))
            K.aa_poly(lay, oval(SP[0] + dx, SP[1] + dy, 26 * q, 18 * q, 0), (225, 80, 90, int(100 * q)))
            K.aa_poly(lay, oval(SP[0] + dx, SP[1] + dy, 3.5, 3.5, 0), (120, 20, 30, 255))
    if not healed:
        x, y, pose, al = fly_pos(t)
        if al > 0.01:
            draw_wasp(lay, x, y, pose, al)
    for k, t0 in enumerate(times):
        bp = clamp((t - t0) / 0.35)
        if 0 < bp < 1 and not healed:
            mx, my = SP[0] + HOOK_STINGS[k][0], SP[1] + HOOK_STINGS[k][1]
            for j in range(12):
                ang = j * 0.5236 + 0.2 + k
                r0, r1 = 40 + 110 * bp, 80 + 180 * bp
                d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                        (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 245, 200, int(255 * (1 - bp))), width=8)
    img.alpha_composite(lay)
    return img


# ================================================================ Querschnitt
def stab_times():
    """3 Stiche im Abschnitt 'tief': (Start, Stelle)."""
    t0 = T["tief"]
    t1 = V["smooth"]
    span = max(1.5, seg_end("tief") - t1)
    return [(t0 + 0.15, 0), (t1 + span * 0.12, 1), (t1 + span * 0.52, 2)]


def stab_state(t):
    """(Stelle, Tiefe 0..1, Hinterleib sichtbar 0..1)."""
    if t < T["tief"]:
        return 0, 0.0, 0.0
    st = stab_times()
    cur = 0
    for k, (t0, s) in enumerate(st):
        if t >= t0 - 0.25:
            cur = k
    t0, s = st[cur]
    dn = ease_out(clamp((t - t0) / 0.18))
    hold = 1.1 if cur == 0 else 0.55
    up = ease_in(clamp((t - t0 - hold) / 0.2)) if cur < 2 else ease_in(clamp((t - seg_end("tief") + 0.45) / 0.3))
    vis = ease(clamp((t - T["tief"]) / 0.3)) * (1 - ease(clamp((t - seg_end("tief") + 0.2) / 0.25)))
    return s, dn * (1 - up), vis


def n_stings(t):
    if t < T["tief"]:
        return 0
    return sum(1 for (t0, _) in stab_times() if t >= t0)


def ven_level(k, t):
    """Giftmenge an Stelle k (0..1)."""
    st = stab_times()
    t0 = st[k][0]
    return ease_out(clamp((t - t0 - 0.1) / 0.8))


def spread(t):
    a = ease(clamp((t - T["glue"]) / max(1.0, seg_end("glue") - T["glue"])))
    return 1 + 1.4 * a


def bump_level(t):
    up = ease(clamp((t - T["schwell"]) / 1.2))
    down = ease(clamp((t - T["heil"] - 0.2) / 1.6))
    return up * (1 - down)


def pain_level(t):
    if t < T["gift"]:
        return 0.0
    if t < T["heil"]:
        return clamp((t - V["break"]) / 0.6)
    return 1 - clamp((t - T["heil"]) / 1.2)


def burst(k, t):
    t0 = T["schwell"] + 0.3 + 0.16 * k
    return ease(clamp((t - t0) / 0.3))


def cell_break(c, t):
    """0 = Zelle ganz, 1 = geplatzt (Phospholipase)."""
    if t < V.get("break", 1e9):
        return 0.0
    rad = 60 + 130 * clamp((t - V["break"]) / 1.6) * spread(t)
    if c["d"] > rad:
        return 0.0
    t0 = V["break"] + c["d"] / 220
    heal = ease(clamp((t - T["heil"] - 0.4) / 1.2))
    return ease(clamp((t - t0) / 0.4)) * (1 - heal)


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["heil"] + 0.2 - 0.1 * k) / 1.0))
    x = lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k)
    y = lerp(sy, ty, mv)
    return x, y, mv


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
    surf = float(PS.surf(CX))
    bl = bump_level(t)
    if bl > 0.01:                                         # Rötung + Quaddel
        a = (G["heat"] * bl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 60, 120, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
        hgt = 100 * bl
        top = [(CX + x, float(PS.surf(CX + x)) - hgt * math.exp(-(x / 210) ** 2)) for x in range(-460, 461, 12)]
        base = [(CX + x, float(PS.surf(CX + x)) + 4) for x in range(460, -461, -12)]
        K.aa_poly(lay, top + base, (226, 172, 176, 255))
        d.line(top, fill=(246, 210, 206, 255), width=6)
        for j in range(14):
            ph = (t * 0.6 + j / 14) % 1
            x0 = CX - 260 + j * 40
            y = float(PS.plexus_y(x0)) - ph * 300
            al = int(200 * bl * math.sin(math.pi * ph))
            d.ellipse([x0 - 7, y - 9, x0 + 7, y + 9], fill=(170, 220, 255, al), outline=(110, 170, 230, al))
    lift = 100 * bl
    # Hautzellen mit Kernen, platzen durch Phospholipase
    for c in G["cells"]:
        b = cell_break(c, t)
        x = c["x"]
        y = c["y"] - lift * math.exp(-((x - CX) / 210) ** 2)
        r = c["r"]
        if b < 0.98:
            al = int(235 * (1 - 0.7 * b))
            pts = oval(x, y, r * (1 + 0.15 * b), r * 0.8, 0.0, 20)
            K.aa_poly(lay, pts, (214, 170, 190, al))
            d.line(pts + [pts[0]], fill=(160, 110, 140, al), width=3)
            d.ellipse([x - 9, y - 8, x + 9, y + 8], fill=(110, 60, 120, al))
        if b > 0.05:                                       # Löcher in der Membran + Inhalt tritt aus
            for j in range(4):
                ang = c["ph"] + j * 1.57
                hx, hy = x + math.cos(ang) * r, y + math.sin(ang) * r * 0.8
                d.ellipse([hx - 7 * b, hy - 7 * b, hx + 7 * b, hy + 7 * b], fill=(30, 20, 40, int(220 * (1 - b * 0.5))))
                ox, oy = x + math.cos(ang) * (r + 16 * b), y + math.sin(ang) * (r * 0.8 + 16 * b)
                d.ellipse([ox - 5, oy - 5, ox + 5, oy + 5], fill=(240, 200, 220, int(200 * b)))
    # Schmerznerven feuern
    fl = pain_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 27 + path[0][0])
            d.line(path, fill=C_PAIN + (int(170 * fl * fk),), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 245, 210, int(al * fl)))
    # Mastzellen + Histamin
    for k, (mx, my) in enumerate(MAST):
        b = burst(k, t)
        reform = ease(clamp((t - T["heil"] - 0.5) / 1.0))
        if b < 1 or reform > 0:
            sw = 1 + 0.18 * clamp((t - T["schwell"]) / 0.3) * (1 - b)
            al = int(255 * max(1 - b, reform))
            r = 44 * sw
            K.aa_poly(lay, oval(mx, my, r, r * 0.86, 0.3 * k, 32), (186, 120, 210, al))
            d.ellipse([mx - 15, my - 13, mx + 15, my + 13], fill=(120, 60, 150, al))
            for g in range(16):
                ga = g * 2.4 + k
                gr = r * 0.62 * ((g * 37 % 10) / 10 * 0.6 + 0.35)
                gx, gy = mx + math.cos(ga) * gr, my + math.sin(ga) * gr * 0.86
                d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=C_HIS + (al,))
    if t >= T["schwell"]:
        fade = 1 - clamp((t - T["heil"] - 0.5) / 1.5)
        for h in G["his"]:
            b = burst(h["m"], t - h["d"])
            if b <= 0:
                continue
            mx, my = MAST[h["m"]]
            rr = h["r"] * ease_out(b)
            x = mx + math.cos(h["a"]) * rr + 4 * math.sin(t * 3 + h["ph"])
            y = my + math.sin(h["a"]) * rr * 0.8 + 4 * math.cos(t * 2.6 + h["ph"])
            al = int(230 * fade)
            if al > 4:
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=C_HIS + (al,))
    # Gift-Wolken an den 3 Einstichen (breiten sich ab 'glue' weiter aus)
    gone = 1 - clamp((t - T["heil"] - 0.3) / 1.4)
    sp_ = spread(t)
    for v in G["ven"]:
        lv = ven_level(v["s"], t - v["e"] * 0.5)
        if lv <= 0 or gone <= 0:
            continue
        sx = SITES[v["s"]]
        rr = v["r"] * (0.25 + 0.75 * lv) * sp_
        x = sx + math.cos(v["a"]) * rr * 1.2 + 3 * math.sin(t * 2 + v["ph"])
        y = DEPTH - 80 + math.sin(v["a"]) * rr * 0.7 + 3 * math.cos(t * 2.3 + v["ph"])
        if t >= T["heil"]:                                 # Abwehrzellen fressen das Gift
            y += 0
        r = v["z"]
        al = gone * lv
        d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=C_VEN + (int(45 * al),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (int(230 * al),), outline=(190, 100, 20, int(255 * al)))
    # Abwehrzellen räumen auf
    if t >= T["heil"] - 0.2:
        for k in range(len(G["immune"])):
            x, y, mv = immune_pos(k, t)
            alpha = int(255 * clamp((t - T["heil"] + 0.2) * 5))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 34 * (1 + 0.13 * math.sin(3 * ang + t * 4 + k) + 0.07 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (240, 236, 222, alpha))
            d.line(pts + [pts[0]], fill=(176, 160, 140, alpha), width=3)
            d.ellipse([x - 13, y - 9, x + 11, y + 11], fill=(150, 120, 190, alpha))
            for q in range(int(mv * 3)):
                d.ellipse([x + 6 - q * 9, y + 12, x + 14 - q * 9, y + 20], fill=C_VEN + (alpha,))
    # Einstichlöcher (dunkle Kanäle) nach dem Herausziehen
    for k, (t0, s) in enumerate(stab_times()):
        if t < t0 + 0.2:
            continue
        cl = 1 - ease(clamp((t - T["heil"] - 0.2) / 1.0))
        if cl <= 0:
            continue
        x = SITES[s]
        y0 = float(PS.surf(x))
        d.line([(x, y0), (x, y0 + (DEPTH - y0) * 0.85)], fill=(90, 10, 25, int(170 * cl)), width=7)
    # Glatter Stachel + Hinterleib (gelb-schwarz) sticht rein und raus
    s, dp, vis = stab_state(t)
    if vis > 0.01:
        x = SITES[s]
        y0s = float(PS.surf(x))
        tip_y = lerp(y0s - 30, DEPTH, dp)
        top_y = y0s - 150 - 40 * (1 - dp)
        al = int(255 * vis)
        d.polygon([(x - 9, top_y + 40), (x + 9, top_y + 40), (x + 1.5, tip_y), (x - 1.5, tip_y)], fill=(25, 20, 14, al))
        d.line([(x - 4, top_y + 50), (x - 1, tip_y - 10)], fill=(140, 140, 150, int(al * 0.6)), width=2)   # Glanz: glatt
        ab = oval(x + 40, top_y - 30, 120, 70, -0.5, 32)
        K.aa_poly(lay, ab, C_WASP + (al,))
        for j in range(4):
            u = -0.6 + j * 0.42
            cx_ = x + 40 + math.cos(-0.5) * u * 120
            cy_ = top_y - 30 + math.sin(-0.5) * u * 120
            d.line([(cx_ - 55 * math.sin(0.5), cy_ - 55 * math.cos(0.5)), (cx_ + 55 * math.sin(0.5), cy_ + 55 * math.cos(0.5))],
                   fill=(20, 16, 10, al), width=22)
        if dp > 0.6:                                          # Gift-Tropfen fließen den Stachel runter
            for j in range(5):
                f = ((t * 2.2) + j / 5) % 1
                yy = lerp(top_y + 40, tip_y, f)
                d.ellipse([x - 6, yy - 6, x + 6, yy + 6], fill=C_VEN + (al,))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_world(d, t, seg, cam):
    if seg != "tief":
        return
    n = n_stings(t)
    if n <= 0:
        return
    st = stab_times()
    last = st[n - 1][0]
    s = ease_out(clamp((t - last) / 0.15))
    f = font(ANTON, int(96 + 40 * (1 - s)))
    K.text_stroke(d, (480, 1700), f"STING x{n}", f, C_WASP + (255,), 9, "mm", sc=(20, 16, 10))
    if t >= V["smooth"]:
        a = int(255 * ease_out(clamp((t - V["smooth"]) / 0.3)))
        K.text_stroke(d, (480, 1590), "SLIDES OUT, STABS AGAIN", font(MONO, 40), (255, 255, 255, a), 5, "mm")


def dyn_anchor(l1, t):
    if l1 == "STINGER":
        s, dp, _ = stab_state(t)
        x = SITES[s]
        y0 = float(PS.surf(x))
        return (x, lerp(y0 - 30, DEPTH, dp) * 0.5 + y0 * 0.5)
    if l1 == "SKIN CELLS":
        c = min(G["cells"], key=lambda c: abs(c["x"] - (CX - 150)) + abs(c["y"] - float(PS.surf(CX - 150)) - 48))
        return (c["x"], c["y"])
    if l1 == "PAIN NERVE":
        path = PS.G["nerve_paths"][1]
        return B.path_point(path, 0.5)
    return (CX, 800)


# ================================================================ Zwischenschnitt: Zell-Mikroskop, Kleber wird zerschnitten
def front_x(t):
    q = Q(CUT_SEG, t)
    return lerp(-80, W + 120, ease(clamp((q - 0.08) / 0.8)))


def frame_cut(t):
    img = G["micro"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fx = front_x(t)
    # Kleber-Fäden (Hyaluronsäure) zwischen den Zellen
    for (x, y, ang, ph) in G["strands"]:
        cut = clamp((fx - x + 40) / 80)
        if cut >= 1:
            continue
        L = 34 * (1 - cut)
        pts = []
        for k in range(7):
            u = (k / 6 - 0.5) * 2
            ox = math.cos(ang) * L * u + math.cos(ang + math.pi / 2) * 6 * math.sin(u * 5 + t * 4 + ph)
            oy = math.sin(ang) * L * u + math.sin(ang + math.pi / 2) * 6 * math.sin(u * 5 + t * 4 + ph)
            pts.append((x + ox, y + oy))
        d.line(pts, fill=C_GLUE + (int(240 * (1 - cut)),), width=7, joint="curve")
        if 0 < cut < 1:
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255, int(200 * (1 - cut))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # Zellen rücken auseinander, wenn der Kleber weg ist
    for (x, y, r, ph) in G["mcells"]:
        loose = clamp((fx - x) / 200)
        dx = 10 * loose * math.sin(ph * 3 + t)
        dy = 10 * loose * math.cos(ph * 2 + t)
        pts = oval(x + dx, y + dy, r * (1 + 0.04 * math.sin(t * 2 + ph)), r * 0.86, ph, 28)
        K.aa_poly(lay, pts, (196, 170, 210, 235))
        d.line(pts + [pts[0]], fill=(130, 110, 170, 255), width=4)
        d.ellipse([x + dx - 20, y + dy - 18, x + dx + 20, y + dy + 18], fill=(90, 60, 140, 255))
        d.ellipse([x + dx - 6, y + dy - 8, x + dx + 2, y + dy], fill=(150, 120, 200, 255))
    # Gift strömt durch die Lücken hinter der Front
    for v in G["mven"]:
        x = fx - 40 - ((t * 260 * v["sp"] + v["ph"] * 900) % 900)
        if x < -20:
            continue
        y = v["y"] + 30 * math.sin(x / 90 + v["ph"] * 6)
        r = v["r"]
        d.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], fill=C_VEN + (50,))
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (235,))
    # Hyaluronidase-Scheren an der Front
    for e in G["enz"]:
        x = fx + 20 * math.sin(t * 3 + e["ph"])
        y = e["y"] + 20 * math.sin(t * 2 + e["ph"])
        op = 0.35 + 0.35 * abs(math.sin(t * 14 * e["sp"] + e["ph"]))
        for sgn in (-1, 1):
            a_ = math.pi + sgn * op
            d.line([(x, y), (x + 34 * math.cos(a_), y + 34 * math.sin(a_))], fill=(255, 255, 255, 255), width=7)
            d.ellipse([x + 34 * math.cos(a_) - 9, y + 34 * math.sin(a_) - 9, x + 34 * math.cos(a_) + 9,
                       y + 34 * math.sin(a_) + 9], outline=(255, 255, 255, 255), width=4)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=C_VEN + (255,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def overlay_cut(d, t):
    q = Q(CUT_SEG, t)
    K.draw_label(d, 290, 735, 110, 640, "CELL GLUE", "HYALURONIC ACID", clamp((q - 0.02) / 0.15))
    fx = front_x(t)
    if q > 0.2:
        K.draw_label(d, fx, 1000, min(fx + 160, K.SAFE_RIGHT - 180), 1120, "HYALURONIDASE", "CUTS IT", clamp((q - 0.2) / 0.15))
    if q > 0.45:
        s = ease_out(clamp((q - 0.45) / 0.12))
        K.text_stroke(d, (480, 1700), "VENOM SPREADS!", font(ANTON, int(80 + 30 * s)), C_VEN + (255,), 8, "mm", sc=(20, 16, 10))
    K.text_stroke(d, (K.SAFE_RIGHT - 120, 560), "X2000", font(MONO, 44), C_WASP + (255,), 5, "mm")


def shakes():
    st = stab_times()
    return ((V["slice"], 22), (V["more"], 14), (st[0][0] + 0.1, 14), (st[1][0] + 0.1, 12), (st[2][0] + 0.1, 12))


def flashes():
    st = stab_times()
    return ((V["slice"], 0.85, False), (T["tief"], 0.6, True), (st[1][0], 0.3, False), (st[2][0], 0.3, False),
            (T["glue"], 0.6, True), (T["schwell"], 0.4, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq, tm = V["slice"], V["question"], V["more"]
    t2 = tm + max(0.6, tq - tm) * 0.5
    ev = [(0.0, "buzz", 1.0), (max(0.0, ts - 1.0), "buzz", 0.8), (ts - 0.08, "whoosh", 0.5), (ts, "hit", 0.8),
          (ts, "boom", 0.5), (ts + 0.05, "squish", 0.6), (tm, "hit", 0.7), (tm + 0.04, "squish", 0.5),
          (t2, "hit", 0.7), (t2 + 0.04, "squish", 0.5), (tq + 0.3, "buzz", 0.9)]
    for (t0, _) in stab_times():
        ev += [(t0 - 0.05, "whoosh", 0.4), (t0, "stretch", 0.6), (t0 + 0.05, "hit", 0.5), (t0 + 0.4, "drip", 0.5)]
    ev += [(S["tief"], "glitch", 0.6)]
    ev += [(V["break"] + 0.1 + 0.2 * k, "pop", 0.6) for k in range(5)]
    ev += [(V["break"] + 0.3, "crackle", 0.5), (S["gift"] + 0.2, "zap", 0.4)]
    ev += [(S["glue"], "glitch", 0.5), (S["glue"] + 0.1, "whoosh", 0.6)]
    ev += [(S["glue"] + D["glue"] * (0.15 + 0.12 * k), "slice", 0.45) for k in range(6)]
    ev += [(S["glue"] + D["glue"] * 0.5, "rise", 0.5)]
    ev += [(S["schwell"] + 0.3 + 0.16 * k, "pop", 0.7) for k in range(len(MAST))]
    ev += [(S["schwell"] + 0.1, "stretch", 0.7), (S["schwell"] + 0.8, "bubble", 0.5)]
    ev += [(S["heil"] + 0.2, "gulp", 0.5), (S["heil"] + 0.7, "gulp", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["ask"] + D["ask"] * 0.7, "pop", 0.4)]
    return ev


def cover_time():
    return T["gift"] + (seg_end("gift") - T["gift"]) * 0.8


COVER_FOCUS = (540, 860, 1.9)


def cover_inset():
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_wasp(lay, SP[0], SP[1], 1.0)
    img.alpha_composite(lay)
    return img.crop((int(SP[0] - 200), int(SP[1] - 300), int(SP[0] + 280), int(SP[1] + 180)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
