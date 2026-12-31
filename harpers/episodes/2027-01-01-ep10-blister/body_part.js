// ---------- Folien-Liste (Folge 10 "Blister") ----------
const IMG = { la: 'ki_layers.jpg', ns: 'ki_newskin.jpg', ge: 'ki_germs.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// rechte Ferse einer erwachsenen Figur (Bildschirm-Koordinaten)
const HEEL = (name, cx, s = S, ff = F) => P(name, cx, ff, s, 240, 1045);
// Ferse von der Seite (Code) mit Blase; extra = weitere SVG-Teile
const FOOTSIDE = (extra = '', cls = 'fs') => `<svg class="abs ${cls}" style="left:40px;top:700px;z-index:6" width="1000" height="760" viewBox="0 0 1000 760">
  <rect x="0" y="600" width="1000" height="40" rx="20" fill="#5a3a22" opacity=".5"/>
  <path d="M160 0 L380 0 L400 380 Q420 470 520 500 L900 520 Q980 540 960 600 L180 600 Q100 600 110 500 Z" fill="#f3c9a8" stroke="#c89470" stroke-width="10"/>
  <g class="bl"><path d="M95 470 Q60 380 150 360 Q230 360 210 470 Z" fill="#fff6f0cc" stroke="#e07a7a" stroke-width="8"/><ellipse cx="140" cy="400" rx="22" ry="14" fill="#fff" opacity=".9"/></g>
  <ellipse class="glow" cx="150" cy="420" rx="150" ry="150" fill="#ff2a3d" opacity=".25"/>${extra}</svg>`;
const SHOE = (x, y, cls = 'shoe', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11" width="${260 * s}" height="${170 * s}" viewBox="0 0 260 170"><path d="M10 40 Q20 10 60 20 L120 70 Q180 90 240 100 Q256 130 240 150 L30 150 Q10 150 10 120Z" fill="#ff4fa0" stroke="#111" stroke-width="7"/><rect x="20" y="140" width="40" height="28" fill="#111"/><path d="M60 60 Q110 90 150 92" stroke="#fff" stroke-width="6" fill="none"/></svg>`;
const NEEDLE = (x, y, cls = 'nd', r = -30) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12;transform:rotate(${r}deg)" width="40" height="300" viewBox="0 0 40 300"><path d="M14 10 Q20 0 26 10 L22 300 L18 300Z" fill="#dfe6ee" stroke="#556" stroke-width="4"/><ellipse cx="20" cy="30" rx="5" ry="12" fill="none" stroke="#556" stroke-width="4"/></svg>`;
const BANDAGE = (x, y, cls = 'bd', r = 0) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12;transform:rotate(${r}deg)" width="300" height="120" viewBox="0 0 300 120"><rect x="5" y="10" width="290" height="100" rx="50" fill="#e8b48a" stroke="#111" stroke-width="7"/><rect x="100" y="22" width="100" height="76" rx="14" fill="#fff4e8"/>${[...Array(8)].map((_, i) => `<circle cx="${30 + (i % 4) * 18 + (i > 3 ? 190 : 0)}" cy="${45 + (i % 2) * 28}" r="4" fill="#b07b55"/>`).join('')}</svg>`;

// Lupe: Ferse ganz nah mit grosser Blase (damit man sie trotz Untertitel sieht)
const LUPE = (x, y, cls = 'lupe') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:14" width="380" height="380" viewBox="0 0 380 380"><defs><clipPath id="lc${cls}"><circle cx="190" cy="190" r="176"/></clipPath></defs>
  <g clip-path="url(#lc${cls})"><rect width="380" height="380" fill="#ffe9d6"/><path d="M-20 120 Q120 90 220 160 Q300 220 400 230 V400 H-20Z" fill="#f3c9a8" stroke="#c89470" stroke-width="8"/>
  <path d="M60 300 Q200 330 400 300 V400 H60Z" fill="#ff4fa0" stroke="#111" stroke-width="7"/>
  <g class="bb"><path d="M110 250 Q120 140 200 140 Q280 140 290 250 Z" fill="#fff6f0" stroke="#e07a7a" stroke-width="9"/><ellipse cx="170" cy="185" rx="26" ry="16" fill="#fff"/><path d="M110 250 Q200 270 290 250" stroke="#ff8a8a" stroke-width="10" fill="none"/></g></g>
  <circle cx="190" cy="190" r="176" fill="none" stroke="#fff" stroke-width="14"/><circle cx="190" cy="190" r="184" fill="none" stroke="#111" stroke-width="5"/></svg>`;

// 1 Hook: Moms neue Schuhe -> riesige Blase
{ const cx = 560, [hx, hy] = HEEL('mom', cx);
slide(0, 'set red', `<div class="rays"></div>${title("MOM'S NEW SHOES:", 'HUGE BLISTER!', '#b07bff')}
  ${ch('mom', { mood: 'pain', L: [40, 380], R: [360, 380] }, cx, F, S, 'mo')}${SHOE(hx - 150, hy - 130, 'shoe', .9)}
  ${LUPE(690, 760, 'lupe')}<svg class="abs ln1" style="left:0;top:0;z-index:13" width="1080" height="1920"><line x1="${hx - 20}" y1="${hy - 60}" x2="800" y2="1100" stroke="#fff" stroke-width="8" stroke-dasharray="18 12"/></svg>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    pop(el.querySelector('.title'), t + .1, { x: -300 }); shake(el.querySelector('.mo'), t + .3, 16);
    tl.set([el.querySelector('.lupe'), el.querySelector('.ln1')], { opacity: 0 }, t); tl.set(el.querySelector('.ln1'), { opacity: 1 }, t + .4); pop(el.querySelector('.lupe'), t + .4, { scale: 0 });
    tl.fromTo(el.querySelector('.lupe .bb'), { scale: .2, svgOrigin: '200 250' }, { scale: 1.15, duration: .8, ease: 'back.out(2)', immediateRender: false }, t + .7); sfx(t + .8, 'stretch', .6); sfx(t + 1.3, 'bubble', .5);
    tl.to(el.querySelector('.lupe .bb'), { scale: 1, svgOrigin: '200 250', duration: .3, yoyo: true, repeat: Math.floor((d - 1.5) / .3) }, t + 1.5);
  }, 'cut', false); }

