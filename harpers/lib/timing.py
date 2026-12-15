# Erzeugt timing.js aus script.json.
#   python3 timing.py                     -> geschaetzte Zeiten (Woerter/Sekunde), fuer Vorschau ohne Ton
#   python3 timing.py --align ton/align.json -> echte Laengen + Wortzeiten aus tools/ton.py (ElevenLabs)
import json, sys, re
S = json.load(open('script.json'))
WPS = {'liam': 3.1, 'zoe': 2.6, 'dad': 3.0, 'max': 2.8, 'mom': 2.6}
GAP = 0.22          # Pause zwischen zwei Zeilen
GAP_WHO = 0.30      # Pause, wenn eine andere Figur spricht
A = None
if '--align' in sys.argv:
    A = json.load(open(sys.argv[sys.argv.index('--align') + 1]))
t = 0.35; out = []; prev = None
for lid, who, txt in S:
    if prev is not None:
        t += GAP_WHO if who != prev else GAP
    if A:
        a = A[lid]
        if a.get('text') != txt:
            sys.exit(f'Ton fuer {lid} passt nicht mehr zum Text - tools/ton.py neu laufen lassen')
        dur = a['dur']; ws = [[w, round(t + s, 3), round(t + e, 3)] for w, s, e in a['words']]
    else:
        words = txt.split(); dur = len(words) / WPS[who] + 0.15 * txt.count('.') + 0.1 * txt.count(',')
        step = dur / len(words)
        ws = [[w, round(t + i * step, 3), round(t + (i + 1) * step, 3)] for i, w in enumerate(words)]
    out.append({'id': lid, 'who': who, 'text': txt, 's': round(t, 3), 'e': round(t + dur, 3), 'w': ws})
    t += dur; prev = who
total = round(t + 1.2, 2)
open('timing.js', 'w').write('window.LINES=' + json.dumps(out) + ';\nwindow.TOTAL=' + str(total) + ';\n')
try:
    h = open('index.html').read(); h = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', h); open('index.html', 'w').write(h)
except FileNotFoundError:
    pass
print('TOTAL', total)
