"""Skorpionstich im neuen Format (Regeln 10.12.2026), Sprecher ElevenLabs „Liam“.
Serie „Animal Stings & Bites“. Fakten: Mayo Clinic / Seattle Children's (lokal: brennender Schmerz,
Kribbeln/Taubheit, leichte Schwellung, Waerme; Gift wirkt auf Nerven; meist nach ~1 Tag abgeklungen;
Erste Hilfe: waschen, kuehlen, bei Allgemeinsymptomen / Kindern sofort aerztliche Hilfe).

Aufruf: python3 video-studio/koerper.py skorpionstich [--preview]
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, FPS, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import koerper_papierschnitt as PS       # Haut-Querschnitt (Gewebe, Gefaesse, Nerven)
import render as R

OUT_DIR = os.path.join(os.path.dirname(K.HERE), "videos", "2026-12-10-scorpion-sting-en")
BUILD = os.path.join(OUT_DIR, ".build")
SR = K.SR
CX = 540.0
TIP = (CX, 960.0)           # Stachelspitze im Querschnitt

VOICE_NAME = "liam"
VOICE_SETTINGS = {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}
SPEED = {"hook": 1.12}
VOICE = [
    ("hook", "Watch your step. Sting! What does the venom do to you?", 0.1),
    ("zoom", "Let's zoom in.", 0.1),
    ("s1", "The stinger stabs into your foot and pumps in venom.", 0.3),
    ("s2", "The venom jams your nerve cells, so they fire nonstop. Burning pain shoots up to your brain.", 0.3),
    ("s3", "Your body fights back. The spot swells and gets warm. Blood carries the venom away.", 0.3),
    ("s4", "Slowly, the nerves calm down. The tingling fades, and the tiny hole seals.", 0.4),
    ("e1", "Most stings fade in about a day!", 0.6),
    ("e2", "Tip: wash it, cool it, and if you feel sick, get medical help fast.", 0.3),
    ("e3", "Which animal should be next?", 0.7),
]

C_RED, C_YEL, C_GRN, C_CYA = (236, 48, 56), (255, 206, 70), (88, 224, 116), (70, 216, 236)
C_VEN = (150, 255, 80)
STAGES = [
    (1, "THE STING", "FIRST SECOND", C_RED, ["tief"]),
    (2, "NERVE ALARM", "FIRST MINUTES", C_YEL, ["nerv", "cut"]),
    (3, "DEFENSE", "FIRST HOURS", C_GRN, ["abwehr", "schwell", "abtrans"]),
    (4, "HEALING", "ABOUT 1 DAY", C_CYA, ["ruhe", "zu"]),
]
SUBS = {
    "tief": ("THE STINGER STABS", "VENOM PUMPS IN"),
    "nerv": ("VENOM JAMS", "YOUR NERVES"),
    "cut": ("BURNING PAIN", "TO YOUR BRAIN"),
    "abwehr": ("YOUR BODY", "FIGHTS BACK"),
    "schwell": ("THE SPOT SWELLS", "AND GETS WARM"),
    "abtrans": ("BLOOD CARRIES", "THE VENOM AWAY"),
    "ruhe": ("THE NERVES", "CALM DOWN"),
    "zu": ("THE TINY HOLE", "SEALS"),
}
HP = [("tief", 85), ("nerv", 70), ("cut", 56), ("abwehr", 62), ("schwell", 70), ("abtrans", 80), ("ruhe", 90),
      ("zu", 96), ("heil", 100)]
LABELS = [
    ("tief", 0.12, TIP, (CX + 170, 800), "STINGER", ""),
    ("tief", 0.55, (CX - 60, 980), (CX - 300, 1130), "VENOM", ""),
    ("nerv", 0.1, (494, 740), (220, 860), "NERVE", "STUCK ON"),
    ("abwehr", 0.15, None, (CX + 170, 1000), "IMMUNE CELLS", "RUSH IN"),
    ("schwell", 0.15, (CX + 120, 720), (CX + 170, 840), "SWELLING", "+ WARMTH"),
    ("abtrans", 0.15, (CX + 220, 1040), (CX + 140, 880), "BLOOD", "WASHES IT OUT"),
    ("ruhe", 0.15, (494, 740), (220, 860), "NERVE", "QUIET AGAIN"),
    ("zu", 0.1, (CX, 650), (CX + 170, 780), "HOLE", "SEALED"),
]
ORDER = ["hook", "zoom", "tief", "nerv", "cut", "abwehr", "schwell", "abtrans", "ruhe", "zu", "heil",
         "tip", "ask", "loop"]

T, V, G = {}, {}, {}

META = {
    "titles": [
        "What Scorpion Venom Does Inside Your Foot",
        "Stung by a Scorpion: The 4 Stages Inside You",
        "Why a Scorpion Sting Burns So Much (Inside View)",
    ],
    "cover_top": "SCORPION",
    "cover_main": "STING X500",
    "badge": "4 STAGES  >  1 DAY",
}


# ================================================================ Stimme (wie koerper_papercut)
def eleven_quota():
    import urllib.request
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",
                                 headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY") or "proxy-injected"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return d.get("character_count", 0), d.get("character_limit", 0)


def load_voice():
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
        y, tmap = K.clean_voice(x)  # Reste/Klicks am Ende weg, lange Pausen kürzen (11.12.2026)
        G.setdefault("voice", {})[k] = (y, tmap, json.load(open(mp3 + ".json")), txt)


def word_at(key, sub):
    x, tmap, align, txt = G["voice"][key]
    chars = "".join(align.get("characters") or [])
    st = align.get("character_start_times_seconds") or []
    i = chars.find(sub)
    if i < 0 or i >= len(st):
        raise SystemExit(f"Wort '{sub}' nicht in der Ausrichtung von {key}")
    return max(0.0, tmap(st[i]))


def timeline():
    load_voice()
    vo, place = [], {}
    gap = {k: g for k, _, g in VOICE}
    dur = {k: len(G["voice"][k][0]) / SR for k, *_ in VOICE}
    cur = 0.05

    def put(k, min_len=0.0):
        nonlocal cur
        place[k] = cur
        vo.append((cur, G["voice"][k][0]))
        cur = max(cur + dur[k] + gap[k], cur + min_len)

    def at(k, w):
        return place[k] + word_at(k, w)

    T["hook"] = 0.0
    put("hook")
    V["slice"] = at("hook", "Sting")
    V["question"] = at("hook", "What") - 0.05
    T["zoom"] = place["hook"] + dur["hook"] + 0.05
    put("zoom", 1.4)
    T["tief"] = cur - 0.05
    put("s1", 2.6)
    T["nerv"] = cur - 0.1
    put("s2", 4.2)
    T["cut"] = max(T["nerv"] + 1.6, at("s2", "Burning") - 0.1)
    T["abwehr"] = cur - 0.1
    put("s3", 5.2)
    T["schwell"] = at("s3", "The spot") - 0.15
    T["abtrans"] = at("s3", "Blood") - 0.15
    T["ruhe"] = cur - 0.1
    put("s4", 3.8)
    T["zu"] = at("s4", "and the tiny") - 0.1
    T["heil"] = cur - 0.1
    put("e1", 2.4)
    T["tip"] = cur - 0.1
    put("e2", 2.6)
    V["tip_words"] = [at("e2", "wash"), at("e2", "cool"), at("e2", "medical")]
    T["ask"] = cur - 0.1
    put("e3", 1.8)
    T["loop"] = cur
    T["end"] = cur + 0.6
    G["vo"] = vo
    return T["end"]


def seg_at(t):
    cur = ORDER[0]
    for n in ORDER:
        if t >= T[n]:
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


def shake(t):
    for t0, amp in ((V["slice"], 30), (T["tief"] + 0.12, 22)):
        dt = t - t0
        if 0 <= dt < 0.25:
            e = math.exp(-dt * 14) * amp
            return e * math.sin(dt * 2 * math.pi * 18), e * math.cos(dt * 2 * math.pi * 14)
    return 0.0, 0.0


# ================================================================ Grafik: Fuss + Skorpion (Makro)
SP = (648.0, 1300.0)        # Stichstelle seitlich am Fuss (nahe Kleinzehen-Seite)
GROUND = 1384               # Fusssohle steht hier auf dem Sand


def oval(cx, cy, a, b, ang, n=28):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + a * math.cos(u) * c - b * math.sin(u) * s, cy + a * math.cos(u) * s + b * math.sin(u) * c)
            for u in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def build_foot():
    """Fuss in Seitenansicht (Zehen nach rechts) auf Sand, Unterschenkel geht nach oben aus dem Bild."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    n1 = K.vnoise(W, H, 40, 21)
    n2 = K.vnoise(W, H, 4, 22, 2)
    hz = 1150.0
    sky = np.array((16, 18, 28), np.float32) * (1 - (ys / hz)[..., None]) + np.array((70, 52, 46), np.float32) * (ys / hz)[..., None]
    depth = np.clip((ys - hz) / (H - hz), 0, 1)
    sand = np.array((176, 138, 92), np.float32) * (0.72 + 0.28 * depth + 0.22 * n1 + 0.1 * n2)[..., None]
    rip = 0.5 + 0.5 * np.sin(np.clip(ys - hz, 0, None) ** 1.15 / 9 + n1 * 6)
    sand *= (1 - 0.06 * rip * (depth > 0))[..., None]
    gm = np.clip((ys - hz) / 6 + 0.5, 0, 1)[..., None]
    bg = sky * (1 - gm) + sand * gm
    ss = 3
    m = Image.new("L", (W * ss, H * ss), 0)
    d = ImageDraw.Draw(m)
    outline = [(268, 0), (500, 0), (492, 600), (486, 900), (500, 1010), (560, 1080), (660, 1160), (760, 1230),
               (830, 1268), (872, 1300), (884, 1340), (868, 1378), (820, 1388), (600, 1388), (420, 1384),
               (300, 1386), (228, 1370), (196, 1320), (198, 1230), (230, 1110), (256, 950), (262, 600)]
    d.polygon([(x * ss, y * ss) for x, y in outline], fill=255)
    m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    mask = np.asarray(m, np.float32) / 255
    h = (0.55 * np.asarray(m.filter(ImageFilter.GaussianBlur(46)), np.float32) +
         0.45 * np.asarray(m.filter(ImageFilter.GaussianBlur(14)), np.float32)) / 255 * 140
    # Knoechel + Zehen als Beulen
    for (cx, cy, rx, ry, hh) in [(330, 1100, 80, 70, 10), (805, 1290, 60, 42, 14), (720, 1250, 50, 40, 10)]:
        h += hh * np.exp(-(((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2))
    gy, gx = np.gradient(h)
    nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
    nx, ny = -gx * nz, -gy * nz
    lam = np.clip(-0.45 * nx - 0.55 * ny + 0.7 * nz, 0, 1)
    skin = np.array((228, 166, 136), np.float32)
    col = skin * (0.42 + 0.72 * lam)[..., None]
    rim = np.clip(1 - nz, 0, 1) ** 1.5
    col = col * (1 - 0.3 * rim[..., None]) + np.array((150, 80, 72), np.float32) * 0.3 * rim[..., None]
    col *= (1 - 0.25 * np.clip((ys - 1330) / 60, 0, 1))[..., None]      # Sohle im Schatten
    col *= (0.96 + 0.08 * K.vnoise(W, H, 5, 23, 2))[..., None]
    sh = np.exp(-(((xs - 545) / 380) ** 2 + ((ys - 1392) / 26) ** 2)) * (1 - mask)
    bg *= (1 - 0.55 * sh)[..., None]
    out = bg * (1 - mask[..., None]) + col * mask[..., None]
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    K.aa_poly(lay, oval(846, 1300, 30, 15, -0.55), (246, 212, 200, 200))        # Zehennagel
    K.aa_poly(lay, oval(840, 1294, 14, 5, -0.55), (255, 244, 240, 150))
    for x0 in (770, 712, 660):                                                   # Zehenfalten
        dl.arc([x0 - 20, 1300, x0 + 20, 1380], 230, 300, fill=(160, 96, 86, 150), width=3)
    rng = np.random.default_rng(5)
    for _ in range(30):
        x, y = rng.uniform(0, W), rng.uniform(1180, H)
        if 180 < x < 900 and y < 1420:
            continue
        r = rng.uniform(5, 14) * (0.6 + 0.6 * (y - 1150) / 770)
        c = int(rng.uniform(90, 140))
        K.aa_poly(lay, oval(x + 4, y + 4, r, r * 0.55, 0), (40, 28, 18, 90))
        K.aa_poly(lay, oval(x, y, r, r * 0.55, 0), (c + 30, c + 10, c - 20, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))
    return img


SC_C, SC_D, SC_L = (196, 146, 60), (104, 70, 26), (238, 200, 118)


def scorpion(lay, ox, oy, strike=0.0, t=0.0, target=SP, alpha=255):
    """Skorpion in Seitenansicht, schaut nach links. (ox, oy) = Mitte des Rumpfes. strike 0..1."""
    def A(c):
        return c + (alpha,)
    d = ImageDraw.Draw(lay)
    gy = oy + 46
    K.aa_poly(lay, oval(ox + 10, gy + 4, 170, 16, 0), (0, 0, 0, int(alpha * 0.35)))
    # Beine: hinten (dunkel) und vorne
    for far in (True, False):
        col = (120, 84, 34) if far else SC_C
        for k, ax in enumerate((-58, -28, 2, 32)):
            wig = 5 * math.sin(t * 10 + k * 1.9 + far)
            dx = -26 + k * 18
            j0 = (ox + ax + (10 if far else 0), oy + 14)
            j1 = (ox + ax + dx * 0.8 + wig + (10 if far else 0), oy - 22 - (6 if far else 0))
            j2 = (ox + ax + dx * 2.2 + wig + (14 if far else 0), gy - (8 if far else 0))
            d.line([j0, j1, j2], fill=A((70, 46, 16) if far else SC_D), width=11, joint="curve")
            d.line([j0, j1, j2], fill=A(col), width=7, joint="curve")
    # Schwanz
    base = (ox + 92, oy - 8)
    lens = [40, 42, 44, 46, 48, 60]
    tot = sum(lens)
    ang = math.radians(-78)
    wig = 0.05 * math.sin(t * 3)
    rest = [base]
    for k, L in enumerate(lens):
        if k:
            ang -= math.radians([0, 30, 32, 34, 36, 30][k]) + wig
        rest.append((rest[-1][0] + math.cos(ang) * L, rest[-1][1] + math.sin(ang) * L))
    pts, acc = [base], 0
    for k, L in enumerate(lens):
        acc += L
        f = acc / tot
        sx = lerp(base[0], target[0], f)
        sy = lerp(base[1], target[1], f) - math.sin(math.pi * f) * 170
        pts.append((lerp(rest[k + 1][0], sx, strike), lerp(rest[k + 1][1], sy, strike)))
    # Rumpf + Kopf
    K.aa_poly(lay, oval(ox + 18, oy + 2, 92, 30, 0.04), A(SC_D))
    K.aa_poly(lay, oval(ox + 18, oy, 88, 26, 0.04), A(SC_C))
    K.aa_poly(lay, oval(ox + 10, oy - 12, 70, 8, 0.04), A(SC_L))
    for k in range(6):
        x = ox - 40 + k * 26
        d.arc([x - 10, oy - 28, x + 10, oy + 28], 280, 80, fill=A(SC_D), width=3)
    K.aa_poly(lay, oval(ox - 74, oy + 4, 40, 25, 0.1), A(SC_D))
    K.aa_poly(lay, oval(ox - 74, oy + 2, 36, 22, 0.1), A(SC_C))
    K.aa_poly(lay, oval(ox - 84, oy - 8, 5, 4, 0), A((30, 20, 8)))
    # Schere
    j0, j1, j2 = (ox - 92, oy + 8), (ox - 124, oy - 22), (ox - 160, oy - 4)
    d.line([j0, j1, j2], fill=A(SC_D), width=17, joint="curve")
    d.line([j0, j1, j2], fill=A(SC_C), width=12, joint="curve")
    K.aa_poly(lay, oval(ox - 182, oy, 36, 19, -0.15), A(SC_D))
    K.aa_poly(lay, oval(ox - 182, oy - 2, 32, 15, -0.15), A(SC_C))
    K.aa_poly(lay, oval(ox - 186, oy - 8, 18, 5, -0.15), A(SC_L))
    d.line([(ox - 210, oy - 8), (ox - 244, oy - 14)], fill=A(SC_D), width=9)
    d.line([(ox - 210, oy + 6), (ox - 240, oy + 2)], fill=A(SC_D), width=8)
    for k in range(5):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        w_ = 28 - k * 2
        d.line([(x0, y0), (x1, y1)], fill=A(SC_D), width=w_ + 6)
        d.line([(x0, y0), (x1, y1)], fill=A(SC_C), width=w_)
        K.aa_poly(lay, oval(x1, y1, w_ / 2 + 3, w_ / 2 + 3, 0, 16), A(SC_D))
        K.aa_poly(lay, oval(x1, y1, w_ / 2 - 1, w_ / 2 - 1, 0, 16), A(SC_C))
        d.line([(lerp(x0, x1, 0.2) - 3, lerp(y0, y1, 0.2) - 3), (lerp(x0, x1, 0.8) - 3, lerp(y0, y1, 0.8) - 3)],
               fill=A(SC_L), width=max(2, w_ // 5))
    a5, tip = pts[5], pts[6]
    ta = math.atan2(tip[1] - a5[1], tip[0] - a5[0])
    vc = (lerp(a5[0], tip[0], 0.38), lerp(a5[1], tip[1], 0.38))
    K.aa_poly(lay, oval(vc[0], vc[1], 27, 20, ta), A(SC_D))
    K.aa_poly(lay, oval(vc[0], vc[1], 24, 17, ta), A((214, 160, 70)))
    n_ = (-math.sin(ta), math.cos(ta))
    K.aa_poly(lay, [(vc[0] + n_[0] * 11, vc[1] + n_[1] * 11), (vc[0] - n_[0] * 11, vc[1] - n_[1] * 11),
                    (tip[0] - n_[0] * 6, tip[1] - n_[1] * 6), tip], A((60, 34, 14)))
    return tip


SC_POS = (880.0, 1398.0)
BASE = (640.0, 1130.0, 1.22)     # Grundkamera im Hook (naeher an Fuss + Skorpion)


def ki_scorpion(lay, dx, dy, strike):
    """KI-Skorpion (SDXL-Turbo + rembg, 2 Posen: 0 = Schwanz oben, 1 = Stich), überblendet nach strike."""
    K.aa_poly(lay, oval(SC_POS[0] + 10 + dx, SC_POS[1] + 50 + dy, 170, 16, 0), (0, 0, 0, 90))
    w = clamp((strike - 0.3) / 0.4)
    for k, a in ((0, 1 - w), (1, w)):
        if a <= 0.01:
            continue
        sp = G["sc"][k]
        if a < 0.99:
            sp = sp.copy()
            sp.putalpha(sp.getchannel("A").point(lambda v: int(v * a)))
        tmp = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        tmp.paste(sp, (int(round(dx)), int(round(dy))), sp)
        lay.alpha_composite(tmp)


def strike_at(t):
    ts = V["slice"]
    if t < ts - 0.12:
        return 0.06 * (0.5 + 0.5 * math.sin(t * 6))
    if t < ts:
        return ease_in((t - (ts - 0.12)) / 0.12)
    return 1 - ease(clamp((t - ts - 0.25) / 0.3))


def frame_foot(t, with_scorpion=True, healed=False):
    img = G["foot"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ts = V["slice"]
    if not healed and t >= ts:
        q = ease_out(clamp((t - ts) / 0.8))
        K.aa_poly(lay, oval(SP[0], SP[1], 36 * q, 28 * q, 0), (220, 70, 70, int(100 * q)))
        K.aa_poly(lay, oval(SP[0], SP[1], 5, 5, 0), (110, 10, 20, 255))
    if with_scorpion:
        leave = ease_in(clamp((t - V["question"] - 0.3) / 0.9))
        if leave < 1:
            if USE_KI:
                ki_scorpion(lay, 560 * leave, 40 * leave + 2 * math.sin(t * 9), strike_at(t))
            else:
                scorpion(lay, SC_POS[0] + 560 * leave, SC_POS[1] + 40 * leave, strike_at(t), t, target=SP)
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


def frame_hook(t):
    img = frame_foot(t, with_scorpion=t < T["zoom"] + 0.5)
    if t >= T["zoom"]:
        tz = t - T["zoom"]
        z = 1.0
        for t0, z0, z1 in ((0.45, 1.0, 2.2), (0.95, 2.2, 4.5)):
            z = lerp(z0, z1, ease(clamp((tz - t0) / 0.3))) if tz >= t0 else z
        zq = ease_in(clamp((t - (T["tief"] - 0.35)) / 0.35))
        z = z * (1 + 2.5 * zq)
        q = ease(clamp(tz / 0.6))
        img = K.camera(img, lerp(BASE[0], SP[0], q), lerp(BASE[1], SP[1], q), z * BASE[2])
        return img, z * BASE[2]
    return K.camera(img, *BASE), BASE[2]


def zoom_level(t):
    tz = t - T["zoom"]
    return "X500" if tz >= 0.95 else ("X100" if tz >= 0.45 else "X1")


# ================================================================ Querschnitt
def prepare_world():
    rng = np.random.default_rng(31)
    ven = []
    for i in range(150):
        ven.append(dict(e=rng.uniform(0.05, 0.85), a=rng.uniform(0, 2 * math.pi), r=abs(rng.normal(0, 1)) * 95 + 25,
                        s=rng.uniform(3.5, 7), eat=rng.random() < 0.35, go=rng.uniform(0, 0.8), ph=rng.uniform(0, 6)))
    G["venom"] = ven
    G["immune"] = [((CX - 300, float(PS.plexus_y(CX - 300))), (CX - 110, 900)),
                   ((CX + 290, float(PS.plexus_y(CX + 290))), (CX + 120, 930)),
                   ((CX - 80, float(PS.artery_y(CX - 80))), (CX - 20, 1010)),
                   ((CX + 120, float(PS.artery_y(CX + 120))), (CX + 40, 860))]


def depth_at(t):
    if t < T["tief"]:
        return 0.0
    q = Q("tief", t)
    return ease_out(clamp(q / 0.12)) * (1 - ease(clamp((q - 0.86) / 0.14)))


def venom_pos(v, t):
    t_pump0, t_pump1 = T["tief"] + 0.1 * (seg_end("tief") - T["tief"]), T["tief"] + 0.85 * (seg_end("tief") - T["tief"])
    te = lerp(t_pump0, t_pump1, v["e"])
    if t < te:
        return None
    s = ease_out(clamp((t - te) / 2.2))
    rr = v["r"] * (0.3 + 0.7 * s) * (1 + 0.25 * ease(clamp((t - T["nerv"]) / 2.0)))
    x = TIP[0] + math.cos(v["a"]) * rr * 1.25 + 3 * math.sin(t * 2 + v["ph"])
    y = TIP[1] - 25 + math.sin(v["a"]) * rr * 0.8 + 3 * math.cos(t * 2.3 + v["ph"])
    a = 1.0
    if v["eat"]:
        te2 = T["abwehr"] + (T["abtrans"] - T["abwehr"]) * (0.35 + 0.6 * v["go"])
        a *= 1 - clamp((t - te2) / 0.25)
    if t >= T["abtrans"]:
        tg = T["abtrans"] + (seg_end("abtrans") - T["abtrans"]) * v["go"] * 0.7
        if t > tg:
            u = clamp((t - tg) / 0.7)
            vy = float(PS.plexus_y(x))
            x2, y2 = x, lerp(y, vy, ease(u))
            if u >= 1:
                x2 = x + 260 * (t - tg - 0.7)
            x, y = x2, y2
            a *= 1 - clamp((t - tg - 0.7) / 0.9)
    if t >= T["ruhe"]:
        a *= 1 - clamp((t - T["ruhe"]) / 0.4)
    return (x, y, a) if a > 0.02 else None


def fire_level(t):
    if t < T["nerv"]:
        return 0.35 * clamp((t - T["tief"] - 0.6) / 0.6)
    if t < T["abwehr"]:
        return 1.0
    if t < T["ruhe"]:
        return lerp(0.85, 0.45, clamp((t - T["abwehr"]) / (T["ruhe"] - T["abwehr"])))
    return 0.45 * (1 - clamp((t - T["ruhe"]) / 1.2))


def heat_level(t):
    up = ease(clamp((t - T["schwell"]) / 0.8))
    down = ease(clamp((t - T["ruhe"]) / 1.6))
    return up * (1 - down)


def immune_pos(k, t):
    (sx, sy), (tx, ty) = G["immune"][k]
    mv = ease(clamp((t - T["abwehr"] - 0.15 * k) / 1.4))
    leave = ease(clamp((t - T["ruhe"]) / 1.4))
    x = lerp(sx, tx, mv) + 6 * math.sin(t * 3 + k)
    y = lerp(sy, ty, mv) + 380 * leave
    return x, y, 1 - leave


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
    # Waerme / Roetung
    hl = heat_level(t)
    if hl > 0.01:
        a = (G["heat"] * hl * (0.85 + 0.15 * math.sin(t * 5))).astype(np.uint8)
        red = Image.new("RGBA", (W, H), (255, 40, 40, 0))
        red.putalpha(Image.fromarray(a))
        img.alpha_composite(red)
        for k in range(4):     # Hitzewellen ueber der Haut
            y0 = 600 - k * 40 - (t * 60 % 40)
            pts = [(CX - 160 + x, y0 + 8 * math.sin(x / 22 + t * 6 + k)) for x in range(0, 321, 8)]
            d.line(pts, fill=(255, 120, 80, int(170 * hl * (1 - k / 4))), width=4)
    # Stichkanal
    surf = float(PS.surf(CX))
    reached = 1.0 if t >= T["tief"] + 0.12 * (seg_end("tief") - T["tief"]) else depth_at(t)
    if reached > 0:
        close = ease(clamp((t - T["zu"]) / max(0.3, (seg_end("zu") - T["zu"]) * 0.8)))
        bot = lerp(surf, TIP[1], reached)
        top_y = lerp(bot, surf, close)
        if close < 0.99:
            d.line([(CX, top_y), (CX, bot)], fill=(70, 8, 18, 255) if close < 0.01 else (110, 30, 40, int(255 * (1 - close))),
                   width=12)
            d.line([(CX - 6, top_y), (CX - 6, bot)], fill=(150, 40, 50, int(200 * (1 - close))), width=2)
        if t >= T["zu"]:
            for j in range(10):
                y = lerp(surf + 10, bot - 10, j / 9)
                if y < top_y - 4:
                    continue
                g = ease_out(clamp((t - T["zu"] - j * 0.05) / 0.4)) * (1 - clamp((t - seg_end("zu") + 0.3) / 0.3))
                for s in (-1, 1):
                    rr = 8 * g
                    d.ellipse([CX + s * 9 - rr, y - rr, CX + s * 9 + rr, y + rr], fill=(246, 178, 178, int(255 * g)),
                              outline=(190, 110, 120, int(255 * g)))
    # Nerven feuern
    fl = fire_level(t)
    if fl > 0.02:
        for path in PS.G["nerve_paths"][1:]:
            fk = 0.6 + 0.4 * math.sin(t * 31 + path[0][0])
            d.line(path, fill=(255, 90, 40, int(170 * fl * fk)), width=10, joint="curve")
            pts = list(reversed(path)) + list(reversed(PS.G["nerve_paths"][0]))
            for pulse in range(int(1 + 4 * fl)):
                pos = ((t * 1.3 + pulse / (1 + 4 * fl)) % 1)
                x, y = path_point(pts, pos)
                for rr, al in ((20, 60), (12, 120), (6, 255)):
                    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 200, int(al * fl)))
        for (ex, ey) in PS.G["nerve_tips"]:
            fk = 0.5 + 0.5 * math.sin(t * 25 + ex)
            for j in range(6):
                ang = j * 1.047 + t * 3
                d.line([(ex + math.cos(ang) * 10, ey + math.sin(ang) * 10),
                        (ex + math.cos(ang) * (22 + 10 * fk), ey + math.sin(ang) * (22 + 10 * fk))],
                       fill=(255, 245, 160, int(230 * fl)), width=3)
    # Gift
    for v in G["venom"]:
        p = venom_pos(v, t)
        if p is None:
            continue
        x, y, a = p
        r = v["s"]
        d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=C_VEN + (int(50 * a),))
        d.ellipse([x - r, y - r, x + r, y + r], fill=C_VEN + (int(235 * a),), outline=(60, 140, 30, int(255 * a)))
    # Abwehrzellen
    if t >= T["abwehr"]:
        for k in range(len(G["immune"])):
            x, y, al = immune_pos(k, t)
            alpha = int(255 * al * clamp((t - T["abwehr"]) * 6))
            if alpha <= 5:
                continue
            pts = []
            for a_ in range(36):
                ang = a_ / 36 * 2 * math.pi
                r_ = 34 * (1 + 0.13 * math.sin(3 * ang + t * 4 + k) + 0.07 * math.sin(5 * ang - t * 3))
                pts.append((x + math.cos(ang) * r_, y + math.sin(ang) * r_ * 0.85))
            K.aa_poly(lay, pts, (240, 222, 182, alpha))
            d.line(pts + [pts[0]], fill=(176, 146, 110, alpha), width=3)
            d.ellipse([x - 13, y - 9, x + 11, y + 11], fill=(170, 120, 175, alpha))
            eaten = int(clamp((t - T["abwehr"] - 0.8) / 1.5) * 3)
            for q in range(eaten):
                d.ellipse([x + 6 - q * 9, y + 12, x + 14 - q * 9, y + 20], fill=C_VEN + (alpha,))
    # Stachel (von oben)
    dp = depth_at(t)
    if dp > 0.01:
        tip = (TIP[0], lerp(surf - 330, TIP[1], dp))
        vc = (tip[0] + 70, tip[1] - 330)
        K.aa_poly(lay, oval(vc[0] + 10, vc[1] + 12, 120, 84, -0.5), (0, 0, 0, 90))
        K.aa_poly(lay, oval(vc[0], vc[1], 124, 88, -0.5), SC_D + (255,))
        K.aa_poly(lay, oval(vc[0], vc[1], 116, 80, -0.5), SC_C + (255,))
        K.aa_poly(lay, oval(vc[0] - 30, vc[1] - 30, 60, 22, -0.5), SC_L + (255,))
        pump = 0.5 + 0.5 * math.sin(t * 14)
        if T["tief"] + 0.3 < t < seg_end("tief") - 0.3:
            K.aa_poly(lay, oval(vc[0] - 10, vc[1] + 10, 50 * pump + 20, 30 * pump + 14, -0.5), C_VEN + (200,))
        sting = [(vc[0] - 60, vc[1] + 40), (vc[0] + 10, vc[1] + 80), (tip[0] + 6, tip[1] - 40), tip, (tip[0] - 4, tip[1] - 50)]
        K.aa_poly(lay, sting, (70, 40, 16, 255))
        d.line([(vc[0] - 50, vc[1] + 44), (tip[0] - 2, tip[1] - 46)], fill=(150, 100, 50, 255), width=3)
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def cam_world(t):
    keys = [("tief", (540, 900, 1.1)), ("nerv", (520, 860, 1.2)), ("abwehr", (540, 930, 1.12)),
            ("schwell", (540, 860, 1.05)), ("abtrans", (560, 960, 1.15)), ("ruhe", (520, 860, 1.12)),
            ("zu", (540, 800, 1.3)), ("heil", (540, 880, 1.1)), ("tip", (540, 900, 1.0))]
    keys = [(T[n], c) for n, c in keys]
    for (t0, c0), (t1, c1) in zip(keys, keys[1:]):
        if t < t1:
            q = ease(clamp((t - t0) / max(0.01, (t1 - t0) * 0.6)))
            return tuple(lerp(a, b, q) for a, b in zip(c0, c1))
    return keys[-1][1]


# ================================================================ Zwischenschnitt Fuss -> Gehirn
BY = 70
BODY_PATH = [(447, 1760), (452, 1600 + BY), (470, 1290 + BY), (540, 1250 + BY), (540, 792 + BY), (540, 650 + BY)]
BRAIN = (540, 600 + BY)
SPINE_LBL = (540, 1000 + BY)
# TEST 11.12.2026 (Nutzer wollte KI-Bilder testen, z. B. den Körper-Frame): KI_BILDER=1 nimmt ein mit
# SDXL-Turbo erzeugtes Körperbild (tools/ki_bild_test.py, img2img auf build_body()) statt der Code-Grafik.
# Seit 11.12.2026 Standard (Nutzer: „alle Bilder so“). KI_BILDER=0 rendert die alte Code-Grafik.
KI_BODY = os.path.join(OUT_DIR, "assets", "body_ki.png")
KI_FOOT = os.path.join(OUT_DIR, "assets", "foot_ki.png")        # img2img auf build_foot(), strength 0.7, Seed 9
KI_TISSUE = os.path.join(OUT_DIR, "assets", "tissue_ki.png")    # img2img auf PS-Gewebe, strength 0.65, Seed 9
USE_KI = os.environ.get("KI_BILDER", "1") == "1" and os.path.exists(KI_BODY)
KI_S, KI_TOP = 0.84, 590          # KI-Bild verkleinern, Kopf unter die Stufen-Box


def ki_pt(x, y):                  # Punkt im KI-Bild (1080x1920) -> Bildschirm
    return (540 + (x - 540) * KI_S, KI_TOP + (y - 370) * KI_S)


if USE_KI:
    BODY_PATH = [ki_pt(*p) for p in [(460, 1800), (466, 1440), (496, 1110), (540, 1030), (540, 560), (545, 450)]]
    BRAIN = ki_pt(545, 430)
    SPINE_LBL = ki_pt(540, 800)


def build_body():
    if USE_KI:
        src = Image.open(KI_BODY).convert("RGB").resize((W, H))
        bg = src.filter(ImageFilter.GaussianBlur(60))
        sm = src.resize((int(W * KI_S), int(H * KI_S)), Image.LANCZOS)
        x0, y0 = ki_pt(0, 0)
        mask = Image.new("L", sm.size, 0)
        ImageDraw.Draw(mask).rectangle([40, 40, sm.size[0] - 40, sm.size[1] - 40], fill=255)
        bg.paste(sm, (int(round(x0)), int(round(y0))), mask.filter(ImageFilter.GaussianBlur(25)))
        return bg.convert("RGBA")
    img = Image.fromarray(np.clip(K.grid_bg(), 0, 255).astype(np.uint8)).convert("RGBA")
    ss = 2
    lay = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    body, edge = (52, 64, 82, 255), (110, 134, 160, 255)

    def S(p):
        return [(x * ss, y * ss) for x, y in p]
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
    d.ellipse([(540 - 66) * ss, (600 - 50) * ss, (540 + 66) * ss, (600 + 50) * ss], fill=(214, 128, 150, 255))
    for k in range(5):
        y = 572 + k * 13
        d.arc([(470 + (k % 2) * 8) * ss, (y - 8) * ss, (610 - (k % 2) * 8) * ss, (y + 8) * ss], 0, 180,
              fill=(160, 80, 108, 255), width=3 * ss)
    for y in range(660, 1250, 34):
        d.rounded_rectangle([(540 - 20) * ss, y * ss, (540 + 20) * ss, (y + 24) * ss], radius=8 * ss,
                            fill=(226, 220, 200, 255), outline=(140, 134, 116, 255), width=2 * ss)
    d.line(S([(540, 650), (540, 1250)]), fill=(240, 210, 118, 200), width=6 * ss)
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
    hx, hy = BODY_PATH[0]
    rq = (t * 2.2) % 1
    d.ellipse([hx - 30 - 50 * rq, hy - 30 - 50 * rq, hx + 30 + 50 * rq, hy + 30 + 50 * rq],
              outline=(236, 48, 56, int(255 * (1 - rq))), width=6)
    d.ellipse([hx - 18, hy - 18, hx + 18, hy + 18], fill=(236, 48, 56, 255))
    if f > 0:
        n = 50
        for k in range(n):
            x, y = path_point(BODY_PATH, f * k / n)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 236, 120, int(200 * k / n)))
        x, y = path_point(BODY_PATH, f)
        for rr, al in ((34, 50), (20, 120), (10, 255)):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 200, al))
    hit = clamp((q - 0.55) / 0.25)
    if hit > 0:
        for j in range(10):
            ang = j * 0.628
            r0, r1 = 110 + 40 * hit, 150 + 70 * hit
            d.line([(BRAIN[0] + math.cos(ang) * r0, BRAIN[1] + math.sin(ang) * r0),
                    (BRAIN[0] + math.cos(ang) * r1, BRAIN[1] + math.sin(ang) * r1)],
                   fill=(255, 80, 80, int(255 * (1 - hit * 0.6))), width=7)
        d.ellipse([BRAIN[0] - 70, BRAIN[1] - 54, BRAIN[0] + 70, BRAIN[1] + 54], fill=(255, 90, 110, int(140 * (1 - hit * 0.5))))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_cut(d, t):
    q = Q("cut", t)
    fs = path_frac_of(BODY_PATH, 3)
    p_sp = (q - 0.05 - 0.5 * fs ** 1.25) / 0.35
    K.draw_label(d, SPINE_LBL[0], SPINE_LBL[1], SPINE_LBL[0] + 140, SPINE_LBL[1] + 120, "SPINE", "RELAYS IT", clamp(p_sp))
    if q > 0.55:
        K.draw_label(d, BRAIN[0], BRAIN[1], 130, BRAIN[1] + 160, "BRAIN", "BURNING!", clamp((q - 0.55) / 0.3))
        s = ease_out(clamp((q - 0.58) / 0.12))
        if s > 0:
            K.text_stroke(d, (BRAIN[0] + 205, BRAIN[1] + 60), "OUCH!", font(ANTON, int(70 + 60 * s)), (236, 48, 56, 255), 8, "mm",
                          sc=(255, 255, 255))


