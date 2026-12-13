#!/usr/bin/env python3
"""Koerper-Renderer: Format „Was in deinem Koerper passiert“ (Verletzung -> Querschnitt -> Heilung im Zeitraffer).

Stil nach Nutzer-Referenzen (02.12.2026), aber realistischer: weich schattierte Gewebe-Querschnitte
statt Pixel-Art, Zeitraffer-Zaehler oben links, Beschriftungen mit Linie + Schreibmaschinen-Effekt,
Makro-Aufnahme am Anfang und Ende, Zoom ueber Zielrahmen, Sprecher (Piper „thorsten-tief“) + Soundeffekte,
KEINE Hintergrundmusik. Alle Grafiken werden per Code gezeichnet (keine KI-Bilder).

Aufruf:  python3 video-studio/koerper.py papierschnitt [--preview]
"""
import argparse
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render as R  # noqa: E402  (Stimme, Soundeffekte, Lautheit)

W, H, FPS = 1080, 1920, 30
# Sichere Bereiche (Shorts/Reels/TikTok-Oberflaeche verdeckt oben ~290 px, unten ~400-670 px, rechts ~190 px)
SAFE_TOP, SAFE_BOTTOM, SAFE_LEFT, SAFE_RIGHT = 290, 1520, 60, W - 200
SR = R.SR
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
ANTON = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
_fonts = {}


def font(path, size):
    k = (path, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]


# ---------------------------------------------------------------- Mathe-Helfer
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(p):
    p = clamp(p)
    return p * p * (3 - 2 * p)


def ease_out(p):
    p = clamp(p)
    return 1 - (1 - p) ** 3


def ease_in(p):
    p = clamp(p)
    return p ** 3


def lerp(a, b, p):
    return a + (b - a) * p


def lerpc(c1, c2, p):
    return tuple(int(round(lerp(a, b, p))) for a, b in zip(c1, c2))


def vnoise(w, h, scale, seed, octaves=4):
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for _ in range(octaves):
        gw, gh = max(2, int(w / scale) + 2), max(2, int(h / scale) + 2)
        a = (rng.random((gh, gw)) * 255).astype(np.uint8)
        acc += amp * np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC), np.float32) / 255
        tot += amp
        amp *= 0.5
        scale = max(2, scale / 2)
    return acc / tot


