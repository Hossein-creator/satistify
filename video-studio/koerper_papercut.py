"""Papierschnitt im NEUEN Format (Regeln vom 10.12.2026) mit Sprecher ElevenLabs „Liam“.

Grafik (Finger, Querschnitt, Blut, Plaettchen, Fibrin, Schorf, Fresszellen, neue Haut) kommt aus
koerper_papierschnitt.py. Neu hier:
  3-Takt-Hook (CAREFUL... / SLICE! / Frage), Zoom X1-X100-X500, 4 Stufen-Boxen mit HP-Balken,
  Untertitel-Box, Zwischenschnitt Schmerzsignal -> Rueckenmark -> Gehirn, HEALED-Checkliste,
  Erste-Hilfe-Tipp, Kamera-Ruck bei der Verletzung, Loop zum Startbild, Cover in den letzten 3 Frames.

Aufruf: python3 video-studio/koerper.py papercut [--preview]
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, FPS, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_papierschnitt as PS
import render as R

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-10-papercut-liam-en")
BUILD = os.path.join(OUT_DIR, ".build")
SR = K.SR
CX = PS.CX

# ---------------------------------------------------------------- Sprecher (Liam, Einstellungen wie genehmigte Probe)
VOICE_NAME = "liam"
SPEED = {"hook": 1.12}      # Hook muss unter 3 s bleiben
VOICE_SETTINGS = {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}
# (Abschnitt, Text, Pause danach in s)
VOICE = [
    ("hook", "Careful with that paper. Slice! What happens inside your finger?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "The paper slices one millimeter into your skin.", 0.3),
    ("s2", "Your nerves fire. Pain races to your brain in a split second.", 0.3),
    ("s3", "A tiny vessel tears, and blood floods the gap. Platelets plug the leak. A sticky net traps the blood.", 0.3),
    ("s4", "The top dries into a scab. Immune cells eat the bacteria. New skin grows back.", 0.4),
    ("e1", "Healed in about a week!", 0.9),
    ("e2", "Tip: wash it, and cover it.", 0.3),
    ("e3", "Which injury should be next?", 0.7),
]

# Farben der Stufen (Playbook: Schaden rot, Nerven gelb, Abwehr gruen, Heilung cyan)
C_RED, C_YEL, C_GRN, C_CYA = (236, 48, 56), (255, 206, 70), (88, 224, 116), (70, 216, 236)
STAGES = [
    (1, "THE CUT", "FIRST SECOND", C_RED, ["tief"]),
    (2, "PAIN SIGNAL", "SPLIT SECOND", C_YEL, ["nerv", "cut"]),
    (3, "STOP THE BLEEDING", "FIRST MINUTES", C_GRN, ["blut", "plaett", "fibrin"]),
    (4, "REPAIR", "HOURS TO DAYS", C_CYA, ["schorf", "fress", "neu"]),
]
# Untertitel-Box: Kurzfassung des Gesprochenen (2. Zeile farbig)
SUBS = {
    "tief": ("THE PAPER SLICES", "1 MM DEEP"),
    "nerv": ("YOUR NERVES", "FIRE!"),
    "cut": ("PAIN RACES", "TO YOUR BRAIN"),
    "blut": ("A VESSEL TEARS", "BLOOD FLOODS IN"),
    "plaett": ("PLATELETS", "PLUG THE LEAK"),
    "fibrin": ("A STICKY NET", "TRAPS THE BLOOD"),
    "schorf": ("THE TOP DRIES", "INTO A SCAB"),
    "fress": ("IMMUNE CELLS", "EAT BACTERIA"),
    "neu": ("NEW SKIN", "GROWS BACK"),
}
# HP-Balken: Zielwert je Abschnitt (faellt bei Schaden, steigt beim Heilen)
HP = [("tief", 86), ("nerv", 78), ("blut", 60), ("plaett", 67), ("fibrin", 74), ("schorf", 80), ("fress", 87),
      ("neu", 95), ("heil", 100)]
# Beschriftungen: (Abschnitt, Start-Anteil, Ziel (Welt) oder None = beweglich, Textposition (Welt), Zeile 1, Zeile 2)
LABELS = [
    ("tief", 0.25, (CX + 52, 645), (CX + 170, 790), "CUT", "1 MM"),
    ("nerv", 0.1, (494, 740), (250, 860), "NERVE", "PAIN!"),
    ("blut", 0.15, (CX + 6, 1040), (CX + 170, 880), "VESSEL", "TORN"),
    ("plaett", 0.15, None, (CX + 170, 820), "PLATELETS", "STICK"),
    ("fibrin", 0.2, None, (CX + 170, 840), "FIBRIN NET", "TRAPS CELLS"),
    ("schorf", 0.25, (CX + 40, 625), (CX + 170, 770), "SCAB", "= BANDAGE"),
    ("fress", 0.12, None, (CX - 180, 800), "BACTERIA", ""),
    ("fress", 0.5, None, (CX + 170, 980), "MACROPHAGE", "EATS GERMS"),
    ("neu", 0.15, None, (CX + 170, 980), "NEW SKIN", ""),
]
ORDER = ["hook", "zoom", "tief", "nerv", "cut", "blut", "plaett", "fibrin", "schorf", "fress", "neu", "heil",
         "tip", "ask", "loop"]
SECTION = {"tief", "nerv", "blut", "plaett", "fibrin", "schorf", "fress", "neu", "heil"}

T = {}      # Abschnitt -> Startzeit
V = {}      # Zeitpunkte (Schnitt, Frage, ...)
G = {}      # weitere Daten (Stimme, Sprites)
MID = ((PS.CUT_A[0] + PS.CUT_B[0]) / 2, (PS.CUT_A[1] + PS.CUT_B[1]) / 2)

META = {
    "titles": [
        "What Really Happens When Paper Slices Your Finger",
        "The 4 Stages of a Paper Cut, Explained",
        "Why a Tiny Paper Cut Hurts So Much (Inside View)",
    ],
    "cover_top": "PAPER CUT",
    "cover_main": "X500 ZOOM",
    "badge": "4 STAGES  >  7 DAYS",
}


# ================================================================ Stimme
def eleven_quota():
    import urllib.request
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",
                                 headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY") or "proxy-injected"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return d.get("character_count", 0), d.get("character_limit", 0)


def load_voice():
    """Je Abschnitt eine Aufnahme (mit Zeichen-Zeiten). Zwischengespeichert in .build, solange der Text gleich bleibt."""
    os.makedirs(BUILD, exist_ok=True)
    need = [(k, txt) for k, txt, _ in VOICE
            if not (os.path.exists(os.path.join(BUILD, f"voice_{k}.mp3"))
                    and open(os.path.join(BUILD, f"voice_{k}.txt")).read() == txt)]
    if need:
        used, lim = eleven_quota()
        chars = sum(len(t) for _, t in need)
        print(f"ElevenLabs: {used}/{lim} Zeichen benutzt, brauche {chars}")
        if used + chars > lim:
            raise SystemExit("ElevenLabs-Kontingent reicht nicht - bitte dem Nutzer melden (keine andere Stimme ohne Rueckfrage).")
    for i, (k, txt, _) in enumerate(VOICE):
        mp3 = os.path.join(BUILD, f"voice_{k}.mp3")
        if (k, txt) in need:
            prev = VOICE[i - 1][1] if i else ""
            nxt = VOICE[i + 1][1] if i + 1 < len(VOICE) else ""
            R.tts_eleven(txt, VOICE_NAME, mp3, prev_text=prev, next_text=nxt, settings=VOICE_SETTINGS,
                         speed=SPEED.get(k, 1.0))
            open(os.path.join(BUILD, f"voice_{k}.txt"), "w").write(txt)
        x = R.ffmpeg_to_mono(mp3)
        idx = np.where(np.abs(x) > 0.012)[0]
        a = max(0, idx[0] - int(0.03 * SR)) if len(idx) else 0
        b = min(len(x), idx[-1] + int(0.06 * SR)) if len(idx) else len(x)
        align = json.load(open(mp3 + ".json"))
        G.setdefault("voice", {})[k] = (x[a:b], a / SR, align, txt)


def word_at(key, sub, occurrence=0):
    """Startzeit (im Clip, nach dem Abschneiden der Stille) des Textstuecks `sub`."""
    x, off, align, txt = G["voice"][key]
    chars = "".join(align.get("characters") or [])
    st = align.get("character_start_times_seconds") or []
    i = -1
    for _ in range(occurrence + 1):
        i = chars.find(sub, i + 1)
    if i < 0 or i >= len(st):
        raise SystemExit(f"Wort '{sub}' nicht in der Ausrichtung von {key}")
    return max(0.0, st[i] - off)


# ================================================================ Zeitplan aus der Stimme
def timeline():
    load_voice()
    vo = []
    gap = {k: g for k, _, g in VOICE}
    dur = {k: len(G["voice"][k][0]) / SR for k, *_ in VOICE}
    cur = 0.05
    place = {}

    def put(k, min_len=0.0):
        nonlocal cur
        place[k] = cur
        vo.append((cur, G["voice"][k][0]))
        end = max(cur + dur[k] + gap[k], cur + min_len)
        cur = end
        return end

    T["hook"] = 0.0
    put("hook")
    V["slice"] = place["hook"] + word_at("hook", "Slice")
    V["question"] = place["hook"] + word_at("hook", "What") - 0.05
    T["zoom"] = place["hook"] + dur["hook"] + 0.05
    put("zoom", min_len=1.7)
    T["tief"] = cur - 0.05
    put("s1", min_len=2.0)
    T["nerv"] = cur - 0.1
    put("s2", min_len=3.6)
    T["cut"] = max(T["nerv"] + 1.4, place["s2"] + word_at("s2", "Pain") - 0.1)
    T["blut"] = cur - 0.1
    put("s3", min_len=6.0)
    V["tear"] = place["s3"] + word_at("s3", "tears") - 0.05
    T["plaett"] = place["s3"] + word_at("s3", "Platelets") - 0.15
    T["fibrin"] = place["s3"] + word_at("s3", "sticky") - 0.35
    T["schorf"] = cur - 0.1
    put("s4", min_len=5.4)
    T["fress"] = place["s4"] + word_at("s4", "Immune") - 0.15
    T["neu"] = place["s4"] + word_at("s4", "New") - 0.15
    T["heil"] = cur - 0.1
    put("e1", min_len=2.8)
    T["tip"] = cur - 0.1
    put("e2", min_len=2.0)
    T["ask"] = cur - 0.1
    put("e3", min_len=1.8)
    T["loop"] = cur
    T["end"] = cur + 0.6
    G["vo"] = vo
    # an die Grafik-Vorlage weitergeben (gleiche Abschnittsnamen)
    names = ["hook", "tief", "nerv", "blut", "plaett", "fibrin", "schorf", "fress", "neu", "heil", "outro"]
    starts = {n: T[n] for n in names if n in T}
    starts["outro"] = T["tip"]
    ends = {"hook": T["zoom"], "tief": T["nerv"], "nerv": T["cut"], "blut": T["plaett"], "plaett": T["fibrin"],
            "fibrin": T["schorf"], "schorf": T["fress"], "fress": T["neu"], "neu": T["heil"], "heil": T["tip"],
            "outro": T["end"]}
    PS.G["starts"] = starts
    PS.G["durs"] = {n: ends[n] - starts[n] for n in starts}
    return T["end"]


def seg_at(t):
    cur = ORDER[0]
    for n in ORDER:
        if n in T and t >= T[n]:
            cur = n
    return cur


def seg_end(n):
    i = ORDER.index(n)
    return T[ORDER[i + 1]] if i + 1 < len(ORDER) else T["end"]


def Q(n, t, a=0.0, b=1.0):
    p = (t - T[n]) / max(1e-3, seg_end(n) - T[n])
    return clamp((p - a) / (b - a))


def stage_of(seg):
    for st in STAGES:
        if seg in st[4]:
            return st
    return None


def hp_at(t):
    v = 100.0
    for n, target in HP:
        if t < T[n] + 0.2:
            break
        q = ease(clamp((t - T[n] - 0.2) / 0.7))
        v = lerp(v, target, q)
        if q < 1:
            break
    return v


# ================================================================ Kamera-Ruck (nur bei Verletzung, 0,25 s)
def shake(t):
    for t0, amp in ((V["slice"], 30), (V["tear"], 20)):
        dt = t - t0
        if 0 <= dt < 0.25:
            e = math.exp(-dt * 14) * amp
            return e * math.sin(dt * 2 * math.pi * 18), e * math.cos(dt * 2 * math.pi * 14)
    return 0.0, 0.0


# ================================================================ Hook + Zoom (Makro)
def paper_u(t):
    ts = V["slice"]
    a = ts - 0.116
    if t < a:
        return 0.32 * ease_in(clamp(t / a)) ** 0.7
    return 0.32 + 1.28 * clamp((t - a) / 0.5)


def draw_paper(lay, u):
    if u >= 1.6:
        return
    d = ImageDraw.Draw(lay)
    ang = math.radians(22)
    c, s = math.cos(ang), math.sin(ang)
    ox, oy = lerp(1250, 120, u), lerp(640, 900, u)

    def P_(x, y):
        return (ox + x * c - y * s * 0.2 + y * 0.35, oy + x * s + y * c * 0.25)
    # Blattflaeche (leicht schraeg von oben) + scharfe Kante
    face = [P_(-700, -40), P_(500, -40), P_(500, -520), P_(-700, -520)]
    face = [(x, y - 0) for x, y in face]
    K.aa_poly(lay, [(x + 18, y + 28) for x, y in face], (0, 0, 0, 70))
    K.aa_poly(lay, face, (236, 234, 226, 235))
    edge = [P_(-700, -40), P_(500, -40), P_(500, 0), P_(-700, 0)]
    K.aa_poly(lay, edge, (250, 249, 244, 255))
    d.line([P_(-700, 0), P_(500, 0)], fill=(170, 166, 156, 255), width=3)
    for k in range(1, 6):   # Linien wie auf Schreibpapier
        y = -40 - k * 80
        d.line([P_(-690, y), P_(490, y)], fill=(150, 180, 220, 150), width=2)


def frame_hook(t):
    img = PS.G["finger"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    PS.draw_cut(lay, clamp((t - (ts - 0.05)) / 0.15), beads=clamp((t - ts - 0.4) / 1.2))
    draw_paper(lay, paper_u(t))
    bp = clamp((t - ts) / 0.35)
    if 0 < bp < 1:      # Aufprall-Strahlen
        mx, my = MID
        for j in range(12):
            ang = j * 0.5236 + 0.2
            r0, r1 = 60 + 170 * bp, 130 + 260 * bp
            d.line([(mx + math.cos(ang) * r0, my + math.sin(ang) * r0),
                    (mx + math.cos(ang) * r1, my + math.sin(ang) * r1)],
                   fill=(255, 250, 230, int(255 * (1 - bp))), width=10)
    lay = lay.filter(ImageFilter.GaussianBlur(0.5))
    img.alpha_composite(lay)
    if t >= T["zoom"]:
        tz = t - T["zoom"]
        # X1 -> X100 -> X500 -> hinein in den Querschnitt
        z = 1.0
        for t0, z0, z1 in ((0.45, 1.0, 2.2), (0.95, 2.2, 4.5)):
            z = lerp(z0, z1, ease(clamp((tz - t0) / 0.3))) if tz >= t0 else z
        zq = ease_in(clamp((t - (T["tief"] - 0.35)) / 0.35))
        z = z * (1 + 2.5 * zq)
        q = ease(clamp(tz / 0.6))
        img = K.camera(img, lerp(540, MID[0], q), lerp(960, MID[1] + 40, q), z)
        return img, z
    return img, 1.0


def zoom_level(t):
    tz = t - T["zoom"]
    return "X500" if tz >= 0.95 else ("X100" if tz >= 0.45 else "X1")


# ================================================================ Zwischenschnitt: Signal -> Rueckenmark -> Gehirn
BY = 70     # Koerper nach unten versetzt (Platz fuer Stufen-Box + HP-Balken)
BODY_PATH = [(250, 1235 + BY), (300, 1015 + BY), (392, 806 + BY), (540, 792 + BY), (540, 740 + BY), (540, 650 + BY)]


def build_body():
    img = Image.fromarray(np.clip(K.grid_bg(), 0, 255).astype(np.uint8)).convert("RGBA")
    ss = 2
    lay = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    body = (52, 64, 82, 255)
    edge = (110, 134, 160, 255)

    def S(p):
        return [(x * ss, y * ss) for x, y in p]
    # Arme, Beine, Rumpf, Hals, Kopf
    for arm in ([(392, 806), (300, 1015), (250, 1235)], [(688, 806), (780, 1015), (830, 1235)]):
        d.line(S(arm), fill=edge, width=74 * ss, joint="curve")
        d.line(S(arm), fill=body, width=62 * ss, joint="curve")
    for leg in ([(470, 1260), (452, 1600), (446, 1950)], [(610, 1260), (628, 1600), (634, 1950)]):
        d.line(S(leg), fill=edge, width=96 * ss, joint="curve")
        d.line(S(leg), fill=body, width=84 * ss, joint="curve")
    d.rounded_rectangle([392 * ss, 770 * ss, 688 * ss, 1290 * ss], radius=70 * ss, fill=body, outline=edge, width=6 * ss)
    d.rectangle([505 * ss, 700 * ss, 575 * ss, 790 * ss], fill=body)
    d.ellipse([(540 - 92) * ss, (620 - 105) * ss, (540 + 92) * ss, (620 + 105) * ss], fill=body, outline=edge, width=6 * ss)
    for (hx, hy) in ((250, 1235), (830, 1235)):
        d.ellipse([(hx - 40) * ss, (hy - 40) * ss, (hx + 40) * ss, (hy + 40) * ss], fill=body, outline=edge, width=6 * ss)
    # Gehirn
    d.ellipse([(540 - 66) * ss, (600 - 50) * ss, (540 + 66) * ss, (600 + 50) * ss], fill=(214, 128, 150, 255))
    for k in range(5):
        y = 572 + k * 13
        d.arc([(470 + (k % 2) * 8) * ss, (y - 8) * ss, (610 - (k % 2) * 8) * ss, (y + 8) * ss], 0, 180,
              fill=(160, 80, 108, 255), width=3 * ss)
    d.line([540 * ss, 552 * ss, 540 * ss, 648 * ss], fill=(160, 80, 108, 255), width=3 * ss)
    # Rueckenmark (Wirbel)
    for y in range(660, 1250, 34):
        d.rounded_rectangle([(540 - 20) * ss, y * ss, (540 + 20) * ss, (y + 24) * ss], radius=8 * ss,
                            fill=(226, 220, 200, 255), outline=(140, 134, 116, 255), width=2 * ss)
    d.line(S([(540, 650), (540, 1250)]), fill=(240, 210, 118, 200), width=6 * ss)
    # Nervenbahn Finger -> Rueckenmark
    d.line(S([(x, y - BY) for x, y in BODY_PATH[:4]]), fill=(240, 210, 118, 190), width=6 * ss, joint="curve")
    lay = lay.resize((W, H), Image.LANCZOS)
    img.alpha_composite(lay, (0, BY))
    return img


def path_point(path, f):
    segs = list(zip(path, path[1:]))
    L = sum(math.dist(a, b) for a, b in segs)
    pos, acc = f * L, 0.0
    for a, b in segs:
        sl = math.dist(a, b)
        if acc + sl >= pos:
            q = (pos - acc) / sl
            return lerp(a[0], b[0], q), lerp(a[1], b[1], q)
        acc += sl
    return path[-1]


def path_frac_of(path, idx):
    segs = list(zip(path, path[1:]))
    L = sum(math.dist(a, b) for a, b in segs)
    return sum(math.dist(a, b) for a, b in segs[:idx]) / L


def frame_cut(t):
    img = G["body"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q("cut", t)
    f = ease_in(clamp((q - 0.05) / 0.5)) ** 0.8
    # Finger leuchtet rot
    hx, hy = BODY_PATH[0]
    rq = (t * 2.2) % 1
    d.ellipse([hx - 30 - 50 * rq, hy - 30 - 50 * rq, hx + 30 + 50 * rq, hy + 30 + 50 * rq],
              outline=(236, 48, 56, int(255 * (1 - rq))), width=6)
    d.ellipse([hx - 18, hy - 18, hx + 18, hy + 18], fill=(236, 48, 56, 255))
    # leuchtende Spur + Signal
    if f > 0:
        n = 40
        for k in range(n):
            fk = f * k / n
            x, y = path_point(BODY_PATH, fk)
            a = int(200 * (k / n))
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 236, 120, a))
        x, y = path_point(BODY_PATH, f)
        for rr, al in ((34, 50), (20, 120), (10, 255)):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 200, al))
    hit = clamp((q - 0.55) / 0.25)
    if hit > 0:     # Gehirn schlaegt Alarm
        for j in range(10):
            ang = j * 0.628
            r0, r1 = 110 + 40 * hit, 150 + 70 * hit
            d.line([(540 + math.cos(ang) * r0, 600 + BY + math.sin(ang) * r0),
                    (540 + math.cos(ang) * r1, 600 + BY + math.sin(ang) * r1)], fill=(255, 80, 80, int(255 * (1 - hit * 0.6))),
                   width=7)
        d.ellipse([540 - 70, 600 + BY - 54, 540 + 70, 600 + BY + 54], fill=(255, 90, 110, int(140 * (1 - hit * 0.5))))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_cut(d, t):
    q = Q("cut", t)
    fs = path_frac_of(BODY_PATH, 3)
    p_sp = (q - 0.05 - 0.5 * fs ** 1.25) / 0.35
    K.draw_label(d, 540, 1000 + BY, 640, 1120 + BY, "SPINE", "RELAYS IT", clamp(p_sp))
    if q > 0.55:
        K.draw_label(d, 540, 600 + BY, 130, 760 + BY, "BRAIN", "ALARM!", clamp((q - 0.55) / 0.3))
        s = ease_out(clamp((q - 0.58) / 0.12))
        if s > 0:
            K.text_stroke(d, (745, 660 + BY), "OUCH!", font(ANTON, int(70 + 60 * s)), (236, 48, 56, 255), 8, "mm",
                          sc=(255, 255, 255))


# ================================================================ Overlays
def draw_stage(d, t, seg):
    st = stage_of(seg)
    if st is None:
        return
    n_, title, span, col, segs = st
    t0 = T[segs[0]]
    x = -(1 - ease_out((t - t0) / 0.3)) * 950
    a = 255
    x0, x1, y0, y1 = 60 + x, 880 + x, 300, 452
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(10, 12, 16, 220), outline=col + (a,), width=5)
    flash = clamp(1 - (t - t0) / 0.35)
    if flash > 0:
        d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], radius=22, outline=(255, 255, 255, int(255 * flash)), width=4)
    K.text_stroke(d, (x0 + 28, y0 + 36), f"STAGE {n_} OF 4", font(MONO, 34), col + (a,), 0, "lm")
    fc = font(MONO, 28)
    tw = fc.getlength(span)
    d.rounded_rectangle([x1 - 28 - tw - 24, y0 + 16, x1 - 28, y0 + 58], radius=12, fill=col + (a,))
    K.text_stroke(d, (x1 - 28 - tw / 2 - 12, y0 + 37), span, fc, (10, 12, 16, a), 0, "mm")
    ft = font(ANTON, 76)
    while ft.getlength(title) > x1 - x0 - 56:
        ft = font(ANTON, ft.size - 4)
    K.text_stroke(d, (x0 + 28, y0 + 104), title, ft, (255, 255, 255, a), 0, "lm")


def draw_hp(d, t, y=492, x_off=0.0):
    v = hp_at(t)
    x0, x1 = 140 + x_off, 760 + x_off
    K.text_stroke(d, (66 + x_off, y), "HP", font(MONO, 38), (255, 255, 255, 255), 4, "lm")
    d.rounded_rectangle([x0 - 4, y - 21, x1 + 4, y + 21], radius=14, fill=(0, 0, 0, 230), outline=(255, 255, 255, 255), width=3)
    d.rounded_rectangle([x0, y - 17, x1, y + 17], radius=11, fill=(48, 50, 56, 255))
    c = lerpc(C_RED, C_GRN, clamp((v - 55) / 40))
    w = (x1 - x0) * v / 100
    if w > 6:
        d.rounded_rectangle([x0, y - 17, x0 + w, y + 17], radius=11, fill=c + (255,))
        d.rounded_rectangle([x0 + 6, y - 13, x0 + w - 6, y - 6], radius=3, fill=(255, 255, 255, 90))
    K.text_stroke(d, (x1 + 18, y), f"{int(round(v))}%", font(MONO, 38), c + (255,), 4, "lm")


def draw_sub(d, t, seg):
    if seg not in SUBS:
        return
    st = stage_of(seg)
    col = st[3] if st else C_YEL
    l1, l2 = SUBS[seg]
    t0, t1 = T[seg], seg_end(seg)
    a = int(255 * min(ease_out((t - t0) / 0.12), clamp((t1 - t) / 0.1)))
    if a <= 0:
        return
    f = font(ANTON, 64)
    y0, y1 = 1338, 1508
    d.rounded_rectangle([60, y0, 880, y1], radius=20, fill=(10, 12, 16, int(a * 0.82)), outline=col + (a,), width=4)
    n = int((t - t0) / 0.022) + 1
    s1, s2 = l1[:n], l2[:max(0, n - len(l1))]
    cx = 470
    K.text_stroke(d, (cx - f.getlength(l1) / 2, y0 + 48), s1, f, (255, 255, 255, a), 0, "lm")
    K.text_stroke(d, (cx - f.getlength(l2) / 2, y0 + 122), s2, f, col + (a,), 0, "lm")


def draw_labels(d, t, seg, cam):
    for (s, a0, anchor, txt, l1, l2) in LABELS:
        if s != seg:
            continue
        p = (Q(s, t) - a0) / 0.4
        if p <= 0:
            continue
        end_fade = clamp((1 - Q(s, t)) / 0.06)
        anc = anchor or PS.dyn_anchor(l1, t)
        ax, ay = K.to_screen(*anc, cam)
        tx, ty = K.to_screen(*txt, cam)
        tx = clamp(tx, K.SAFE_LEFT, K.SAFE_RIGHT)
        K.draw_label(d, ax, ay, tx, ty, l1, l2, clamp(p), int(255 * end_fade))
        rq = (t * 1.6) % 1
        rr = 14 + 40 * rq
        d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], outline=(255, 206, 70, int(220 * (1 - rq) * end_fade)), width=4)


def big(d, y, txt, size, col, a=255, stroke=8, cx=500):
    f = font(ANTON, size)
    while f.getlength(txt) > 800:
        f = font(ANTON, f.size - 4)
    K.text_stroke(d, (cx, y), txt, f, col + (a,), stroke, "mm")


def overlay_hook(d, t):
    ts, tq = V["slice"], V["question"]
    if t < ts:
        big(d, 390, "CAREFUL WITH", 100, (255, 255, 255))
        big(d, 510, "THAT PAPER...", 130, C_YEL)
    elif t < tq:
        s = ease_out(clamp((t - ts) / 0.12))
        f = font(ANTON, int(lerp(380, 250, s)))
        K.text_stroke(d, (500, 470), "SLICE!", f, C_RED + (255,), 12, "mm", sc=(255, 255, 255))
    else:
        a = int(255 * ease_out((t - tq) / 0.15))
        big(d, 370, "WHAT HAPPENS", 84, (255, 255, 255), a, 7)
        big(d, 462, "INSIDE YOUR", 84, (255, 255, 255), a, 7)
        big(d, 590, "FINGER?", 150, C_RED, a, 10)


def overlay_zoom(d, t, z):
    tz = t - T["zoom"]
    a = int(255 * ease_out(tz / 0.15) * clamp((T["tief"] - 0.1 - t) / 0.2))
    big(d, 400, "LET'S ZOOM IN!", 120, C_YEL, a, 9)
    mx, my = MID
    sx, sy = (mx - lerp(540, MID[0], ease(clamp(tz / 0.6)))) * z + W / 2, (my - lerp(960, MID[1] + 40, ease(clamp(tz / 0.6)))) * z + H / 2
    bw, bh = 300, 190
    col = (90, 230, 205, int(a * (0.75 + 0.25 * math.sin(t * 22))))
    K.draw_brackets(d, sx, sy, bw, bh, col, L=40, wd=7)
    lv = zoom_level(t)
    pop = clamp(1 - min(abs(tz - 0.45), abs(tz - 0.95), abs(tz)) / 0.15)
    f = font(MONO, int(60 + 24 * pop))
    K.text_stroke(d, (sx + bw / 2 + 8, sy - bh / 2 - 34), lv, f, (90, 230, 205, a), 5, "lm")


def overlay_heal(d, t):
    q = (t - T["heil"])
    a = int(255 * ease_out(clamp((q - 0.35) / 0.2)))
    if a <= 0:
        return
    s = ease_out(clamp((q - 0.35) / 0.18))
    K.text_stroke(d, (480, 380), "HEALED!", font(ANTON, int(130 + 50 * (1 - s))), C_GRN + (a,), 10, "mm")
    draw_hp(d, t)
    y0 = 1050
    d.rounded_rectangle([60, y0, 880, y0 + 4 * 104 + 40], radius=22, fill=(10, 12, 16, int(a * 0.85)), outline=C_GRN + (a,), width=4)
    for k, (n_, title, span, col, segs) in enumerate(STAGES):
        tk = 0.6 + k * 0.32
        r = ease_out(clamp((q - tk) / 0.15))
        if r <= 0:
            continue
        y = y0 + 40 + k * 104 + 30
        al = int(255 * r)
        bx = 110
        d.rounded_rectangle([bx - 30, y - 30, bx + 30, y + 30], radius=10, fill=(20, 24, 30, al), outline=col + (al,), width=4)
        c = clamp((q - tk) / 0.12)
        p1, p2, p3 = (bx - 16, y + 2), (bx - 4, y + 15), (bx + 20, y - 16)
        if c > 0:
            m = (lerp(p1[0], p2[0], clamp(c * 2)), lerp(p1[1], p2[1], clamp(c * 2)))
            d.line([p1, m], fill=C_GRN + (al,), width=9)
            if c > 0.5:
                e = (lerp(p2[0], p3[0], clamp(c * 2 - 1)), lerp(p2[1], p3[1], clamp(c * 2 - 1)))
                d.line([p2, e], fill=C_GRN + (al,), width=9)
        K.text_stroke(d, (bx + 56, y), title, font(ANTON, 58), col + (al,), 0, "lm")


def overlay_tip(d, t):
    q = t - T["tip"]
    a = int(255 * ease_out(q / 0.2))
    K.draw_label(d, MID[0], MID[1] + 4, 640, 1000, "HEALED", "AFTER ~7 DAYS", clamp((q - 0.1) / 0.5), a)
    y0 = 1130
    d.rounded_rectangle([60, y0, 880, y0 + 330], radius=22, fill=(10, 12, 16, int(a * 0.88)), outline=C_GRN + (a,), width=5)
    K.text_stroke(d, (90, y0 + 50), "FIRST AID TIP", font(MONO, 40), C_GRN + (a,), 0, "lm")
    words = V["tip_words"]
    for k, (txt, sub) in enumerate((("WASH IT", "CLEAN WATER + SOAP"), ("COVER IT", "WITH A BANDAGE"))):
        r = ease_out(clamp((t - words[k]) / 0.15))
        if r <= 0:
            continue
        al = int(a * r)
        y = y0 + 130 + k * 115
        d.ellipse([90, y - 32, 154, y + 32], fill=C_GRN + (al,))
        K.text_stroke(d, (122, y), str(k + 1), font(MONO, 40), (10, 12, 16, al), 0, "mm")
        K.text_stroke(d, (180, y - 8), txt, font(ANTON, 66), (255, 255, 255, al), 0, "lm")
        K.text_stroke(d, (180 + font(ANTON, 66).getlength(txt) + 24, y - 2), sub, font(MONO, 28), (200, 200, 200, al), 0, "lm")


def overlay_ask(d, t):
    a = int(255 * ease_out((t - T["ask"]) / 0.15))
    big(d, 400, "WHICH INJURY", 104, (255, 255, 255), a, 8)
    big(d, 520, "SHOULD BE NEXT?", 104, C_YEL, a, 8)


def frame_healed(t):
    img = PS.G["finger"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    PS.draw_cut(lay, 1.0, heal=1.0)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    zq = 1 - ease_out(clamp((t - T["tip"]) / 0.6))
    return K.camera(img, lerp(540, MID[0], zq), lerp(960, MID[1], zq), 1 + 5 * zq)


# ================================================================ Bild
def core_frame(t):
    seg = seg_at(t)
    cam = None
    if seg in ("hook", "zoom"):
        img, z = frame_hook(t)
    elif seg == "cut":
        img = frame_cut(t)
    elif seg in ("tip", "ask", "loop"):
        img = frame_healed(t)
    else:
        world = PS.frame_section(t)
        cam = PS.cam_section(t)
        img = K.camera(world, *cam)
    img = img.convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if seg == "hook":
        overlay_hook(d, t)
    elif seg == "zoom":
        overlay_zoom(d, t, z)
    elif seg == "heil":
        overlay_heal(d, t)
    elif seg == "tip":
        overlay_tip(d, t)
    elif seg in ("ask", "loop"):
        overlay_ask(d, t)
    else:
        if cam is not None:
            draw_labels(d, t, seg, cam)
        else:
            overlay_cut(d, t)
        draw_stage(d, t, seg)
        draw_hp(d, t)
        draw_sub(d, t, seg)
    img.alpha_composite(ov)
    arr = np.asarray(img.convert("RGB"), np.float32) * PS.G["vig"]
    # Blitz bei Schnitt und Szenenwechsel, Glitch beim Eintauchen
    for t0, strength, glitch in ((V["slice"], 0.9, False), (T["tief"], 0.8, True), (T["cut"], 0.6, True),
                                 (T["blut"], 0.5, False), (T["tip"], 0.6, False)):
        dt = t - t0
        if -0.04 <= dt < 0.25:
            fl = clamp(1 - abs(dt) / 0.2) * strength
            arr = arr * (1 - fl) + 255 * fl
            if glitch and 0 <= dt < 0.18:
                rng = np.random.default_rng(int(t * 1000))
                for _ in range(8):
                    y0 = int(rng.integers(0, H - 60))
                    h_ = int(rng.integers(8, 60))
                    arr[y0:y0 + h_] = np.roll(arr[y0:y0 + h_], int(rng.integers(-60, 60)), axis=1)
                arr[..., 0] = np.roll(arr[..., 0], 6, axis=1)
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    dx, dy = shake(t)
    if dx or dy:
        out = K.camera(out, W / 2 + dx, H / 2 + dy, 1.06)
    return out


_first = {}


def render_frame(i):
    t = i / FPS
    if t >= T["loop"]:
        # Loop: zurueck zum allerersten Bild (nahtlose Schleife)
        if "f0" not in _first:
            _first["f0"] = np.asarray(core_frame(0.0), np.float32)
        q = ease(clamp((t - T["loop"]) / (T["end"] - T["loop"] - 1 / FPS)))
        a = np.asarray(core_frame(t), np.float32)
        return np.clip(a * (1 - q) + _first["f0"] * q, 0, 255).astype(np.uint8).tobytes()
    return core_frame(t).tobytes()


# ================================================================ Ton
def sfx_events():
    S = T
    ev = []
    ts = V["slice"]
    ev += [(0.0, "whoosh", 0.35), (0.05, "type", 0.3), (ts - 0.12, "whoosh", 0.8), (ts - 0.03, "slice", 1.0),
           (ts, "hit", 0.9), (ts, "boom", 0.6), (V["question"], "pop", 0.6),
           (ts + 0.55, "drip", 0.5), (ts + 0.85, "drip", 0.5), (ts + 1.15, "drip", 0.5)]
    ev += [(S["zoom"], "whoosh", 0.8), (S["zoom"] + 0.45, "whoosh", 0.9), (S["zoom"] + 0.95, "whoosh", 1.0),
           (S["zoom"] + 0.45, "tick", 0.6), (S["zoom"] + 0.95, "tick", 0.6), (S["zoom"] + 0.05, "pop", 0.5)]
    ev += [(S["tief"], "glitch", 0.7), (S["tief"], "boom", 0.4), (S["tief"] + 0.1, "slice", 0.6)]
    for st in STAGES:   # neue Stufen-Box
        ev += [(S[st[4][0]], "whoosh", 0.6), (S[st[4][0]] + 0.25, "pop", 0.6)]
    # HP-Balken: tick beim Fallen, sparkle beim Steigen
    prev = 100
    for n, target in HP:
        t0 = S[n] + 0.2
        if target < prev:
            for k in range(6):
                ev.append((t0 + k * 0.1, "tick", 0.5))
        else:
            ev.append((t0, "sparkle", 0.35))
        prev = target
    for n in SUBS:
        ev.append((S[n] + 0.02, "type", 0.25))
    for (s, a0, *_r) in LABELS:
        ev.append((S[s] + (seg_end(s) - S[s]) * a0, "type", 0.35))
    D = {n: seg_end(n) - S[n] for n in ORDER if n in S}
    ev += [(S["nerv"] + 0.05, "zap", 0.7), (S["nerv"] + 0.5, "heartbeat", 0.8), (S["nerv"] + 0.9, "zap", 0.5)]
    fs = path_frac_of(BODY_PATH, 3)
    ev += [(S["cut"], "glitch", 0.5), (S["cut"] + 0.05, "zap", 0.8),
           (S["cut"] + D["cut"] * (0.05 + 0.5 * fs ** 1.25), "zap", 0.7),
           (S["cut"] + D["cut"] * 0.55, "heartbeat", 1.0), (S["cut"] + D["cut"] * 0.58, "pop", 0.8)]
    ev += [(V["tear"], "boom", 0.5), (V["tear"], "squish", 0.8), (S["blut"] + 0.6, "bubble", 0.7),
           (S["blut"] + 1.4, "bubble", 0.6), (S["blut"] + D["blut"] * 0.7, "drip", 0.7)]
    for (f, s_, dl) in PS.G["plates"][::3]:
        ev.append((S["plaett"] + D["plaett"] * (dl * 0.6 + 0.3), "pop", 0.4))
    ev += [(S["fibrin"] + D["fibrin"] * x, "stretch", 0.5) for x in (0.05, 0.3, 0.55)]
    ev += [(S["schorf"] + 0.2, "crackle", 0.8), (S["schorf"] + 1.0, "crackle", 0.6)]
    ev += [(S["fress"] + 0.05, "wiggle", 0.6)]
    for e in [0.55, 0.62, 0.7, 0.76, 0.82, 0.88, 0.93]:
        ev.append((S["fress"] + D["fress"] * e, "gulp", 0.6))
    ev += [(S["neu"] + D["neu"] * x, "sparkle", 0.4) for x in (0.1, 0.45, 0.8)]
    ev += [(S["heil"] + 0.35, "sparkle", 0.8), (S["heil"] + 0.35, "whoosh", 0.6)]
    for k in range(4):
        ev.append((S["heil"] + 0.6 + k * 0.32, "ding", 0.8))
    ev += [(S["tip"], "whoosh", 0.8), (S["tip"] + 0.1, "type", 0.3)]
    for w in V["tip_words"]:
        ev.append((w, "pop", 0.7))
    ev += [(S["ask"], "pop", 0.7), (S["ask"] + 0.05, "whoosh", 0.5), (S["loop"], "whoosh", 0.6)]
    return ev


# ================================================================ Cover
def make_covers():
    t = T["fibrin"] + (seg_end("fibrin") - T["fibrin"]) * 0.5
    world = PS.frame_section(t)
    fin = PS.G["finger"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    PS.draw_cut(lay, 1.0, beads=1.0)
    fin.alpha_composite(lay)
    mx, my = MID
    inset = fin.crop((int(mx - 210), int(my - 210), int(mx + 210), int(my + 210)))
    K.make_thumbnails(META, world, inset, os.path.join(OUT_DIR, "output"), BUILD, focus=(CX, 900, 2.1))


def main(preview=False, audio_only=False):
    PS.prepare()
    G["body"] = build_body()
    total = timeline()
    # Zeitpunkte der Tipp-Woerter
    pl = {k: p for (p, _), (k, *_r) in zip(G["vo"], VOICE)}
    V["tip_words"] = [pl["e2"] + word_at("e2", "wash"), pl["e2"] + word_at("e2", "cover")]
    print(f"Dauer: {total:.1f} s")
    print("Abschnitte:", {k: round(v, 2) for k, v in T.items()})
    os.makedirs(os.path.join(OUT_DIR, "output"), exist_ok=True)
    n = int(total * FPS)
    make_covers()
    if preview:
        names = ["hook", "hook", "hook", "zoom", "tief", "nerv", "cut", "blut", "plaett", "fibrin", "schorf", "fress",
                 "neu", "heil", "tip", "ask"]
        ts = [0.0, V["slice"] + 0.1, V["question"] + 0.4] + [T[x] + (seg_end(x) - T[x]) * 0.7 for x in names[3:]]
        ims = [Image.frombytes("RGB", (W, H), render_frame(int(x * FPS))).resize((270, 480)) for x in ts]
        sheet = Image.new("RGB", (270 * 8, 480 * 2))
        for j, im in enumerate(ims):
            sheet.paste(im, ((j % 8) * 270, (j // 8) * 480))
        p = os.path.join(BUILD, "preview.jpg")
        sheet.save(p, quality=88)
        print(p)
        return
    wav = os.path.join(BUILD, "mix.wav")
    K.build_audio(total + K.COVER_TAIL_FRAMES / FPS, G["vo"], sfx_events(), wav)  # ohne Musik
    if audio_only:
        K.remux_audio(os.path.join(OUT_DIR, "output", "video.mp4"), wav, head_sec=0)  # altes Video ohne Cover am Anfang
        print("Ton ersetzt")
        return
    out = os.path.join(OUT_DIR, "output", "video.mp4")
    K.encode(render_frame, n, out, wav, procs=os.cpu_count() or 4,
             tail_image=os.path.join(OUT_DIR, "output", "cover_9x16.jpg"))
    print(out)