# ================================================================ Overlays (wie koerper_papercut)
def draw_stage(d, t, seg):
    st = stage_of(seg)
    if st is None:
        return
    n_, title, span, col, segs = st
    t0 = T[segs[0]]
    x = -(1 - ease_out((t - t0) / 0.3)) * 950
    x0, x1, y0, y1 = 60 + x, 880 + x, 300, 452
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(10, 12, 16, 220), outline=col + (255,), width=5)
    flash = clamp(1 - (t - t0) / 0.35)
    if flash > 0:
        d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], radius=22, outline=(255, 255, 255, int(255 * flash)), width=4)
    K.text_stroke(d, (x0 + 28, y0 + 36), f"STAGE {n_} OF 4", font(MONO, 34), col + (255,), 0, "lm")
    fc = font(MONO, 28)
    tw = fc.getlength(span)
    d.rounded_rectangle([x1 - 28 - tw - 24, y0 + 16, x1 - 28, y0 + 58], radius=12, fill=col + (255,))
    K.text_stroke(d, (x1 - 28 - tw / 2 - 12, y0 + 37), span, fc, (10, 12, 16, 255), 0, "mm")
    ft = font(ANTON, 76)
    while ft.getlength(title) > x1 - x0 - 56:
        ft = font(ANTON, ft.size - 4)
    K.text_stroke(d, (x0 + 28, y0 + 104), title, ft, (255, 255, 255, 255), 0, "lm")


