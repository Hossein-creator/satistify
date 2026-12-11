#!/usr/bin/env python3
"""KI-Körper (Skorpion v3, body_ki.png) in neuer Farbe: Nerven (goldene Pixel) und Glashaut getrennt umfärben.
Lage bleibt exakt gleich (Schmerzweg-Koordinaten passen weiter). 12.12.2026.
  python3 tools/body_farbe.py ziel.png nerv_r,g,b haut_r,g,b
"""
import sys
import numpy as np
from PIL import Image

src = "/home/user/satistify/videos/2026-12-10-scorpion-sting-en/assets/body_ki.png"
out, nerv, haut = sys.argv[1], [float(v) for v in sys.argv[2].split(",")], [float(v) for v in sys.argv[3].split(",")]
a = np.asarray(Image.open(src).convert("RGB"), np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
lum = 0.3 * r + 0.59 * g + 0.11 * b
gold = np.clip(((r - b) - 40) / 80, 0, 1) * np.clip((r - g + 60) / 60, 0, 1)
nv = (lum / 255)[..., None] ** 0.8 * np.array(nerv)[None, None] * 1.25
hv = (lum / 255)[..., None] * np.array(haut)[None, None] * 1.9
o = hv * (1 - gold[..., None]) + nv * gold[..., None]
Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(out)
print(out)
