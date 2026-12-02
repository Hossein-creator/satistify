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


def build_audio(total, voices, events, out_wav, music=True):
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
        track += m * 10 ** ((-24 - lm) / 20)     # Musik deutlich unter den Effekten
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
    if kind == "type":
        return R.type_ticks()
    return R.sfx(kind)


# ---------------------------------------------------------------- Rendering-Pipeline
def encode(frame_fn, n_frames, out_mp4, wav, procs=4):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(procs) as pool:
        for i, fr in enumerate(pool.imap(frame_fn, range(n_frames), chunksize=4)):
            p.stdin.write(fr)
            if i % 150 == 0:
                print(f"  Frame {i}/{n_frames}", flush=True)
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("thema")
    ap.add_argument("--preview", action="store_true", help="nur Standbilder")
    a = ap.parse_args()
    mod = __import__(f"koerper_{a.thema}")
    mod.main(preview=a.preview)
