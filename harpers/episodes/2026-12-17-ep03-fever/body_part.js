// ---------- Folien-Liste (Folge 3 "Fever") ----------
const IMG = { brain: 'ki_brain.jpg', imm: 'ki_immune.jpg', th: 'ki_thermal.jpg', mus: 'ki_muscle.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// Fieber-Thermometer (digital) mit Zahl
const THERMO = (x, y, cls = 'thm', v = '37.0') => `<div class="abs ${cls}" style="left:${x}px;top:${y}px;width:300px;height:150px;background:#fff;border:9px solid #111;border-radius:75px;z-index:12;display:flex;align-items:center;justify-content:center;font-size:84px;color:#111"><span class="tv">${v}</span><span style="font-size:52px">°C</span></div>`;
function thermoTo(el, cls, t, a, b, dur, warn = 38) {
  const v = el.querySelector('.' + cls + ' .tv'), box = el.querySelector('.' + cls);
  counter(v, t, a, b, dur, x => x.toFixed(1));
  if (b >= warn) tl.to(box, { background: '#ff5a4a', color: '#fff', duration: .3 }, t + dur * .7);
}
// Hitzewellen ueber einer Figur
const WAVES = (x, y, n = 3, cls = 'wv') => Array.from({ length: n }, (_, i) => `<svg class="abs ${cls}" style="left:${x + i * 90}px;top:${y}px;z-index:7" width="60" height="200"><path d="M30 190 Q0 150 30 100 Q60 50 30 0" stroke="#ff7a3a" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/></svg>`).join('');
function wavesUp(el, t, d, cls = 'wv') { el.querySelectorAll('.' + cls).forEach((s, i) => tl.fromTo(s, { y: 40, opacity: 0 }, { y: -110, opacity: .9, duration: 1, repeat: Math.max(0, Math.floor(d / 1)), ease: 'none', immediateRender: false }, t + i * .25)); }
// Decken-Stapel (Code), faellt von oben auf Zoe
const BLANKETS = (x, y, n = 5) => Array.from({ length: n }, (_, i) => `<div class="abs bk bk${i}" style="left:${x - 20 + (i % 2) * 30}px;top:${y - i * 70}px;width:${440 - i * 18}px;height:90px;border-radius:40px;border:7px solid #111;z-index:${9 + i};background:${['#3d7bff', '#ff8a00', '#b07bff', '#2ee66b', '#ff2a3d'][i % 5]}"></div>`).join('');
function blanketsDrop(el, t, n = 5, gap = .22) { for (let i = 0; i < n; i++) { pop(el.querySelector('.bk' + i), t + i * gap, { y: -700 }, .35); sfx(t + i * gap + .3, 'hit', .5); } }
const ZOE_BED = (cls = 'z1', mood = 'pain') => ch('zoe', { mood, L: [60, 420], R: [340, 420] }, 540, F, S, cls);

// 1 Hook: Zoe gluehend heiss, Thermometer steigt
{ const cx = 540, s = 1.0, [hx, hy] = P('zoe', cx, F, s, 200, 190);
slide(0, 'set red', `<div class="rays"></div>${title('YOUR SISTER IS', 'BURNING UP!', '#ff2a3d')}
  ${ch('zoe', { mood: 'pain', L: [140, 230], R: [260, 230] }, cx, F, s, 'z1')}
  <div class="abs glow" style="left:${hx - 200}px;top:${hy - 200}px;width:400px;height:400px;border-radius:50%;background:radial-gradient(#ff7a1acc,#ff2a0000 70%);z-index:7"></div>
  ${WAVES(hx - 130, hy - 360)}${THERMO(720, 1180, 'thm')}`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.z1'), t + .3, 12); wavesUp(el, t + .1, d);
    tl.fromTo(el.querySelector('.glow'), { scale: .5, opacity: .3 }, { scale: 1.15, opacity: 1, duration: .5, yoyo: true, repeat: 5, immediateRender: false }, t + .1);
    pop(el.querySelector('.title'), t + .1, { x: -300 }); pop(el.querySelector('.thm'), t + .3, { x: 300 });
    thermoTo(el, 'thm', t + .5, 37, 39.4, Math.max(.8, d - .8));
  }, 'cut', false); }

