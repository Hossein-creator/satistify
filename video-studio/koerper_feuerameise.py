"""Feuerameisen-Stich im Skorpion-v3-Look (17.12.2026), Tier-Stich, Sprecher Liam.

Fakten:
- Rote Feuerameisen (Solenopsis invicta) beißen sich zuerst mit den Kiefern (Mandibeln) in der Haut fest und
  stechen dann mit dem Stachel am Hinterleib. Sie drehen sich dabei im Kreis und stechen mehrmals, so entsteht
  ein Ring aus Stichen (deShazo et al. 1990, J Allergy Clin Immunol 85:? „Fire ant attacks“; AAAAI „Fire Ants“).
- Das Gift besteht zu über 95 % aus Alkaloiden (Piperidine, „Solenopsine“). Sie töten Hautzellen ab und
  machen den brennenden Schmerz, daher der Name (deShazo et al. 1990; Haight & Tschinkel 2003, J Insect Physiol).
- Innerhalb von etwa 24 Stunden bildet sich eine weiße Pustel. Sie ist steril, also abgestorbene Zellen, kein
  Eiter durch Keime (AAAAI „Fire Ant Stings“; deShazo et al. 1990).
- Die Pustel heilt in etwa einer Woche ab (3-10 Tage, deShazo et al. 1990). Aufkratzen/Aufstechen kann sie
  entzünden (Mayo Clinic „Fire ant stings“: nicht kratzen, Pustel nicht öffnen).
- Erste Hilfe (Mayo Clinic): mit Wasser und Seife waschen, kühlen (Kühlpack), nicht aufstechen.
  Atemnot oder Schwellung im Gesicht: Notruf (Allergie, selten).

Neu (Stil-Log): Fuß im Gras mit krabbelnden Feuerameisen und Erdhügel (KI), neuer Zoom „ring“ (8 Stichpunkte
im Kreis + kreisender Pfeil), Code-Ameise im Querschnitt beißt mit Kiefern zu und sticht mit dem Hinterleib,
feuerrote Gift-Funken, Zellen werden grau und reißen auf, gelbe Schmerz-Blitze den Nerv hoch, weiße Pustel
wölbt sich aus der Haut. Zwischenschnitt: Haut von oben (KI), Ameise hält sich mit den Kiefern fest und dreht
sich im Kreis, bei jedem Halt ein neuer roter Stich. Querschnitt sandstein-beige mit Glut-Orange und Türkis.

Aufruf: python3 video-studio/koerper.py feuerameise [--preview]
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

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-17-fire-ant-sting-en")
A = os.path.join(OUT_DIR, "assets")
CX = 540.0
C_FIRE = (255, 110, 30)       # Glut-Orange: Gift
C_ANT = (150, 40, 18)         # Ameise rot-braun
C_ANT2 = (90, 22, 10)
C_PUS = (246, 242, 226)       # Pustel
C_DEAD = (150, 150, 150)

SPEED = {"hook": 1.1}
VOICE = [
    ("hook", "A red fire ant, just 3 millimeters long, on your foot. Sting! Why does it burn like fire?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "First it bites into your skin with its 2 jaws. Then it stabs in the 1 stinger on its back end.", 0.3),
    ("s2", "Still holding on, it spins around and stings again and again, in a ring.", 0.3),
    ("s3", "Its venom is over 95 percent alkaloids. They kill your skin cells, and that's the burning.", 0.3),
    ("s4", "Within 24 hours, a white bump forms. It's dead cells, not germs.", 0.4),
    ("e1", "Your body cleans it up, and it heals in about 7 days.", 0.5),
    ("e2", "Tip: wash it with soap and water, add a cold pack, and never pop it.", 0.3),
    ("e3", "Which sting should we zoom into next?", 0.7),
]
STAGES = [
    (1, "BITE + STING", "1 SECOND", C_RED, ["grab"]),
    (2, "RING OF STINGS", "SECONDS", C_YEL, ["circle"]),
    (3, "BURNING", "MINUTES", C_FIRE, ["burn"]),
    (4, "WHITE BUMP", "24 HOURS", C_PUS, ["pustule"]),
]
SUBS = {
    "grab": ("JAWS HOLD ON", "STINGER STABS"),
    "circle": ("IT SPINS", "STINGS AGAIN"),
    "burn": ("95% ALKALOIDS", "CELLS DIE"),
    "pustule": ("WHITE BUMP", "DEAD CELLS"),
}
HP = [("grab", 84), ("circle", 70), ("burn", 52), ("pustule", 48), ("heil", 100)]
LABELS = [
    ("grab", 0.1, None, (CX - 330, 650), "JAWS", "GRIP THE SKIN"),
    ("grab", 0.55, None, (CX + 250, 1180), "STINGER", "VENOM IN"),
    ("burn", 0.15, None, (CX + 250, 1200), "DEAD CELLS", "TURN GREY"),
    ("burn", 0.55, None, (CX - 330, 1560), "PAIN NERVE", "BURNING!"),
    ("pustule", 0.2, None, (CX + 260, 720), "PUSTULE", "WHITE BUMP"),
    ("pustule", 0.6, None, (CX - 330, 1180), "NO GERMS", "JUST DEAD CELLS"),
]
ORDER = ["hook", "zoom", "grab", "circle", "burn", "pustule", "heil", "tip", "ask", "loop"]
META = {
    "titles": [
        "Why A Fire Ant Sting Burns Like Fire",
        "What Fire Ant Venom Does Inside Your Skin",
        "Never Pop A Fire Ant Bump, Here's Why",
    ],
    "cover_top": "FIRE ANT",
    "cover_main": "WHY IT BURNS",
    "badge": "95% ALKALOIDS",
}
HOOK = {
    "pre": [("A FIRE ANT", 110, (255, 255, 255)), ("ON YOUR FOOT", 110, C_FIRE)],
    "act": "STING!",
    "q": [("WHY DOES", 96, (255, 255, 255)), ("IT BURN", 120, (255, 255, 255)), ("LIKE FIRE?", 130, C_FIRE)],
}
TIP = ("FIRE ANT STING", [("WASH IT", "SOAP + WATER", C_GRN), ("COLD PACK", "EASES THE BURN", C_CYA),
                          ("NEVER POP", "THE WHITE BUMP", C_YEL)], C_FIRE)
ASK = ("WHICH STING", "SHOULD BE NEXT?")
HEAL_WORD = "HEALED!"
SP = (560.0, 1060.0)
BASE = (560.0, 1050.0, 1.3)
ZOOM_STYLE = "ring"
ZOOM_LEVELS = ("X1", "X60", "X300")
ZOOM_COL = C_FIRE
KI_BODY = os.path.join(A, "body_ki.png")
BODY_START = [(470, 1500), (468, 1380), (470, 1250), (480, 1110), (505, 1040), (540, 900)]
CUT_SEG = "circle"
CUT_TEXT = ("RING OF STINGS", "SAME ANT", "AGAIN")
CAM_KEYS = [("grab", (540, 820, 1.0)), ("burn", (540, 980, 1.04)), ("pustule", (540, 820, 1.04)),
            ("heil", (540, 950, 1.0)), ("tip", (540, 950, 1.0))]


def place(put, at, pl, dur):
    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Sting") - 0.05
    V["question"] = at("hook", "Why") - 0.05
    T["zoom"] = pl["hook"] + dur["hook"] + 0.05
    c = put("zoom", 1.4)
    T["grab"] = c - 0.05
    c = put("s1", 4.2)
    V["stab"] = at("s1", "Then") - 0.05
    T["circle"] = c - 0.1
    c = put("s2", 3.4)
    T["burn"] = c - 0.1
    c = put("s3", 4.2)
    V["kill"] = at("s3", "They") - 0.05
    T["pustule"] = c - 0.1
    c = put("s4", 3.2)
    T["heil"] = c - 0.1
    c = put("e1", 2.8)
    T["tip"] = c - 0.1
    c = put("e2", 3.2)
    V["tip_words"] = [at("e2", "wash"), at("e2", "cold"), at("e2", "never")]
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
    rng = np.random.default_rng(17)
    G["venom"] = [dict(a=rng.uniform(0, 2 * math.pi), r=rng.uniform(0.15, 1.0), ph=rng.uniform(0, 6)) for _ in range(44)]
    s0 = float(G["surf"][int(CX)])
    G["cells"] = [(CX + 150 + rng.uniform(-230, 230), s0 + 90 + rng.uniform(0, 330), rng.uniform(26, 40), rng.uniform(0, 1))
                  for _ in range(34)]
    G["crawl"] = [(rng.uniform(0, 1), rng.uniform(-1, 1)) for _ in range(6)]


def stab_tip():
    s0 = float(G["surf"][int(CX)])
    return CX + 150, s0 + 300


# ================================================================ Hook-Szene
def draw_ant_top(d, x, y, ang, sc=1.0, a=255, legs_t=0.0):
    """Ameise von oben: Kopf mit Kiefern vorne (Richtung ang), Brust, Hinterleib, 6 Beine."""
    c, s = math.cos(ang), math.sin(ang)

    def P(u, v):
        return (x + (u * c - v * s) * sc, y + (u * s + v * c) * sc)
    for k, u in enumerate((-10, 12, 34)):
        for side in (-1, 1):
            w = 8 * math.sin(legs_t * 14 + k * 2 + side)
            d.line([P(u, 0), P(u + 18 + w, side * 46), P(u + 6 + w, side * 70)], fill=C_ANT2 + (a,), width=max(2, int(5 * sc)))
    for u, r in ((52, 15), (22, 13), (-30, 24)):
        cx, cy = P(u, 0)
        d.ellipse([cx - r * sc, cy - r * 0.85 * sc, cx + r * sc, cy + r * 0.85 * sc], fill=C_ANT + (a,))
    for side in (-1, 1):
        d.line([P(64, side * 6), P(84, side * 14), P(92, side * 4)], fill=C_ANT2 + (a,), width=max(2, int(6 * sc)))
        d.line([P(58, side * 10), P(80, side * 30), P(100, side * 36)], fill=C_ANT2 + (a,), width=max(1, int(3 * sc)))


def frame_scene(t, healed=False):
    img = G["scene"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts, tq = V["slice"], V["question"]
    sx, sy = SP
    if not healed:                                       # Code-Ameisen krabbeln den Fuß hoch
        for i, (ph, side) in enumerate(G["crawl"]):
            f = (t * 0.12 + ph) % 1
            x, y = sx + 140 * side + 60 * math.sin(t * 2 + i), lerp(1600, sy + 60, f)
            if i == 0 and t >= ts - 0.4:
                x, y = sx + 30, sy + 40
            draw_ant_top(d, x, y, -math.pi / 2 + 0.3 * side, 0.9, 235, t + i)
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.5))
        for k in range(6):                               # roter Stich-Ring
            if k / 6 > q:
                break
            ang = k * math.pi / 3
            px, py = sx + 46 * math.cos(ang), sy + 46 * math.sin(ang)
            d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(190, 20, 30, 255))
        if t > tq - 0.1:                                 # Glut-Puls
            pq = clamp((t - tq + 0.1) / 0.4)
            rq = (t * 1.6) % 1
            r = 80 + 150 * rq
            d.ellipse([sx - r, sy - r * 0.8, sx + r, sy + r * 0.8], outline=C_FIRE + (int(230 * (1 - rq) * pq),), width=8)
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
def ant_on(t):
    """Ameise im Querschnitt sichtbar (0..1): kommt bei grab, krabbelt am Ende von grab weg."""
    if t < T["grab"] or t >= T["circle"]:
        return 0.0
    return ease_out(clamp((t - T["grab"]) / 0.4))


def stinger(t):
    if t < V["stab"] or t >= T["circle"]:
        return 0.0
    return ease_in(clamp((t - V["stab"]) / 0.35))


def venom_amount(t):
    if t < V["stab"] + 0.3:
        return 0.0
    a = ease_out(clamp((t - V["stab"] - 0.3) / 1.4))
    gone = ease(clamp((t - T["heil"] - 0.4) / 1.8)) if t >= T["heil"] else 0.0
    return a * (1 - gone)


def dead_q(t):
    if t < V.get("kill", 1e9):
        return 0.0
    q = ease(clamp((t - V["kill"]) / 1.4))
    heal = ease(clamp((t - T["heil"] - 0.6) / 2.0)) if t >= T["heil"] else 0.0
    return q * (1 - heal)


def pus_q(t):
    if t < T["pustule"]:
        return 0.0
    q = ease_out(clamp((t - T["pustule"] - 0.2) / 1.2))
    heal = ease(clamp((t - T["heil"] - 0.4) / 2.0)) if t >= T["heil"] else 0.0
    return q * (1 - heal)


def surf_at(x, t):
    s = float(G["surf"][int(clamp(x, 0, W - 1))])
    return s - 120 * pus_q(t) * math.exp(-((x - CX - 150) / 170) ** 2)


def draw_ant_side(lay, d, t, a):
    """Ameise von der Seite auf der Haut: Kopf links mit Kiefern im Gewebe, Hinterleib rechts mit Stachel."""
    s0 = float(G["surf"][int(CX)])
    bob = 6 * math.sin(t * 9)
    hx, hy = CX - 170, s0 - 90 + bob
    K.aa_poly(lay, oval(hx, hy, 78, 62, -0.2), C_ANT + (a,))                     # Kopf
    K.aa_poly(lay, oval(CX - 50, s0 - 140 + bob, 70, 40, 0.15), C_ANT + (a,))  # Brust
    K.aa_poly(lay, oval(CX + 120, s0 - 130 + bob, 110, 78, 0.35), C_ANT2 + (a,))  # Hinterleib
    d.ellipse([hx - 40, hy - 30, hx - 16, hy - 6], fill=(20, 10, 5, a))         # Auge
    for k, x0 in enumerate((CX - 80, CX - 40, CX)):                            # Beine
        w = 10 * math.sin(t * 12 + k)
        d.line([(x0, s0 - 130), (x0 - 40 + w, s0 - 210), (x0 - 70 + w, s0 - 4)], fill=C_ANT2 + (a,), width=12, joint="curve")
    gq = ease_out(clamp((t - T["grab"] - 0.2) / 0.4))                          # Kiefer greifen in die Haut
    for side, dx in ((-1, -60), (1, 10)):
        d.line([(hx - 40, hy + 40), (hx + dx * 0.6, s0 + 10 + 60 * gq), (hx + dx, s0 + 40 * gq)],
               fill=(60, 15, 8, a), width=16, joint="curve")
    sq = stinger(t)                                                            # Stachel
    tx, ty = stab_tip()
    bx, by = CX + 190, s0 - 70 + bob
    if sq > 0:
        d.line([(bx, by), (lerp(bx, tx, sq), lerp(by, ty, sq))], fill=(40, 10, 5, a), width=10)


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
    tx, ty = stab_tip()
    # Glut unter der Stichstelle (Brennen)
    dq = dead_q(t)
    if dq > 0:
        for rr, al in ((320, 50), (220, 80), (130, 110)):
            r = rr * (0.4 + 0.6 * dq)
            d.ellipse([tx - r, ty - r * 0.7, tx + r, ty + r * 0.7], fill=C_FIRE + (int(al * dq * (0.8 + 0.2 * math.sin(t * 8))),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # Hautzellen um die Stichstelle: rosa -> grau, reißen auf
    for (x, y, r, ph) in G["cells"]:
        k = clamp(dq * 1.6 - ph * 0.6)
        col = lerpc((236, 170, 150), C_DEAD, k)
        K.aa_poly(lay, oval(x, y, r * (1 - 0.2 * k), r * 0.75 * (1 - 0.2 * k), ph * 3), col + (230,))
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=lerpc((120, 60, 110), (90, 90, 90), k) + (230,))
        if k > 0.6:
            d.line([(x - r * 0.6, y - 4), (x + r * 0.5, y + 6)], fill=(60, 60, 60, int(255 * (k - 0.6) / 0.4)), width=4)
    # Schmerz-Nerv: gelbe Blitze laufen nach links unten
    if dq > 0.2:
        nerve = [(tx - 40, ty + 40), (tx - 200, ty + 150), (tx - 330, ty + 170), (tx - 480, ty + 320), (60, ty + 420)]
        d.line(nerve, fill=(255, 230, 120, int(150 * dq)), width=8, joint="curve")
        for k in range(3):
            f = ((t * 1.8 + k / 3) % 1)
            x, y = B.path_point(nerve, f)
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 240, 90, int(255 * dq)))
    # Gift-Funken aus der Stachelspitze
    va = venom_amount(t)
    if va > 0:
        for g in G["venom"]:
            spread = 40 + 240 * va
            x = tx + math.cos(g["a"] + t * 0.35) * spread * g["r"]
            y = ty + math.sin(g["a"] + t * 0.35) * spread * 0.55 * g["r"]
            r = 9 + 4 * math.sin(t * 5 + g["ph"])
            d.ellipse([x - r, y - r, x + r, y + r], fill=C_FIRE + (int(235 * va),))
    # Pustel: weiße Kuppel wölbt sich aus der Haut
    pq = pus_q(t)
    if pq > 0.01:
        pts = [(x, surf_at(x, t)) for x in range(int(CX - 20), int(CX + 330), 10)]
        base = [(x, float(G["surf"][min(int(x), W - 1)]) + 60 * pq) for x in range(int(CX + 320), int(CX - 30), -10)]
        K.aa_poly(lay, pts + base, C_PUS + (int(240 * clamp(pq * 1.5)),))
        d.line(pts, fill=(255, 255, 255, int(255 * pq)), width=6)
        for k in range(7):
            x = CX + 30 + k * 40
            y = surf_at(x, t) + 40 + 14 * math.sin(k * 2 + t * 2)
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(170, 170, 160, int(220 * pq)))
    # Ameise
    aq = ant_on(t)
    if aq > 0:
        draw_ant_side(lay, d, t, int(255 * aq))
    elif t >= V.get("stab", 1e9) and t < T["heil"]:
        s0 = float(G["surf"][int(CX)])
        d.line([(CX + 190, s0), (tx, ty)], fill=(110, 20, 20, 180), width=8)       # Stichkanal
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))
    return img


# ================================================================ Zwischenschnitt: Ring aus Stichen (Haut von oben)
def ring_angle(q):
    return -math.pi / 2 + 2 * math.pi * 0.88 * ease(clamp((q - 0.08) / 0.8))


def frame_cut(t):
    img = G["skin"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q(CUT_SEG, t)
    cx, cy, R = 540, 1020, 230
    ang = ring_angle(q)
    n = int((ang + math.pi / 2) / (math.pi / 4)) + 1
    for k in range(min(8, n)):                          # Stiche bleiben als rote Punkte
        a0 = -math.pi / 2 + k * math.pi / 4 + math.pi
        px, py = cx + R * math.cos(a0), cy + R * math.sin(a0)
        for rr, al in ((46, 70), (30, 120)):
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(230, 60, 50, al))
        d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(170, 10, 20, 255))
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(150, 20, 30, 230))   # Biss in der Mitte
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.arc([cx - R - 60, cy - R - 60, cx + R + 60, cy + R + 60], math.degrees(-math.pi / 2 + math.pi),
          math.degrees(ang + math.pi), fill=C_YEL + (200,), width=8)
    # Ameise: Kiefer an der Mitte, Hinterleib zeigt nach außen
    sc = 2.6
    draw_ant_top(d, cx - 30 * sc * math.cos(ang), cy - 30 * sc * math.sin(ang), ang + math.pi, sc, 255, t)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


def overlay_cut(d, t):
    q = Q(CUT_SEG, t)
    K.draw_label(d, 540, 1020, 250, 1400, "JAWS", "HOLD ON", clamp((q - 0.05) / 0.2))
    ang = ring_angle(q)
    if q > 0.3:
        a0 = -math.pi / 2 + math.pi
        K.draw_label(d, 540 + 230 * math.cos(a0), 1020 + 230 * math.sin(a0), 850, 1225, "NEW STING", "EVERY STOP",
                     clamp((q - 0.3) / 0.2))
    s = ease_out(clamp((q - 0.55) / 0.12))
    if s > 0:
        K.text_stroke(d, (540, 1650), "AGAIN AND AGAIN!", font(ANTON, int(60 + 26 * s)), C_YEL + (255,), 8, "mm",
                      sc=(40, 20, 10))


def dyn_anchor(l1, t):
    s0 = float(G["surf"][int(CX)])
    tx, ty = stab_tip()
    if l1 == "JAWS":
        return (CX - 200, s0 + 20)
    if l1 == "STINGER":
        return (lerp(CX + 190, tx, 0.6), lerp(s0 - 70, ty, 0.6))
    if l1 == "DEAD CELLS":
        x, y, *_ = G["cells"][3]
        return (x, y)
    if l1 == "PAIN NERVE":
        return (tx - 330, ty + 170)
    if l1 == "PUSTULE":
        return (CX + 150, surf_at(CX + 150, t) + 20)
    if l1 == "NO GERMS":
        return (CX + 110, surf_at(CX + 110, t) + 50)
    return (CX, 800)


def shakes():
    return ((V["slice"], 30), (V["stab"], 16), (V["kill"] + 0.3, 12))


def flashes():
    return ((V["slice"], 0.9, False), (T["grab"], 0.5, True), (T["burn"], 0.5, True),
            (T["pustule"], 0.4, True), (T["tip"], 0.6, False))


def sfx_topic(D):
    S = T
    ts, tq = V["slice"], V["question"]
    ev = [(0.05, "wind", 0.35), (0.3, "wiggle", 0.45), (max(0.0, ts - 0.15), "whoosh", 0.6),
          (ts, "hit", 0.9), (ts + 0.05, "squish", 0.6), (tq + 0.1, "crackle", 0.5)]
    ev += [(S["grab"], "glitch", 0.5), (S["grab"] + 0.2, "wiggle", 0.5), (S["grab"] + 0.45, "squish", 0.7)]
    ev += [(V["stab"], "stretch", 0.7), (V["stab"] + 0.3, "hit", 0.7)] + [(V["stab"] + 0.4 + k * 0.25, "bubble", 0.5) for k in range(4)]
    c = S["circle"]
    ev += [(c, "glitch", 0.5)] + [(c + D["circle"] * (0.08 + 0.8 * k / 8), "pop", 0.55) for k in range(8)]
    ev += [(c + D["circle"] * 0.6, "zap", 0.45)]
    ev += [(S["burn"], "crackle", 0.6), (V["kill"], "crackle", 0.6), (V["kill"] + 0.5, "zap", 0.5),
           (V["kill"] + 1.0, "squish", 0.4), (V["kill"] + 1.4, "zap", 0.4)]
    ev += [(S["pustule"] + 0.2, "rise", 0.6), (S["pustule"] + 0.9, "bubble", 0.5), (S["pustule"] + 1.4, "pop", 0.4)]
    ev += [(S["heil"] + 0.2, "whoosh", 0.6)] + [(S["heil"] + 0.4 + k * 0.15, "sparkle", 0.35) for k in range(4)]
    ev += [(S["tip"] - 0.6, "sparkle", 0.5), (S["tip"] - 0.35, "pop", 0.4)]
    ev += [(S["ask"] + D["ask"] * 0.65, "sparkle", 0.45), (S["ask"] + D["ask"] * 0.85, "pop", 0.4)]
    return ev


def cover_time():
    return V["stab"] + 0.9


COVER_FOCUS = (540, 760, 1.3)


def cover_inset():
    img = frame_scene(V["slice"] + 0.8)
    return img.crop((int(SP[0] - 240), int(SP[1] - 240), int(SP[0] + 240), int(SP[1] + 240)))


def main(preview=False, audio_only=False):
    B.main(__import__(__name__), preview=preview, audio_only=audio_only)
