"""Gemeinsamer Unterbau für Videos im Skorpion-v3-Look (seit 12.12.2026).

Der Ablauf (Stimme -> Zeitplan, Stufen-Box, HP-Balken, Untertitel, Namensschilder, Zoom, Körper-Zwischenschnitt,
HEALED-Liste, Tipp, Frage, Loop, Cover vorne/hinten, Soundeffekte) ist hier. Eine Themen-Datei
(`koerper_<thema>.py`) liefert nur: Texte, Stufen, KI-Szene, KI-Querschnitt-Animation und eigene Effekte.
So bleibt der Aufbau auf Skorpion-v3-Niveau und jedes Thema bekommt trotzdem eigene Bilder und Effekte.

Themen-Datei muss setzen (siehe koerper_mueckenstich.py):
  OUT_DIR, VOICE, SPEED, STAGES, SUBS, HP, LABELS, ORDER, META, HOOK, TIP, ASK, HEAL_WORD,
  SP, BASE, ZOOM_STYLE, KI_BODY, BODY_START (Punkte im KI-Körper), CUT_SEG, CUT_TEXT,
  place(put, at, place, dur), prepare(), frame_scene(t, healed), frame_world(t), CAM_KEYS,
  dyn_anchor(l1, t), sfx_topic(D), shakes(), flashes(), cover_inset()
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import koerper as K
from koerper import W, H, FPS, clamp, ease, ease_out, ease_in, lerp, lerpc, font, MONO, ANTON
import render as R

SR = K.SR
M = None
T, V, G = {}, {}, {}
VOICE_NAME = "liam"
VOICE_SETTINGS = {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}
C_RED, C_YEL, C_GRN, C_CYA = (236, 48, 56), (255, 206, 70), (88, 224, 116), (70, 216, 236)


def setup(mod):
    global M
    M = mod
    M.BUILD = os.path.join(M.OUT_DIR, ".build")


def oval(cx, cy, a, b, ang, n=28):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + a * math.cos(u) * c - b * math.sin(u) * s, cy + a * math.cos(u) * s + b * math.sin(u) * c)
            for u in np.linspace(0, 2 * math.pi, n, endpoint=False)]


# ================================================================ Stimme
def eleven_quota():
    import urllib.request
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",
                                 headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY") or "proxy-injected"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return d.get("character_count", 0), d.get("character_limit", 0)


def load_voice():
    os.makedirs(M.BUILD, exist_ok=True)
    need = [(k, txt) for k, txt, _ in M.VOICE
            if not (os.path.exists(os.path.join(M.BUILD, f"voice_{k}.mp3"))
                    and open(os.path.join(M.BUILD, f"voice_{k}.txt")).read() == txt)]
    if need:
        used, lim = eleven_quota()
        chars = sum(len(t) for _, t in need)
        print(f"ElevenLabs: {used}/{lim} Zeichen benutzt, brauche {chars}")
        if used + chars > lim:
            raise SystemExit("ElevenLabs-Kontingent reicht nicht - bitte dem Nutzer melden (keine andere Stimme ohne Rueckfrage).")
    for i, (k, txt, _) in enumerate(M.VOICE):
        mp3 = os.path.join(M.BUILD, f"voice_{k}.mp3")
        if (k, txt) in need:
            prev = M.VOICE[i - 1][1] if i else ""
            nxt = M.VOICE[i + 1][1] if i + 1 < len(M.VOICE) else ""
            R.tts_eleven(txt, VOICE_NAME, mp3, prev_text=prev, next_text=nxt, settings=VOICE_SETTINGS,
                         speed=M.SPEED.get(k, 1.0))
            open(os.path.join(M.BUILD, f"voice_{k}.txt"), "w").write(txt)
        x = R.ffmpeg_to_mono(mp3)
        y, tmap = K.clean_voice(x)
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
    gap = {k: g for k, _, g in M.VOICE}
    dur = {k: len(G["voice"][k][0]) / SR for k, *_ in M.VOICE}
    cur = [0.05]

    def put(k, min_len=0.0):
        place[k] = cur[0]
        vo.append((cur[0], G["voice"][k][0]))
        cur[0] = max(cur[0] + dur[k] + gap[k], cur[0] + min_len)
        return cur[0]

    def at(k, w):
        return place[k] + word_at(k, w)

    M.place(put, at, place, dur)
    G["vo"] = vo
    return T["end"]


def seg_at(t):
    cur = M.ORDER[0]
    for n in M.ORDER:
        if t >= T[n]:
            cur = n
    return cur


def seg_end(n):
    i = M.ORDER.index(n)
    return T[M.ORDER[i + 1]] if i + 1 < len(M.ORDER) else T["end"]


def Q(n, t, a=0.0, b=1.0):
    p = (t - T[n]) / max(1e-3, seg_end(n) - T[n])
    return clamp((p - a) / (b - a))


def stage_of(seg):
    for st in M.STAGES:
        if seg in st[4]:
            return st
    return None


def hp_at(t):
    v = 100.0
    for n, target in M.HP:
        if t < T[n] + 0.2:
            break
        q = ease(clamp((t - T[n] - 0.2) / 0.7))
        v = lerp(v, target, q)
        if q < 1:
            break
    return v


def shake(t):
    for t0, amp in M.shakes():
        dt = t - t0
        if 0 <= dt < 0.25:
            e = math.exp(-dt * 14) * amp
            return e * math.sin(dt * 2 * math.pi * 18), e * math.cos(dt * 2 * math.pi * 14)
    return 0.0, 0.0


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


# ================================================================ Hook-Szene + Zoom
def zoom_levels():
    return getattr(M, "ZOOM_LEVELS", ("X1", "X100", "X500"))


def frame_hook(t):
    img = M.frame_scene(t, healed=False)
    BASE, SP = M.BASE, M.SP
    if t >= T["zoom"]:
        tz = t - T["zoom"]
        z = 1.0
        for t0, z0, z1 in ((0.45, 1.0, 2.2), (0.95, 2.2, 4.5)):
            z = lerp(z0, z1, ease(clamp((tz - t0) / 0.3))) if tz >= t0 else z
        zq = ease_in(clamp((t - (T[M.ORDER[2]] - 0.35)) / 0.35))
        z = z * (1 + 2.5 * zq)
        q = ease(clamp(tz / 0.6))
        img = K.camera(img, lerp(BASE[0], SP[0], q), lerp(BASE[1], SP[1], q), z * BASE[2])
        if M.ZOOM_STYLE == "thermal":
            img = thermal(img, ease(clamp(tz / 0.4)))
        return img, z * BASE[2]
    return K.camera(img, *BASE), BASE[2]


def thermal(img, a):
    """Wärmebild-Look (Gänsehaut): Helligkeit -> Farbskala blau-lila-rot-gelb."""
    if a <= 0.01:
        return img
    g = np.asarray(img.convert("L"), np.float32) / 255
    stops = np.array([(10, 10, 60), (40, 40, 200), (150, 40, 190), (240, 60, 60), (255, 200, 60), (255, 255, 220)], np.float32)
    x = np.clip(g * (len(stops) - 1), 0, len(stops) - 1.001)
    i = x.astype(int)
    f = (x - i)[..., None]
    col = stops[i] * (1 - f) + stops[i + 1] * f
    base = np.asarray(img.convert("RGB"), np.float32)
    out = base * (1 - a) + col * a
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def zoom_level(t):
    tz = t - T["zoom"]
    lv = zoom_levels()
    return lv[2] if tz >= 0.95 else (lv[1] if tz >= 0.45 else lv[0])


def big(d, y, txt, size, col, a=255, stroke=8, cx=500):
    f = font(ANTON, size)
    while f.getlength(txt) > 800:
        f = font(ANTON, f.size - 4)
    K.text_stroke(d, (cx, y), txt, f, col + (a,), stroke, "mm")


def overlay_hook(d, t):
    ts, tq = V["slice"], V["question"]
    hk = M.HOOK
    if t < ts:
        y = 390
        for txt, size, col in hk["pre"]:
            big(d, y, txt, size, col)
            y += 130
    elif t < tq:
        s = ease_out(clamp((t - ts) / 0.12))
        f = font(ANTON, int(lerp(380, 250, s)))
        while f.getlength(hk["act"]) > 920:
            f = font(ANTON, f.size - 8)
        K.text_stroke(d, (500, 470), hk["act"], f, hk.get("act_col", C_RED) + (255,), 12, "mm", sc=(255, 255, 255))
    else:
        a = int(255 * ease_out((t - tq) / 0.15))
        y = 370
        for txt, size, col in hk["q"]:
            big(d, y, txt, size, col, a, 7 if size < 120 else 10)
            y += 120


def overlay_zoom(d, t, z):
    tz = t - T["zoom"]
    a = int(255 * ease_out(tz / 0.15) * clamp((T[M.ORDER[2]] - 0.1 - t) / 0.2))
    big(d, 400, M.HOOK.get("zoom", "LET'S ZOOM IN!"), 120, C_YEL, a, 9)
    BASE, SP = M.BASE, M.SP
    q = ease(clamp(tz / 0.6))
    sx = (SP[0] - lerp(BASE[0], SP[0], q)) * z + W / 2
    sy = (SP[1] - lerp(BASE[1], SP[1], q)) * z + H / 2
    pop = clamp(1 - min(abs(tz - 0.45), abs(tz - 0.95), abs(tz)) / 0.15)
    col = getattr(M, "ZOOM_COL", (90, 230, 205))
    style = M.ZOOM_STYLE
    if style == "lens":                       # Mikroskop-Linse mit Fadenkreuz und Skala
        r = 150 + 30 * math.sin(t * 6)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=col + (a,), width=8)
        d.ellipse([sx - r - 16, sy - r - 16, sx + r + 16, sy + r + 16], outline=col + (int(a * 0.4),), width=3)
        d.line([(sx - r, sy), (sx + r, sy)], fill=col + (int(a * 0.7),), width=3)
        d.line([(sx, sy - r), (sx, sy + r)], fill=col + (int(a * 0.7),), width=3)
        for k in range(-4, 5):
            d.line([(sx + k * 28, sy - 10), (sx + k * 28, sy + 10)], fill=col + (a,), width=3)
        tx, ty = min(sx + r + 10, K.SAFE_RIGHT - 160), sy - r - 30
    elif style == "scan":                     # Röntgen-Scan: Balken fährt über das Bild
        yy = 700 + ((tz * 900) % 1000)
        d.rectangle([0, yy - 6, W, yy + 6], fill=col + (int(a * 0.9),))
        d.rectangle([0, yy - 40, W, yy - 6], fill=col + (int(a * 0.18),))
        K.draw_brackets(d, sx, sy, 300, 190, col + (a,), L=40, wd=7)
        tx, ty = min(sx + 158, K.SAFE_RIGHT - 160), sy - 129
    elif style == "hex":                      # Glukose-Ring (Food Inside You, 13.12.2026): drehendes Sechseck
        for k, (rr, al) in enumerate(((170, 1.0), (205, 0.45))):
            ang0 = t * (1.4 if k == 0 else -0.9)
            pts = [(sx + rr * math.cos(ang0 + j * math.pi / 3), sy + rr * math.sin(ang0 + j * math.pi / 3)) for j in range(6)]
            d.line(pts + [pts[0]], fill=col + (int(a * al),), width=8 if k == 0 else 4, joint="curve")
            if k == 0:
                for (px, py) in pts:
                    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=col + (a,))
        tx, ty = min(sx + 215, K.SAFE_RIGHT - 160), sy - 170
    elif style == "heat":                     # Hitze-Ringe + Thermometer (Verbrennung, 13.12.2026)
        for k in range(3):
            ph = (t * 1.3 + k / 3) % 1
            rr = 60 + 200 * ph
            pts = [(sx + rr * math.cos(j * math.pi / 24) * (1 + 0.06 * math.sin(j * 1.3 + t * 9)),
                    sy + rr * math.sin(j * math.pi / 24) * (1 + 0.06 * math.sin(j * 1.3 + t * 9))) for j in range(48)]
            d.line(pts + [pts[0]], fill=col + (int(a * (1 - ph)),), width=7)
        temp = int(lerp(37, 220, ease(clamp(tz / 1.1))))
        K.text_stroke(d, (sx, sy + 170), f"{temp} °C", font(MONO, 52), (255, 230, 200, a), 5, "mm")
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy - 170
    elif style == "ripple":                   # Wasser-Ringe + fallender Tropfen (Schrumpelfinger, 13.12.2026)
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1
            rx, ry = 50 + 260 * ph, (50 + 260 * ph) * 0.45
            d.ellipse([sx - rx, sy - ry, sx + rx, sy + ry], outline=col + (int(a * (1 - ph)),), width=7)
        dq = (t * 1.2) % 1
        dy = sy - 320 * (1 - dq)
        d.ellipse([sx - 14, dy - 22, sx + 14, dy + 14], fill=col + (int(a * (1 - dq * 0.6)),))
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy - 150
    elif style == "sonar":                    # Sonar-Kreise + drehender Strahl (Qualle, 14.12.2026)
        for k in range(3):
            rr = 90 + k * 75
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=col + (int(a * (0.8 - 0.2 * k)),), width=4)
        ang = t * 4.0
        for j in range(14):
            aa = ang - j * 0.06
            d.line([(sx, sy), (sx + 240 * math.cos(aa), sy + 240 * math.sin(aa))], fill=col + (int(a * (1 - j / 14) * 0.8),), width=6)
        ph = (t * 1.5) % 1
        rr = 240 * ph
        d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=(255, 255, 255, int(a * (1 - ph))), width=3)
        tx, ty = min(sx + 250, K.SAFE_RIGHT - 160), sy - 190
    elif style == "impact":                   # Aufprall: Risse + Druckwelle (Blauer Fleck, 14.12.2026)
        rng = np.random.default_rng(7)
        g = ease_out(clamp(tz / 0.35))
        for j in range(9):
            ang = j * 0.698 + rng.uniform(-0.2, 0.2)
            pts, r = [(sx, sy)], 0
            for k in range(5):
                r += rng.uniform(30, 55) * g
                aa = ang + rng.uniform(-0.35, 0.35)
                pts.append((sx + r * math.cos(aa), sy + r * math.sin(aa)))
            d.line(pts, fill=col + (a,), width=6, joint="curve")
        ph = (t * 1.6) % 1
        rr = 60 + 230 * ph
        d.ellipse([sx - rr, sy - rr * 0.8, sx + rr, sy + rr * 0.8], outline=(255, 255, 255, int(a * (1 - ph))), width=8)
        tx, ty = min(sx + 240, K.SAFE_RIGHT - 160), sy - 190
    elif style == "frost":                    # Eiskristall wächst (Hirnfrost, 14.12.2026)
        g = ease_out(clamp(tz / 0.9))
        rot = t * 0.6
        for j in range(6):
            aa = rot + j * math.pi / 3
            L = 230 * g
            ex, ey = sx + L * math.cos(aa), sy + L * math.sin(aa)
            d.line([(sx, sy), (ex, ey)], fill=col + (a,), width=7)
            for k in (0.35, 0.6, 0.82):
                bx, by = sx + L * k * math.cos(aa), sy + L * k * math.sin(aa)
                bl = 70 * (1 - k) * 1.6 * g
                for s_ in (-1, 1):
                    d.line([(bx, by), (bx + bl * math.cos(aa + s_ * 0.8), by + bl * math.sin(aa + s_ * 0.8))],
                           fill=col + (int(a * 0.85),), width=5)
        d.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], fill=(255, 255, 255, a))
        tx, ty = min(sx + 250, K.SAFE_RIGHT - 160), sy - 200
    elif style == "crosshair":                # Zielfernrohr: Ring + Fadenkreuz + Entfernungs-Striche (Zecke, 15.12.2026)
        g = ease_out(clamp(tz / 0.4))
        rr = 230 - 60 * g
        d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=col + (a,), width=6)
        d.ellipse([sx - rr * 0.5, sy - rr * 0.5, sx + rr * 0.5, sy + rr * 0.5], outline=col + (int(a * 0.5),), width=3)
        for ang in (0, math.pi / 2, math.pi, 1.5 * math.pi):
            d.line([(sx + math.cos(ang) * rr * 0.35, sy + math.sin(ang) * rr * 0.35),
                    (sx + math.cos(ang) * (rr + 50), sy + math.sin(ang) * (rr + 50))], fill=col + (a,), width=5)
        for k in range(-4, 5):
            if k:
                d.line([(sx + k * 30, sy + rr + 70), (sx + k * 30, sy + rr + 70 + (16 if k % 2 else 28))], fill=col + (int(a * 0.8),), width=3)
        d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=(255, 80, 80, a))
        tx, ty = min(sx + 230, K.SAFE_RIGHT - 160), sy - 200
    elif style == "pulse":                    # Monitor-Kurve mit Zacke "HIC" (Schluckauf, 15.12.2026)
        x0 = sx - 330
        pts = []
        for i in range(67):
            x = x0 + i * 10
            ph = ((t * 1.4) % 1) * 660
            dd = abs(i * 10 - ph)
            y = sy + 6 * math.sin(i * 0.5) - (160 * math.exp(-(dd / 22) ** 2) if dd < 80 else 0)
            pts.append((x, y))
        d.line(pts, fill=col + (a,), width=6, joint="curve")
        d.rounded_rectangle([sx - 350, sy - 230, sx + 350, sy + 90], 20, outline=col + (int(a * 0.6),), width=4)
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy - 290
    elif style == "fangs":                    # 2 Bissmarken + Gift-Tropfen-Ringe (Schlangenbiss, 16.12.2026)
        g = ease_out(clamp(tz / 0.35))
        for side in (-1, 1):
            px = sx + side * 70
            d.ellipse([px - 16, sy - 16, px + 16, sy + 16], fill=(140, 10, 20, a))
            for k in range(3):
                rq = ((t * 1.3 + k / 3) % 1)
                rr = 20 + 110 * rq * g
                d.ellipse([px - rr, sy - rr * 0.7, px + rr, sy + rr * 0.7], outline=col + (int(a * (1 - rq)),), width=5)
        d.line([(sx - 70, sy - 150), (sx - 70, sy - 40)], fill=col + (int(a * 0.7),), width=4)
        d.line([(sx + 70, sy - 150), (sx + 70, sy - 40)], fill=col + (int(a * 0.7),), width=4)
        d.line([(sx - 70, sy - 150), (sx + 70, sy - 150)], fill=col + (int(a * 0.7),), width=4)
        K.text_stroke(d, (sx, sy - 185), "2 FANGS", font(MONO, 40), col + (a,), 4, "mm")
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy + 150
    elif style == "ring":                     # Ring aus Stichpunkten + kreisender Pfeil (Feuerameise, 17.12.2026)
        g = ease_out(clamp(tz / 0.4))
        R = 130
        for k in range(8):
            if k / 8 > g:
                break
            ang = k * math.pi / 4 - math.pi / 2
            px, py = sx + R * math.cos(ang), sy + R * math.sin(ang)
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(200, 20, 30, a))
            d.ellipse([px - 26, py - 26, px + 26, py + 26], outline=col + (int(a * 0.6),), width=4)
        ang = t * 4.0
        d.arc([sx - R - 40, sy - R - 40, sx + R + 40, sy + R + 40], math.degrees(ang), math.degrees(ang) + 70, fill=col + (a,), width=9)
        hx, hy = sx + (R + 40) * math.cos(ang + 1.22), sy + (R + 40) * math.sin(ang + 1.22)
        d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=col + (a,))
        K.text_stroke(d, (sx, sy - R - 90), "RING OF STINGS", font(MONO, 40), col + (a,), 4, "mm")
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy + 150
    elif style == "jaws3":                    # 3 Kiefer im Y + Zahnreihen (Blutegel, 18.12.2026)
        g = ease_out(clamp(tz / 0.4))
        R = 120
        d.ellipse([sx - R - 20, sy - R - 20, sx + R + 20, sy + R + 20], outline=col + (int(a * 0.8),), width=8)
        for k in range(3):
            ang = -math.pi / 2 + k * 2 * math.pi / 3 + 0.15 * math.sin(t * 18 + k)
            L = R * g
            d.line([(sx, sy), (sx + L * math.cos(ang), sy + L * math.sin(ang))], fill=(200, 20, 30, a), width=12)
            for z in range(5):
                zx, zy = sx + (20 + z * 20) * g * math.cos(ang), sy + (20 + z * 20) * g * math.sin(ang)
                d.ellipse([zx - 6, zy - 6, zx + 6, zy + 6], fill=(255, 255, 255, a))
        K.text_stroke(d, (sx, sy - R - 80), "3 JAWS", font(MONO, 40), col + (a,), 4, "mm")
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy + 150
    elif style == "hazard":                   # Warnband gelb-schwarz läuft um den Stich + 3 Stichpunkte (Wespe, 31.12.2026)
        g = ease_out(clamp(tz / 0.4))
        R = 150 * g + 1
        n = 24
        for k in range(n):
            a0 = (k / n) * 2 * math.pi + t * 1.6
            a1 = a0 + 2 * math.pi / n
            c = (250, 206, 30) if k % 2 == 0 else (20, 18, 14)
            d.arc([sx - R, sy - R, sx + R, sy + R], math.degrees(a0), math.degrees(a1), fill=c + (a,), width=22)
        for k, (dx, dy) in enumerate(((0, 0), (40, -12), (-34, 10))):
            pk = ease_out(clamp((tz - 0.15 * k) / 0.2))
            r = 9 * pk * z / 2.2
            d.ellipse([sx + dx * z / 3 - r, sy + dy * z / 3 - r, sx + dx * z / 3 + r, sy + dy * z / 3 + r],
                      fill=(200, 20, 30, a))
        K.text_stroke(d, (sx, sy - R - 70), "3 STINGS", font(MONO, 40), col + (a,), 4, "mm")
        tx, ty = min(sx + 200, K.SAFE_RIGHT - 160), sy + 170
    elif style == "spikes":                   # Kranz aus Glasnadeln zeigt nach innen (Brennnessel, 01.01.2027)
        g = ease_out(clamp(tz / 0.35))
        R0 = 230 - 70 * g
        for k in range(18):
            ang = k / 18 * 2 * math.pi + t * 0.8
            r1, r2 = R0 + 70, R0
            p1 = (sx + math.cos(ang) * r1, sy + math.sin(ang) * r1)
            p2 = (sx + math.cos(ang) * r2, sy + math.sin(ang) * r2)
            d.line([p1, p2], fill=(225, 245, 255, a), width=7)
            d.ellipse([p1[0] - 9, p1[1] - 9, p1[0] + 9, p1[1] + 9], fill=col + (a,))
            d.ellipse([p2[0] - 4, p2[1] - 4, p2[0] + 4, p2[1] + 4], fill=(255, 255, 255, a))
        d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], outline=(255, 255, 255, a), width=4)
        K.text_stroke(d, (sx, sy - R0 - 110), "GLASS NEEDLES", font(MONO, 40), col + (a,), 4, "mm")
        tx, ty = min(sx + 230, K.SAFE_RIGHT - 160), sy + 200
    elif style == "claws":                    # 3 Krallen-Schnitte ratschen nacheinander durch (Katzenkratzer, 02.01.2027)
        for k in range(3):
            g = ease_out(clamp((tz - 0.12 * k) / 0.25))
            if g <= 0:
                continue
            ox = (k - 1) * 95
            x0, y0 = sx + ox + 150, sy - 210
            x1, y1 = lerp(x0, sx + ox - 150, g), lerp(y0, sy + 210, g)
            d.line([(x0, y0), (x1, y1)], fill=col + (int(a * 0.35),), width=34)
            d.line([(x0, y0), (x1, y1)], fill=(255, 250, 245, a), width=12)
            d.polygon([(x1 - 14, y1 - 6), (x1 + 10, y1 - 16), (x1 - 4, y1 + 30)], fill=(255, 255, 255, a))
        r = 250 + 16 * math.sin(t * 7)
        d.arc([sx - r, sy - r, sx + r, sy + r], 200, 340, fill=col + (a,), width=8)
        d.arc([sx - r, sy - r, sx + r, sy + r], 20, 160, fill=col + (a,), width=8)
        K.text_stroke(d, (sx, sy - r - 60), "3 CLAWS", font(MONO, 44), col + (a,), 4, "mm")
        tx, ty = min(sx + 270, K.SAFE_RIGHT - 160), sy + 210
    else:                                   # thermal / brackets: Sucher-Ecken + Kreis
        K.draw_brackets(d, sx, sy, 300, 190, col + (int(a * (0.75 + 0.25 * math.sin(t * 22))),), L=40, wd=7)
        if style == "thermal":
            rr = 60 + 30 * ((t * 2) % 1)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=(255, 255, 255, int(a * 0.8)), width=4)
            K.text_stroke(d, (sx, sy + 140), "-2 °C", font(MONO, 44), (170, 210, 255, a), 4, "mm")
        tx, ty = min(sx + 158, K.SAFE_RIGHT - 160), sy - 129
    K.text_stroke(d, (tx, ty), zoom_level(t), font(MONO, int(60 + 24 * pop)), col + (a,), 5, "lm")


# ================================================================ Körper-Zwischenschnitt
KI_S, KI_TOP = 0.84, 590


def ki_pt(x, y):
    return (540 + (x - 540) * KI_S, KI_TOP + (y - 370) * KI_S)


def body_path():
    return [ki_pt(*p) for p in M.BODY_START]


def build_body():
    src = Image.open(M.KI_BODY).convert("RGB").resize((W, H))
    bg = src.filter(ImageFilter.GaussianBlur(60))
    sm = src.resize((int(W * KI_S), int(H * KI_S)), Image.LANCZOS)
    x0, y0 = ki_pt(0, 0)
    mask = Image.new("L", sm.size, 0)
    ImageDraw.Draw(mask).rectangle([40, 40, sm.size[0] - 40, sm.size[1] - 40], fill=255)
    bg.paste(sm, (int(round(x0)), int(round(y0))), mask.filter(ImageFilter.GaussianBlur(25)))
    return bg.convert("RGBA")


def frame_cut(t):
    img = G["body"].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    q = Q(M.CUT_SEG, t)
    back = getattr(M, "CUT_BACK", False)
    span = 0.42 if back else 0.5
    f = ease_in(clamp((q - 0.05) / span)) ** 0.8
    path = G["path"]
    pc = getattr(M, "CUT_COL", (255, 236, 120))
    hx, hy = path[0]
    rq = (t * 2.2) % 1
    d.ellipse([hx - 30 - 50 * rq, hy - 30 - 50 * rq, hx + 30 + 50 * rq, hy + 30 + 50 * rq],
              outline=C_RED + (int(255 * (1 - rq)),), width=6)
    d.ellipse([hx - 18, hy - 18, hx + 18, hy + 18], fill=C_RED + (255,))
    if f > 0:
        n = 50
        for k in range(n):
            x, y = path_point(path, f * k / n)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=pc + (int(200 * k / n),))
        x, y = path_point(path, f)
        for rr, al in ((34, 50), (20, 120), (10, 255)):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 250, 230, al))
    hit0 = 0.05 + span
    hit = clamp((q - hit0) / 0.2)
    B = G["brain"]
    if hit > 0:
        for j in range(10):
            ang = j * 0.628
            r0, r1 = 110 + 40 * hit, 150 + 70 * hit
            d.line([(B[0] + math.cos(ang) * r0, B[1] + math.sin(ang) * r0),
                    (B[0] + math.cos(ang) * r1, B[1] + math.sin(ang) * r1)],
                   fill=pc[:2] + (80,) + (int(255 * (1 - hit * 0.6)),), width=7)
        d.ellipse([B[0] - 70, B[1] - 54, B[0] + 70, B[1] + 54], fill=(255, 90, 110, int(140 * (1 - hit * 0.5))))
    if back:                                   # Befehl zurück vom Gehirn zur Haut (andere Farbe)
        fb = ease_in(clamp((q - hit0 - 0.08) / 0.32))
        bc = getattr(M, "CUT_BACK_COL", (120, 200, 255))
        if fb > 0:
            for k in range(40):
                x, y = path_point(path, 1 - fb * k / 40)
                d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=bc + (int(220 * k / 40),))
            x, y = path_point(path, 1 - fb)
            for rr, al in ((30, 60), (16, 140), (8, 255)):
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=bc + (al,))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(lay)
    return img


def overlay_cut(d, t):
    q = Q(M.CUT_SEG, t)
    back = getattr(M, "CUT_BACK", False)
    span = 0.42 if back else 0.5
    path = G["path"]
    fs = path_frac_of(path, len(path) - 3)
    sp = path_point(path, fs)
    p_sp = (q - 0.05 - span * fs ** 1.25) / 0.3
    m1, m2 = getattr(M, "CUT_MID", ("SPINE", "RELAYS IT"))
    K.draw_label(d, sp[0], sp[1], sp[0] + 150, sp[1] + 150, m1, m2, clamp(p_sp))
    B = G["brain"]
    hit0 = 0.05 + span
    l1, l2, word = M.CUT_TEXT
    if q > hit0:
        K.draw_label(d, B[0], B[1], 130, B[1] + 160, l1, l2, clamp((q - hit0) / 0.25))
        s = ease_out(clamp((q - hit0 - 0.03) / 0.12))
        if s > 0:
            K.text_stroke(d, (B[0] + 205, B[1] + 60), word, font(ANTON, int(70 + 60 * s)), C_RED + (255,), 8, "mm",
                          sc=(255, 255, 255))
    if back and q > hit0 + 0.1:
        bl = M.CUT_BACK_TEXT
        hx, hy = path[0]
        K.draw_label(d, hx, hy, 640, hy + 120, bl[0], bl[1], clamp((q - hit0 - 0.3) / 0.25))


# ================================================================ Overlays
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
    K.text_stroke(d, (x0 + 28, y0 + 36), f"STAGE {n_} OF {len(M.STAGES)}", font(MONO, 34), col + (255,), 0, "lm")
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
    if seg not in M.SUBS:
        return
    st = stage_of(seg)
    col = st[3] if st else C_YEL
    l1, l2 = M.SUBS[seg]
    t0, t1 = T[seg], seg_end(seg)
    a = int(255 * min(ease_out((t - t0) / 0.12), clamp((t1 - t) / 0.1)))
    if a <= 0:
        return
    f = font(ANTON, 64)
    for ln in (l1, l2):
        while f.getlength(ln) > 780:
            f = font(ANTON, f.size - 4)
    y0, y1 = 1338, 1508
    d.rounded_rectangle([60, y0, 880, y1], radius=20, fill=(10, 12, 16, int(a * 0.82)), outline=col + (a,), width=4)
    n = int((t - t0) / 0.022) + 1
    s1, s2 = l1[:n], l2[:max(0, n - len(l1))]
    K.text_stroke(d, (470 - f.getlength(l1) / 2, y0 + 48), s1, f, (255, 255, 255, a), 0, "lm")
    K.text_stroke(d, (470 - f.getlength(l2) / 2, y0 + 122), s2, f, col + (a,), 0, "lm")


def draw_labels(d, t, seg, cam):
    for (s, a0, anchor, txt, l1, l2) in M.LABELS:
        if s != seg:
            continue
        p = (Q(s, t) - a0) / 0.4
        if p <= 0:
            continue
        end_fade = clamp((1 - Q(s, t)) / 0.06)
        if end_fade <= 0:
            continue
        anc = anchor or M.dyn_anchor(l1, t)
        ax, ay = K.to_screen(*anc, cam)
        tx, ty = K.to_screen(*txt, cam)
        tx = clamp(tx, K.SAFE_LEFT, K.SAFE_RIGHT)
        K.draw_label(d, ax, ay, tx, ty, l1, l2, clamp(p), int(255 * end_fade))
        rq = (t * 1.6) % 1
        rr = 14 + 40 * rq
        d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], outline=(255, 206, 70, int(220 * (1 - rq) * end_fade)), width=4)


def overlay_heal(d, t):
    q = t - T["heil"]
    a = int(255 * ease_out(clamp((q - 0.35) / 0.2)))
    if a <= 0:
        return
    s = ease_out(clamp((q - 0.35) / 0.18))
    f = font(ANTON, int(130 + 50 * (1 - s)))
    while f.getlength(M.HEAL_WORD) > 860:
        f = font(ANTON, f.size - 6)
    K.text_stroke(d, (480, 380), M.HEAL_WORD, f, C_GRN + (a,), 10, "mm")
    (getattr(M, "draw_meter", None) or draw_hp)(d, t)
    y0 = 1050
    n = len(M.STAGES)
    d.rounded_rectangle([60, y0, 880, y0 + n * 104 + 40], radius=22, fill=(10, 12, 16, int(a * 0.85)), outline=C_GRN + (a,), width=4)
    for k, (n_, title, span, col, segs) in enumerate(M.STAGES):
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
        ft = font(ANTON, 58)
        while ft.getlength(title) > 680:
            ft = font(ANTON, ft.size - 4)
        K.text_stroke(d, (bx + 56, y), title, ft, col + (al,), 0, "lm")


def overlay_tip(d, t):
    q = t - T["tip"]
    a = int(255 * ease_out(q / 0.2))
    title, rows, tcol = M.TIP
    y0 = 1040
    d.rounded_rectangle([60, y0, 880, y0 + 440], radius=22, fill=(10, 12, 16, int(a * 0.88)), outline=tcol + (a,), width=5)
    K.text_stroke(d, (90, y0 + 50), title, font(MONO, 40), tcol + (a,), 0, "lm")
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
        fs = font(MONO, 30)
        while 180 + f.getlength(txt) + 22 + fs.getlength(sub) > 860:
            fs = font(MONO, fs.size - 2)
        K.text_stroke(d, (180 + f.getlength(txt) + 22, y - 2), sub, fs, col + (al,), 0, "lm")


def overlay_ask(d, t):
    a = int(255 * ease_out((t - T["ask"]) / 0.15))
    big(d, 400, M.ASK[0], 104, (255, 255, 255), a, 8)
    big(d, 520, M.ASK[1], 104, C_YEL, a, 8)


def frame_end(t):
    img = M.frame_scene(t, healed=True)
    BASE, SP = M.BASE, M.SP
    zq = 1 - ease_out(clamp((t - T["tip"]) / 0.6))
    return K.camera(img, lerp(BASE[0], SP[0], zq), lerp(BASE[1], SP[1], zq), BASE[2] * (1 + 4 * zq))


def cam_world(t):
    keys = [(T[n], c) for n, c in M.CAM_KEYS]
    for (t0, c0), (t1, c1) in zip(keys, keys[1:]):
        if t < t1:
            q = ease(clamp((t - t0) / max(0.01, (t1 - t0) * 0.6)))
            return tuple(lerp(a, b, q) for a, b in zip(c0, c1))
    return keys[-1][1]


# ================================================================ Bild
def core_frame(t):
    seg = seg_at(t)
    cam = None
    if seg in ("hook", "zoom"):
        img, z = frame_hook(t)
    elif seg == M.CUT_SEG:
        img = (getattr(M, "frame_cut", None) or frame_cut)(t)
    elif seg in ("tip", "ask", "loop"):
        img = frame_end(t)
    else:
        cam = cam_world(t)
        img = K.camera(M.frame_world(t), *cam)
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
            if hasattr(M, "overlay_world"):
                M.overlay_world(d, t, seg, cam)
        else:
            (getattr(M, "overlay_cut", None) or overlay_cut)(d, t)
        draw_stage(d, t, seg)
        (getattr(M, "draw_meter", None) or draw_hp)(d, t)
        draw_sub(d, t, seg)
    img.alpha_composite(ov)
    arr = np.asarray(img.convert("RGB"), np.float32) * G["vig"]
    for t0, strength, glitch in M.flashes():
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
    D = {n: seg_end(n) - S[n] for n in M.ORDER}
    ev = [(0.0, "type", 0.3)]
    ev += [(V["question"], "pop", 0.6)]
    z = S["zoom"]
    ev += [(z, "whoosh", 0.8), (z + 0.45, "whoosh", 0.9), (z + 0.95, "whoosh", 1.0),
           (z + 0.45, "tick", 0.6), (z + 0.95, "tick", 0.6), (z + 0.05, "pop", 0.5)]
    for st in M.STAGES:
        ev += [(S[st[4][0]], "whoosh", 0.6), (S[st[4][0]] + 0.25, "pop", 0.6)]
    prev = 100
    for n, target in M.HP:
        t0 = S[n] + 0.2
        if target < prev:
            ev += [(t0 + k * 0.1, "tick", 0.5) for k in range(6)]
        else:
            ev.append((t0, "sparkle", 0.35))
        prev = target
    for n in M.SUBS:
        ev.append((S[n] + 0.02, "type", 0.25))
    for (s, a0, *_r) in M.LABELS:
        ev.append((S[s] + D[s] * a0, "type", 0.35))
    c = M.CUT_SEG
    if hasattr(M, "frame_cut"):                # eigener Zwischenschnitt bringt eigene Sounds (sfx_topic)
        ev += [(S["heil"] + 0.35, "sparkle", 0.8), (S["heil"] + 0.35, "whoosh", 0.6)]
        ev += [(S["heil"] + 0.6 + k * 0.32, "ding", 0.8) for k in range(len(M.STAGES))]
        ev += [(S["tip"], "whoosh", 0.8), (S["tip"] + 0.1, "type", 0.3)]
        ev += [(w, "pop", 0.7) for w in V["tip_words"]]
        ev += [(S["ask"], "pop", 0.7), (S["ask"] + 0.05, "whoosh", 0.5), (S["loop"], "whoosh", 0.6)]
        return ev + M.sfx_topic(D)
    span = 0.42 if getattr(M, "CUT_BACK", False) else 0.5
    path = G["path"]
    fs = path_frac_of(path, len(path) - 3)
    ev += [(S[c], "glitch", 0.5), (S[c] + 0.05, "zap", 0.8),
           (S[c] + D[c] * (0.05 + span * fs ** 1.25), "zap", 0.7),
           (S[c] + D[c] * (0.05 + span), "heartbeat", 1.0), (S[c] + D[c] * (0.08 + span), "pop", 0.8)]
    if getattr(M, "CUT_BACK", False):
        ev += [(S[c] + D[c] * (0.13 + span), "zap", 0.6), (S[c] + D[c] * 0.92, "zap", 0.6)]
    ev += [(S["heil"] + 0.35, "sparkle", 0.8), (S["heil"] + 0.35, "whoosh", 0.6)]
    ev += [(S["heil"] + 0.6 + k * 0.32, "ding", 0.8) for k in range(len(M.STAGES))]
    ev += [(S["tip"], "whoosh", 0.8), (S["tip"] + 0.1, "type", 0.3)]
    ev += [(w, "pop", 0.7) for w in V["tip_words"]]
    ev += [(S["ask"], "pop", 0.7), (S["ask"] + 0.05, "whoosh", 0.5), (S["loop"], "whoosh", 0.6)]
    ev += M.sfx_topic(D)
    return ev


# ================================================================ Ablauf
def make_covers():
    world = M.frame_world(M.cover_time())
    K.make_thumbnails(M.META, world, M.cover_inset(), os.path.join(M.OUT_DIR, "output"), M.BUILD,
                      focus=getattr(M, "COVER_FOCUS", (540, 880, 2.0)))


def main(mod, preview=False, audio_only=False):
    setup(mod)
    G["vig"] = K.vignette_mask()
    G["body"] = build_body()
    G["path"] = body_path()
    G["brain"] = G["path"][-1]
    M.prepare()
    total = timeline()
    print(f"Dauer: {total:.1f} s")
    print("Abschnitte:", {k: round(float(v), 2) for k, v in T.items()})
    os.makedirs(os.path.join(M.OUT_DIR, "output"), exist_ok=True)
    make_covers()
    if preview:
        names = [n for n in M.ORDER if n not in ("hook", "loop")]
        ts = [0.0, V["slice"] + 0.02, V["question"] + 0.4] + [T[x] + (seg_end(x) - T[x]) * 0.7 for x in names]
        ims = [Image.frombytes("RGB", (W, H), render_frame(int(x * FPS))).resize((270, 480)) for x in ts]
        cols = 8
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (270 * cols, 480 * rows))
        for j, im in enumerate(ims):
            sheet.paste(im, ((j % cols) * 270, (j // cols) * 480))
        p = os.path.join(M.BUILD, "preview.jpg")
        sheet.save(p, quality=88)
        print(p)
        return
    wav = os.path.join(M.BUILD, "mix.wav")
    K.build_audio(T["end"] + K.COVER_TAIL_FRAMES / FPS, G["vo"], sfx_events(), wav)  # ohne Musik
    out = os.path.join(M.OUT_DIR, "output", "video.mp4")
    if audio_only:
        K.remux_audio(out, wav)
        print("Ton ersetzt")
        return
    K.encode(render_frame, int(total * FPS), out, wav, procs=os.cpu_count() or 4,
             tail_image=os.path.join(M.OUT_DIR, "output", "cover_9x16.jpg"))
    print(out)