// 2 Hook: Max holt eine Nadel
{ const cx = 560, [hx, hy] = P('max', cx, F, S, 330, 300);
slide(at('h1', 'Then'), 'set dark', `${title('BIG BROTHER MAX', 'GRABS A NEEDLE!', '#3d7bff')}
  ${ch('max', { mood: 'proud', L: [20, 400], R: [330, 300] }, cx, F, S, 'm1')}${NEEDLE(hx - 20, hy - 260, 'nd', 20)}
  <div class="stamp st" style="top:1060px;font-size:150px">POP IT?!</div>`,
  (el, t, d) => {
    const mm = el.querySelector('.m1'); gsap.set(mm, { filter: 'brightness(0) drop-shadow(0 0 30px #3d7bff)' });
    enter(mm, t, 0, 80); tl.to(mm, { filter: 'brightness(1) drop-shadow(0 0 0px #3d7bff)', duration: .6 }, t + d - .7);
    pop(el.querySelector('.nd'), t + .2, { y: -200, rotation: 200 }); sfx(t + .3, 'sparkle', .5);
    tl.set(el.querySelector('.st'), { opacity: 0 }, t); const w = wordT('h1', 'pop');
    pop(el.querySelector('.st'), w, { scale: 3, rotation: -12 }, .3); shake(el.querySelector('.cam'), w + .1, 26); sfx(w + .1, 'boom', .6);
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL'); }

// 3 Freitag 17 Uhr: 3 Meilen in neuen Schuhen
{ const cx = 520, [hx, hy] = HEEL('mom', cx);
slide(at('a1'), 'set', `${title('FRIDAY', '5:00 PM', '#b07bff')}
  ${ch('mom', { mood: 'happy', L: [20, 300], R: [380, 520] }, cx, F, S, 'mo')}${SHOE(hx - 150, hy - 130, 'shoe', .9)}
  <svg class="abs bag" style="left:${cx + 150}px;top:1060px;z-index:12" width="180" height="200" viewBox="0 0 180 200"><path d="M50 50 Q50 0 90 0 Q130 0 130 50" stroke="#111" stroke-width="10" fill="none"/><rect x="10" y="50" width="160" height="150" rx="14" fill="#ffd23a" stroke="#111" stroke-width="8"/><text x="90" y="145" font-size="46" text-anchor="middle" font-family="Anton" fill="#111">SALE</text></svg>
  <div class="abs cnt" style="left:80px;top:1240px;padding:10px 30px;border-radius:30px;background:#111c;border:6px solid #b07bff;font-size:80px;color:#fff;z-index:12">0.0 MI</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.mo'), t, -500, 0);
    tl.set(el.querySelector('.bag'), { opacity: 0 }, t); pop(el.querySelector('.bag'), t + .4, { y: 200 }); sfx(t + .5, 'pop', .4);
    tl.set(el.querySelector('.cnt'), { opacity: 0 }, t); pop(el.querySelector('.cnt'), t + .6, { x: -200 }); counter(el.querySelector('.cnt'), t + .7, 0, 3, Math.max(.8, d - .9), v => v.toFixed(1) + ' MI');
    tl.to(el.querySelector('.mo'), { y: -20, duration: .25, yoyo: true, repeat: Math.floor(d / .25), ease: 'power1.out' }, t + .5);
    for (let k = 0; k < Math.floor((d - .5) / .5); k++) sfx(t + .6 + k * .5, 'step', .5);
    tl.to(el.querySelector('.shoe'), { y: -20, duration: .25, yoyo: true, repeat: Math.floor(d / .25), ease: 'power1.out' }, t + .5);
  }, 'slideL'); }

// 4 "Ouch! My heel!"
{ const cx = 600, [hx, hy] = HEEL('mom', cx);
slide(at('a2'), 'set red', `${title('OUCH!', 'MY HEEL!', '#b07bff')}
  ${ch('mom', { mood: 'shock', L: [30, 120], R: [370, 120] }, cx, F, S, 'mo')}
  <div class="bubble b1" style="left:40px;top:560px;font-size:56px">A GIANT BUBBLE!</div>
  ${LUPE(40, 1000, 'lupe2')}<svg class="abs ln2" style="left:0;top:0;z-index:13" width="1080" height="1920"><line x1="${hx - 20}" y1="${hy - 60}" x2="330" y2="1300" stroke="#fff" stroke-width="8" stroke-dasharray="18 12"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.mo'), t + .05, 24); flash(t, '#ff2a3d');
    const g = wordT('a2', 'giant'); pop(el.querySelector('.lupe2'), t + .2, { scale: 0 });
    tl.fromTo(el.querySelector('.lupe2 .bb'), { scale: .4, svgOrigin: '200 250' }, { scale: 1.2, duration: .5, ease: 'back.out(2)', immediateRender: false }, g); sfx(g, 'stretch', .6);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Jeder Schritt tut weh -> "Max": will helfen wie im TikTok -> a3 (Regel 9, nur Titel)
{ const cmo = 330, cm = 800, [hx, hy] = HEEL('mom', cmo), [nx, ny] = P('max', cm, F, S, 330, 300);
slide(at('a2b'), 'set', `${title('EVERY STEP', 'HURTS', '#b07bff')}<div class="w2">${title('MAX WANTS', 'TO HELP', '#3d7bff')}</div>
  ${ch('mom', { mood: 'pain', L: [40, 700], R: [360, 700] }, cmo, F, S, 'mo')}
  ${ch('max', { mood: 'happy', L: [20, 400], R: [330, 300] }, cm, F, S, 'm1')}${NEEDLE(nx - 20, ny - 260, 'nd', 20)}
  ${thought('POP IT!<br>EASY!', 520, 620, 440, 'TIKTOK VIDEO', 120, 'th')}${meter('PAIN', 40, 1180, 'mp')}
  <div class="w3">${title("MAX'S FIX:", 'POP IT WITH A NEEDLE!', '#3d7bff')}</div>
  <div class="bubble b3" style="left:400px;top:600px;font-size:54px;--tx:380px">IT'S EASY!</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.mp'), t + .2, { x: -200 }); meterTo(el.querySelector('.mp'), t + .3, 10, 80, .8);
    tl.to(el.querySelector('.mo'), { y: 30, rotation: 3, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor(d / .3)), ease: 'power1.inOut' }, t + .2);
    for (let k = 0; k < 3; k++) { sfx(t + .3 + k * .6, 'step', .5); sfx(t + .35 + k * .6, 'hit', .3); }
    tl.set([el.querySelector('.m1'), el.querySelector('.nd'), el.querySelector('.th')], { opacity: 0 }, t);
    const a = wordT('a2b', 'Max'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.m1'), { opacity: 1 }, a); enter(el.querySelector('.m1'), a, 400, 0);
    const b = wordT('a2b', 'just'); tl.set(el.querySelector('.th'), { opacity: 1 }, b); pop(el.querySelector('.th'), b, { scale: 0 }); sfx(b + .1, 'pop', .4);
    const w3 = el.querySelector('.w3 .title'); tl.set([w3, el.querySelector('.b3')], { opacity: 0 }, t);
    const c = at('a3'); tl.to([w2, el.querySelector('.th'), el.querySelector('.mp')], { opacity: 0, duration: .15 }, c);
    tl.set(w3, { opacity: 1 }, c); pop(w3, c, { x: -300 }, .3); pop(el.querySelector('.b3'), c + .15);
    tl.set(el.querySelector('.nd'), { opacity: 1 }, c); pop(el.querySelector('.nd'), c + .1, { y: -200, rotation: 180 }); sfx(c + .2, 'sparkle', .5);
  }, 'slideL'); }

// 6 STOP! -> "The": Haut oben = gratis Pflaster
{ const cx = 720;
slide(at('a4'), 'set grey', `${ch('max', { mood: 'proud', L: [20, 400], R: [330, 300] }, cx, F, S, 'm1')}${ch('mom', { mood: 'worried' }, 260, F, S, 'mo')}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">STOP!</div><div class="w2">${title('TOP SKIN =', 'FREE BANDAGE', '#2ee66b')}</div>${BANDAGE(390, 980, 'bd')}`,
  (el, t, d) => {
    gsap.set([el.querySelector('.m1'), el.querySelector('.mo')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const w2 = el.querySelector('.w2 .title') || el.querySelector(':scope > .title'); tl.set(w2, { opacity: 0 }, t); tl.set(el.querySelector('.bd'), { opacity: 0 }, t);
    const a = wordT('a4', 'The'); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -200 });
    tl.set(el.querySelector('.bd'), { opacity: 1 }, a + .3); pop(el.querySelector('.bd'), a + .3, { scale: 0, rotation: -30 }); sfx(a + .35, 'ding', .4);
  }, 'cut'); }

// 7 KI: aufgestochen -> Keime in die rohe Haut
slide(at('a4', 'Pop'), 'inside', `${inside(IMG.ge, '')}
  ${title('POP IT:', 'GERMS GET IN', '#ff2a3d')}
  ${label('RAW SKIN', 60, 1300, 470, 1000, 'lr')}${label('GERMS', 600, 600, 390, 790, 'lg2')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff2a3d', .5);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, rotation: -4, filter: 'blur(8px)' }, { scale: 1.04, rotation: 2, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'lr', t + .4); popLabel(el, 'lg2', t + .7); sfx(t + .3, 'squish', .6); sfx(t + .8, 'wiggle', .5); depth(el, t, d);
  }, 'wipe', false);

// 8 "Let's zoom in" – Dr. Liam schrumpft in Moms Ferse
{ const cx = 760, s = 1, [nx, ny] = HEEL('mom', cx, s);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('mom', { mood: 'worried' }, cx, F, s, 'mo')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 9 KI: Schuh reibt, obere Schicht reißt -> "Clear": Serum = Kissen
slide(at('b2'), 'inside', `${inside(IMG.la, `<g class="rb"></g>`)}
  ${title('SHOE RUBS:', 'TOP LAYER TEARS', '#ff8a1a')}<div class="w2">${title('SERUM', '= A CUSHION', '#5ee0ff', '#111')}</div>
  ${label('TOP LAYER', 40, 560, 330, 790, 'lt')}${label('SERUM', 640, 1260, 540, 840, 'ls')}
  <div class="abs rub" style="left:-420px;top:520px;width:420px;height:120px;border-radius:60px;background:#ff4fa0;border:8px solid #111;z-index:9"></div>
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const a = wordT('b2', 'Clear');
    tl.fromTo(el.querySelector('.rub'), { x: 0 }, { x: 1500, duration: .55, repeat: Math.max(1, Math.floor((a - t - .3) / .55)), ease: 'power1.inOut', immediateRender: false }, t + .3);
    for (let k = 0; k < Math.floor((a - t - .3) / .55); k++) sfx(t + .5 + k * .55, 'slice', .4);
    tl.set(el.querySelector('.rub'), { opacity: 0 }, a); popLabel(el, 'lt', wordT('b2', 'top'));
    tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    popLabel(el, 'ls', a + .3); sfx(a + .2, 'bubble', .6); tl.to(el.querySelector('.kibg'), { scaleY: 1.1, duration: .5, yoyo: true, repeat: 1, transformOrigin: '50% 60%' }, a + .3);
    depth(el, t, d);
  }, 'wipe', false);

// 10 KI: neue Haut wächst, 7 Tage
slide(at('b3'), 'inside', `${inside(IMG.ns, '')}
  ${title('UNDER THE CUSHION:', 'NEW SKIN GROWS', '#2ee66b', '#111')}
  ${label('NEW SKIN CELLS', 40, 1280, 351, 917, 'lc')}
  <div class="abs dy" style="left:740px;top:600px;padding:10px 30px;border-radius:26px;background:#111c;border:6px solid #2ee66b;font-size:80px;color:#fff;z-index:12">DAY 0</div><div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); popLabel(el, 'lc', t + .5);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.12, filter: 'brightness(.7)' }, { scale: 1.02, filter: 'brightness(1.1)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t); sfx(t + .3, 'sparkle', .4);
    const a = wordT('b3', 'In'); tl.set(el.querySelector('.dy'), { opacity: 0 }, t); pop(el.querySelector('.dy'), a, { scale: 0 });
    counter(el.querySelector('.dy'), a + .1, 0, 7, Math.max(.8, d - (a - t) - .3), v => 'DAY ' + Math.round(v)); for (let k = 0; k < 4; k++) sfx(a + .2 + k * .3, 'tick', .4);
    tl.to(el.querySelector('.kibg'), { filter: 'brightness(1.1) saturate(1.3)', duration: .5 }, a + .5); sfx(wordT('b3', 'soaks'), 'gulp', .5); depth(el, t, d);
  }, 'cut', false);

// 11 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'WHAT SHOULD MOM DO?', '#ffcf2e', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:80px;top:600px;font-size:58px">SO WHAT NOW?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 12 Schritt 1: zu lassen, nicht abziehen
slide(at('c2'), 'set', `${title('STEP 1', 'LEAVE IT CLOSED', '#2ee66b')}
  ${FOOTSIDE(`<g class="hand"><path d="M420 120 Q360 160 300 250" stroke="#f3c9a8" stroke-width="60" stroke-linecap="round" fill="none"/></g>`)}
  <div class="bigx" style="left:330px;top:640px;width:420px;height:420px"><i class="x1" style="transform:rotate(45deg);width:480px;top:170px"></i><i class="x2" style="transform:rotate(-45deg);width:480px;top:170px"></i></div>
  <div class="abs np" style="left:560px;top:1220px;padding:10px 30px;border-radius:26px;background:#ff2a3d;color:#fff;font-size:56px;z-index:12">DON'T PEEL!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.fs'), t, { x: -500 });
    tl.fromTo(el.querySelector('.hand'), { x: 300, y: -200 }, { x: 0, y: 0, duration: .5, immediateRender: false }, t + .4);
    const n = wordT('c2', "don't"); tl.set([el.querySelector('.x1'), el.querySelector('.x2'), el.querySelector('.np')], { opacity: 0 }, t);
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { opacity: 1 }, n);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n + .15);
    tl.to(el.querySelector('.hand'), { x: 300, y: -200, duration: .4 }, n + .3); pop(el.querySelector('.np'), n + .2, { y: 100 }); sfx(n + .2, 'hit', .5);
  }, 'slideU', false);

