"""Holzsplitter im Finger, Skorpion-v3-Look (12.12.2026), Alltagsverletzung, Sprecher Liam.

Fakten (Cleveland Clinic / Mayo Clinic „Splinter removal“, CDC Tetanus): Splitter bringt Keime mit;
Schmerznerven melden sofort; weiße Blutkörperchen kommen; nach 1-2 Tagen kann sich Eiter bilden;
kleine, oberflächliche Splitter können vom Körper nach draußen geschoben werden (einige Tage);
Erste Hilfe: waschen, mit sauberer Pinzette im selben Winkel herausziehen; Arzt bei Rötung/Schwellung,
tiefen Splittern oder wenn die letzte Tetanus-Impfung bei verschmutzter Wunde über 5 Jahre her ist.

Neu (Stil-Log): Finger auf altem Holzbrett bei Tageslicht, Röntgen-Scan-Balken beim Zoom, Querschnitt in
Bernstein/Orange, KI-Splitter-Sprite im Gewebe, Keime als grüne Stäbchen, Eiter-Tasche, Splitter wandert raus,
Körper in Rauchglas mit orangen Nerven.

Aufruf: python3 video-studio/koerper.py splitter [--preview]
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, clamp, ease, ease_out, ease_in, lerp
import koerper_papierschnitt as PS
import koerper_v3basis as B
from koerper_v3basis import T, V, G, Q, seg_end, oval, C_RED, C_YEL, C_GRN, C_CYA

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-12-splinter-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_GERM = (120, 230, 70)
C_PUS = (240, 222, 140)
ANG = math.radians(36)                  # Splitter zeigt nach rechts unten
UX, UY = math.cos(ANG), math.sin(ANG)
STIP = (CX + 190, 900.0)                # Spitze, wenn ganz drin

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "Careful with that old plank. Stuck! What happens if you leave it in?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "A 1 centimeter splinter rips into your finger, and germs ride in with it.", 0.3),
    ("s2", "Pain nerves fire in under 1 second. The signal races to your brain.", 0.3),
    ("s3", "White blood cells rush in to eat the germs.", 0.3),
    ("s4", "Within 1 or 2 days, dead cells and germs pile up as pus.", 0.3),
    ("s5", "That pus pocket slowly pushes the splinter up and out, and new skin grows.", 0.4),
    ("e1", "Small splinters often work their way out in a few days!", 0.6),
    ("e2", "Tip: wash it, use clean tweezers, and see a doctor if it is red after 2 days, "
           "or your last tetanus shot was over 5 years ago.", 0.3),
    ("e3", "What should we zoom into next?", 0.7),
]
STAGES = [
    (1, "IT'S IN!", "FIRST SECOND", C_RED, ["tief"]),
    (2, "PAIN ALARM", "UNDER 1 SEC", C_YEL, ["nerv", "cut"]),
    (3, "DEFENSE", "1-2 DAYS", C_GRN, ["abwehr", "eiter"]),
    (4, "PUSH OUT", "A FEW DAYS", C_CYA, ["raus", "zu"]),
]
SUBS = {
    "tief": ("THE SPLINTER RIPS IN", "GERMS RIDE ALONG"),
    "nerv": ("PAIN NERVES", "FIRE INSTANTLY"),
    "cut": ("THE SIGNAL RACES", "TO YOUR BRAIN"),
    "abwehr": ("WHITE BLOOD CELLS", "EAT THE GERMS"),
    "eiter": ("DEAD CELLS + GERMS", "BECOME PUS"),
    "raus": ("THE PUS POCKET", "PUSHES IT OUT"),
    "zu": ("NEW SKIN", "GROWS BACK"),
}
HP = [("tief", 84), ("nerv", 72), ("cut", 64), ("abwehr", 66), ("eiter", 70), ("raus", 86), ("zu", 95), ("heil", 100)]
LABELS = [
    ("tief", 0.2, None, (CX + 180, 760), "SPLINTER", "1 CM OF WOOD"),
    ("tief", 0.6, None, (CX - 310, 1150), "GERMS", "RIDE IN"),
    ("nerv", 0.1, (494, 740), (220, 860), "PAIN NERVE", "FIRING"),
    ("abwehr", 0.15, None, (CX + 160, 1100), "WHITE BLOOD", "CELLS"),
    ("eiter", 0.2, None, (CX + 170, 1060), "PUS", "DEAD CELLS + GERMS"),
    ("raus", 0.25, None, (CX - 330, 860), "PUSHED", "UP + OUT"),
    ("zu", 0.1, None, (CX + 170, 780), "NEW SKIN", ""),
]
ORDER = ["hook", "zoom", "tief", "nerv", "cut", "abwehr", "eiter", "raus", "zu", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "What a Splinter Does Inside Your Finger",
        "What Happens If You Never Pull Out a Splinter",
        "Splinter in Your Finger: The 4 Stages Inside",
    ],
    "cover_top": "SPLINTER",
    "cover_main": "LEFT INSIDE",
    "badge": "4 STAGES  >  DAYS",
}
HOOK = {
    "pre": [("CAREFUL,", 120, (255, 255, 255)), ("OLD WOOD...", 150, C_YEL)],
    "act": "STUCK!",
    "q": [("WHAT IF YOU", 84, (255, 255, 255)), ("LEAVE IT", 150, (240, 170, 80)), ("IN THERE?", 84, (255, 255, 255))],
}
TIP = ("FIRST AID TIP", [("WASH IT", "SOAP + WATER", C_GRN), ("TWEEZERS", "CLEAN, SAME ANGLE", C_GRN),
                         ("RED 2 DAYS?", "SEE A DOCTOR!", C_RED)], C_GRN)
ASK = ("WHAT SHOULD WE", "ZOOM INTO NEXT?")
HEAL_WORD = "HEALED!"
SP = (742.0, 1238.0)
BASE = (640.0, 1110.0, 1.35)
ZOOM_STYLE = "scan"
ZOOM_LEVELS = ("X1", "X100", "X400")
ZOOM_COL = (255, 190, 90)
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(205, 1185), (250, 1060), (340, 860), (400, 660), (470, 600), (540, 570), (545, 510), (545, 440)]
CUT_SEG = "cut"
CUT_TEXT = ("BRAIN", "PAIN ALARM", "OUCH!")
CUT_COL = (255, 180, 80)
CAM_KEYS = [("tief", (560, 860, 1.1)), ("nerv", (520, 860, 1.15)), ("abwehr", (560, 920, 1.08)),
            ("eiter", (580, 880, 1.15)), ("raus", (520, 800, 1.1)), ("zu", (440, 760, 1.25)),
            ("heil", (540, 880, 1.1)), ("tip", (540, 900, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Stuck")
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["tief"] = c - 0.05
    c = put("s1", 3.0)
    T["nerv"] = c - 0.1
    c = put("s2", 3.6)
    T["cut"] = max(T["nerv"] + 1.5, at("s2", "The signal") - 0.1)
    T["abwehr"] = c - 0.1
    c = put("s3", 2.4)
    T["eiter"] = c - 0.1
    c = put("s4", 2.8)
    T["raus"] = c - 0.1
    c = put("s5", 3.8)
    T["zu"] = at("s5", "and new skin") - 0.1
    T["heil"] = c - 0.1
    c = put("e1", 2.4)
    T["tip"] = c - 0.1
    c = put("e2", 2.6)
    V["tip_words"] = [at("e2", "wash"), at("e2", "tweezers"), at("e2", "doctor")]
    T["ask"] = c - 0.1
    c = put("e3", 1.8)
    T["loop"] = c
    T["end"] = c + 0.6


# ================================================================ Sprite
def splinter_sprite(length, ang):
    """KI-Splitter: lange Achse per PCA waagerecht, Spitze nach rechts, dann um ang drehen. Liefert (Bild, Spitze)."""
    im = Image.open(os.path.join(A, "splinter_ki.png")).convert("RGBA")
    a = np.asarray(im.getchannel("A")) > 60
    ys, xs = np.nonzero(a)
    cx, cy = xs.mean(), ys.mean()
    cov = np.cov(np.stack([xs - cx, ys - cy]))
    ev, evec = np.linalg.eigh(cov)
    vx, vy = evec[:, 1]
    rot = math.degrees(math.atan2(vy, vx))
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    a = np.asarray(im.getchannel("A"), np.float32) / 255
    wl = a[:, : im.size[0] // 4].sum()
    wr = a[:, -im.size[0] // 4:].sum()
    if wr > wl:                         # dünnes Ende (Spitze) nach rechts
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    s = length / im.size[0]
    im = im.resize((int(im.size[0] * s), max(6, int(im.size[1] * s * 1.6))), Image.LANCZOS)
    im = im.rotate(-math.degrees(ang), resample=Image.BICUBIC, expand=True)
    a = np.asarray(im.getchannel("A")) > 60
    ys, xs = np.nonzero(a)
    k = np.argmax(xs * math.cos(ang) + ys * math.sin(ang))
    return im, (xs[k], ys[k])


def prepare():
    PS.prepare()
    G["tissue"] = Image.open(os.path.join(A, "tissue_ki.png")).convert("RGBA").resize((W, H))
    G["scene"] = Image.open(os.path.join(A, "scene_ki.png")).convert("RGBA").resize((W, H))
    G["spl_big"] = splinter_sprite(600, ANG)
    G["spl_small"] = splinter_sprite(190, math.radians(152))
    rng = np.random.default_rng(17)
    G["germs"] = [dict(f=rng.uniform(0.0, 0.6), o=rng.normal(0, 26), a=rng.uniform(0, math.pi), d=rng.uniform(0, 1),
                       eat=rng.uniform(0.1, 0.95), late=rng.random() < 0.4) for _ in range(46)]
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX + 40, 860)),
                   ((CX + 300, float(PS.plexus_y(CX + 300))), (CX + 200, 950)),
                   ((CX - 60, float(PS.artery_y(CX - 60))), (CX + 90, 980)),
                   ((CX + 200, float(PS.artery_y(CX + 200))), (CX + 150, 860)),
                   ((CX - 200, float(PS.plexus_y(CX - 200))), (CX - 20, 790))]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(150 * np.exp(-(((xs - CX - 80) / 300) ** 2 + ((ys - 840) / 240) ** 2)), 0, 255)


# ================================================================ Hook-Szene
def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed and t < ts:                    # Finger rutscht übers Brett: Bewegungslinien
        for k in range(5):
            ph = (t * 2.2 + k / 5) % 1
            y = SP[1] - 60 + k * 16
            x0 = SP[0] - 120 - 300 * ph
            d.line([(x0, y), (x0 - 140, y)], fill=(255, 255, 255, int(160 * (1 - ph))), width=5)
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.8))
        K.aa_poly(lay, oval(SP[0] - 4, SP[1] - 8, 30 * q, 16 * q, 0), (220, 70, 70, int(110 * q)))
        im, (tx, ty) = G["spl_small"]
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(im, (int(SP[0] - 6 - tx), int(SP[1] - 10 - ty)), im)
        lay.alpha_composite(tmp)
        K.aa_poly(lay, oval(SP[0] - 6, SP[1] - 10, 4, 4, 0), (120, 10, 20, 255))
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1 and not healed:
        mx, my = SP
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 50 + 160 * bp, 120 + 240 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)], fill=(255, 250, 230, int(255 * (1 - bp))), width=10)
    img.alpha_composite(lay)
    return img


# ================================================================ Querschnitt
def spl_offset(t):
    """Wie weit die Spitze gegenüber STIP entlang der Achse zurück liegt (px)."""
    if t < T["tief"]:
        return 900.0
    q = Q("tief", t)
    slide = 520 * (1 - ease_out(clamp(q / 0.25)))
    out = 0.0
    if t >= T["raus"]:
        out = 620 * ease_in(clamp((t - T["raus"]) / max(0.5, T["zu"] - T["raus"] + 0.6)))
    return slide + out


def spl_tip(t):
    o = spl_offset(t)
    return STIP[0] - UX * o, STIP[1] - UY * o


def on_splinter(f, t):
    """Punkt auf dem Splitter: f = 0 Spitze ... 1 Ende (600 px)."""
    tx, ty = spl_tip(t)
    return tx - UX * 600 * f, ty - UY * 600 * f


def germ_pos(g, t):
    if t < T["tief"]:
        return None
    x, y = on_splinter(g["f"], t)
    nx, ny = -UY, UX
    spread = ease(clamp((t - T["nerv"]) / 3.0))
    x += nx * g["o"] * (1 + 1.5 * spread) + 30 * spread * math.cos(g["a"]) + 3 * math.sin(t * 4 + g["d"] * 9)
    y += ny * g["o"] * (1 + 1.5 * spread) + 30 * spread * math.sin(g["a"])
    a = 1.0
    if g["late"]:
        a *= clamp((t - T["nerv"] - g["d"] * 2) / 0.3)
    te = T["abwehr"] + (seg_end("eiter") - T["abwehr"]) * g["eat"]
    a *= 1 - clamp((t - te) / 0.25)
    return (x, y, a) if a > 0.02 else None


def pus_level(t):
    up = ease(clamp((t - T["eiter"]) / 1.4))
    down = ease(clamp((t - T["raus"] - 0.8) / max(0.5, T["zu"] - T["raus"])))
    return up * (1 - down)


def fire_level(t):
    if t < T["nerv"]:
        return 0.3 * clamp((t - T["tief"] - 0.4) / 0.5)
    if t < T["abwehr"]:
        return 1.0
    if t < T["raus"]:
        return lerp(0.7, 0.3, clamp((t - T["abwehr"]) / (T["raus"] - T["abwehr"])))
    return 0.3 * (1 - clamp((t - T["raus"]) / 1.2))


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["abwehr"] - 0.12 * k) / 1.3))
    leave = ease(clamp((t - T["raus"] - 0.3) / 1.2))
    x = lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k)
    y = lerp(sy, ty, mv) + 380 * leave
    return x, y, 1 - leave


def entry_point(t):
    surf_x = CX - 120
    return surf_x, float(PS.surf(surf_x))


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
    # Entzündung (warm)
    hl = ease(clamp((t - T["abwehr"]) / 1.0)) * (1 - ease(clamp((t - T["raus"]) / 2.0)))
    if hl > 0.01:
        a = (G["heat"] * hl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 80, 30, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
    # Nerven feuern
    fl = fire_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 31 + path[0][0])
            d.line(path, fill=(255, 150, 40, int(170 * fl * fk)), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.4 + pulse / (1 + 4 * fl)) % 1)
                x, y = B.path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 245, 190, int(al * fl)))
    # Eiter-Tasche um den Splitter
    pl = pus_level(t)
    if pl > 0.01:
        cx, cy = on_splinter(0.22, t)
        L, Wd = 230 * (0.5 + 0.5 * pl), 110 * pl
        pts = oval(cx, cy, L, Wd, ANG, 40)
        K.aa_poly(lay, oval(cx, cy, L + 14, Wd + 14, ANG, 40), (200, 120, 60, int(120 * pl)))
        K.aa_poly(lay, pts, C_PUS + (int(225 * pl),))
        K.aa_poly(lay, oval(cx - 20, cy - 20, L * 0.5, Wd * 0.35, ANG, 30), (255, 245, 200, int(150 * pl)))
        rng = np.random.default_rng(3)
        for j in range(26):
            u, v = rng.uniform(-0.8, 0.8), rng.uniform(-0.7, 0.7)
            x = cx + UX * L * u - UY * Wd * v
            y = cy + UY * L * u + UX * Wd * v
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(190, 170, 110, int(200 * pl)))
    # Keime
    for g in G["germs"]:
        p = germ_pos(g, t)
        if p is None:
            continue
        x, y, a = p
        ca, sa = math.cos(g["a"]), math.sin(g["a"])
        d.line([(x - ca * 10, y - sa * 10), (x + ca * 10, y + sa * 10)], fill=(40, 110, 30, int(255 * a)), width=11)
        d.line([(x - ca * 10, y - sa * 10), (x + ca * 10, y + sa * 10)], fill=C_GERM + (int(255 * a),), width=7)
    # Weiße Blutkörperchen
    if t >= T["abwehr"]:
        for k in range(len(G["immune"])):
            x, y, al = immune_pos(k, t)
            alpha = int(255 * al * clamp((t - T["abwehr"]) * 6))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 36 * (1 + 0.13 * math.sin(3 * ang + t * 4 + k) + 0.07 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (246, 240, 226, alpha))
            d.line(pts + [pts[0]], fill=(180, 160, 130, alpha), width=3)
            d.ellipse([x - 14, y - 9, x + 12, y + 11], fill=(160, 110, 180, alpha))
            eaten = int(clamp((t - T["abwehr"] - 0.6) / 1.5) * 3)
            for q in range(eaten):
                d.line([(x + 2 - q * 10, y + 16), (x + 12 - q * 10, y + 16)], fill=C_GERM + (alpha,), width=6)
    # Splitter (KI-Sprite)
    o = spl_offset(t)
    if o < 880:
        im, (tx, ty) = G["spl_big"]
        sx, sy = spl_tip(t)
        al = 1 - clamp((o - 560) / 120)
        sp = im
        if al < 0.99:
            sp = im.copy()
            sp.putalpha(sp.getchannel("A").point(lambda v: int(v * al)))
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(sp, (int(sx - tx), int(sy - ty)), sp)
        lay.alpha_composite(tmp)
    # Wunde schließt sich (neue Haut)
    ex, ey = entry_point(t)
    if t >= T["tief"] and t < T["zu"]:
        K.aa_poly(lay, oval(ex + 10, ey + 6, 26, 12, ANG), (120, 30, 30, 200))
    if t >= T["zu"]:
        for j in range(8):
            x, y = ex + UX * 18 * j, ey + 8 + UY * 18 * j
            g = ease_out(clamp((t - T["zu"] - j * 0.05) / 0.4)) * (1 - clamp((t - seg_end("zu") + 0.3) / 0.3))
            for s in (-1, 1):
                rr = 8 * g
                d.ellipse([x + s * 9 - rr, y - rr, x + s * 9 + rr, y + rr], fill=(250, 200, 170, int(255 * g)),
                          outline=(200, 130, 100, int(255 * g)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def dyn_anchor(l1, t):
    if l1 == "SPLINTER":
        return on_splinter(0.1, t)
    if l1 == "GERMS":
        return on_splinter(0.35, t)
    if l1 == "WHITE BLOOD":
        x, y, _ = immune_pos(1, t)
        return (x, y)
    if l1 == "PUS":
        return on_splinter(0.22, t)
    if l1 == "PUSHED":
        return on_splinter(0.55, t)
    if l1 == "NEW SKIN":
        return entry_point(t)
    return (CX, 800)


def shakes():
    return ((V["slice"], 30), (T["tief"] + 0.12, 22))


def flashes():
    return ((V["slice"], 0.9, False), (T["tief"], 0.8, True), (T["cut"], 0.6, True),
            (T["abwehr"], 0.4, False), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts = V["slice"]
    ev = [(x, "creak", 0.35) for x in np.arange(0.15, ts - 0.2, 0.45)]
    ev += [(ts - 0.1, "whoosh", 0.7), (ts, "hit", 0.9), (ts, "boom", 0.6), (ts + 0.03, "crackle", 0.7),
           (ts + 0.05, "squish", 0.5)]
    ev += [(S["tief"], "glitch", 0.7), (S["tief"] + 0.05, "creak", 0.8), (S["tief"] + 0.15, "boom", 0.5),
           (S["tief"] + 0.15, "hit", 0.5), (S["tief"] + D["tief"] * 0.6, "wiggle", 0.4)]
    ev += [(S["nerv"] + x, "zap", 0.7 - 0.1 * (k % 2)) for k, x in enumerate(np.arange(0.05, D["nerv"] - 0.2, 0.4))]
    ev += [(S["nerv"] + 0.5, "heartbeat", 0.7)]
    ev += [(S["abwehr"] + 0.1, "wiggle", 0.6), (S["abwehr"] + 0.8, "gulp", 0.5), (S["abwehr"] + 1.3, "gulp", 0.5)]
    ev += [(S["eiter"] + 0.1, "bubble", 0.7), (S["eiter"] + 0.8, "squish", 0.5), (S["eiter"] + 1.4, "bubble", 0.5)]
    ev += [(S["raus"] + 0.2, "stretch", 0.7), (S["raus"] + D["raus"] * 0.7, "pop", 0.7), (S["raus"] + 0.6, "creak", 0.4)]
    ev += [(S["zu"] + x, "pop", 0.4) for x in (0.05, 0.2, 0.35, 0.5)]
    return ev


def cover_time():
    return T["eiter"] + (seg_end("eiter") - T["eiter"]) * 0.85


COVER_FOCUS = (600, 860, 1.8)


def cover_inset():
    img = frame_scene(V["slice"] + 1.0)
    return img.crop((int(SP[0] - 260), int(SP[1] - 280), int(SP[0] + 220), int(SP[1] + 200)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