def draw_hp(d, t, y=492):
    v = hp_at(t)
    x0, x1 = 140, 760
    K.text_stroke(d, (66, y), "HP", font(MONO, 38), (255, 255, 255, 255), 4, "lm")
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
    K.text_stroke(d, (470 - f.getlength(l1) / 2, y0 + 48), s1, f, (255, 255, 255, a), 0, "lm")
    K.text_stroke(d, (470 - f.getlength(l2) / 2, y0 + 122), s2, f, col + (a,), 0, "lm")


def dyn_anchor(l1, t):
    if l1 == "IMMUNE CELLS":
        x, y, _ = immune_pos(1, t)
        return (x, y)
    return (CX, 800)


def draw_labels(d, t, seg, cam):
    for (s, a0, anchor, txt, l1, l2) in LABELS:
        if s != seg:
            continue
        p = (Q(s, t) - a0) / 0.4
        if p <= 0:
            continue
        end_fade = clamp((1 - Q(s, t)) / 0.06)
        if s == "tief" and l1 == "STINGER":
            end_fade *= 1 - clamp((Q(s, t) - 0.45) / 0.08)
        if end_fade <= 0:
            continue
        anc = anchor or dyn_anchor(l1, t)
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
        big(d, 390, "WATCH YOUR", 110, (255, 255, 255))
        big(d, 520, "STEP...", 150, C_YEL)
    elif t < tq:
        s = ease_out(clamp((t - ts) / 0.12))
        K.text_stroke(d, (500, 470), "STING!", font(ANTON, int(lerp(380, 250, s))), C_RED + (255,), 12, "mm",
                      sc=(255, 255, 255))
    else:
        a = int(255 * ease_out((t - tq) / 0.15))
        big(d, 370, "WHAT DOES THE", 84, (255, 255, 255), a, 7)
        big(d, 490, "VENOM", 150, C_VEN, a, 10)
        big(d, 610, "DO TO YOU?", 84, (255, 255, 255), a, 7)