// 13 Schritt 2: weiches Pflaster / Blasenpflaster
slide(at('c3'), 'set', `${title('STEP 2', 'SOFT BANDAGE OR PAD', '#2ee66b')}
  ${FOOTSIDE('', 'fs2')}${BANDAGE(40, 1010, 'bd', -90)}
  <div class="abs ok" style="left:640px;top:760px;font-size:140px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.fs2'), t, { x: -500 });
    tl.fromTo(el.querySelector('.bd'), { x: 600, y: -500, rotation: 40 }, { x: 0, y: 0, rotation: 0, duration: .6, ease: 'back.out(1.4)', immediateRender: false }, t + .5); sfx(t + 1, 'squish', .6);
    tl.to(el.querySelector('.fs2 .glow'), { opacity: 0, duration: .8 }, t + 1.1);
    tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), t + 1.3, { scale: 0 }); sfx(t + 1.35, 'ding', .5);
  }, 'slideU', false);

// 14 Schritt 3: geplatzt -> sanft waschen + neu abdecken
slide(at('c4'), 'set blur', `${title('STEP 3', 'POPPED? WASH + COVER', '#2ee66b')}
  ${FOOTSIDE('', 'fs3')}<div class="sp"></div>
  ${['WASH GENTLY', 'COVER AGAIN'].map((s, i) => `<div class="card k${i}" style="left:560px;top:${760 + i * 190}px;width:440px;height:150px;font-size:54px;display:flex;align-items:center;justify-content:center;z-index:12">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.fs3'), t, { x: -500 });
    tl.to(el.querySelector('.fs3 .bl'), { scaleY: .4, opacity: .6, svgOrigin: '150 470', duration: .3 }, t + .5); sfx(t + .5, 'pop', .5);
    const w = wordT('c4', 'wash'), c = wordT('c4', 'cover');
    tl.set([el.querySelector('.k0'), el.querySelector('.k1')], { opacity: 0 }, t); pop(el.querySelector('.k0'), w, { x: 300 }); pop(el.querySelector('.k1'), c, { x: 300 }); sfx(c + .1, 'ding', .4);
    const sp = el.querySelector('.sp');
    for (let i = 0; i < 12; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 30 + rnd() * 40;
      Object.assign(q.style, { left: 100 + rnd() * 300 + 'px', top: 1000 + rnd() * 200 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', border: '5px solid #fff', background: '#bfe6ff88', zIndex: 13, opacity: 0 }); sp.appendChild(q);
      tl.fromTo(q, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, y: -60 - rnd() * 80, duration: .6, ease: 'back.out(2)', immediateRender: false }, w + .1 + rnd() * .5); }
    sfx(w + .2, 'bubble', .6);
  }, 'cut', false);

// 15 Schmerz lässt nach -> "And": am Morgen greift Mom zu den Schuhen
{ const cmo = 430, [hx, hy] = HEEL('mom', cmo);
slide(at('c5'), 'set', `${title('THE PAIN', 'EASES', '#2ee66b')}<div class="w2">${title('NEXT MORNING:', 'MOM GRABS HER SHOES', '#b07bff')}</div>
  ${ch('mom', { mood: 'happy', L: [40, 640], R: [360, 640] }, cmo, F, S, 'mo')}${SHOE(cmo + 180, 1250, 'shoe', 1.1)}
  ${meter('PAIN', 60, 1180, 'mp', 70, '#ff2a3d')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.mp'), t + .2); meterTo(el.querySelector('.mp'), t + .4, 70, 10, 1); sfx(t + .5, 'sparkle', .4);
    tl.set(el.querySelector('.shoe'), { opacity: 0 }, t);
    const a = wordT('c5', 'And'); tl.to([t1, el.querySelector('.mp')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.shoe'), { opacity: 1 }, a + .3); pop(el.querySelector('.shoe'), a + .3, { y: 200, rotation: 30 }); sfx(a + .35, 'pop', .5);
  }, 'slideL'); }

// 16 Mom: wieder die neuen Schuhe -> "Lots" -> "But" (Regel 9)
{ const cmo = 540, [hx, hy] = HEEL('mom', cmo);
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S PLAN:", 'SAME SHOES AGAIN!', '#b07bff')}
  ${ch('mom', { mood: 'happy', L: [60, 300], R: [340, 640] }, cmo, F, S, 'mo')}${SHOE(hx - 150, hy - 130, 'shoe', .9)}
  <div class="w2">${title('LOTS OF PEOPLE', 'DO THAT', '#111')}</div><div class="w3">${title('SAME SHOE, SAME SPOT', '= BLISTER TEARS', '#ff2a3d')}</div>
  <div class="bubble b1" style="left:60px;top:560px;font-size:52px">THEY'RE SO PRETTY!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title');
    const xs = [el.querySelector('.x1'), el.querySelector('.x2')];
    tl.set(xs, { scaleX: 0 }, t); tl.set([w2, w3], { opacity: 0 }, t);
    enter(el.querySelector('.mo'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m); tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(el.querySelector('.mo'), { filter: 'grayscale(0) brightness(1)' }, { filter: 'grayscale(1) brightness(.6)', duration: .3, immediateRender: false }, m + .3);
    tl.fromTo(xs[0], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(xs[1], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
    const b = wordT('d2', 'But'); tl.to(w2, { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3);
    tl.to(el.querySelector('.shoe'), { x: 30, duration: .1, yoyo: true, repeat: 9 }, b + .2); sfx(b + .3, 'slice', .5); sfx(wordT('d2', 'tear'), 'squish', .6);
  }, 'slideL', false); }

// 17 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 18 Schritt 4: Infektion -> Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'SIGNS OF INFECTION', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['RED, HOT, SWOLLEN', 'PUS', 'FEVER: SEE A DOCTOR'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:50px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6;${i === 2 ? 'background:#ff2a3d;color:#fff' : ''}">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    const ts = [wordT('d4', 'red'), wordT('d4', 'pus'), wordT('d4', 'fever')];
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), ts[i], { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, ts[i] + .3); });
    sfx(wordT('d4', 'doctor') + .1, 'ding', .5);
  }, 'slideU', false);