// 2 Hook: Dad macht es schlimmer (Silhouette)
slide(at('h1', 'And'), 'set dark', `${title('AND DAD MAKES IT', 'WORSE!', '#ff5a4a')}
  ${ch('dad', { mood: 'worried', L: [70, 170], R: [330, 170] }, 540, F, S, 'd1')}<div class="qs"></div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #ff5a4a)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #ff5a4a)', duration: .6 }, t + d - .7);
    const qs = el.querySelector('.qs');
    [[150, 760, -20], [880, 700, 18], [900, 1120, -8], [130, 1160, 12]].forEach(([x, y, r], i) => {
      const q = document.createElement('div'); q.className = 'abs'; q.textContent = '?';
      Object.assign(q.style, { left: x + 'px', top: y + 'px', fontSize: '200px', color: '#ff5a4a', webkitTextStroke: '6px #111', zIndex: 14 });
      qs.appendChild(q); pop(q, t + .3 + i * .25, { rotation: r * 3 }); tl.to(q, { rotation: r, y: -30, duration: 1.2, yoyo: true, repeat: 1 }, t + .8 + i * .25);
    });
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL');

// 3 Donnerstag 21 Uhr: Zoe kann nicht schlafen
slide(at('a1'), 'set', `${title('THURSDAY', '9:00 PM', '#3d7bff')}
  ${ch('zoe', { mood: 'worried', L: [120, 220], R: [280, 220] }, 640, F, S, 'z1')}
  <div class="abs zz" style="left:240px;top:700px;font-size:150px;color:#fff;-webkit-text-stroke:6px #111;z-index:9">Z<span style="font-size:110px">z</span><span style="font-size:80px">z</span></div>
  <div class="bigx" style="left:180px;top:650px;width:400px;height:400px"><i class="x1" style="transform:rotate(45deg);width:440px;top:170px"></i><i class="x2" style="transform:rotate(-45deg);width:440px;top:170px"></i></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.z1'), t, 300, 0);
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t);
    pop(el.querySelector('.zz'), t + .3, { y: 100 });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + 1);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + 1.15);
    tilt(el, 'z1', -8, t + .4);
  }, 'slideL');

// 4 "Daddy, I feel so hot. And so cold." – Fieber + Zittern
slide(at('a2'), 'set red', `${title('ZOE HAS A', 'HIGH FEVER', '#ff2a3d')}
  ${ch('zoe', { mood: 'pain', L: [120, 420], R: [280, 420] }, 640, F, S, 'z1')}
  <div class="bubble b1" style="left:60px;top:560px;font-size:62px;--tx:300px">SO HOT... AND COLD!</div>${THERMO(70, 1180, 'thm', '38.6')}`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); flash(t, '#ff2a3d'); pop(el.querySelector('.title'), t + .2, { y: 200 });
    pop(el.querySelector('.thm'), t + .3, { x: -300 }); thermoTo(el, 'thm', t + .4, 38.6, 39.4, 1.2);
    tl.to(el.querySelector('.z1'), { x: 7, duration: .05, yoyo: true, repeat: Math.floor(d / .05) }, t + .5); sfx(t + .5, 'hit', .3);
  }, 'cut');

