#!/usr/bin/env python3
"""Harpers-Folge fertig machen: Stimmen, Soundeffekte, Cover, fertiges Video.

    python3 harpers/tools/ton.py harpers/episodes/<folge>            # echt: ElevenLabs -> output/video.mp4
    python3 harpers/tools/ton.py harpers/episodes/<folge> --test     # Platzhalter-Stimme (lokal) -> output/TEST_*.mp4

Ablauf:
 1. Stimmen pro Zeile (script.json) -> ton/voice_<id>.mp3 (+ .json Ausrichtung). Schon vorhandene Zeilen mit gleichem
    Text und gleicher Stimme werden NICHT neu bezahlt (ton/ wird mit committet).
 2. Klicks/lange Pausen weg (K.clean_voice), echte Wortzeiten -> ton/align.json
 3. build.sh baut slides.js + timing.js mit den echten Zeiten (timing.py --align)
 4. Soundeffekte: jedes Ereignis der Animation (pop, Folienwechsel, Wackeln, Tropfen ...) aus window.SFX
 5. Mischung wie Body From the Inside (K.build_audio: Stimme + Effekte, KEINE Musik, Lautheit ca. -14 LUFS)
 6. Bild ohne Ton rendern (HyperFrames), Cover (Standbild ohne Untertitel) 0,2 s an den Anfang und 1 s ans Ende
 7. Laenge pruefen (max 85 s inkl. Cover)

Regeln: nur Stimmen mit "bestaetigt": true aus lib/stimmen.json fuer echte Videos. ElevenLabs-Schluessel kommt
vom Proxy (Netzwerk-Secret), nie ins Repo. Ist das Kontingent zu klein: abbrechen und melden, nie andere Stimme.
"""
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np

HARP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(HARP)
sys.path.insert(0, os.path.join(REPO, "video-studio"))
import koerper as K  # noqa: E402
import render as R  # noqa: E402

SR = R.SR
MAX_LEN = 85.0
MIN_SZENE = 2.4   # nur mit --szenen-pausen
SATZ_PAUSE = 0.22  # laengste Atempause im Satz (Nutzer 15.12.2026: keine kleinen Pausen)
# Nutzer 15.12.2026 (echte Stimmen): KEINE Extra-Pausen einbauen, um kurze Szenen zu strecken.
# Es bleiben nur die normalen Abstaende aus timing.py (GAP/GAP_WHO/ABSATZ). Alte Logik nur noch per --szenen-pausen.
PAUSE_MAX_WORT = 0.9    # Pause mitten in einer Zeile (an Satzgrenze) hoechstens so lang
PAUSE_MAX_ZEILE = 1.2   # zusaetzliche Pause vor einer Zeile hoechstens so lang
TESTVOICES = os.path.join(HARP, "tools", ".testvoices")