// 19 Geschafft: alte Sneaker für 1 Woche
{ const cx = 420, [hx, hy] = HEEL('mom', cx);
slide(at('e1'), 'set', `${title('PHEW!', 'OLD SNEAKERS, 1 WEEK', '#2ee66b')}
  ${ch('mom', { mood: 'proud', L: [20, 120], R: [380, 120] }, cx, F, S, 'mo')}
  <svg class="abs snk" style="left:${hx - 150}px;top:${hy - 110}px;z-index:11" width="240" height="140" viewBox="0 0 240 140"><path d="M10 60 Q20 20 70 30 L130 60 Q200 70 230 90 Q240 120 220 130 L20 130 Q6 130 10 100Z" fill="#fff" stroke="#111" stroke-width="7"/><path d="M10 115 H230" stroke="#3d7bff" stroke-width="14"/><path d="M70 50 l20 20 M90 46 l20 20 M110 52 l20 20" stroke="#111" stroke-width="5"/></svg>
  <div class="conf"></div><div class="emo er" style="left:600px;top:600px;background:#13994a">COMFY!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.mo'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 }); tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    pop(el.querySelector('.snk'), t + .2, { y: 200 }); sfx(t + .3, 'pop', .5);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 20 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">A: PAPER CUT</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">B: SPLINTER</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    ['p1', 'p2', 'p3', 'p4'].forEach((p, i) => enter(el.querySelector('.' + p), t + .1 + i * .12, 0, 120));
    const q = wordT('e2', 'Comment'); tl.set([el.querySelector('.ca'), el.querySelector('.cb')], { opacity: 0 }, t); pop(el.querySelector('.ca'), q, { x: -300 }); pop(el.querySelector('.cb'), q + .25, { x: 300 });
    tl.to([el.querySelector('.ca'), el.querySelector('.cb')], { y: -14, duration: .3, yoyo: true, repeat: 7, stagger: .15 }, q + .8);
  }, 'slideL');

// ---------- Folien bauen ----------
SL.sort((a, b) => a.t - b.t);
const END = TOTAL;
document.getElementById('setIn').innerHTML = kitchenSVG();
SL.forEach((s, i) => {
  const set = s.bg.startsWith('set'); s.set = set;
  const el = document.createElement('div'); el.className = 'slide ' + (set ? 'tr' : 'bg-inside'); el.style.zIndex = i + 1;
  const tint = set ? s.bg.split(' ').slice(1).map(c => `<div class="tint ${c}"></div>`).join('') : '';
  el.innerHTML = `${tint}<div class="tw abs" style="inset:0"><div class="cam">${s.html}</div></div>`; stage.appendChild(el);
  const ti = el.querySelector('.title'); if (ti) el.appendChild(ti);
  s.el = el; s.d = (i + 1 < SL.length ? SL[i + 1].t : END) - s.t;
});
SL.forEach((s, i) => {
  const { el, t, d } = s; const T = Math.max(0, t);
  tl.set(el, { visibility: 'visible' }, T);
  const tw = el.querySelector('.tw');
  const tr = { slideL: [{ xPercent: 100 }, { xPercent: 0 }], slideU: [{ yPercent: 100 }, { yPercent: 0 }],
    wipe: [{ clipPath: 'circle(0% at 50% 52%)' }, { clipPath: 'circle(80% at 50% 52%)' }], cut: [{}, {}] }[s.trans];
  const target = s.set ? tw : el;
  if (i > 0 && s.trans !== 'cut') tl.fromTo(target, tr[0], Object.assign({ duration: .32, ease: 'power3.out', immediateRender: false }, tr[1]), T);
  if (i > 0) flash(T, '#fff', s.trans === 'cut' ? .45 : .25);
  if (s.set) { // fester Schauplatz: Kamera steht, nur Filter
    const f = s.bg.includes('grey') ? 'grayscale(1) blur(0px)' : s.bg.includes('blur') || s.bg.includes('xray') ? 'grayscale(0) blur(9px)' : 'grayscale(0) blur(0px)';
    tl.set('#setIn', { filter: f }, T);
  }
  s.go(el, T, d);
  const nxtSet = i + 1 < SL.length && SL[i + 1].set;
  if (i + 1 < SL.length) tl.set(el, { visibility: 'hidden' }, T + d + (nxtSet ? 0 : .4));
  tl.set('#host', { visibility: s.host ? 'visible' : 'hidden' }, T);
});
pop('#host', SL[1].t, { x: -200 });