// 5 Zoe hat Angst (Gedanken)
{ const cx = 760, [hx, hy] = P('zoe', cx, F, S, 40, 180);
slide(at('a2b'), 'set', `${title('ZOE FEELS', 'SCARED', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'worried', L: [120, 420], R: [280, 420] }, cx, F, S, 'z1')}
  ${thought('WHY AM I<br>SHAKING?', 40, 620, 430, 'ZOE THINKS', 300)}
  ${meter('FEAR', 60, 1180, 'mf')}<div class="heart hz" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    pop(el.querySelector('.th'), t + .25, { y: 60 }); pop(el.querySelector('.mf'), t + .3, { x: 200 });
    meterTo(el.querySelector('.mf'), t + .4, 10, 85, 1.1); heartbeat(el.querySelector('.hz'), t + .3, d);
    sweat(el.querySelector('.fx'), t + .5, hx, hy, 2);
  }, 'slideL'); }

// 6 Dad + Erinnerung an seinen Vater
{ const cx = 760, s = .9, [hx, hy] = P('dad', cx, F, s, 40, 200);
slide(at('a2b', 'And'), 'set', `${title('DAD', 'PANICS', '#ff5a4a')}
  ${ch('dad', { mood: 'worried', L: [70, 170], R: [330, 170] }, cx, F, s, 'd1')}
  ${thought('MY DAD ALWAYS SAID:<br>"SWEAT IT OUT!"', 30, 640, 470, 'MEMORY', 340, 'th mem')}
  ${meter('PANIC', 60, 1180, 'mp')}<div class="heart hd2" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.d1'), t, 300, 0);
    pop(el.querySelector('.mp'), t + .2, { x: 200 }); meterTo(el.querySelector('.mp'), t + .3, 10, 90, .9);
    heartbeat(el.querySelector('.hd2'), t + .2, d, .24); sweat(el.querySelector('.fx'), t + .3, hx, hy, 3, .45);
    const th = el.querySelector('.mem'); gsap.set(th, { filter: 'sepia(.6)' }); pop(th, t + .5, { y: 60 });
    armTo(el, 'd1', 'L', [70, 170], [90, 200], t + .2, .2, Math.floor(d / .2));
  }, 'slideL'); }

