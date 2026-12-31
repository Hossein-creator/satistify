"""Brennnessel im Skorpion-v3-Look (01.01.2027), Serie „Animal Stings & Bites“ (Pflanzen-Stich), Sprecher Liam.

Fakten:
- Brennhaare (Trichome) der Großen Brennnessel (Urtica dioica) haben eine Spitze aus Kieselsäure (Silica, glasartig).
  Bei Berührung bricht das Köpfchen ab, das Haar wirkt wie eine Kanüle und spritzt seinen Inhalt in die Haut
  (Fu et al. 2006, Annals of Botany 98:57 „Long-lasting pain after nettle stings: oxalic and tartaric acids“;
  Wikipedia „Urtica dioica“, „Trichome“).
- Inhalt: Histamin, Acetylcholin, Serotonin; der lang anhaltende Schmerz wird Oxalsäure und Weinsäure zugeschrieben
  (Fu et al. 2006).
- Folge: Quaddeln (weiße Erhebungen) mit Rötung = Kontakt-Urtikaria, Mastzellen setzen Histamin frei;
  klingt meist innerhalb von 24 Stunden ab (NHS inform „Urticaria“; Healthline „Stinging nettle rash“).
- Tipp: nicht reiben/kratzen, mit Seife und Wasser waschen, Haare mit Klebeband abziehen; Atemnot = Notruf
  (Cleveland Clinic / Healthline „Nettle rash“).

Neu (Stil-Log): Garten mit dichten KI-Brennnesseln + KI-Arm, KI-Nesselzweig streift über den Arm, 20 Quaddeln poppen auf,
neuer Zoom „spikes“ (Kranz aus Glasnadeln zieht sich zusammen), Querschnitt selbst schiefer-blau eingefärbt
(Vorlage, nicht nur Prompt), 3 Glas-Brennhaare hängen von einem Blatt, Köpfchen brechen ab (Splitter fliegen),
2 Stoffe in 2 Farben (Histamin magenta, Acetylcholin cyan), Zwischenschnitt Nerven-Mikroskop mit Säure-Kristallen
+ Stundenuhr, 3 kleine weiße Quaddeln statt einer großen Beule.

Aufruf: python3 video-studio/koerper.py nessel [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp, font, MONO, ANTON
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2027-01-01-stinging-nettle-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_HIS = (255, 80, 210)       # Histamin (magenta)
C_ACH = (60, 230, 255)       # Acetylcholin (cyan)
C_ACID = (190, 255, 90)      # Säuren (giftgrün)
C_PAIN = (255, 210, 70)
C_NET = (120, 220, 90)
C_GLASS = (225, 245, 255)
SITES = [CX - 190, CX + 10, CX + 200]   # 3 Brennhaare
LEAF_Y = 380.0
HAIR_L = 175.0
DEPTH_IN = 150.0             # wie tief das Haar in die Haut geht

SPEED = {}
VOICE = [
    ("hook", "You brush past a nettle in the garden. In 1 second, your arm burns and 20 white bumps pop up. Why?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "Each nettle hair has a tip made of silica, like glass. Touch it, and the tip snaps off.", 0.15),
    ("s2", "The hair turns into a needle and injects histamine and acetylcholine.", 0.15),
    ("s3", "Then 2 acids, oxalic and tartaric, keep it burning for hours.", 0.15),
    ("s4", "Mast cells dump more histamine, and 2 things appear: white bumps and red skin.", 0.15),
    ("e1", "Most of it fades within 24 hours.", 0.15),
    ("e2", "Tip: don't rub it. Wash with soap and water, then pull the hairs out with tape. Can't breathe? Call 911.", 0.2),
    ("e3", "Which sting should we zoom into next?", 0.35),
]
STAGES = [
    (1, "GLASS TIP SNAPS", "1 SECOND", C_RED, ["tief"]),
    (2, "NEEDLE INJECTS", "SECONDS", C_YEL, ["gift"]),
    (3, "ACIDS BURN ON", "HOURS", C_ACID, ["acid"]),
    (4, "WHITE BUMPS", "MINUTES", (255, 110, 170), ["schwell"]),
]
SUBS = {
    "tief": ("SILICA TIP", "SNAPS LIKE GLASS"),
    "gift": ("HISTAMINE +", "ACETYLCHOLINE"),
    "acid": ("OXALIC + TARTARIC", "ACID"),
    "schwell": ("MAST CELLS", "BUMPS + RED SKIN"),
}
HP = [("tief", 84), ("gift", 68), ("acid", 60), ("schwell", 52), ("heil", 100)]
MAST = [(CX - 320, 880), (CX + 320, 890), (CX - 160, 1170), (CX + 210, 1180), (CX + 30, 1240)]
LABELS = [
    ("tief", 0.05, None, (CX + 250, 700), "NETTLE HAIR", "GLASS TIP"),
    ("gift", 0.45, None, (CX + 250, 1240), "PAIN NERVE", "FIRES"),
    ("schwell", 0.1, MAST[1], (CX + 230, 1080), "MAST CELL", "HISTAMINE"),
    ("schwell", 0.5, None, (CX + 250, 700), "WHITE BUMP", "FLUID LEAKS"),
]
ORDER = ["hook", "zoom", "tief", "gift", "acid", "schwell", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why Stinging Nettles Burn Your Skin",
        "What A Nettle Sting Does Inside Your Skin",
        "Nettle Hairs Are Tiny Glass Needles",
    ],
    "cover_top": "NETTLE STING",
    "cover_main": "GLASS NEEDLES",
    "badge": "INSIDE YOUR SKIN",
}
HOOK = {
    "pre": [("A NETTLE", 130, (255, 255, 255)), ("BRUSHES YOUR ARM", 96, C_NET)],
    "act": "BURN!",
    "q": [("20 WHITE", 120, (255, 255, 255)), ("BUMPS.", 120, C_NET), ("WHY?", 150, C_RED)],
}
TIP = ("NETTLE STING TIP", [("DON'T RUB", "HANDS OFF", C_YEL), ("SOAP + TAPE", "HAIRS OUT", C_GRN),
                            ("CAN'T BREATHE?", "CALL 911!", C_RED)], C_NET)
ASK = ("WHICH STING", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1185.0)
BASE = (610.0, 1130.0, 1.55)
ZOOM_STYLE = "spikes"
ZOOM_LEVELS = ("X1", "X80", "X400")
ZOOM_COL = C_NET
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(800, 990), (740, 860), (690, 700), (630, 610), (548, 590), (545, 520), (545, 440)]
CUT_SEG = "acid"
CUT_TEXT = ("ACID", "BURNS", "HOURS")
CAM_KEYS = [("tief", (540, 760, 1.08)), ("gift", (540, 820, 1.05)), ("schwell", (540, 790, 1.08)),
            ("heil", (540, 880, 1.06)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "burns") - 0.25
    V["bumps"] = at("hook", "20") - 0.05
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tief"] = c - 0.05
    c = put("s1", 4.0)
    V["touch"] = at("s1", "Touch") - 0.05
    V["snap"] = at("s1", "snaps") - 0.1
    T["gift"] = c - 0.1
    c = put("s2", 3.2)
    V["inject"] = at("s2", "injects") - 0.05
    T["acid"] = c - 0.1
    c = put("s3", 3.2)
    T["schwell"] = c - 0.1
    c = put("s4", 3.2)
    V["white"] = at("s4", "white") - 0.05
    V["red"] = at("s4", "red") - 0.05
    T["heil"] = c - 0.1
    c = put("e1", 2.2)
    T["tip"] = c - 0.1
    c = put("e2", 3.2)
    V["tip_words"] = [at("e2", "don't"), at("e2", "Wash"), at("e2", "Can't")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ Vorbereitung
def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    im = Image.open(os.path.join(A, "nettle_ki.png")).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    s = 620 / max(im.size)
    G["nettle"] = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    rng = np.random.default_rng(101)
    bumps = []
    while len(bumps) < 20:
        x, y = rng.uniform(-170, 170), rng.uniform(-55, 70)
        if (x / 175) ** 2 + (y / 75) ** 2 < 1:
            bumps.append((SP[0] + x, SP[1] + y, rng.uniform(6, 10), rng.uniform(0, 0.8)))
    G["bumps"] = bumps
    G["chem"] = [dict(s=int(rng.integers(0, 3)), c=int(rng.integers(0, 2)), a=rng.uniform(0, 2 * math.pi),
                      r=abs(rng.normal(0, 1)) * 70 + 15, z=rng.uniform(3.5, 6.0), ph=rng.uniform(0, 6),
                      e=rng.uniform(0, 0.7)) for _ in range(170)]
    G["his"] = [dict(m=int(rng.integers(0, len(MAST))), a=rng.uniform(0, 2 * math.pi), r=rng.uniform(40, 220),
                     d=rng.uniform(0, 0.4), ph=rng.uniform(0, 6)) for _ in range(140)]
    G["shards"] = [dict(s=k % 3, a=rng.uniform(-2.6, -0.5), v=rng.uniform(160, 340), rot=rng.uniform(-8, 8),
                        L=rng.uniform(8, 16)) for k in range(24)]
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX - 180, 860)),
                   ((CX + 300, float(PS.plexus_y(CX + 300))), (CX + 190, 870)),
                   ((CX - 60, float(PS.artery_y(CX - 60))), (CX + 10, 900))]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(170 * np.exp(-(((xs - CX) / 430) ** 2 + ((ys - 760) / 240) ** 2)), 0, 255)
    # Nerven-Mikroskop für den Zwischenschnitt
    bg = G["tissue"].convert("RGB").filter(ImageFilter.GaussianBlur(26))
    arr = np.asarray(bg, np.float32) * 0.35 + np.array((8, 14, 40), np.float32)
    G["micro"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    trunk = [(-40, 1500), (200, 1380), (420, 1260), (600, 1150), (780, 1010), (960, 900), (1140, 840)]
    branches = [[(420, 1260), (380, 1050), (300, 860), (250, 640)],
                [(600, 1150), (640, 960), (700, 760), (720, 560)],
                [(780, 1010), (900, 1100), (1010, 1260), (1120, 1380)],
                [(200, 1380), (150, 1560), (120, 1760)]]
    G["nerves"] = [trunk] + branches
    xt = []
    for p in G["nerves"]:
        for k in range(len(p) - 1):
            for u in (0.25, 0.7):
                x = lerp(p[k][0], p[k + 1][0], u)
                y = lerp(p[k][1], p[k + 1][1], u)
                if 60 < x < W - 60 and 520 < y < 1800:
                    xt.append(dict(x=x, y=y, kind=len(xt) % 2, ang=rng.uniform(0, math.pi), ph=rng.uniform(0, 6),
                                   d=rng.uniform(0, 0.5)))
    G["xtals"] = xt


# ================================================================ Hook-Szene
def nettle_pos(t):
    """Nesselzweig streift von rechts nach links über den Arm; bei V['slice'] genau über der Stelle."""
    ts = V["slice"]
    x = SP[0] + 40 - (t - ts) * 520
    y = SP[1] - 150 + 25 * math.sin(t * 2.2)
    rot = 8 * math.sin(t * 1.7) - 6
    al = clamp((x + 260) / 300) * clamp((1500 - x) / 300)
    return x, y, rot, al


def draw_nettle(lay, x, y, rot, al):
    sp = G["nettle"].rotate(rot, resample=Image.BICUBIC, expand=True)
    if al < 0.99:
        sp.putalpha(sp.getchannel("A").point(lambda v: int(v * al)))
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    sh.putalpha(sp.getchannel("A").point(lambda v: int(v * 0.35)))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(x - sp.size[0] / 2 + 20), int(y - sp.size[1] / 2 + 60)))
    lay.alpha_composite(sp, (int(x - sp.size[0] / 2), int(y - sp.size[1] / 2)))


def bump_state(t):
    """Wie weit die 20 Quaddeln im Hook sichtbar sind."""
    return t - V["bumps"]


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if not healed:
        if t > V["slice"]:                                     # Rötung brennt sich ein
            q = ease_out(clamp((t - V["slice"]) / 1.0))
            K.aa_poly(lay, oval(SP[0], SP[1] + 5, 210 * q, 85 * q, 0), (230, 70, 80, int(70 * q)))
        bt = bump_state(t)
        for k, (x, y, r, dl) in enumerate(G["bumps"]):
            q = ease_out(clamp((bt - dl) / 0.25))
            if q <= 0:
                continue
            rr = r * (q + 0.25 * math.sin(math.pi * clamp((bt - dl) / 0.25)))
            K.aa_poly(lay, oval(x, y, rr * 2.1, rr * 1.7, 0), (235, 90, 100, int(120 * q)))
            K.aa_poly(lay, oval(x, y, rr, rr * 0.8, 0), (250, 240, 236, int(240 * q)))
            d.ellipse([x - rr * 0.4, y - rr * 0.5, x, y - rr * 0.1], fill=(255, 255, 255, int(200 * q)))
        x, y, rot, al = nettle_pos(t)
        if al > 0.01:
            draw_nettle(lay, x, y, rot, al)
        bp = clamp((t - V["slice"]) / 0.35)
        if 0 < bp < 1:
            for j in range(14):
                ang = j * 0.4488 + 0.2
                r0, r1 = 50 + 120 * bp, 90 + 200 * bp
                d.line([(SP[0] + math.cos(ang) * r0, SP[1] + math.sin(ang) * r0 * 0.7),
                        (SP[0] + math.cos(ang) * r1, SP[1] + math.sin(ang) * r1 * 0.7)],
                       fill=(255, 240, 200, int(255 * (1 - bp))), width=8)
    img.alpha_composite(lay)
    if not healed and bump_state(t) > 0 and t < T["zoom"]:
        n = min(20, int(clamp(bump_state(t) / 1.05) * 20) + 1)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(ov)
        s = ease_out(clamp(bump_state(t) / 0.2))
        K.text_stroke(dd, (SP[0] + 10, SP[1] + 190), f"{n} BUMPS", font(ANTON, int(70 + 20 * s)), (255, 255, 255, int(255 * s)),
                      8, "mm", sc=(20, 40, 20))
        img.alpha_composite(ov)
    return img


# ================================================================ Querschnitt
def leaf_drop(t):
    """Blatt kommt runter (0 = Haare über der Haut, 1 = Spitzen berühren die Haut)."""
    return ease(clamp((t - T["tief"]) / 0.6)) * 0.55 + 0.45 * ease(clamp((t - V["touch"]) / 0.35))


def pierce(t):
    """0..1 wie tief die Haare nach dem Abbrechen in der Haut stecken."""
    return ease_out(clamp((t - V["snap"] - 0.1) / 0.35))


def hair_vis(t):
    return ease(clamp((t - T["tief"]) / 0.3)) * (1 - ease(clamp((t - seg_end("gift") + 0.3) / 0.3)))


def chem_level(k, t):
    t0 = V["inject"] + 0.15 * k
    return ease_out(clamp((t - t0) / 0.9))


def bump_level(t):
    up = ease(clamp((t - V.get("white", T["schwell"]) + 0.3) / 1.0))
    down = ease(clamp((t - T["heil"] - 0.2) / 1.6))
    return up * (1 - down)


def red_level(t):
    up = ease(clamp((t - V.get("red", T["schwell"]) + 0.6) / 1.0))
    down = ease(clamp((t - T["heil"] - 0.2) / 1.6))
    return up * (1 - down)


def pain_level(t):
    if t < V.get("inject", 1e9):
        return 0.0
    if t < T["heil"]:
        return clamp((t - V["inject"]) / 0.6)
    return 1 - clamp((t - T["heil"]) / 1.2)


def burst(k, t):
    t0 = T["schwell"] + 0.3 + 0.16 * k
    return ease(clamp((t - t0) / 0.3))


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["heil"] + 0.2 - 0.1 * k) / 1.0))
    return lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k), lerp(sy, ty, mv), mv


def surf_lift(x, t):
    """Oberfläche: 3 kleine weiße Quaddeln über den Einstichen."""
    bl = bump_level(t)
    return sum(46 * bl * math.exp(-((x - s) / 70) ** 2) for s in SITES)


def hair_geom(k, t):
    """(Basis-y, Spitzen-y, Spitze abgebrochen?) eines Haares in Weltkoordinaten."""
    x = SITES[k]
    surf = float(PS.surf(x))
    gap = 70 * (1 - leaf_drop(t))
    tip_y = surf - gap + DEPTH_IN * pierce(t)
    base_y = tip_y - HAIR_L
    return x, base_y, tip_y, t >= V["snap"]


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
    rl = red_level(t)
    if rl > 0.01:                                          # rote Haut (breiter Hof)
        a = (G["heat"] * rl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 50, 90, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
    bl = bump_level(t)
    if bl > 0.01:                                          # 3 weiße Quaddeln
        top = [(x, float(PS.surf(x)) - surf_lift(x, t)) for x in range(-20, W + 21, 10)]
        base = [(x, float(PS.surf(x)) + 4) for x in range(W + 20, -21, -10)]
        K.aa_poly(lay, top + base, (238, 226, 230, int(255 * clamp(bl * 3))))
        d.line(top, fill=(255, 250, 250, 255), width=6)
        for s in SITES:                                    # Flüssigkeit steigt in jede Quaddel
            for j in range(5):
                ph = (t * 0.7 + j / 5 + s / 300) % 1
                x0 = s - 40 + j * 20
                y = float(PS.plexus_y(x0)) - ph * 330
                al = int(200 * bl * math.sin(math.pi * ph))
                d.ellipse([x0 - 7, y - 9, x0 + 7, y + 9], fill=(190, 230, 255, al), outline=(120, 180, 235, al))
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
            K.aa_poly(lay, oval(mx, my, r, r * 0.86, 0.3 * k, 32), (176, 130, 220, al))
            d.ellipse([mx - 15, my - 13, mx + 15, my + 13], fill=(110, 70, 160, al))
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
    # 2 Stoffe aus den Haarspitzen (Histamin magenta, Acetylcholin cyan)
    gone = 1 - clamp((t - T["heil"] - 0.3) / 1.4)
    for v in G["chem"]:
        lv = chem_level(v["s"], t - v["e"] * 0.5)
        if lv <= 0 or gone <= 0:
            continue
        x0, _, ty, _ = hair_geom(v["s"], min(t, seg_end("gift")))
        rr = v["r"] * (0.25 + 0.75 * lv) * (1 + 0.6 * clamp((t - T["acid"]) / 3))
        x = x0 + math.cos(v["a"]) * rr * 1.1 + 3 * math.sin(t * 2 + v["ph"])
        y = ty + 20 + math.sin(v["a"]) * rr * 0.75 + 3 * math.cos(t * 2.3 + v["ph"])
        col = C_HIS if v["c"] == 0 else C_ACH
        r = v["z"]
        al = gone * lv
        d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=col + (int(45 * al),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(230 * al),))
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
    # Blatt + 3 Glas-Brennhaare
    hv = hair_vis(t)
    if hv > 0.01:
        al = int(255 * hv)
        _, b0, _, _ = hair_geom(0, t)
        ly = b0 - 6
        leaf = [(x, ly - 40 + 12 * math.sin(x / 70 + 1.3)) for x in range(-20, W + 21, 20)]
        leaf += [(x, ly + 8 + 10 * math.sin(x / 55)) for x in range(W + 20, -21, -20)]
        K.aa_poly(lay, leaf, (40, 110, 44, al))
        for x in range(0, W, 46):
            d.line([(x, ly - 30), (x + 23, ly - 2)], fill=(90, 160, 80, int(al * 0.6)), width=3)
        for k in range(3):
            x, by, ty, snapped = hair_geom(k, t)
            sq = 0.0
            if t >= V.get("inject", 1e9):
                sq = 0.5 + 0.5 * math.sin((t - V["inject"]) * 9 + k)
            bw = 30 * (1 - 0.25 * sq)
            K.aa_poly(lay, oval(x, by + 10, bw, 34, 0, 24), (190, 230, 200, int(al * 0.9)))   # Sockel (Giftblase)
            d.ellipse([x - 12, by, x + 12, by + 22], fill=C_HIS + (int(al * 0.8),))
            d.ellipse([x - 6, by + 18, x + 6, by + 30], fill=C_ACH + (int(al * 0.8),))
            d.polygon([(x - 11, by + 30), (x + 11, by + 30), (x + 3, ty), (x - 3, ty)], fill=C_GLASS + (int(al * 0.85),))
            d.line([(x - 5, by + 40), (x - 1, ty - 10)], fill=(255, 255, 255, al), width=2)
            if not snapped:
                d.ellipse([x - 8, ty - 4, x + 8, ty + 12], fill=C_GLASS + (al,), outline=(160, 200, 230, al), width=2)
            if t >= V.get("inject", 1e9):                       # Inhalt fließt das Röhrchen runter
                for j in range(6):
                    f = ((t * 2.0) + j / 6 + k * 0.3) % 1
                    yy = lerp(by + 34, ty, f)
                    d.ellipse([x - 4, yy - 4, x + 4, yy + 4], fill=(C_HIS if j % 2 else C_ACH) + (al,))
        if t >= V.get("snap", 1e9):                             # Glassplitter fliegen weg
            dt = t - V["snap"]
            if dt < 1.2:
                for sh in G["shards"]:
                    x0, _, _, _ = hair_geom(sh["s"], V["snap"])
                    y0 = float(PS.surf(x0)) - 6
                    x = x0 + math.cos(sh["a"]) * sh["v"] * dt
                    y = y0 + math.sin(sh["a"]) * sh["v"] * dt + 260 * dt * dt
                    a_ = sh["rot"] * dt
                    L = sh["L"]
                    sa = int(255 * (1 - dt / 1.2))
                    d.polygon([(x + math.cos(a_) * L, y + math.sin(a_) * L), (x - math.sin(a_) * 4, y + math.cos(a_) * 4),
                               (x - math.cos(a_) * L, y - math.sin(a_) * L)], fill=C_GLASS + (sa,))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_world(d, t, seg, cam):
    if seg == "tief" and t >= V["snap"]:
        s = ease_out(clamp((t - V["snap"]) / 0.15))
        K.text_stroke(d, (480, 1700), "SNAP!", font(ANTON, int(110 + 40 * (1 - s))), C_GLASS + (255,), 9, "mm", sc=(20, 40, 60))
        a = int(255 * s)
        K.text_stroke(d, (480, 1590), "3 GLASS TIPS BREAK", font(MONO, 40), (255, 255, 255, a), 5, "mm")
    if seg == "gift" and t >= V["inject"]:
        for k, (txt, col) in enumerate((("HISTAMINE", C_HIS), ("ACETYLCHOLINE", C_ACH))):
            a = int(255 * ease_out(clamp((t - V["inject"] - 0.3 * k) / 0.25)))
            y = 1600 + k * 90
            d.ellipse([170, y - 24, 218, y + 24], fill=col + (a,), outline=(255, 255, 255, a), width=4)
            K.text_stroke(d, (250, y), txt, font(ANTON, 64), col + (a,), 7, "lm", sc=(10, 12, 20))
    if seg == "schwell":
        for k, (w, txt) in enumerate(((V["white"], "WHITE BUMPS"), (V["red"], "RED SKIN"))):
            if t < w:
                continue
            s = ease_out(clamp((t - w) / 0.15))
            col = (250, 245, 245) if k == 0 else (255, 80, 110)
            K.text_stroke(d, (480, 1600 + k * 100), txt, font(ANTON, int(70 + 24 * (1 - s))), col + (255,), 8, "mm",
                          sc=(20, 16, 20))


def dyn_anchor(l1, t):
    if l1 == "NETTLE HAIR":
        x, by, ty, _ = hair_geom(2, t)
        return (x + 6, (by + ty) / 2)
    if l1 == "PAIN NERVE":
        return B.path_point(PS.G["nerve_paths"][1], 0.5)
    if l1 == "WHITE BUMP":
        x = SITES[2]
        return (x, float(PS.surf(x)) - surf_lift(x, t) * 0.6)
    return (CX, 800)


# ================================================================ Zwischenschnitt: Nerven-Mikroskop mit Säure-Kristallen
def xtal_on(x, t):
    q = Q(CUT_SEG, t)
    return ease_out(clamp((q - 0.1 - x["d"] * 0.5) / 0.15))


def frame_cut(t):
    img = G["micro"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q(CUT_SEG, t)
    fire = clamp((q - 0.15) / 0.2)
    for i, p in enumerate(G["nerves"]):
        w = 70 if i == 0 else 38
        d.line(p, fill=(150, 110, 40, 255), width=w + 14, joint="curve")
        d.line(p, fill=(240, 200, 90, 255), width=w, joint="curve")
        d.line([(x - 6, y - 10) for x, y in p], fill=(255, 240, 180, 200), width=max(6, w // 5), joint="curve")
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if fire > 0:                                         # Impulse rasen den Nerv entlang (immer wieder)
        for i, p in enumerate(G["nerves"]):
            pts = p if i == 0 else list(reversed(p))
            for k in range(3):
                pos = (t * 0.9 + k / 3 + i * 0.17) % 1
                x, y = B.path_point(pts, pos)
                for rr, al in ((34, 60), (20, 130), (9, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 220, int(al * fire)))
    for x in G["xtals"]:                                  # Kristalle docken an und stechen
        on = xtal_on(x, t)
        if on <= 0:
            continue
        cx, cy = x["x"], x["y"]
        jig = 3 * math.sin(t * 20 + x["ph"])
        a = int(255 * on)
        if x["kind"] == 0:                                # Oxalsäure: lange Nadeln
            for j in range(3):
                ang = x["ang"] + j * 1.05
                L = 46 * on
                d.line([(cx - math.cos(ang) * L + jig, cy - math.sin(ang) * L),
                        (cx + math.cos(ang) * L + jig, cy + math.sin(ang) * L)], fill=C_ACID + (a,), width=7)
                d.line([(cx - math.cos(ang) * L + jig, cy - math.sin(ang) * L - 2),
                        (cx + math.cos(ang) * L + jig, cy + math.sin(ang) * L - 2)], fill=(245, 255, 220, a), width=2)
        else:                                             # Weinsäure: Prismen
            s = 30 * on
            c, sn = math.cos(x["ang"]), math.sin(x["ang"])
            pts = [(cx + jig + px * c - py * sn, cy + px * sn + py * c) for px, py in
                   ((-s, -s * 0.6), (0, -s), (s, -s * 0.6), (s, s * 0.6), (0, s), (-s, s * 0.6))]
            d.polygon(pts, fill=(170, 240, 120, a), outline=(240, 255, 210, a))
            d.line([pts[1], pts[4]], fill=(240, 255, 210, a), width=2)
        if on > 0.9 and math.sin(t * 13 + x["ph"] * 3) > 0.55:    # Funke = Nerv feuert
            for j in range(6):
                ang = j * 1.047 + x["ph"]
                d.line([(cx + math.cos(ang) * 24, cy + math.sin(ang) * 24),
                        (cx + math.cos(ang) * 44, cy + math.sin(ang) * 44)], fill=(255, 245, 160, 255), width=4)
    # Stundenuhr
    cx, cy, R = 860, 720, 92
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(10, 14, 20, 220), outline=C_ACID + (255,), width=6)
    for k in range(12):
        ang = k / 12 * 2 * math.pi
        d.line([(cx + math.sin(ang) * (R - 14), cy - math.cos(ang) * (R - 14)),
                (cx + math.sin(ang) * (R - 4), cy - math.cos(ang) * (R - 4))], fill=(255, 255, 255, 255), width=4)
    hrs = 12 * ease(clamp((q - 0.2) / 0.75))
    ang = hrs / 12 * 2 * math.pi
    d.pieslice([cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12], -90, -90 + hrs / 12 * 360, fill=C_ACID + (110,))
    d.line([(cx, cy), (cx + math.sin(ang) * (R - 20), cy - math.cos(ang) * (R - 20))], fill=(255, 255, 255, 255), width=7)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.5)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    K.text_stroke(ImageDraw.Draw(ov), (cx, cy + R + 44), f"{int(hrs)} H", font(ANTON, 60), (255, 255, 255, 255), 6, "mm")
    img.alpha_composite(ov)
    return img


def overlay_cut(d, t):
    q = Q(CUT_SEG, t)
    K.draw_label(d, 285, 800, 110, 660, "PAIN NERVE", "NERVE ENDING", clamp((q - 0.02) / 0.15))
    if q > 0.2:
        xo = next(x for x in G["xtals"] if x["kind"] == 0 and x["y"] > 1200)
        xt = next(x for x in G["xtals"] if x["kind"] == 1 and x["y"] > 1000)
        K.draw_label(d, xo["x"], xo["y"], 130, 1560, "OXALIC ACID", "NEEDLES", clamp((q - 0.2) / 0.15))
        K.draw_label(d, xt["x"], xt["y"], min(xt["x"] + 120, K.SAFE_RIGHT - 180), 1180, "TARTARIC ACID", "CRYSTALS",
                     clamp((q - 0.3) / 0.15))
    if q > 0.5:
        s = ease_out(clamp((q - 0.5) / 0.12))
        K.text_stroke(d, (480, 1700), "STILL BURNING!", font(ANTON, int(80 + 30 * s)), C_ACID + (255,), 8, "mm", sc=(20, 30, 10))
    K.text_stroke(d, (K.SAFE_RIGHT - 120, 560), "X2000", font(MONO, 44), C_NET + (255,), 5, "mm")


def shakes():
    return ((V["slice"], 20), (V["bumps"], 10), (V["snap"] + 0.05, 16), (V["inject"], 10), (T["schwell"] + 0.3, 10))


def flashes():
    return ((V["slice"], 0.85, False), (T["tief"], 0.6, True), (V["snap"], 0.45, False), (T["gift"], 0.3, False),
            (T["acid"], 0.6, True), (T["schwell"], 0.4, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq, tb = V["slice"], V["question"], V["bumps"]
    ev = [(0.0, "whoosh", 0.5), (max(0.0, ts - 0.6), "whoosh", 0.7), (ts, "hit", 0.6), (ts, "zap", 0.7),
          (ts + 0.1, "crackle", 0.6), (tq + 0.2, "whoosh", 0.5)]
    ev += [(tb + G["bumps"][k][3], "pop", 0.35) for k in range(0, 20, 2)]
    ev += [(S["tief"], "glitch", 0.6), (V["touch"], "tick", 0.5), (V["snap"], "creak", 0.8), (V["snap"], "hit", 0.6), (V["snap"] + 0.05, "sparkle", 0.6),
           (V["snap"] + 0.15, "stretch", 0.6), (V["snap"] + 0.3, "hit", 0.5)]
    ev += [(V["inject"] + 0.1 * k, "drip", 0.5) for k in range(4)]
    ev += [(V["inject"] + 0.3, "zap", 0.5), (S["gift"] + D["gift"] * 0.7, "crackle", 0.4)]
    ev += [(S["acid"], "glitch", 0.5), (S["acid"] + 0.1, "whoosh", 0.6)]
    ev += [(S["acid"] + D["acid"] * (0.15 + 0.11 * k), "zap", 0.35) for k in range(7)]
    ev += [(S["acid"] + D["acid"] * 0.3, "tick", 0.4), (S["acid"] + D["acid"] * 0.55, "rise", 0.5)]
    ev += [(S["schwell"] + 0.3 + 0.16 * k, "pop", 0.7) for k in range(len(MAST))]
    ev += [(V["white"], "bubble", 0.6), (V["white"] + 0.1, "stretch", 0.6), (V["red"], "rise", 0.5)]
    ev += [(S["heil"] + 0.2, "gulp", 0.5), (S["heil"] + 0.7, "gulp", 0.4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["ask"] + D["ask"] * 0.7, "pop", 0.4)]
    return ev


def cover_time():
    return T["gift"] + (seg_end("gift") - T["gift"]) * 0.8


COVER_FOCUS = (540, 760, 1.8)


def cover_inset():
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for (x, y, r, _) in G["bumps"]:
        K.aa_poly(lay, oval(x, y, r * 2.1, r * 1.7, 0), (235, 90, 100, 120))
        K.aa_poly(lay, oval(x, y, r, r * 0.8, 0), (250, 240, 236, 240))
    draw_nettle(lay, SP[0] + 40, SP[1] - 150, -6, 1.0)
    img.alpha_composite(lay)
    return img.crop((int(SP[0] - 240), int(SP[1] - 330), int(SP[0] + 240), int(SP[1] + 150)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