def overlay_zoom(d, t, z):
    tz = t - T["zoom"]
    a = int(255 * ease_out(tz / 0.15) * clamp((T["tief"] - 0.1 - t) / 0.2))
    big(d, 400, "LET'S ZOOM IN!", 120, C_YEL, a, 9)
    q = ease(clamp(tz / 0.6))
    sx = (SP[0] - lerp(BASE[0], SP[0], q)) * z + W / 2
    sy = (SP[1] - lerp(BASE[1], SP[1], q)) * z + H / 2
    bw, bh = 300, 190
    K.draw_brackets(d, sx, sy, bw, bh, (90, 230, 205, int(a * (0.75 + 0.25 * math.sin(t * 22)))), L=40, wd=7)
    pop = clamp(1 - min(abs(tz - 0.45), abs(tz - 0.95), abs(tz)) / 0.15)
    tx = min(sx + bw / 2 + 8, K.SAFE_RIGHT - 150)
    K.text_stroke(d, (tx, sy - bh / 2 - 34), zoom_level(t), font(MONO, int(60 + 24 * pop)), (90, 230, 205, a), 5, "lm")


def overlay_heal(d, t):
    q = t - T["heil"]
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
    y0 = 1040
    d.rounded_rectangle([60, y0, 880, y0 + 440], radius=22, fill=(10, 12, 16, int(a * 0.88)), outline=C_GRN + (a,), width=5)
    K.text_stroke(d, (90, y0 + 50), "FIRST AID TIP", font(MONO, 40), C_GRN + (a,), 0, "lm")
    rows = (("WASH IT", "SOAP + WATER", C_GRN), ("COOL IT", "COLD, WET CLOTH", C_GRN),
            ("FEEL SICK?", "GET MEDICAL HELP!", C_RED))
    for k, (txt, sub, col) in enumerate(rows):
        r = ease_out(clamp((t - V["tip_words"][k]) / 0.15))
        if r <= 0:
            continue
        al = int(a * r)
        y = y0 + 135 + k * 112
        d.ellipse([90, y - 32, 154, y + 32], fill=col + (al,))
        K.text_stroke(d, (122, y), str(k + 1), font(MONO, 40), (10, 12, 16, al), 0, "mm")
        f = font(ANTON, 62)
        K.text_stroke(d, (180, y - 6), txt, f, (255, 255, 255, al), 0, "lm")
        K.text_stroke(d, (180 + f.getlength(txt) + 22, y - 2), sub, font(MONO, 30), col + (al,), 0, "lm")