// 7 Dads Loesung: mehr Decken
const BL = `${ch('dad', { mood: 'happy', R: [430, 380], L: [60, 700] }, 260, F, .9, 'd1')}${ZOE_BED('z1')}${BLANKETS(330, 1260)}`;
slide(at('a3'), 'set', `${title("DAD'S FIX:", 'MORE BLANKETS!', '#ff5a4a')}${BL}
  <div class="bubble b1" style="left:40px;top:560px;font-size:62px;--tx:200px">LET'S SWEAT IT OUT!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15);
    blanketsDrop(el, t + .4, 5, Math.min(.3, (d - .6) / 5));
  }, 'slideU');

// 8 WRONG!
slide(at('a4'), 'set grey', `${BL}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WRONG!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.z1')], { filter: 'grayscale(1) brightness(.7)' });
    el.querySelectorAll('.bk').forEach(b => gsap.set(b, { filter: 'grayscale(1) brightness(.7)' }));
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut');

// 9 KI Waermebild: Decken halten die Hitze fest
slide(at('a4', 'A'), 'inside', `${inside(IMG.th, `<g class="arrs"></g>`)}
  ${title('BLANKETS TRAP', 'THE HEAT', '#ff8a00')}
  ${label('TRAPPED HEAT', 620, 1180, 600, 1000, 'l1')}${label('THERMAL CAMERA', 40, 520, 300, 700, 'l2')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { filter: 'hue-rotate(60deg) saturate(.3)' }, { filter: 'hue-rotate(0deg) saturate(1)', duration: .9, immediateRender: false }, t);
    const g = el.querySelector('.arrs');
    for (let i = 0; i < 5; i++) { const x = 240 + i * 150;
      g.insertAdjacentHTML('beforeend', `<path d="M${x} 1000 L${x} 820 M${x - 26} 860 L${x} 820 L${x + 26} 860" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>`);
      const a = g.lastElementChild;
      tl.fromTo(a, { y: 0, opacity: 0 }, { y: -50, opacity: 1, duration: .4, yoyo: true, repeat: Math.max(1, Math.floor(d / .4)), ease: 'power1.inOut', immediateRender: false }, t + .3 + i * .1); }
    popLabel(el, 'l2', t + .2); popLabel(el, 'l1', t + .6);
  }, 'wipe');

// 10 Temperatur steigt weiter
slide(at('a4', 'So'), 'inside', `${inside(IMG.th)}
  ${title('HER TEMPERATURE', 'CLIMBS HIGHER', '#ff2a3d')}${THERMO(390, 1000, 'thm', '39.4')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    tl.fromTo(el.querySelector('.kibg'), { filter: 'brightness(1) saturate(1)' }, { filter: 'brightness(1.35) saturate(1.4)', duration: d, ease: 'none', immediateRender: false }, t);
    pop(el.querySelector('.thm'), t + .2, { y: 300 }); thermoTo(el, 'thm', t + .3, 39.4, 40.1, d - .5);
    tl.to(el.querySelector('.thm'), { scale: 1.08, duration: .25, yoyo: true, repeat: Math.floor(d / .25) }, t + .3);
  }, 'cut', false);

// 11 "Let's zoom in" – Dr. Liam schrumpft in Zoe hinein
{ const [nx, ny] = P('zoe', 800, F, .85, 200, 380);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 320, F, S, 'l1')}${ch('zoe', { mood: 'worried' }, 800, F, .85, 'z1')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    const lb = el.querySelector('.l1');
    tl.to(lb, { scale: .03, x: nx - 320, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 12 KI Blutgefaess: Keime drin, Immunzellen schlagen Alarm (Titelwechsel bei "Her")
slide(at('b2'), 'inside', `${inside(IMG.imm, `<g class="alarm"></g>`)}
  ${title('GERMS GOT IN', 'IMMUNE ALARM!', '#ff2a3d')}
  ${label('GERMS', 640, 520, 800, 760, 'lv')}${label('IMMUNE CELL', 40, 1180, 280, 880, 'li')}
  ${ch('liam', { mood: 'worried', R: [380, 200] }, 950, 1300, .24, 'ml')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'lv', t + .5); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const h = wordT('b2', 'Her'); popLabel(el, 'li', h);
    const g = el.querySelector('.alarm');
    for (let i = 0; i < 4; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="280" cy="860" r="60" fill="none" stroke="#ff2a3d" stroke-width="10"/>`);
      tl.fromTo(g.lastElementChild, { scale: 1, opacity: 1, svgOrigin: '280 860' }, { scale: 6, opacity: 0, duration: .8, immediateRender: false }, h + .1 + i * .3); }
    flash(h, '#ff2a3d', .5); sfx(h + .1, 'zap', .6); depth(el, t, d);
  }, 'wipe', false);

// 13 KI Gehirn: Thermostat (Hypothalamus)
const DIAL = (cls = 'dial') => `<svg class="abs ${cls}" style="left:60px;top:940px;z-index:12" width="320" height="320" viewBox="0 0 320 320">
  <circle cx="160" cy="160" r="140" fill="#fff" stroke="#111" stroke-width="14"/>
  <path d="M60 230 A110 110 0 1 1 260 230" fill="none" stroke="url(#dg)" stroke-width="26"/>
  <defs><linearGradient id="dg"><stop offset="0" stop-color="#3d7bff"/><stop offset="1" stop-color="#ff2a3d"/></linearGradient></defs>
  <line class="ndl" x1="160" y1="160" x2="160" y2="60" stroke="#111" stroke-width="16" stroke-linecap="round"/><circle cx="160" cy="160" r="18" fill="#111"/></svg>`;
