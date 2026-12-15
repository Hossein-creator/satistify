# Erzeugt timing.js aus script.json.
#   python3 timing.py                        -> geschaetzte Zeiten (Woerter/Sekunde), fuer Vorschau ohne Ton
#   python3 timing.py --align ton/align.json -> echte Laengen + Wortzeiten aus tools/ton.py (ElevenLabs)
#
# Tempo (Nutzer, 15.12.2026: "etwas langsamer, Szenen nicht so schnell, Absaetze nach Bedarf"):
#   - Pause zwischen Zeilen GAP, bei Sprecherwechsel GAP_WHO
#   - Absatz (ABSATZ) nach jedem Abschnitt (erster Buchstabe der Zeilen-id wechselt: h -> a -> b ...)
#   - folge.json "absatz": {"<zeile>": sek} = eigener Absatz NACH dieser Zeile (ueberschreibt den automatischen)
#   - ton/pausen.json (macht tools/ton.py automatisch): Pause vor einer Zeile oder vor einem Wort,
#     damit jede Szene mindestens MIN_SZENE Sekunden steht.
import json, os, re, sys

S = json.load(open('script.json'))
WPS = {'liam': 2.85, 'zoe': 2.4, 'dad': 2.75, 'max': 2.6, 'mom': 2.4}
# Nutzer 15.12.2026 (echte Stimmen): "es gibt noch kleine Pausen" -> enger
GAP = 0.15
GAP_WHO = 0.25
ABSATZ = 0.30
F = json.load(open('folge.json')) if os.path.exists('folge.json') else {}
P = json.load(open('ton/pausen.json')) if os.path.exists('ton/pausen.json') else {}
vor_zeile = P.get('vor_zeile', {})
vor_wort = P.get('vor_wort', {})
absatz = F.get('absatz', {})
A = None
if '--align' in sys.argv:
    A = json.load(open(sys.argv[sys.argv.index('--align') + 1]))

t = 0.35; out = []; prev = None
for lid, who, txt in S:
    if prev is not None:
        t += GAP_WHO if who != prev[1] else GAP
        if prev[0] in absatz:
            t += absatz[prev[0]]
        elif prev[0][0] != lid[0]:
            t += ABSATZ
    t += vor_zeile.get(lid, 0)
    if A:
        a = A[lid]
        if a.get('text') != txt:
            sys.exit(f'Ton fuer {lid} passt nicht mehr zum Text - tools/ton.py neu laufen lassen')
        dur = a['dur']; rel = [list(w) for w in a['words']]
    else:
        words = txt.split(); dur = len(words) / WPS[who] + 0.15 * txt.count('.') + 0.1 * txt.count(',')
        step = dur / len(words)
        rel = [[w, i * step, (i + 1) * step] for i, w in enumerate(words)]
    # Pausen vor einzelnen Woertern: Ton wird an der Wortgrenze geteilt (cut = [Stelle im Clip, Pause])
    cuts = []
    shift = 0.0
    pw = {int(k): v for k, v in vor_wort.get(lid, {}).items()}
    ws = []
    for i, (w, s, e) in enumerate(rel):
        if i in pw and i > 0:
            cut_at = (rel[i - 1][2] + s) / 2
            cuts.append([round(cut_at, 3), pw[i]])
            shift += pw[i]
        ws.append([w, round(t + s + shift, 3), round(t + e + shift, 3)])
    out.append({'id': lid, 'who': who, 'text': txt, 's': round(t, 3), 'e': round(t + dur + shift, 3), 'w': ws, 'cut': cuts})
    t += dur + shift; prev = (lid, who)
total = round(t + 1.4, 2)
open('timing.js', 'w').write('window.LINES=' + json.dumps(out) + ';\nwindow.TOTAL=' + str(total) + ';\n')
try:
    h = open('index.html').read(); h = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', h); open('index.html', 'w').write(h)
except FileNotFoundError:
    pass
print('TOTAL', total)