def voronoi(w, h, pts):
    pts = np.asarray(pts, np.float32)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    d1 = np.full((h, w), 1e9, np.float32)
    d2 = np.full((h, w), 1e9, np.float32)
    idx = np.zeros((h, w), np.int32)
    for i, (px, py) in enumerate(pts):
        x0, x1 = int(max(0, px - 90)), int(min(w, px + 90))
        y0, y1 = int(max(0, py - 90)), int(min(h, py + 90))
        if x0 >= x1 or y0 >= y1:
            continue
        d = (xs[y0:y1, x0:x1] - px) ** 2 + (ys[y0:y1, x0:x1] - py) ** 2
        a1, a2 = d1[y0:y1, x0:x1], d2[y0:y1, x0:x1]
        m = d < a1
        d2[y0:y1, x0:x1] = np.where(m, a1, np.minimum(a2, d))
        idx[y0:y1, x0:x1] = np.where(m, i, idx[y0:y1, x0:x1])
        d1[y0:y1, x0:x1] = np.where(m, d, a1)
    return np.sqrt(d1), np.sqrt(d2), idx


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- Sprites (supersampled = weiche Kanten)
def sprite_rbc(r=13, squash=1.0, angle=0.0, ss=4):
    S = int(r * 2 * ss + 8 * ss)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    R_ = r * ss
    d.ellipse([c - R_, c - R_ * squash, c + R_, c + R_ * squash], fill=(196, 28, 44, 255))
    d.ellipse([c - R_ * 0.92, c - R_ * squash * 0.92, c + R_ * 0.86, c + R_ * squash * 0.86], fill=(214, 42, 58, 255))
    d.ellipse([c - R_ * 0.5, c - R_ * squash * 0.45, c + R_ * 0.5, c + R_ * squash * 0.5], fill=(150, 14, 30, 255))
    d.arc([c - R_ * 0.85, c - R_ * squash * 0.85, c + R_ * 0.8, c + R_ * squash * 0.8], 200, 290,
          fill=(255, 140, 140, 255), width=int(2.2 * ss))
    im = im.rotate(angle, resample=Image.BICUBIC)
    return im.resize((S // ss, S // ss), Image.LANCZOS)


RBC_SPRITES = {}


def rbc(r, k):
    key = (r, k % 16)
    if key not in RBC_SPRITES:
        sq = [1.0, 0.85, 0.65, 0.45][key[1] % 4]
        RBC_SPRITES[key] = sprite_rbc(r, sq, (key[1] // 4) * 45 + 10)
    return RBC_SPRITES[key]


def paste_c(img, spr, x, y, alpha=1.0):
    if alpha <= 0.01:
        return
    if alpha < 0.99:
        spr = spr.copy()
        a = spr.getchannel("A").point(lambda v: int(v * alpha))
        spr.putalpha(a)
    img.alpha_composite(spr, (int(x - spr.width / 2), int(y - spr.height / 2))) if (
        0 <= int(x - spr.width / 2) and 0 <= int(y - spr.height / 2)
        and int(x + spr.width / 2) < img.width and int(y + spr.height / 2) < img.height) else \
        img.paste(spr, (int(x - spr.width / 2), int(y - spr.height / 2)), spr)


def aa_poly(layer, pts, fill, ss=3):
    """Polygon mit Kantenglaettung auf RGBA-Ebene."""
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = int(min(xs)) - 2, int(min(ys)) - 2
    x1, y1 = int(max(xs)) + 3, int(max(ys)) + 3
    w, h = max(1, x1 - x0), max(1, y1 - y0)
    m = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(m).polygon([((x - x0) * ss, (y - y0) * ss) for x, y in pts], fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    if len(fill) == 4:
        m = m.point(lambda v: v * fill[3] // 255)
    col = Image.new("RGBA", (w, h), fill[:3] + (255,))
    col.putalpha(m)
    layer.alpha_composite(col, (x0, y0)) if x0 >= 0 and y0 >= 0 else layer.paste(col, (x0, y0), col)


# ---------------------------------------------------------------- Texte / Overlays
def text_stroke(d, xy, txt, f, fill, stroke=4, anchor="la", sc=(0, 0, 0)):
    if len(fill) == 4:                       # Kontur blendet mit dem Text aus
        if fill[3] <= 0:
            return
        sc = tuple(sc[:3]) + (fill[3],)
    d.text(xy, txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)


def draw_counter(d, mode, value_txt, alpha=255):
    x, y = SAFE_LEFT, SAFE_TOP + 20
    col = (245, 245, 245, alpha)
    if mode == "slow":
        d.polygon([(x, y - 16), (x + 26, y), (x, y + 16)], fill=col)
        text_stroke(d, (x + 44, y), "SLOW MO", font(MONO, 40), col, 3, "lm")
    else:
        for k in (0, 24):
            d.polygon([(x + k, y - 16), (x + k + 24, y), (x + k, y + 16)], fill=col)
        num, unit = value_txt
        f = font(MONO, 44)
        if unit == "DAY":
            text_stroke(d, (x + 66, y), "DAY ", f, col, 3, "lm")
            text_stroke(d, (x + 66 + f.getlength("DAY "), y), num, f, (255, 206, 70, alpha), 3, "lm")
        else:
            text_stroke(d, (x + 66, y), num, f, (255, 206, 70, alpha), 3, "lm")
            text_stroke(d, (x + 66 + f.getlength(num + " "), y), unit, f, col, 3, "lm")


def fmt_time(sec):
    if sec < 60:
        return (str(int(sec)), "SEC")
    if sec < 3600:
        return (str(int(sec // 60)), "MIN")
    if sec < 86400:
        return (str(int(sec // 3600)), "HR")
    return (str(int(sec // 86400)), "DAY")


def draw_label(d, ax, ay, tx, ty, l1, l2, p, alpha=255):
    """Beschriftung: Punkt am Ziel, Linie, Text (weiss + gelb) mit Schreibmaschinen-Effekt."""
    if p <= 0:
        return
    lp = ease_out(p * 3)
    ex, ey = lerp(ax, tx, lp), lerp(ay, ty, lp)
    d.line([(ax, ay), (ex, ey)], fill=(0, 0, 0, int(alpha * 0.8)), width=7)
    d.line([(ax, ay), (ex, ey)], fill=(255, 255, 255, alpha), width=3)
    r = 7
    d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=(255, 255, 255, alpha), outline=(0, 0, 0, alpha), width=2)
    n = int(clamp((p - 0.25) / 0.75) * (len(l1) + len(l2)) * 1.0 + 0.999) if p > 0.25 else 0
    s1, s2 = l1[:n], l2[:max(0, n - len(l1))]
    f1, f2 = font(MONO, 46), font(MONO, 38)
    up = ty < ay
    y1 = ty - (92 if up else -4)
    tw = max(f1.getlength(l1), f2.getlength(l2))
    x0 = tx if tx >= ax - 5 else tx - tw          # Text immer komplett im Bild
    x0 = max(SAFE_LEFT, min(SAFE_RIGHT - tw, x0))
    text_stroke(d, (x0, y1), s1, f1, (255, 255, 255, alpha), 5, "la")
    text_stroke(d, (x0, y1 + 50), s2, f2, (255, 206, 70, alpha), 5, "la")


def draw_brackets(d, cx, cy, w, h, col, L=34, wd=6):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    for (x, y, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([(x, y), (x + sx * L, y)], fill=col, width=wd)
        d.line([(x, y), (x, y + sy * L)], fill=col, width=wd)


def camera(img, cx, cy, z):
    if abs(z - 1) < 1e-3 and abs(cx - W / 2) < 0.5 and abs(cy - H / 2) < 0.5:
        return img
    w, h = W / z, H / z
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    return img.transform((W, H), Image.EXTENT, box, resample=Image.BICUBIC)


def to_screen(x, y, cam):
    cx, cy, z = cam
    return ((x - cx) * z + W / 2, (y - cy) * z + H / 2)


def grid_bg():
    a = np.zeros((H, W, 3), np.float32)
    ys, xs = np.mgrid[0:H, 0:W]
    a[:] = (11, 13, 17)
    g = ((xs % 64) < 2) | ((ys % 64) < 2)
    a[g] = (24, 28, 34)
    vig = 1 - 0.45 * (((xs - W / 2) / W) ** 2 + ((ys - H / 2) / H) ** 2) * 2
    return a * vig[..., None]


def vignette_mask():
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.38 * np.clip((((xs - W / 2) / (W * 0.62)) ** 2 + ((ys - H / 2) / (H * 0.62)) ** 2) - 0.25, 0, 1)
    return v[..., None]


# ---------------------------------------------------------------- Audio
def music_loop(total, bpm=104, seed=3):
    """Eigene, lizenzfreie Hintergrundmusik: leichter, neugieriger Wissenschafts-Lofi
    (Pad + Pluck-Arpeggio + weiche Kick/Hi-Hat). Kein Content-ID-Risiko."""
    n = int((total + 1) * SR)
    t = np.arange(n) / SR
    beat = 60 / bpm
    bar = beat * 4
    rng = np.random.default_rng(seed)
    out = np.zeros(n, np.float32)
    # Akkorde Am - F - C - G (Grundtoene in Hz)
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 261.63, 329.63], [196.0, 246.94, 293.66]]
    nb = int(total / bar) + 2
    for b in range(nb):
        ch = chords[b % 4]
        i0, i1 = int(b * bar * SR), min(n, int((b + 1) * bar * SR))
        if i0 >= n:
            break
        tt = t[i0:i1] - b * bar
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.3)
        for f in ch:  # weiches Pad
            out[i0:i1] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.002 * tt))
        out[i0:i1] += 0.06 * env * np.sin(2 * np.pi * ch[0] / 2 * tt)  # Bass
        for s in range(8):  # Pluck-Arpeggio in Achteln
            f = ch[[0, 1, 2, 1, 0, 2, 1, 2][s]] * 2
            j0 = i0 + int(s * beat / 2 * SR)
            L = int(0.35 * SR)
            j1 = min(n, j0 + L)
            if j0 >= n:
                break
            u = np.arange(j1 - j0) / SR
            out[j0:j1] += 0.07 * np.exp(-u * 9) * (np.sin(2 * np.pi * f * u) + 0.25 * np.sin(2 * np.pi * f * 3 * u))
        for s in range(4):  # Kick auf 1 und 3, Hi-Hat in Achteln
            j0 = i0 + int(s * beat * SR)
            if j0 >= n:
                break
            if s in (0, 2):
                L = min(n - j0, int(0.25 * SR))
                u = np.arange(L) / SR
                out[j0:j0 + L] += 0.22 * np.sin(2 * np.pi * (50 + 70 * np.exp(-u * 30)) * u) * np.exp(-u * 12)
            for hh in (0, 0.5):
                h0 = j0 + int(hh * beat * SR)
                L = min(n - h0, int(0.05 * SR))
                if L <= 0:
                    continue
                x = rng.standard_normal(L)
                x = x - np.convolve(x, np.ones(4) / 4, mode="same")
                out[h0:h0 + L] += 0.035 * x * np.exp(-np.arange(L) / SR * 70)
    fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 1.5).clip(0))
    return (out * fade)[: int(total * SR)]


def build_audio(total, voices, events, out_wav, music=False, music_lufs=-24):
    # Seit 10.12.2026: KEINE Hintergrundmusik (Nutzer-Wunsch). Nur Stimme + Soundeffekte.
    track = np.zeros(int((total + 1) * SR), np.float32)
    vtrack = np.zeros_like(track)
    for at, sig in voices:
        R.add(vtrack, sig, at, 1.0)
    if voices:
        lv = R.lufs(vtrack)
        vtrack *= 10 ** ((-15.5 - lv) / 20)
    sfx = np.zeros_like(track)
    cache = {}
    for at, kind, gain in events:
        if kind not in cache:
            cache[kind] = extra_sfx(kind)
        R.add(sfx, cache[kind], at, gain)
    peak = np.max(np.abs(sfx)) or 1
    sfx = sfx / peak * (0.35 if voices else 0.6)
    track = vtrack + sfx
    if music:
        m = music_loop(total)
        m = np.pad(m, (0, len(track) - len(m)))
        lm = R.lufs(m)
        track += m * 10 ** ((music_lufs - lm) / 20)     # Musik deutlich unter den Effekten (mit Sprecher ca. -27)
    lt = R.lufs(track[: int(total * SR)])
    track *= 10 ** ((-14.5 - lt) / 20)
    track = np.tanh(track * 1.1) / 1.1
    track = track[: int(total * SR)]
    import wave
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes())


def extra_sfx(kind):
    rng = np.random.default_rng(hash(kind) % 1000)
    if kind == "slice":
        n = int(0.28 * SR)
        t = np.arange(n) / SR
        x = rng.standard_normal(n)
        x = x - np.convolve(x, np.ones(6) / 6, mode="same")  # hell, papierig
        env = np.sin(np.linspace(0, np.pi, n)) ** 0.6 * np.exp(-t * 4)
        return 0.9 * x * env
    if kind == "squish":
        n = int(0.25 * SR)
        t = np.arange(n) / SR
        f = 180 + 260 * np.exp(-t * 18)
        return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    if kind == "bubble":
        out = np.zeros(int(1.2 * SR))
        for k in range(7):
            n = int(0.06 * SR)
            t = np.arange(n) / SR
            f = 300 + 500 * rng.random() + 900 * t / t[-1]
            s = 0.4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 50)
            i = int(rng.random() * (len(out) - n))
            out[i:i + n] += s
        return out
    if kind == "zap":
        n = int(0.35 * SR)
        t = np.arange(n) / SR
        x = np.sign(np.sin(2 * np.pi * (90 + 40 * np.sin(t * 60)) * t)) * 0.3 + rng.standard_normal(n) * 0.25
        return x * np.exp(-t * 9) * (rng.random(n) > 0.3)
    if kind == "glitch":
        n = int(0.3 * SR)
        x = np.repeat(rng.standard_normal(n // 200 + 1), 200)[:n] * 0.5
        return x * np.exp(-np.arange(n) / SR * 8)
    if kind == "crackle":
        n = int(0.6 * SR)
        x = np.zeros(n)
        for _ in range(40):
            i = int(rng.random() * (n - 300))
            x[i:i + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 40) * rng.uniform(0.3, 1)
        return 0.6 * x
    if kind == "stretch":
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        f = 300 + 900 * t / t[-1]
        return 0.3 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))
    if kind == "gulp":
        n = int(0.22 * SR)
        t = np.arange(n) / SR
        f = 420 - 300 * t / t[-1]
        return 0.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10)
    if kind == "sparkle":
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        x = np.zeros(n)
        for k, f in enumerate((1568, 2093, 2637, 3136)):
            i = int(k * 0.06 * SR)
            u = t[: n - i]
            x[i:] += 0.25 * np.sin(2 * np.pi * f * u) * np.exp(-u * 8)
        return x
    if kind == "wiggle":
        n = int(0.4 * SR)
        t = np.arange(n) / SR
        f = 600 + 200 * np.sin(2 * np.pi * 14 * t)
        return 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1])
    if kind == "drip":
        n = int(0.18 * SR)
        t = np.arange(n) / SR
        f = 900 + 1400 * t / t[-1]
        return 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 25)
    if kind == "buzz":        # Mücke (12.12.2026): hohes Sirren mit Vibrato, an- und abschwellend
        n = int(1.2 * SR)
        t = np.arange(n) / SR
        f = 560 + 40 * np.sin(2 * np.pi * 7 * t) + 30 * rng.standard_normal(n).cumsum() / np.sqrt(n)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = 0.5 * np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
        return 0.35 * x * np.sin(np.pi * t / t[-1]) ** 0.7
    if kind == "wind":        # Kälte (12.12.2026): kalter Windstoß, gefiltertes Rauschen
        n = int(1.4 * SR)
        t = np.arange(n) / SR
        x = rng.standard_normal(n)
        for k in (40, 40):
            x = np.convolve(x, np.ones(k) / k, mode="same")
        x = x / (np.max(np.abs(x)) or 1)
        return 0.6 * x * np.sin(np.pi * t / t[-1]) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.3 * t))
    if kind == "creak":       # Holz/Splitter (12.12.2026): kurzes Knarzen
        n = int(0.4 * SR)
        t = np.arange(n) / SR
        pulses = (np.sin(2 * np.pi * (35 + 25 * t / t[-1]) * t) > 0.97).astype(float)
        x = np.convolve(pulses, np.exp(-np.arange(200) / 25) * np.sin(np.arange(200) * 0.9), mode="same")
        return 0.6 * x / (np.max(np.abs(x)) or 1) * np.exp(-t * 3)
    if kind == "step":        # Schritt (13.12.2026): dumpfer Tritt
        n = int(0.16 * SR)
        t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (95 - 40 * t / t[-1]) * t) * np.exp(-t * 30)
        nz = np.convolve(rng.standard_normal(n), np.ones(12) / 12, mode="same") * np.exp(-t * 60)
        return 0.8 * x + 0.5 * nz
    if kind == "freeze":      # Hirnfrost (14.12.2026): Eis knistert, hohes Klirren + Knacken
        n = int(0.8 * SR)
        t = np.arange(n) / SR
        x = np.zeros(n)
        for k in range(10):
            i = int(rng.random() * (n - 2000))
            f = rng.uniform(2500, 5200)
            u = np.arange(n - i) / SR
            x[i:] += 0.12 * np.sin(2 * np.pi * f * u) * np.exp(-u * 18)
        cr = rng.standard_normal(n) * (rng.random(n) > 0.985)
        return x + 0.5 * np.convolve(cr, np.exp(-np.arange(60) / 8), mode="same") * np.exp(-t * 3)
    if kind == "rise":        # Anstieg (13.12.2026): Ton steigt schnell nach oben (Zucker-Spitze)
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        f = 220 * 2 ** (2.2 * t / t[-1])
        ph = 2 * np.pi * np.cumsum(f) / SR
        return 0.35 * (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.sin(np.pi * t / t[-1]) ** 0.5
    if kind == "type":
        return R.type_ticks()
    return R.sfx(kind)


# ---------------------------------------------------------------- Thumbnails (eigene pro Video, rotes Design)
RED = (226, 24, 36)
RED_DARK = (92, 0, 10)
WHITE = (255, 255, 255)


def red_grade(img, strength=0.55):
    """Farblook Richtung Rot + rote Vignette (Thumbnail-Stil des Kanals)."""
    a = np.asarray(img.convert("RGB"), np.float32)
    lum = a.mean(axis=2, keepdims=True)
    red = np.concatenate([lum * 1.25 + 30, lum * 0.42, lum * 0.42], axis=2)
    a = a * (1 - strength) + red * strength
    a = np.clip((a - 128) * 1.15 + 128, 0, 255)
    h, w = a.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    v = np.clip(((xs - w / 2) / (w * 0.6)) ** 2 + ((ys - h / 2) / (h * 0.6)) ** 2, 0, 1)[..., None]
    a = a * (1 - 0.7 * v) + np.array(RED_DARK, np.float32) * 0.7 * v
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")


def red_banner(d, cx, cy, txt, f, pad=26, tilt=0):
    tw = f.getlength(txt)
    bb = f.getbbox(txt)
    th = bb[3] - bb[1]
    x0, x1, y0, y1 = cx - tw / 2 - pad, cx + tw / 2 + pad, cy - th / 2 - pad * 0.7, cy + th / 2 + pad * 0.7
    d.polygon([(x0 + 10, y0 + 12), (x1 + 10, y0 + 12 - tilt), (x1 + 10, y1 + 12 - tilt), (x0 + 10, y1 + 12)], fill=(0, 0, 0, 200))
    d.polygon([(x0, y0), (x1, y0 - tilt), (x1, y1 - tilt), (x0, y1)], fill=RED + (255,), outline=WHITE + (255,))
    text_stroke(d, (cx, cy - tilt / 2), txt, f, WHITE + (255,), 0, "mm")


def make_thumbnails(meta, section, inset, out_dir, build_dir, focus=(540, 900, 2.1)):
    """Eigenes Cover 9:16 + Thumbnail 16:9 pro Video.
    meta: {cover_top, cover_main, badge, titles[3]} ; section: Welt-Bild (Querschnitt) ; inset: Aussenansicht (quadratisch)."""
    os.makedirs(out_dir, exist_ok=True)
    cx, cy, z = focus
    cov = red_grade(camera(section.convert("RGB"), cx, cy, z))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(ov)
    for y in range(0, 900):  # oben dunkelrot -> transparent (Platz fuer Text)
        g.line([(0, y), (W, y)], fill=RED_DARK + (int(235 * (1 - y / 900) ** 1.2),))
    cov.alpha_composite(ov)
    d = ImageDraw.Draw(cov)
    # Lupe mit Aussenansicht + Pfeil
    r = 175
    ox, oy = 80, 1120
    ins = inset.convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    d.ellipse([ox - 16, oy - 16, ox + 2 * r + 16, oy + 2 * r + 16], fill=WHITE + (255,))
    d.ellipse([ox - 10, oy - 10, ox + 2 * r + 10, oy + 2 * r + 10], fill=RED + (255,))
    cov.paste(ins, (ox, oy), m)
    ax0, ay0, ax1, ay1 = ox + 2 * r - 20, oy + 40, 500, 1000
    d.line([(ax0, ay0), (ax1, ay1)], fill=WHITE + (255,), width=22)
    d.line([(ax0, ay0), (ax1, ay1)], fill=RED + (255,), width=12)
    ang = math.atan2(ay1 - ay0, ax1 - ax0)
    tip = (ax1 + math.cos(ang) * 30, ay1 + math.sin(ang) * 30)
    left = (ax1 + math.cos(ang + 2.4) * 34, ay1 + math.sin(ang + 2.4) * 34)
    right = (ax1 + math.cos(ang - 2.4) * 34, ay1 + math.sin(ang - 2.4) * 34)
    d.polygon([tip, left, right], fill=RED + (255,), outline=WHITE + (255,))
    # Text: max. 4 Woerter, weiss + rotes Band
    text_stroke(d, (W / 2, 400), meta["cover_top"], font(ANTON, 112), WHITE + (255,), 9, "mm")
    fm = font(ANTON, 176)
    while fm.getlength(meta["cover_main"]) > W - 160:
        fm = font(ANTON, fm.size - 8)
    red_banner(d, W / 2, 580, meta["cover_main"], fm, tilt=14)
    if meta.get("badge"):
        f = font(MONO, 48)
        tw = f.getlength(meta["badge"])
        d.rounded_rectangle([W / 2 - tw / 2 - 30, 735, W / 2 + tw / 2 + 30, 813], radius=39, fill=(20, 0, 4, 235),
                            outline=RED + (255,), width=5)
        text_stroke(d, (W / 2, 774), meta["badge"], f, WHITE + (255,), 0, "mm")
    cov = cov.convert("RGB")
    cov.save(os.path.join(out_dir, "cover_9x16.jpg"), quality=92)
    # 16:9
    th = Image.new("RGB", (1280, 720), RED_DARK)
    right = red_grade(camera(section.convert("RGB"), cx, cy - 20, z * 1.15)).convert("RGB")
    right = right.crop((0, 560, 1080, 1360)).resize((810, 600))
    th.paste(right, (470, 60))
    gm = Image.new("L", (360, 720), 0)
    for x in range(360):
        ImageDraw.Draw(gm).line([(x, 0), (x, 720)], fill=int(255 * (1 - x / 360) ** 0.8))
    th.paste(Image.new("RGB", (360, 720), RED_DARK), (470, 0), gm)
    thr = th.convert("RGBA")
    dt = ImageDraw.Draw(thr)
    words = meta["cover_top"].split()
    y = 150
    for wd in words:
        text_stroke(dt, (60, y), wd, font(ANTON, 118), WHITE + (255,), 8, "lm")
        y += 128
    f2 = font(ANTON, 128)
    while f2.getlength(meta["cover_main"]) > 600:
        f2 = font(ANTON, f2.size - 6)
    tw = f2.getlength(meta["cover_main"])
    red_banner(dt, 60 + tw / 2 + 20, y + 40, meta["cover_main"], f2, pad=20, tilt=8)
    ins2 = inset.convert("RGB").resize((220, 220), Image.LANCZOS)
    m2 = Image.new("L", (220, 220), 0)
    ImageDraw.Draw(m2).ellipse([0, 0, 219, 219], fill=255)
    dt.ellipse([1028, 448, 1252, 672], fill=WHITE + (255,))
    dt.ellipse([1032, 452, 1248, 668], fill=RED + (255,))
    thr.paste(ins2, (1030, 450), m2)
    th = thr.convert("RGB")
    th.save(os.path.join(out_dir, "thumbnail_16x9.jpg"), quality=92)
    # Glance-Test (klein wie im Feed)
    small = Image.new("RGB", (2 * 180 + 30 + 320, 320), (30, 30, 30))
    small.paste(cov.resize((180, 320)), (0, 0))
    small.paste(cov.crop((0, 285, 1080, 1635)).resize((180, 225)), (195, 0))
    small.paste(th.resize((320, 180)), (390, 0))
    small.save(os.path.join(build_dir, "glance_test.jpg"), quality=90)
    write_meta(meta, out_dir)


def write_meta(meta, out_dir):
    """meta.json + Titel-Pruefung: jeder Titel/Cover-Text darf im Kanal nur EINMAL vorkommen."""
    import glob
    import json
    vid_dir = os.path.dirname(out_dir)
    root = os.path.dirname(vid_dir)
    mine = {t.lower() for t in meta["titles"]} | {(meta["cover_top"] + " " + meta["cover_main"]).lower()}
    for p in glob.glob(os.path.join(root, "*", "meta.json")):
        if os.path.dirname(p) == vid_dir:
            continue
        other = json.load(open(p))
        theirs = {t.lower() for t in other.get("titles", [])} | {(other["cover_top"] + " " + other["cover_main"]).lower()}
        dup = mine & theirs
        if dup:
            raise SystemExit(f"Titel/Cover schon verwendet in {p}: {dup} - bitte neuen Titel waehlen.")
    json.dump(meta, open(os.path.join(vid_dir, "meta.json"), "w"), ensure_ascii=False, indent=2)


# ---------------------------------------------------------------- Rendering-Pipeline
COVER_TAIL_FRAMES = 30  # Nutzer-Wunsch 02.12.2026 + LOKAL 13.12.2026: Cover als letzte 1 s ins Video (in YouTube Studio als Bild 3 waehlbar)
COVER_HEAD_SEC = 0.2    # Nutzer-Wunsch 11.12.2026: Cover auch AM ANFANG 0,2 s (Vorschau auf allen Plattformen); Ton startet 0,2 s spaeter


def clean_voice(x, thr_db=-40.0, max_pause=0.35, blip_max=0.25, blip_gap=0.25, pad_pre=0.03, pad_post=0.06):
    """ElevenLabs-Clip säubern (11.12.2026, Nutzer hörte Pausen/komische Laute im Skorpion-Video).

    - Reste am Ende/Anfang weg: ein kurzer Laut (< blip_max s) nach/vor einer Stille (>= blip_gap s)
      ist ein Klick oder der angeschnittene Anfang des nächsten Satzes.
    - Pausen im Satz, die länger als max_pause sind, werden auf max_pause gekürzt (10 ms Überblendung).
    Gibt (neues Signal, tmap) zurück. tmap(t) rechnet eine Zeit im Original-Clip (z. B. aus der
    ElevenLabs-Ausrichtung) in die Zeit im gesäuberten Clip um.
    """
    hop = int(0.01 * SR)
    n = len(x) // hop
    if n < 3:
        return x, (lambda t: t)
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    loud = 20 * np.log10(rms + 1e-9) > thr_db
    regs, i = [], 0
    while i < n:
        if loud[i]:
            j = i
            while j < n and loud[j]:
                j += 1
            if regs and (i - regs[-1][1]) * 0.01 < 0.08:
                regs[-1][1] = j
            else:
                regs.append([i, j])
            i = j
        else:
            i += 1
    if not regs:
        return x, (lambda t: t)
    while len(regs) > 1 and (regs[-1][1] - regs[-1][0]) * 0.01 < blip_max and (regs[-1][0] - regs[-2][1]) * 0.01 >= blip_gap:
        regs.pop()
    while len(regs) > 1 and (regs[0][1] - regs[0][0]) * 0.01 < blip_max and (regs[1][0] - regs[0][1]) * 0.01 >= blip_gap:
        regs.pop(0)
    a = max(0, regs[0][0] * hop - int(pad_pre * SR))
    b = min(len(x), regs[-1][1] * hop + int(pad_post * SR))
    # Abschnitte behalten: [a, ende Region k + halbe Pause] ...
    keep = []
    s = a
    for r0, r1 in zip(regs, regs[1:]):
        g0, g1 = r0[1] * hop, r1[0] * hop
        if (g1 - g0) / SR > max_pause:
            half = int(max_pause * SR / 2)
            keep.append((s, g0 + half))
            s = g1 - half
    keep.append((s, b))
    xf = int(0.01 * SR)
    out, segs, pos = [], [], 0
    for s0, s1 in keep:
        seg = x[s0:s1].astype(np.float32).copy()
        if out and len(seg) > xf and len(out[-1]) > xf:
            ramp = np.linspace(0, 1, xf, dtype=np.float32)
            out[-1][-xf:] = out[-1][-xf:] * (1 - ramp) + seg[:xf] * ramp
            seg = seg[xf:]
            s0 += xf
        segs.append((s0 / SR, s1 / SR, pos / SR))
        out.append(seg)
        pos += len(seg)
    y = np.concatenate(out)

    def tmap(t):
        for s0, s1, p in segs:
            if t < s1:
                return p + max(0.0, t - s0)
        s0, s1, p = segs[-1]
        return p + (s1 - s0)
    return y, tmap


def encode(frame_fn, n_frames, out_mp4, wav, procs=4, tail_image=None, head_sec=COVER_HEAD_SEC):
    """Video bauen. tail_image = Cover: kommt 0,2 s an den ANFANG (head_sec) und als letzte 3 Frames ans Ende."""
    head_n = int(round(head_sec * FPS)) if tail_image is not None else 0
    delay = int(round(head_n * 1000 / FPS))
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p"]
    if delay:
        cmd += ["-af", f"adelay={delay}:all=1"]
    cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    if head_n:
        hb = Image.open(tail_image).convert("RGB").resize((W, H)).tobytes()
        for _ in range(head_n):
            p.stdin.write(hb)
    with Pool(procs) as pool:
        for i, fr in enumerate(pool.imap(frame_fn, range(n_frames), chunksize=4)):
            p.stdin.write(fr)
            if i % 150 == 0:
                print(f"  Frame {i}/{n_frames}", flush=True)
    if tail_image is not None:
        tb = Image.open(tail_image).convert("RGB").resize((W, H)).tobytes()
        for _ in range(COVER_TAIL_FRAMES):
            p.stdin.write(tb)
    p.stdin.close()
    p.wait()


def remux_audio(mp4, wav, head_sec=COVER_HEAD_SEC):
    """Nur den Ton eines fertigen Videos ersetzen (Bild wird kopiert, nicht neu gerendert).
    head_sec: Cover-Vorlauf am Anfang (0 fuer alte Videos ohne Cover am Anfang)."""
    tmp = mp4 + ".tmp.mp4"
    delay = int(round(int(round(head_sec * FPS)) * 1000 / FPS))
    af = ["-af", f"adelay={delay}:all=1"] if delay else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy"]
                   + af + ["-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("thema")
    ap.add_argument("--preview", action="store_true", help="nur Standbilder")
    ap.add_argument("--audio-only", action="store_true", help="nur Ton neu mischen und ins fertige Video setzen")
    a = ap.parse_args()
    mod = __import__(f"koerper_{a.thema}")
    if a.audio_only:
        mod.main(audio_only=True)
    else:
        mod.main(preview=a.preview)