slide(at('b3'), 'inside', `${inside(IMG.brain, `<circle class="hyp" cx="560" cy="1080" r="70" fill="none" stroke="#ffd23a" stroke-width="10"/>`)}
  ${title("BRAIN'S", 'THERMOSTAT', '#ff8a00')}
  ${label('HYPOTHALAMUS', 560, 1300, 560, 1150, 'lh')}${DIAL()}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.15 }, { scale: 1, duration: 1, ease: 'power2.out', immediateRender: false }, t);
    tl.fromTo(el.querySelector('.hyp'), { scale: .3, opacity: 0, svgOrigin: '560 1080' }, { scale: 1, opacity: 1, duration: .4, immediateRender: false }, t + .4);
    tl.to(el.querySelector('.hyp'), { scale: 1.4, svgOrigin: '560 1080', duration: .35, yoyo: true, repeat: Math.floor(d / .35) }, t + .8);
    popLabel(el, 'lh', t + .6); pop(el.querySelector('.dial'), t + .8, { rotation: -90 });
    tl.fromTo(el.querySelector('.ndl'), { rotation: -60, svgOrigin: '160 160' }, { rotation: -60, svgOrigin: '160 160', duration: .01, immediateRender: false }, t + .8);
  }, 'wipe', false);

// 14 Thermostat dreht hoch, Keime moegen keine Hitze
slide(at('b3', 'It'), 'inside', `${inside(IMG.imm)}<div class="abs heatov" style="inset:0;background:radial-gradient(circle at 50% 55%,#ff6a0066,#ff2a0033 60%,#0000 90%);z-index:5;opacity:0"></div>
  ${title('HEAT UP', 'ON PURPOSE', '#ff2a3d')}${DIAL('dial d2')}<div class="w2">${title('GERMS', 'HATE THE HEAT', '#2ee66b', '#111')}</div><g></g>
  <div class="abs gx" style="left:120px;top:700px;font-size:120px;color:#5ac850;-webkit-text-stroke:5px #111;z-index:12">&#10006;</div><div class="zoomtag">X500</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set(w2, { opacity: 0 }, t); tl.set(el.querySelector('.gx'), { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.d2'), t + .1);
    tl.fromTo(el.querySelector('.d2 .ndl'), { rotation: -60, svgOrigin: '160 160' }, { rotation: 70, svgOrigin: '160 160', duration: 1.2, ease: 'power2.inOut', immediateRender: false }, t + .3); sfx(t + .3, 'rise', .6);
    tl.to(el.querySelector('.heatov'), { opacity: 1, duration: 1.2 }, t + .4);
    const b = wordT('b3', 'because');
    tl.to(t1, { opacity: 0, duration: .15 }, b); tl.set(w2, { opacity: 1 }, b); pop(w2, b, { y: -150 }, .3);
    tl.fromTo(el.querySelector('.kibg'), { filter: 'saturate(1) brightness(1)' }, { filter: 'saturate(.5) brightness(.8)', duration: .6, immediateRender: false }, b);
    tl.set(el.querySelector('.gx'), { opacity: 1 }, b + .3); pop(el.querySelector('.gx'), b + .3, { scale: 3 }); depth(el, t, d);
  }, 'cut', false);

