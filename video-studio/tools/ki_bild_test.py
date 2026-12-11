#!/usr/bin/env python3
"""KI-Bilder (seit 11.12.2026 für ALLE Bilder): KI-Bild statt Code-Grafik, lokal mit SDXL-Turbo (Hugging Face, kein API-Key).

Der Nutzer wollte Google Flow testen. Flow hat keine Schnittstelle und es gibt keinen Gemini-Key,
deshalb SDXL-Turbo (Stability AI) auf der CPU. img2img: das per Code gezeichnete Bild ist die
Vorlage, damit Gehirn, Wirbelsäule und Schmerzweg an derselben Stelle bleiben.

  python3 ki_bild_test.py vorlage.png ausgabe.png "prompt" [--strength 0.55] [--seed 7]
"""
import argparse
import os
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")  # xethub-Server ist im Netz gesperrt
import torch
from diffusers import AutoPipelineForImage2Image
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("init")
ap.add_argument("out")
ap.add_argument("prompt")
ap.add_argument("--strength", type=float, default=0.55)
ap.add_argument("--steps", type=int, default=4)
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--size", default="576x1024")
a = ap.parse_args()

torch.set_num_threads(4)
pipe = AutoPipelineForImage2Image.from_pretrained("stabilityai/sdxl-turbo", variant="fp16", torch_dtype=torch.bfloat16)
pipe.enable_attention_slicing()
w, h = map(int, a.size.split("x"))
src = Image.open(a.init).convert("RGB")
init = src.resize((w, h), Image.LANCZOS)
g = torch.Generator().manual_seed(a.seed)
img = pipe(prompt=a.prompt, image=init, strength=a.strength, num_inference_steps=a.steps,
           guidance_scale=0.0, generator=g).images[0]
img.resize(src.size, Image.LANCZOS).save(a.out)
print(a.out)