def overlay_ask(d, t):
    a = int(255 * ease_out((t - T["ask"]) / 0.15))
    big(d, 400, "WHICH ANIMAL", 104, (255, 255, 255), a, 8)
    big(d, 520, "SHOULD BE NEXT?", 104, C_YEL, a, 8)


def frame_end(t):
    img = frame_foot(t, with_scorpion=False, healed=True)
    zq = 1 - ease_out(clamp((t - T["tip"]) / 0.6))
    return K.camera(img, lerp(BASE[0], SP[0], zq), lerp(BASE[1], SP[1], zq), BASE[2] * (1 + 4 * zq))


# ================================================================ Bild
def core_frame(t):
    seg = seg_at(t)
    cam = None
    if seg in ("hook", "zoom"):
        img, z = frame_hook(t)
    elif seg == "cut":
        img = frame_cut(t)
    elif seg in ("tip", "ask", "loop"):
        img = frame_end(t)
    else:
        cam = cam_world(t)
        img = K.camera(frame_world(t), *cam)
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
    arr = np.asarray(img.convert("RGB"), np.float32) * G["vig"]
    for t0, strength, glitch in ((V["slice"], 0.9, False), (T["tief"], 0.8, True), (T["cut"], 0.6, True),
                                 (T["abwehr"], 0.5, False), (T["tip"], 0.6, False)):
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
        if "f0" not in _first:
            _first["f0"] = np.asarray(core_frame(0.0), np.float32)
        q = ease(clamp((t - T["loop"]) / (T["end"] - T["loop"] - 1 / FPS)))
        a = np.asarray(core_frame(t), np.float32)
        return np.clip(a * (1 - q) + _first["f0"] * q, 0, 255).astype(np.uint8).tobytes()
    return core_frame(t).tobytes()