// 15 Max fragt
slide(at('c1'), 'set', `${title('BIG BROTHER MAX', "IT'S HELPING?", '#3d7bff')}
  ${ch('max', { mood: 'shock', L: [10, 300], R: [390, 300] }, 600, F, S, 'm1')}<div class="bubble b1" style="left:80px;top:600px;font-size:62px">SO THE FEVER HELPS?</div>`,
  (el, t, d) => { enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 16 38 Grad = Fieber
slide(at('c2'), 'set blur', `${title('YES! FEVER =', '38°C OR MORE', '#ff8a00')}${THERMO(390, 860, 'thm', '36.5')}
  <div class="abs" style="left:150px;top:1080px;width:780px;height:40px;border-radius:20px;background:linear-gradient(90deg,#3d7bff,#2ee66b 40%,#ffd23a 60%,#ff2a3d);border:6px solid #111;z-index:6"></div>
  <div class="abs mk" style="left:560px;top:1050px;width:22px;height:100px;background:#111;z-index:7"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.thm'), t + .1, { scale: .2 });
    thermoTo(el, 'thm', t + .3, 36.5, 38, Math.min(1.2, d - .3));
    tl.fromTo(el.querySelector('.mk'), { x: -300 }, { x: 160, duration: Math.min(1.2, d - .3), ease: 'power1.inOut', immediateRender: false }, t + .3);
  }, 'slideU', false);

// 17 Schritt 1: eine leichte Decke
slide(at('c2', 'Step'), 'set', `${title('STEP 1', 'ONE LIGHT BLANKET', '#2ee66b')}${ZOE_BED('z1', 'happy')}
  <div class="abs lb1" style="left:310px;top:1280px;width:460px;height:70px;border-radius:30px;border:6px solid #111;background:#cfe8ff;opacity:.92;z-index:9"></div>
  <div class="abs ok1" style="left:780px;top:760px;font-size:180px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.lb1'), t + .3, { y: -500 }); sfx(t + .6, 'pop', .5);
    pop(el.querySelector('.ok1'), t + .9, { scale: 3 }); tilt(el, 'z1', 6, t + .5);
  }, 'cut', false);

// 18 Schritt 2: kleine Schlucke Wasser (Titelwechsel bei "A fever dries you out")
slide(at('c3'), 'set', `${title('STEP 2', 'SMALL SIPS OF WATER', '#2ee66b')}
  ${ch('zoe', { mood: 'happy', R: [330, 330] }, 400, F, S, 'z1')}
  <div class="abs gl" style="left:640px;top:980px;width:200px;height:300px;border:9px solid #111;border-top:none;border-radius:0 0 30px 30px;background:linear-gradient(#ffffff22 0 30%,#5ec8ffdd 30%);z-index:9"></div>
  <div class="abs" style="left:720px;top:880px;width:16px;height:300px;background:#ff2a3d;border:4px solid #111;transform:rotate(-14deg);z-index:10"></div>
  <div class="abs sips" style="left:640px;top:1320px;font-size:90px;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:12">SIP 1</div>
  <div class="w2">${title('A FEVER', 'DRIES YOU OUT', '#ff8a00')}</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.gl'), t + .2, { y: 300 }); pop(el.querySelector('.sips'), t + .5);
    counter(el.querySelector('.sips'), t + .5, 1, 9, d - .6, v => 'SIP ' + Math.round(v));
    tl.to(el.querySelector('.gl'), { background: 'linear-gradient(#ffffff22 0 75%,#5ec8ffdd 75%)', duration: d - .6, ease: 'none' }, t + .5);
    const a = wordT('c3', 'A'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
  }, 'slideL', false);

// 19 Schritt 3: Fiebermittel fuer Kinder (Titelwechsel bei "Never")
slide(at('c4'), 'set blur', `${title('STEP 3', 'KIDS FEVER MEDICINE', '#2ee66b')}
  <div class="abs btl" style="left:300px;top:760px;width:220px;height:400px;border:9px solid #111;border-radius:30px;background:#ff8a00;z-index:6">
    <div class="abs" style="left:40px;top:-70px;width:140px;height:70px;background:#fff;border:9px solid #111;border-radius:14px"></div>
    <div class="abs" style="left:20px;top:120px;width:180px;height:150px;background:#fff;border-radius:12px;color:#111;font-size:50px;text-align:center;line-height:150px">KIDS</div></div>
  <div class="abs spn" style="left:600px;top:980px;width:240px;height:70px;background:#fff;border:8px solid #111;border-radius:35px;z-index:6"></div>
  <div class="w2">${title('NEVER ASPIRIN', 'UNDER 16!', '#ff2a3d')}</div>
  <div class="abs pill" style="left:600px;top:1200px;width:200px;height:200px;border-radius:50%;background:#fff;border:9px solid #111;z-index:7;color:#111;font-size:44px;display:flex;align-items:center;justify-content:center">ASPIRIN</div>
  <div class="bigx" style="left:540px;top:1140px;width:320px;height:320px"><i class="x1" style="transform:rotate(45deg);width:360px;top:130px"></i><i class="x2" style="transform:rotate(-45deg);width:360px;top:130px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set(w2, { opacity: 0 }, t); tl.set([el.querySelector('.pill'), el.querySelector('.x1'), el.querySelector('.x2')], { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.btl'), t + .2, { rotation: -30 }); pop(el.querySelector('.spn'), t + .5, { x: 300 });
    const n = wordT('c4', 'Never'); tl.to(t1, { opacity: 0, duration: .15 }, n); tl.set(w2, { opacity: 1 }, n); pop(w2, n, { y: -150 }, .3);
    tl.set(el.querySelector('.pill'), { opacity: 1 }, n); pop(el.querySelector('.pill'), n + .1, { scale: .2 });
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { opacity: 1 }, n + .4);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n + .4);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n + .55); flash(n + .4, '#ff1e2d', .5);
  }, 'slideU');

