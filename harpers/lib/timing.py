# Erzeugt timing.js aus script.json. Ohne Audio: geschaetzte Zeiten (Woerter/Sekunde).
# Spaeter: --align dir  -> liest ElevenLabs-Alignments (voice_<id>.json) und echte Laengen.
import json,sys,re
S=json.load(open('script.json'))
WPS={'liam':3.1,'zoe':2.6,'dad':3.0,'max':2.8,'mom':2.6}
GAP=0.22; t=0.35; out=[]
for lid,who,txt in S:
    words=txt.split(); dur=len(words)/WPS[who]+0.15*txt.count('.')+0.1*txt.count(',')
    ws=[]; step=dur/len(words); 
    for i,w in enumerate(words): ws.append([w,round(t+i*step,3),round(t+(i+1)*step,3)])
    out.append({'id':lid,'who':who,'text':txt,'s':round(t,3),'e':round(t+dur,3),'w':ws})
    t+=dur+GAP
total=round(t+1.2,2)
open('timing.js','w').write('window.LINES='+json.dumps(out)+';\nwindow.TOTAL='+str(total)+';\n')
try:
    h=open('index.html').read(); h=re.sub(r'data-duration="[\d.]+"',f'data-duration="{total}"',h); open('index.html','w').write(h)
except FileNotFoundError: pass
print('TOTAL',total)
