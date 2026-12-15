# KI-Bilder fuer eine Harpers-Folge: DreamShaper XL Lightning, lokal, ohne Schluessel (Hugging Face).
# img2img aus Code-Vorlagen (tpl/*.svg -> png mit tools/tpl_render.js, oder fertige jpg-Vorlagen).
# Aufruf:  python3 harpers/tools/ki_bilder.py <folgen-ordner> [name ...] [--seeds 3,8]
# Liest <folge>/ki_jobs.json: {"name": ["tpl/datei.png", "prompt", strength], ...}
# Schreibt <folge>/assets/ki_<name>_s<seed>.jpg  (bestes Bild danach als assets/ki_<name>.jpg kopieren)
import os, sys, time, json
os.environ['HF_HUB_DISABLE_XET'] = '1'
import torch
from diffusers import AutoPipelineForImage2Image, DPMSolverMultistepScheduler
from huggingface_hub import snapshot_download
from PIL import Image
args = sys.argv[1:]; seeds = [3, 8]
if '--seeds' in args:
    i = args.index('--seeds'); seeds = [int(x) for x in args[i + 1].split(',')]; del args[i:i + 2]
E = os.path.abspath(args[0]); JOBS = json.load(open(E + '/ki_jobs.json')); names = args[1:] or list(JOBS)
NEG = ("text, letters, watermark, signature, blurry, deformed, extra fingers, ugly, low quality, cartoon face, frame, "
       "nsfw, nude, suggestive")
p = snapshot_download('Lykon/dreamshaper-xl-lightning', allow_patterns=['*.json', '*.txt', '*fp16.safetensors'])
torch.set_num_threads(os.cpu_count() or 4)
pipe = AutoPipelineForImage2Image.from_pretrained(p, variant='fp16', torch_dtype=torch.bfloat16)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, algorithm_type='sde-dpmsolver++', use_karras_sigmas=True)
os.makedirs(E + '/assets', exist_ok=True); print('loaded', flush=True)
for n in names:
    src, prompt, st = JOBS[n]
    f = os.path.join(E, src)
    if not os.path.exists(f) and os.path.exists(f[:-4] + '.svg'):  # Vorlage aus SVG rendern
        os.system(f'node {os.path.dirname(os.path.abspath(__file__))}/tpl_render.js "{f[:-4]}.svg"')
    init = Image.open(f).convert('RGB').resize((768, 1344), Image.LANCZOS)
    for seed in seeds:
        t0 = time.time()
        img = pipe(prompt=prompt, negative_prompt=NEG, image=init, strength=st, num_inference_steps=8, guidance_scale=2.0,
                   generator=torch.Generator().manual_seed(seed)).images[0]
        img.resize((1080, 1920), Image.LANCZOS).save(f'{E}/assets/ki_{n}_s{seed}.jpg', quality=90)
        print(n, seed, round(time.time() - t0), 's', flush=True)