// 20 Zoe geht es besser
slide(at('c5'), 'set', `${title('ZOE FEELS', 'A BIT BETTER', '#2ee66b')}
  ${ch('zoe', { mood: 'happy', R: [330, 380] }, 760, F, S, 'z1')}
  ${thought('MMM...<br>NOT SO HOT', 40, 640, 420, 'ZOE THINKS', 280)}
  ${meter('FEAR', 60, 1180, 'mf', 85)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.th'), t + .2, { y: 60 });
    pop(el.querySelector('.mf'), t + .1); meterTo(el.querySelector('.mf'), t + .3, 85, 35, 1.2);
    tl.to(el.querySelector('.mf .fill'), { background: 'linear-gradient(90deg,#7dff9a,#2ee66b)', duration: 1 }, t + .3);
    tilt(el, 'z1', 8, t + .3);
  }, 'slideL');

// 21 Mom ist ungeduldig
{ const [hx, hy] = P('mom', 760, F, .9, 40, 200);
slide(at('c5', 'But'), 'set', `${title('MOM WANTS IT', 'GONE NOW!', '#b07bff')}
  ${ch('mom', { mood: 'worried', L: [300, 560], R: [100, 560] }, 760, F, .9, 'o1')}
  ${thought('HURRY UP,<br>FEVER!', 40, 640, 420, 'MOM THINKS', 280)}
  ${meter('IMPATIENCE', 60, 1180, 'mg', 20)}<div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.th'), t + .15, { y: 60 }); pop(el.querySelector('.mg'), t + .1);
    meterTo(el.querySelector('.mg'), t + .2, 20, 95, .8); sweat(el.querySelector('.fx'), t + .2, hx, hy, 2, .5);
    tl.to(el.querySelector('.o1'), { x: 10, duration: .1, yoyo: true, repeat: Math.floor(d / .1) }, t + .4);
  }, 'slideL'); }

// 22 Mom: kaltes Bad -> bei d2 nur Titelwechsel (Regel 9)
const BATH = `<div class="abs tub" style="left:120px;top:1260px;width:560px;height:300px;background:#fff;border:10px solid #111;border-radius:0 0 140px 140px;z-index:6;overflow:hidden">
  <div class="abs" style="left:0;top:40px;width:560px;height:260px;background:#9fe2ff"></div></div>
  ${[[180, 1240], [300, 1220], [430, 1250], [540, 1230]].map(([x, y], i) => `<div class="abs ic ic${i}" style="left:${x}px;top:${y}px;width:90px;height:90px;background:#e8f8ff;border:6px solid #5ec8ff;border-radius:16px;z-index:7"></div>`).join('')}`;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S FIX:", 'A COLD BATH!', '#b07bff')}${BATH}
  ${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 850, F, .9, 'o1')}
  <div class="w2">${title('LOTS OF PARENTS', 'TRY THIS', '#111')}</div>
  <div class="bubble b1" style="left:40px;top:600px;font-size:60px;--tx:560px">A COLD BATH!</div>
  <div class="bigx" style="left:150px;top:1060px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 }); pop(el.querySelector('.tub'), t + .2, { y: 300 });
    [0, 1, 2, 3].forEach(i => pop(el.querySelector('.ic' + i), t + .5 + i * .15, { y: -500, rotation: 90 }));
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.o1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false);