# ================================================================ Ton
def sfx_events():
    S = T
    D = {n: seg_end(n) - S[n] for n in ORDER}
    ts = V["slice"]
    ev = [(0.0, "type", 0.3)]
    ev += [(x, "tick", 0.35) for x in np.arange(0.1, ts - 0.2, 0.18)]        # Skorpion-Beine tippeln
    ev += [(ts - 0.12, "whoosh", 0.8), (ts, "hit", 0.9), (ts, "boom", 0.6), (ts + 0.05, "squish", 0.6),
           (V["question"], "pop", 0.6)]
    ev += [(x, "tick", 0.3) for x in np.arange(V["question"] + 0.3, V["question"] + 1.2, 0.12)]   # haut ab
    ev += [(S["zoom"], "whoosh", 0.8), (S["zoom"] + 0.45, "whoosh", 0.9), (S["zoom"] + 0.95, "whoosh", 1.0),
           (S["zoom"] + 0.45, "tick", 0.6), (S["zoom"] + 0.95, "tick", 0.6), (S["zoom"] + 0.05, "pop", 0.5)]
    ev += [(S["tief"], "glitch", 0.7), (S["tief"] + 0.12, "boom", 0.5), (S["tief"] + 0.12, "hit", 0.5)]
    ev += [(S["tief"] + D["tief"] * x, "gulp", 0.6) for x in (0.25, 0.42, 0.59, 0.76)]   # Gift wird gepumpt
    ev += [(S["tief"] + D["tief"] * 0.3, "bubble", 0.5)]
    for st in STAGES:
        ev += [(S[st[4][0]], "whoosh", 0.6), (S[st[4][0]] + 0.25, "pop", 0.6)]
    prev = 100
    for n, target in HP:
        t0 = S[n] + 0.2
        if target < prev:
            ev += [(t0 + k * 0.1, "tick", 0.5) for k in range(6)]
        else:
            ev.append((t0, "sparkle", 0.35))
        prev = target
    for n in SUBS:
        ev.append((S[n] + 0.02, "type", 0.25))
    for (s, a0, *_r) in LABELS:
        ev.append((S[s] + D[s] * a0, "type", 0.35))
    ev += [(S["nerv"] + x, "zap", 0.7 - 0.1 * (k % 2)) for k, x in enumerate(np.arange(0.05, D["nerv"] - 0.2, 0.45))]
    ev += [(S["nerv"] + 0.6, "heartbeat", 0.7)]
    fs = path_frac_of(BODY_PATH, 3)
    ev += [(S["cut"], "glitch", 0.5), (S["cut"] + 0.05, "zap", 0.8),
           (S["cut"] + D["cut"] * (0.05 + 0.5 * fs ** 1.25), "zap", 0.7),
           (S["cut"] + D["cut"] * 0.55, "heartbeat", 1.0), (S["cut"] + D["cut"] * 0.58, "pop", 0.8)]
    ev += [(S["abwehr"] + 0.1, "wiggle", 0.6), (S["abwehr"] + 0.9, "wiggle", 0.5)]
    ev += [(S["abwehr"] + D["abwehr"] * x, "gulp", 0.5) for x in (0.5, 0.75)]
    ev += [(S["schwell"] + 0.1, "stretch", 0.6), (S["schwell"] + 0.7, "crackle", 0.4)]
    ev += [(S["abtrans"] + 0.2, "bubble", 0.7), (S["abtrans"] + 1.0, "bubble", 0.6)]
    ev += [(S["ruhe"] + 0.2, "sparkle", 0.4)]
    ev += [(S["zu"] + x, "pop", 0.4) for x in (0.05, 0.2, 0.35, 0.5)]
    ev += [(S["heil"] + 0.35, "sparkle", 0.8), (S["heil"] + 0.35, "whoosh", 0.6)]
    ev += [(S["heil"] + 0.6 + k * 0.32, "ding", 0.8) for k in range(4)]
    ev += [(S["tip"], "whoosh", 0.8), (S["tip"] + 0.1, "type", 0.3)]
    ev += [(w, "pop", 0.7) for w in V["tip_words"]]
    ev += [(S["ask"], "pop", 0.7), (S["ask"] + 0.05, "whoosh", 0.5), (S["loop"], "whoosh", 0.6)]
    return ev