def sh(cmd, **kw):
    print("  $", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.run(cmd, check=True, **kw)


def eleven_quota():
    import urllib.request
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription",
                                 headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY") or "proxy-injected"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return d.get("character_count", 0), d.get("character_limit", 0)


def test_voice(txt, v, wav):
    model = os.path.join(TESTVOICES, v["test"] + ".onnx")
    if not os.path.exists(model):
        sys.exit(f"Testsprecher fehlt: {model} (siehe harpers/README.md, Abschnitt Ton)")
    sh([sys.executable, "-m", "piper", "-m", model, "-f", wav, "--length-scale", str(round(v.get("test_tempo", 1.0) * 1.1, 3))],
       input=txt.encode(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def words_even(txt, dur):
    """Platzhalter-Stimme hat keine Ausrichtung: Woerter nach Buchstaben-Anteil verteilen."""
    ws = txt.split()
    wts = [len(w) + 2 for w in ws]
    tot = sum(wts)
    out, t = [], 0.0
    for w, k in zip(ws, wts):
        d = dur * k / tot
        out.append([w, round(t, 3), round(t + d, 3)])
        t += d
    return out


def make_voices(ep, script, voices, test):
    os.makedirs(os.path.join(ep, "ton"), exist_ok=True)
    who_missing = sorted({who for _, who, _ in script if not voices.get(who, {}).get("bestaetigt")})
    if who_missing and not test:
        sys.exit("STOPP: Stimmen nicht vom Nutzer bestaetigt fuer: " + ", ".join(who_missing)
                 + " (lib/stimmen.json). Ohne Zustimmung keine Harpers-Folge mit Ton - Body-Video machen.")
    need = []
    for lid, who, txt in script:
        base = os.path.join(ep, "ton", f"voice_{lid}")
        sig = f"{voices[who]['voice_id']}|{voices[who].get('settings', {}).get('speed', 1.0)}|{txt}"
        if not test and not (os.path.exists(base + ".mp3") and os.path.exists(base + ".txt")
                             and open(base + ".txt").read() == sig):
            need.append((lid, who, txt))
    if need:
        used, lim = eleven_quota()
        chars = sum(len(t) for *_, t in need)
        print(f"ElevenLabs: {used}/{lim} Zeichen benutzt, brauche {chars} fuer {len(need)} Zeilen")
        if used + chars > lim:
            sys.exit(f"STOPP: ElevenLabs-Kontingent reicht nicht ({lim - used} frei, {chars} noetig). "
                     "Dem Nutzer melden, keine andere Stimme.")
    align = {}
    for i, (lid, who, txt) in enumerate(script):
        v = voices[who]
        base = os.path.join(ep, "ton", f"voice_{lid}")
        if test:
            wav = os.path.join(ep, "ton", f"test_{lid}.wav")
            test_voice(txt, v, wav)
            y, _ = K.clean_voice(R.ffmpeg_to_mono(wav), max_pause=SATZ_PAUSE)
            words = words_even(txt, len(y) / SR)
        else:
            if (lid, who, txt) in need:
                # Satzmelodie: Nachbarzeilen derselben Figur als Kontext
                prev = script[i - 1][2] if i and script[i - 1][1] == who else ""
                nxt = script[i + 1][2] if i + 1 < len(script) and script[i + 1][1] == who else ""
                R.tts_eleven(txt, v["voice_id"], base + ".mp3", prev_text=prev, next_text=nxt,
                             settings=v.get("settings"))
                open(base + ".txt", "w").write(f"{v['voice_id']}|{v.get('settings', {}).get('speed', 1.0)}|{txt}")
            y, tmap = K.clean_voice(R.ffmpeg_to_mono(base + ".mp3"), max_pause=SATZ_PAUSE)
            wt = R.eleven_word_timings(txt, json.load(open(base + ".mp3.json")), 0.0)
            words = ([[w, round(tmap(s), 3), round(max(tmap(e), tmap(s) + 0.05), 3)] for w, s, e in wt]
                     if wt else words_even(txt, len(y) / SR))
        align[lid] = {"text": txt, "who": who, "dur": round(len(y) / SR, 3), "words": words}
        K_cache[lid] = y
        print(f"  {lid:4s} {who:4s} {len(y) / SR:5.2f}s  {txt[:60]}")
    json.dump(align, open(os.path.join(ep, "ton", "align.json"), "w"), indent=1)
    return align


K_cache = {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folge")
    ap.add_argument("--test", action="store_true", help="lokale Platzhalter-Stimme, Ergebnis NIE posten")
    ap.add_argument("--entwurf", action="store_true", help="schneller Render (draft) zum Ansehen")
    ap.add_argument("--szenen-pausen", action="store_true", help="kurze Szenen mit Extra-Pausen strecken (Nutzer will das NICHT, 15.12.2026)")
    ap.add_argument("--nur-ton", action="store_true", help="Bild nicht neu rendern (output/video_stumm.mp4 nutzen)")
    a = ap.parse_args()
    ep = os.path.abspath(a.folge)
    script = json.load(open(os.path.join(ep, "script.json")))
    voices = json.load(open(os.path.join(HARP, "lib", "stimmen.json")))
    meta_p = os.path.join(ep, "folge.json")
    meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    out = os.path.join(ep, "output")
    os.makedirs(out, exist_ok=True)

    print("1) Stimmen" + (" (TEST-Platzhalter)" if a.test else " (ElevenLabs)"))
    make_voices(ep, script, voices, a.test)

    print("2) Folie + Zeiten bauen" + (", jede Szene mindestens %.1f s (Pausen an Satzgrenzen)" % MIN_SZENE
                                       if a.szenen_pausen else ", ohne Extra-Pausen"))
    env = dict(os.environ, NODE_PATH="/opt/node22/lib/node_modules")
    helper = os.path.join(HARP, "tools", "ton_helfer.js")
    pz = os.path.join(ep, "ton", "pausen.json")
    if os.path.exists(pz):
        os.remove(pz)
    pausen = {"vor_zeile": {}, "vor_wort": {}}
    words_of = {lid: txt.split() for lid, _, txt in script}
    for runde in range(4 if a.szenen_pausen else 1):
        sh(["bash", os.path.join(HARP, "build.sh"), ep], stdout=subprocess.DEVNULL)
        sz = json.loads(subprocess.run(["node", helper, "szenen", ep], check=True, capture_output=True, text=True,
                                       env=env).stdout)
        sc, neu, kurz = sz["scenes"], 0, []
        if not a.szenen_pausen:
            break
        for i, (t0, _) in enumerate(sc):
            t1, anc = (sc[i + 1] if i + 1 < len(sc) else (sz["end"], None))
            need = MIN_SZENE - (t1 - t0)
            if need <= 0.02:
                continue
            if not anc:
                kurz.append((i, round(t1 - t0, 2)))
                continue
            lid, word = anc
            k = 0
            if word:
                k = next((j for j, w in enumerate(words_of[lid])
                          if re.sub(r"[^\w']", "", w).lower().startswith(word.lower())), 0)
            if k == 0:
                pausen["vor_zeile"][lid] = round(min(PAUSE_MAX_ZEILE, pausen["vor_zeile"].get(lid, 0) + need), 3)
            elif words_of[lid][k - 1][-1] in ".,!?:;":
                d = pausen["vor_wort"].setdefault(lid, {})
                d[str(k)] = round(min(PAUSE_MAX_WORT, d.get(str(k), 0) + need), 3)
            else:   # mitten im Satz keine Pause (klingt unnatuerlich), Szene ist gewollt kurz
                kurz.append((i, round(t1 - t0, 2)))
                continue
            neu += 1
        old = json.load(open(pz)) if os.path.exists(pz) else None
        if old == pausen:   # Obergrenze erreicht, nichts mehr zu tun
            neu = 0
        if not neu:
            break
        json.dump(pausen, open(pz, "w"), indent=1)
        print(f"   Runde {runde + 1}: {neu} Szenen verlaengert")
    if kurz:
        print("   Bewusst kurz (Wechsel mitten im Satz): " + ", ".join(f"Szene {i + 1} {d}s" for i, d in kurz))
    timing = open(os.path.join(ep, "timing.js")).read()
    lines = json.loads(timing.split("window.LINES=", 1)[1].split(";\n", 1)[0])
    total = float(timing.split("window.TOTAL=", 1)[1].split(";", 1)[0])
    full = total + K.COVER_HEAD_SEC + K.COVER_TAIL_FRAMES / K.FPS
    print(f"   Laenge {total:.2f}s + Cover = {full:.2f}s")
    if full > MAX_LEN:
        sys.exit(f"STOPP: Folge zu lang ({full:.1f}s > {MAX_LEN}s). Text kuerzen (Playbook: 60-80 s).")

    print("3) Soundeffekte aus der Animation")
    ev = json.loads(subprocess.run(["node", helper, "sfx", ep], check=True, capture_output=True, text=True,
                                   env=env).stdout)
    ev.sort()
    events, last = [], {}
    for t, kind, g in ev:   # gleiche Art kurz hintereinander nur einmal, max. 2 Effekte pro 0,1 s
        if t - last.get(kind, -9) < 0.15 or sum(1 for e in events if abs(e[0] - t) < 0.1) >= 2:
            continue
        events.append((t, kind, g))
        last[kind] = t
    kinds = {}
    for _, k, _ in events:
        kinds[k] = kinds.get(k, 0) + 1
    print(f"   {len(events)} Effekte: " + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())))

    print("4) Mischen (Stimme + Effekte, keine Musik)")
    vo = []
    for l in lines:   # Zeile an den Pausen-Stellen teilen (cut = [Stelle im Clip, Pause])
        y, pos, extra = K_cache[l["id"]], 0, 0.0
        for c_at, c_p in l.get("cut", []):
            i = int(c_at * SR)
            vo.append((l["s"] + pos / SR + extra, y[pos:i]))
            pos, extra = i, extra + c_p
        vo.append((l["s"] + pos / SR + extra, y[pos:]))
    wav = os.path.join(ep, "ton", "mix.wav")
    K.build_audio(total, vo, events, wav)

    print("5) Bild rendern (HyperFrames, ohne Ton)")
    stumm = os.path.join(out, "video_stumm.mp4")
    if not (a.nur_ton and os.path.exists(stumm)):
        envh = dict(os.environ, HYPERFRAMES_TELEMETRY="0")
        sh(["npx", "hyperframes", "render", "-q", "draft" if a.entwurf else "looks", "-o", stumm], cwd=ep, env=envh)

    print("6) Cover + fertiges Video")
    png = os.path.join(ep, "ton", "cover.png")
    sh(["node", helper, "cover", ep, str(meta.get("cover_t", 0.8)), png], env=env)
    cover = os.path.join(out, "cover_9x16.jpg")
    from PIL import Image
    Image.open(png).convert("RGB").resize((1080, 1920)).save(cover, quality=92)
    final = os.path.join(out, "TEST_platzhalterstimme_NICHT_POSTEN.mp4" if a.test else "video.mp4")
    head, tail, fps = K.COVER_HEAD_SEC, K.COVER_TAIL_FRAMES / K.FPS, K.FPS
    vf = f"scale=1080:1920,setsar=1,fps={fps},format=yuv420p"
    fc = (f"[0:v]{vf}[a];[1:v]{vf}[b];[2:v]{vf}[c];[a][b][c]concat=n=3:v=1:a=0[v];"
          f"[3:a]adelay={int(round(head * 1000))}:all=1,apad=whole_dur={full:.3f},atrim=0:{full:.3f}[au]")
    # kein -shortest: ffmpegs Sync-Queue laeuft sonst voll ("No space left on device")
    sh(["ffmpeg", "-v", "error", "-y",
        "-loop", "1", "-framerate", str(fps), "-t", f"{head}", "-i", cover,
        "-i", stumm,
        "-loop", "1", "-framerate", str(fps), "-t", f"{tail}", "-i", cover,
        "-i", wav, "-filter_complex", fc, "-map", "[v]", "-map", "[au]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
        "-t", f"{full:.3f}", "-movflags", "+faststart", final])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final],
                             capture_output=True, text=True).stdout)
    print(f"FERTIG: {final} ({d:.1f}s), Cover: {cover}")
    if a.test:
        print("ACHTUNG: Testvideo mit Platzhalter-Stimme - NIE hochladen.")


if __name__ == "__main__":
    main()