// 23 KI Muskel: Zittern macht noch mehr Hitze
slide(at('d2', 'But'), 'inside', `${inside(IMG.mus)}<div class="abs heatov" style="inset:0;background:radial-gradient(circle at 50% 52%,#ff8a0088,#ff2a0000 70%);z-index:5;opacity:0"></div>
  ${title('SHIVERING MAKES', 'MORE HEAT', '#ff2a3d')}
  ${label('MUSCLES SHAKE', 40, 1380, 400, 1150, 'lm')}${THERMO(700, 1080, 'thm', '39.0')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.kibg'), { x: 8, duration: .05, yoyo: true, repeat: Math.floor(d / .05) }, t + .3); sfx(t + .3, 'hit', .4);
    tl.to(el.querySelector('.heatov'), { opacity: 1, duration: 1.2 }, t + .4);
    popLabel(el, 'lm', t + .5); pop(el.querySelector('.thm'), t + .6, { x: 300 }); thermoTo(el, 'thm', t + .8, 39, 39.8, d - 1);
    flash(t, '#ff6a00', .5); depth(el, t, d);
  }, 'wipe', false);

// 24 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 25 Schritt 4: sofort Hilfe holen
slide(at('d4'), 'set', `${title('STEP 4', 'GET HELP FAST', '#ff2a3d')}
  ${ch('liam', { mood: 'worried', R: [470, 330] }, 280, F, S, 'l1')}
  ${["RASH WON'T FADE", 'STIFF NECK', 'FEVER 5+ DAYS'].map((s, i) => `<div class="card c${i}" style="left:520px;top:${700 + i * 190}px;width:520px;height:150px;font-size:58px;display:flex;align-items:center;justify-content:center;z-index:6">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    [0, 1, 2].forEach(i => { pop(el.querySelector('.c' + i), t + .4 + i * .5, { x: 400 }); tl.to(el.querySelector('.c' + i), { background: '#ff2a3d', color: '#fff', duration: .2, yoyo: true, repeat: 3 }, t + .7 + i * .5); });
  }, 'slideU', false);

// 26 Geschafft
slide(at('e1'), 'set', `${title('PHEW!', 'FEVER GOING DOWN', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'proud', L: [40, 110], R: [360, 110] }, 400, F, 1.0, 'z1')}${ch('dad', { mood: 'happy', L: [60, 700], R: [340, 700] }, 830, F, .85, 'd1')}
  <div class="conf"></div>${meter("DAD'S PANIC", 640, 1180, 'mg', 90)}<div class="emo er" style="left:640px;top:600px;background:#13994a">RELIEF!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.z1'), t, 0, 200); pop(el.querySelector('.title'), t + .1, { y: -150 });
    pop(el.querySelector('.mg'), t + .1); meterTo(el.querySelector('.mg'), t + .2, 90, 0, .8); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.z1'), { y: -40, duration: .2, yoyo: true, repeat: 3, ease: 'power1.out' }, t + .2);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#b07bff'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
  }, 'cut', false);

// 27 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:6">A: SCRAPED KNEE</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:6">B: BEE STING</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    ['p1', 'p2', 'p3', 'p4'].forEach((p, i) => enter(el.querySelector('.' + p), t + .1 + i * .12, 0, 120));
    const q = wordT('e2', 'Comment'); pop(el.querySelector('.ca'), q, { x: -300 }); pop(el.querySelector('.cb'), q + .25, { x: 300 });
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