# ================================================================ Cover + Ablauf
def make_covers():
    t = T["nerv"] + (seg_end("nerv") - T["nerv"]) * 0.6
    world = frame_world(t)
    img = G["foot"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if USE_KI:
        ki_scorpion(lay, 0, 0, 1.0)
    else:
        scorpion(lay, SC_POS[0], SC_POS[1], 1.0, 0.0, target=SP)
    img.alpha_composite(lay)
    inset = img.crop((int(SP[0] - 150), int(SP[1] - 260), int(SP[0] + 330), int(SP[1] + 220)))
    K.make_thumbnails(META, world, inset, os.path.join(OUT_DIR, "output"), BUILD, focus=(CX, 880, 2.0))


def main(preview=False, audio_only=False):
    PS.prepare()
    G["tissue"] = PS.G["tissue"]
    G["vig"] = PS.G["vig"]
    G["foot"] = build_foot()
    G["body"] = build_body()
    if USE_KI:
        G["tissue"] = Image.open(KI_TISSUE).convert("RGBA").resize((W, H))
        G["foot"] = Image.open(KI_FOOT).convert("RGBA").resize((W, H))
        G["sc"] = [Image.open(os.path.join(OUT_DIR, "assets", f"scorpion_ki_{k}.png")).convert("RGBA") for k in (0, 1)]
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    G["heat"] = np.clip(150 * np.exp(-(((xs - CX) / 300) ** 2 + ((ys - 820) / 240) ** 2)), 0, 255)
    prepare_world()
    total = timeline()
    print(f"Dauer: {total:.1f} s")
    print("Abschnitte:", {k: round(float(v), 2) for k, v in T.items()})
    os.makedirs(os.path.join(OUT_DIR, "output"), exist_ok=True)
    make_covers()
    if preview:
        names = ["zoom", "tief", "tief", "nerv", "cut", "abwehr", "schwell", "abtrans", "ruhe", "zu", "heil", "tip", "ask"]
        fr = [0.7, 0.3, 0.75, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.8, 0.9, 0.7]
        ts = [0.0, V["slice"] + 0.02, V["question"] + 0.4] + [T[x] + (seg_end(x) - T[x]) * f for x, f in zip(names, fr)]
        ims = [Image.frombytes("RGB", (W, H), render_frame(int(x * FPS))).resize((270, 480)) for x in ts]
        sheet = Image.new("RGB", (270 * 8, 480 * 2))
        for j, im in enumerate(ims):
            sheet.paste(im, ((j % 8) * 270, (j // 8) * 480))
        p = os.path.join(BUILD, "preview.jpg")
        sheet.save(p, quality=88)
        print(p)
        return
    wav = os.path.join(BUILD, "mix.wav")
    K.build_audio(T["end"] + K.COVER_TAIL_FRAMES / FPS, G["vo"], sfx_events(), wav)  # ohne Musik
    if audio_only:
        K.remux_audio(os.path.join(OUT_DIR, "output", "video.mp4"), wav)
        print("Ton ersetzt")
        return
    out = os.path.join(OUT_DIR, "output", "video.mp4")
    K.encode(render_frame, int(total * FPS), out, wav, procs=os.cpu_count() or 4,
             tail_image=os.path.join(OUT_DIR, "output", "cover_9x16.jpg"))
    print(out)
