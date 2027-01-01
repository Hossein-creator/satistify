// ---------- Folien-Liste (Folge 12 "Sneezing fit") ----------
const IMG = { du: 'ki_dust.jpg', no: 'ki_nose.jpg', sp: 'ki_spray.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
const MOUTH = (name, cx, s = S, ff = F) => P(name, cx, ff, s, 200, 292);
const BOXES = (x, y, cls = 'bx', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12" width="${300 * s}" height="${330 * s}" viewBox="0 0 300 330">
  ${[[20, 200, 260, 120], [40, 100, 220, 100], [60, 10, 180, 90]].map(([bx, by, bw, bh], i) => `<rect x="${bx}" y="${by}" width="${bw}" height="${bh}" fill="${['#c49660', '#b88a58', '#d0a46c'][i]}" stroke="#111" stroke-width="7"/><path d="M${bx + bw / 2} ${by} V${by + bh}" stroke="#8a6238" stroke-width="8"/><text x="${bx + bw / 2}" y="${by + bh / 2 + 14}" font-size="38" text-anchor="middle" font-family="Anton" fill="#c0202a">XMAS</text>`).join('')}</svg>`;
const DUST = (x, y, cls = 'du', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:13" width="${420 * s}" height="${300 * s}" viewBox="0 0 420 300"><g fill="#b9b2a6" opacity=".85">
  <circle cx="90" cy="170" r="80"/><circle cx="190" cy="120" r="100"/><circle cx="300" cy="170" r="85"/><circle cx="220" cy="210" r="80"/><circle cx="130" cy="220" r="60"/></g>
  <g fill="#8a8276">${[...Array(14)].map((_, i) => `<circle cx="${40 + (i * 53) % 340}" cy="${40 + (i * 37) % 230}" r="${4 + i % 4}"/>`).join('')}</g></svg>`;
const MASK = (x, y, cls = 'mk', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:13" width="${200 * s}" height="${130 * s}" viewBox="0 0 200 130"><path d="M10 30 L0 10 M190 30 L200 10" stroke="#fff" stroke-width="6"/><path d="M20 20 Q100 0 180 20 L175 95 Q100 135 25 95Z" fill="#8fd0ff" stroke="#111" stroke-width="6"/><path d="M35 50 H165 M40 75 H160" stroke="#5aa8e0" stroke-width="5"/></svg>`;
const TISSUE = (x, y, cls = 'ts', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12" width="${240 * s}" height="${220 * s}" viewBox="0 0 240 220"><path d="M90 80 Q120 0 150 80Z" fill="#fff" stroke="#bbb" stroke-width="5"/><rect x="10" y="80" width="220" height="130" rx="14" fill="#3d7bff" stroke="#111" stroke-width="7"/><ellipse cx="120" cy="92" rx="60" ry="12" fill="#0d2a6a"/><path d="M30 190 Q120 130 210 190" stroke="#8fd0ff" stroke-width="8" fill="none"/></svg>`;
const HEART = (x, y, cls = 'hr', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:13" width="${220 * s}" height="${200 * s}" viewBox="0 0 220 200"><path d="M110 190 L20 100 Q-10 60 20 30 Q60 0 110 50 Q160 0 200 30 Q230 60 200 100Z" fill="#ff2a3d" stroke="#111" stroke-width="8"/><path d="M60 60 Q70 40 90 45" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/></svg>`;
const ECG = (x, y, cls = 'ecg') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12" width="640" height="200" viewBox="0 0 640 200"><rect width="640" height="200" rx="20" fill="#08102acc" stroke="#2ee66b" stroke-width="6"/>
  <path class="ln" d="M20 110 H120 L140 110 L160 40 L180 170 L200 110 H300 L320 110 L340 40 L360 170 L380 110 H480 L500 110 L520 40 L540 170 L560 110 H620" stroke="#2ee66b" stroke-width="8" fill="none"/></svg>`;
// Nies-Sprühstoß aus dem Mund (Tröpfchen fliegen nach dir)
function sneeze(box, t, x, y, dir = 1, n = 16) {
  for (let i = 0; i < n; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 8 + rnd() * 14;
    Object.assign(q.style, { left: x + 'px', top: y + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', background: '#dff2ff', border: '3px solid #8fc8ff', zIndex: 15 }); box.appendChild(q);
    tl.fromTo(q, { x: 0, y: 0, opacity: 0 }, { x: dir * (200 + rnd() * 380), y: (rnd() - .5) * 260, opacity: 1, duration: .45, ease: 'power2.out', immediateRender: false }, t + rnd() * .06);
    tl.to(q, { opacity: 0, duration: .3 }, t + .45); }
}
function achoo(box, t, x, y, rot = -10, size = 110) {
  const a = document.createElement('div'); a.className = 'abs';
  Object.assign(a.style, { left: x + 'px', top: y + 'px', fontSize: size + 'px', color: '#fff', WebkitTextStroke: '6px #111', paintOrder: 'stroke fill', textShadow: '8px 8px 0 #111', zIndex: 16, transform: `rotate(${rot}deg)`, opacity: 0 });
  a.textContent = 'ACHOO!'; box.appendChild(a);
  tl.fromTo(a, { opacity: 1, scale: .3 }, { scale: 1.1, duration: .25, ease: 'back.out(3)', immediateRender: false }, t); tl.to(a, { opacity: 0, duration: .25 }, t + .6);
}

// 1 Hook: Zoe niest 7-mal -> "Then": Max hält die Nase zu
{ const cz = 330, cm = 790, [zx, zy] = MOUTH('zoe', cz);
slide(0, 'set', `<div class="rays"></div>${title('ZOE: 7 SNEEZES', 'IN A ROW!', '#ffcf2e', '#111')}<div class="w2">${title('MAX HOLDS ONE IN:', 'PINCHES HIS NOSE!', '#3d7bff')}</div>
  ${ch('zoe', { mood: 'pain', L: [60, 420], R: [340, 420] }, cz, F, S, 'zo')}<div class="sp"></div>
  ${ch('max', { mood: 'worried', L: [40, 500], R: [232, 246] }, cm, F, S, 'mx')}
  <div class="abs cnt" style="left:60px;top:1240px;padding:10px 30px;border-radius:30px;background:#111c;border:6px solid #ffcf2e;font-size:76px;color:#fff;z-index:14">SNEEZE 1</div>
  ${meter('PRESSURE', 600, 1240, 'mp', 10, '#ff2a3d')}`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t + .1, { x: -300 }); const sp = el.querySelector('.sp'), zo = el.querySelector('.zo');
    const a = wordT('h1', 'Then'), k7 = [0, 1, 2, 3, 4, 5, 6].map(k => t + .25 + k * ((a - t - .35) / 7));
    k7.forEach((s, k) => { sneeze(sp, s, zx + 20, zy, 1, 10); tl.to(zo, { y: 20, rotation: 4, duration: .08, yoyo: true, repeat: 1 }, s); sfx(s, 'whoosh', .45); sfx(s + .02, 'pop', .35); });
    achoo(sp, k7[0], zx - 60, zy - 330, -12, 100);
    counter(el.querySelector('.cnt'), t + .25, 1, 7, a - t - .35, v => 'SNEEZE ' + Math.round(v));
    tl.set([el.querySelector('.mx'), el.querySelector('.mp')], { opacity: 0 }, t);
    tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.mx'), { opacity: 1 }, a); enter(el.querySelector('.mx'), a, 400, 0); sfx(a + .05, 'whoosh', .4);
    const p = wordT('h1', 'pinching'); tl.set(el.querySelector('.mp'), { opacity: 1 }, p); pop(el.querySelector('.mp'), p, { x: 200 }); meterTo(el.querySelector('.mp'), p + .1, 10, 95, .8); sfx(p + .1, 'stretch', .6);
    tl.to(el.querySelector('.mx'), { scaleX: 1.04, scaleY: .97, duration: .15, yoyo: true, repeat: 5, transformOrigin: '50% 100%' }, p + .2);
  }, 'cut', false); }

// 2 Samstag 11 Uhr: Dad trägt 4 staubige Weihnachtskisten vom Dachboden
{ const cd = 460, [bx, by] = P('dad', cd, F, S, 200, 420);
slide(at('a1'), 'set', `${title('SATURDAY', '11:00 AM', '#ff8a1a')}
  ${ch('dad', { mood: 'happy', L: [40, 380], R: [360, 380] }, cd, F, S, 'dd')}${BOXES(bx - 150, by - 250, 'bx', 1)}<div class="df"></div>
  <div class="abs ph" style="left:690px;top:520px;width:330px;height:520px;padding:14px 14px 60px;background:#fff;border:5px solid #111;transform:rotate(6deg);z-index:11;box-shadow:10px 10px 0 #0006">
    <img src="assets/${IMG.du}" style="width:100%;height:100%;object-fit:cover"><div style="position:absolute;left:0;right:0;bottom:8px;text-align:center;color:#111;font-size:40px">THE ATTIC</div></div>
  <div class="abs cnt" style="left:60px;top:1240px;padding:10px 30px;border-radius:30px;background:#111c;border:6px solid #ff8a1a;font-size:76px;color:#fff;z-index:14">BOX 0</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.dd'), t, -500, 0); pop(el.querySelector('.bx'), t + .1, { x: -500 });
    tl.to([el.querySelector('.dd'), el.querySelector('.bx')], { y: -16, duration: .25, yoyo: true, repeat: Math.floor(d / .25), ease: 'power1.out' }, t + .5);
    for (let k = 0; k < Math.floor((d - .5) / .5); k++) sfx(t + .6 + k * .5, 'step', .5);
    const ph = wordT('a1', 'attic'); tl.set(el.querySelector('.ph'), { opacity: 0 }, t); pop(el.querySelector('.ph'), Math.min(ph, t + 1.5), { x: 400, rotation: 30 }); sfx(Math.min(ph, t + 1.5), 'whoosh', .5);
    const df = el.querySelector('.df');
    for (let i = 0; i < 22; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 8 + rnd() * 16;
      Object.assign(q.style, { left: bx - 140 + rnd() * 280 + 'px', top: by - 240 + rnd() * 200 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', background: '#b9b2a6', zIndex: 14 }); df.appendChild(q);
      tl.fromTo(q, { opacity: 0, y: 0 }, { opacity: .9, y: 160 + rnd() * 220, x: (rnd() - .5) * 160, duration: 1.4, repeat: 2, ease: 'power1.in', immediateRender: false }, t + .3 + rnd()); }
    const b = wordT('a1', '4'); tl.set(el.querySelector('.cnt'), { opacity: 0 }, t); pop(el.querySelector('.cnt'), b, { x: -200 });
    counter(el.querySelector('.cnt'), b + .05, 0, 4, .8, v => 'BOX ' + Math.round(v)); for (let k = 0; k < 4; k++) sfx(b + .1 + k * .2, 'tick', .45);
  }, 'slideL'); }

// 3 "Achoo! Achoo! I can't stop!"
{ const cz = 560, [zx, zy] = MOUTH('zoe', cz);
slide(at('a2'), 'set', `${title('ACHOO!', 'ACHOO!', '#ffcf2e', '#111')}
  ${ch('zoe', { mood: 'pain', L: [40, 300], R: [360, 300] }, cz, F, S, 'zo')}<div class="sp"></div>
  <div class="bubble b1" style="left:60px;top:600px;font-size:60px">I CAN'T STOP!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: 200 }); const sp = el.querySelector('.sp'), zo = el.querySelector('.zo');
    [wordT('a2', 'Achoo'), t + .75].forEach((s, k) => { sneeze(sp, s, zx + 20, zy, k ? -1 : 1, 16); achoo(sp, s, k ? 80 : 600, 820 + k * 120, k ? 10 : -10, 100);
      shake(zo, s, 20); sfx(s, 'whoosh', .6); sfx(s + .03, 'hit', .35); });
    tl.set(el.querySelector('.b1'), { opacity: 0 }, t); pop(el.querySelector('.b1'), wordT('a2', 'I'), { rotation: -10 }); sfx(wordT('a2', 'I'), 'pop', .4);
  }, 'cut'); }

// 4 Staubwolke -> "Then": Max spürt ein Niesen -> a3: Max' Plan (Regel 9, nur Titel)
{ const cz = 280, cm = 790, [zx, zy] = MOUTH('zoe', cz), [mx, my] = MOUTH('max', cm);
slide(at('a2b'), 'set', `${title('THE DUST CLOUD', "HITS ZOE'S NOSE", '#8a8276')}<div class="w2">${title('MAX FEELS', 'A SNEEZE COMING', '#3d7bff')}</div>
  <div class="w3">${title("MAX'S PLAN:", 'HOLD IT IN!', '#3d7bff')}</div>
  ${ch('zoe', { mood: 'pain', L: [40, 300], R: [360, 300] }, cz, F, S, 'zo')}${DUST(600, 520, 'du', 1)}
  ${ch('max', { mood: 'worried', L: [40, 500], R: [360, 500] }, cm, F, S, 'mx')}${ch('max', { mood: 'proud', L: [40, 500], R: [232, 246] }, cm, F, S, 'mx2')}
  ${thought('AH... AH...', 480, 640, 360, '', 110, 'th')}<div class="bubble b3" style="left:420px;top:620px;font-size:60px;--tx:360px">WATCH!</div>
  ${meter('PRESSURE', 600, 1240, 'mp', 10, '#ff2a3d')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title');
    tl.set([w2, w3, el.querySelector('.mx'), el.querySelector('.mx2'), el.querySelector('.th'), el.querySelector('.b3'), el.querySelector('.mp')], { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); sfx(t + .1, 'wind', .6);
    tl.fromTo(el.querySelector('.du'), { x: 300, scale: .6 }, { x: zx - 700, y: zy - 640, scale: 1.1, duration: 1.6, ease: 'power1.inOut', immediateRender: false }, t + .1);
    tl.to(el.querySelector('.du'), { opacity: 0, duration: .4 }, t + 1.8);
    const n = wordT('a2b', 'nose'); shake(el.querySelector('.zo'), n, 18); sneeze(el.querySelector('.cam'), n + .1, zx + 20, zy, 1, 12); sfx(n + .1, 'whoosh', .5); tilt(el, 'zo', 8, n);
    const a = wordT('a2b', 'Then'); tl.to([t1, el.querySelector('.zo')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.mx'), { opacity: 1 }, a); enter(el.querySelector('.mx'), a, 400, 0); sfx(a + .05, 'whoosh', .4);
    const f = wordT('a2b', 'feels'); tl.set(el.querySelector('.th'), { opacity: 1 }, f); pop(el.querySelector('.th'), f, { scale: 0 }); sfx(f + .05, 'rise', .5);
    const c = at('a3'); tl.to([w2, el.querySelector('.th')], { opacity: 0, duration: .15 }, c); tl.set(w3, { opacity: 1 }, c); pop(w3, c, { x: -300 }, .3);
    tl.set(el.querySelector('.mx'), { opacity: 0 }, c); tl.set(el.querySelector('.mx2'), { opacity: 1 }, c); pop(el.querySelector('.b3'), c + .15); sfx(c + .1, 'squish', .5);
    tl.set(el.querySelector('.mp'), { opacity: 1 }, c + .2); pop(el.querySelector('.mp'), c + .2, { x: 200 }); meterTo(el.querySelector('.mp'), c + .3, 10, 98, 1); sfx(c + .3, 'stretch', .6);
    tl.to(el.querySelector('.mx2'), { scaleX: 1.05, scaleY: .96, duration: .12, yoyo: true, repeat: 7, transformOrigin: '50% 100%' }, c + .3);
  }, 'slideL'); }

// 5 STOP! -> "A": Druck auf Ohren + Hals -> "Doctors": Mann riss sich den Hals
{ const cx = 560, [ex, ey] = P('max', cx, F, S, 62, 214), [tx, ty] = P('max', cx, F, S, 200, 380);
slide(at('a4'), 'set grey', `${ch('max', { mood: 'shock', L: [40, 500], R: [232, 246] }, cx, F, S, 'mx')}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">STOP!</div><div class="w2">${title('HELD-IN SNEEZE', '= HUGE PRESSURE', '#ff2a3d')}</div><div class="w3">${title('DOCTORS SAW A MAN', 'TEAR HIS THROAT', '#ff2a3d')}</div>
  ${label('EARS', 60, 760, ex, ey, 'le')}${label('THROAT', 720, 1120, tx, ty, 'lt')}
  <svg class="abs zap" style="left:${tx - 60}px;top:${ty - 40}px;z-index:14" width="120" height="100" viewBox="0 0 120 100"><path d="M10 50 L40 20 L55 55 L80 15 L110 50" stroke="#ff2a3d" stroke-width="12" fill="none" stroke-linejoin="round"/></svg>
  <div class="card src" style="left:60px;top:1250px;width:520px;height:100px;font-size:40px;display:flex;align-items:center;justify-content:center;z-index:14">BMJ CASE REPORTS, 2018</div>`,
  (el, t, d) => {
    gsap.set(el.querySelector('.mx'), { filter: 'grayscale(1) brightness(.75)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const w2 = el.querySelector('.w2 .title') || el.querySelector(':scope > .title'), w3 = el.querySelector('.w3 .title');
    tl.set([w2, w3, el.querySelector('.zap'), el.querySelector('.src')], { opacity: 0 }, t);
    const a = wordT('a4', 'A'); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -200 });
    tl.to(el.querySelector('.mx'), { filter: 'grayscale(0) brightness(1)', duration: .3 }, a);
    popLabel(el, 'le', wordT('a4', 'ears')); sfx(wordT('a4', 'ears'), 'pop', .5); popLabel(el, 'lt', wordT('a4', 'throat')); sfx(wordT('a4', 'throat'), 'pop', .5);
    tl.to(el.querySelector('.mx'), { scale: 1.03, duration: .1, yoyo: true, repeat: 9, transformOrigin: '50% 100%' }, a + .2); sfx(a + .2, 'stretch', .5);
    const b = wordT('a4', 'Doctors'); tl.to(w2, { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3);
    pop(el.querySelector('.src'), b + .2, { x: -300 }); sfx(b + .25, 'type', .5);
    const r = wordT('a4', 'tear'); tl.set(el.querySelector('.zap'), { opacity: 1 }, r); pop(el.querySelector('.zap'), r, { scale: 0 }); flash(r, '#ff2a3d', .5); sfx(r, 'crackle', .6);
  }, 'cut'); }

// 6 "Let's zoom in" – Dr. Liam schrumpft in Zoes Nase
{ const cx = 760, s = 1, [nx, ny] = P('zoe', cx, F, s, 200, 244);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('zoe', { mood: 'worried' }, cx, F, s, 'zo')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 500, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 7 KI: Staub landet auf Nervenenden -> "They": Alarm ans Nies-Zentrum im Hirnstamm
slide(at('b2'), 'inside', `${inside(IMG.no, '')}<div class="dd2"></div><div class="sg"></div>
  ${title('DUST LANDS ON', 'NERVE ENDINGS', '#ffd23a', '#111')}<div class="w2">${title('ALARM TO THE', 'SNEEZE CENTER', '#ff2a3d')}</div>
  ${label('NERVE ENDINGS', 40, 1380, 480, 930, 'ln')}${label('DUST', 700, 600, 600, 560, 'ld')}
  <div class="card br" style="left:660px;top:1150px;width:380px;height:150px;font-size:46px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:14;background:#ff2a3d;color:#fff">BRAIN STEM:<br>SNEEZE!</div>
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set([w2, el.querySelector('.br')], { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    const dd = el.querySelector('.dd2');
    for (let i = 0; i < 18; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 12 + rnd() * 20;
      Object.assign(q.style, { left: 60 + rnd() * 960 + 'px', top: '300px', width: sz + 'px', height: sz + 'px', borderRadius: '40%', background: '#a09080', border: '3px solid #d8cfc0', zIndex: 9 }); dd.appendChild(q);
      tl.fromTo(q, { y: 0, opacity: 0, rotation: 0 }, { y: 520 + rnd() * 150, opacity: 1, rotation: 180, duration: 1.2, ease: 'power1.in', immediateRender: false }, t + .2 + rnd() * .9); }
    sfx(t + .4, 'drip', .4); popLabel(el, 'ld', t + .6); popLabel(el, 'ln', wordT('b2', 'nerve')); sfx(wordT('b2', 'nerve'), 'zap', .5);
    const a = wordT('b2', 'They'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const sg = el.querySelector('.sg');
    for (let k = 0; k < 10; k++) { const q = document.createElement('div'); q.className = 'abs';
      Object.assign(q.style, { left: [220, 480, 780, 980][k % 4] - 14 + 'px', top: '900px', width: '28px', height: '28px', borderRadius: '50%', background: '#fff6b0', boxShadow: '0 0 24px 10px #ffd040', zIndex: 10 }); sg.appendChild(q);
      tl.fromTo(q, { y: 0, opacity: 1 }, { y: 800, opacity: 0, duration: .6, ease: 'power1.in', immediateRender: false }, a + .1 + k * .12); }
    sfx(a + .1, 'zap', .6); const br = wordT('b2', 'brain'); pop(el.querySelector('.br'), Math.min(br, a + 1.4), { scale: 0 }); sfx(Math.min(br, a + 1.4), 'ding', .5);
    tl.to(el.querySelector('.br'), { scale: 1.08, duration: .2, yoyo: true, repeat: 5 }, Math.min(br, a + 1.4) + .4); depth(el, t, d);
  }, 'wipe', false);

// 8 Brust drückt, Augen zu, Luft schießt raus (Code, Zoe von der Seite)
{ const cz = 420, [zx, zy] = MOUTH('zoe', cz), [cx2, cy2] = P('zoe', cz, F, S, 200, 520);
slide(at('b3'), 'set', `${title('CHEST SQUEEZES,', 'EYES SHUT', '#ff8a1a')}<div class="w2">${title('AIR', 'BLASTS OUT!', '#5ee0ff', '#111')}</div>
  ${ch('zoe', { mood: 'pain', L: [40, 300], R: [360, 300] }, cz, F, S, 'zo')}<div class="sp"></div>
  <svg class="abs ar" style="left:${cx2 - 260}px;top:${cy2 - 90}px;z-index:13" width="520" height="180" viewBox="0 0 520 180"><path d="M10 90 H150 M150 90 l-40 -40 M150 90 l-40 40" stroke="#ff8a1a" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M510 90 H370 M370 90 l40 -40 M370 90 l40 40" stroke="#ff8a1a" stroke-width="16" fill="none" stroke-linecap="round"/></svg>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.ar'), t + .2, { scale: 0 }); sfx(t + .25, 'squish', .6);
    tl.to(el.querySelector('.zo'), { scaleX: .93, duration: .4, yoyo: true, repeat: 1, transformOrigin: '50% 100%' }, t + .3);
    tl.to(el.querySelector('.ar'), { scaleX: .7, duration: .3, yoyo: true, repeat: 3 }, t + .5);
    const a = wordT('b3', 'air'); tl.to([t1, el.querySelector('.ar')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const b = wordT('b3', 'blasts'); sneeze(el.querySelector('.sp'), b, zx + 20, zy, 1, 26); achoo(el.querySelector('.sp'), b, 560, 760, -8, 120);
    shake(el.querySelector('.cam'), b, 30); flash(b, '#5ee0ff', .4); sfx(b, 'boom', .6); sfx(b + .05, 'whoosh', .7);
  }, 'slideL', false); }

// 9 KI: Sprühnebel fliegt bis zu 26 Fuß
slide(at('b3', 'The'), 'inside', `${inside(IMG.sp, '')}<div class="fl"></div>
  ${title('THE SPRAY FLIES', 'UP TO 26 FEET', '#5ee0ff', '#111')}
  <div class="abs ft" style="left:560px;top:1240px;padding:10px 34px;border-radius:30px;background:#111c;border:6px solid #5ee0ff;font-size:110px;color:#fff;z-index:12">0 FT</div>
  <div class="abs sr" style="left:60px;top:1420px;padding:6px 20px;border-radius:14px;background:#0009;color:#cfe4ff;font-size:36px;z-index:12">MIT STUDY, JAMA 2020</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.3, x: -120 }, { scale: 1.05, x: 60, duration: d, ease: 'power1.out', immediateRender: false }, t); sfx(t + .05, 'wind', .6);
    const fl = el.querySelector('.fl');
    for (let i = 0; i < 30; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 6 + rnd() * 14;
      Object.assign(q.style, { left: '-20px', top: 860 + (rnd() - .5) * 300 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', background: '#eaf6ff', boxShadow: '0 0 10px #bfe6ff', zIndex: 9 }); fl.appendChild(q);
      tl.fromTo(q, { x: 0, opacity: 1 }, { x: 1150, y: (rnd() - .5) * 600, opacity: .2, duration: .9 + rnd() * .6, ease: 'power1.out', repeat: 2, immediateRender: false }, t + rnd() * .8); }
    const n = wordT('b3', '26'); tl.set([el.querySelector('.ft'), el.querySelector('.sr')], { opacity: 0 }, t); pop(el.querySelector('.ft'), Math.min(n - .4, t + .6), { scale: 0 });
    counter(el.querySelector('.ft'), Math.min(n - .4, t + .6) + .05, 0, 26, .9, v => Math.round(v) + ' FT'); for (let k = 0; k < 4; k++) sfx(Math.min(n - .4, t + .6) + .1 + k * .2, 'tick', .4);
    pop(el.querySelector('.sr'), t + 1.2, { x: -200 }); depth(el, t, d);
  }, 'cut', false);

// 10 Max fragt
slide(at('c1'), 'set', `${title('BIG BROTHER MAX', 'WHAT SHOULD WE DO?', '#3d7bff')}
  ${ch('max', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'm1')}<div class="bubble b1" style="left:80px;top:600px;font-size:58px">SO WHAT NOW?</div>`,
  (el, t, d) => { enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 11 Schritt 1: rauslassen, in Taschentuch oder Ellenbogen
{ const cz = 420, [zx, zy] = MOUTH('zoe', cz);
slide(at('c2'), 'set', `${title('STEP 1', 'LET IT OUT: TISSUE OR ELBOW', '#2ee66b')}
  ${ch('zoe', { mood: 'pain', L: [230, 300], R: [360, 500] }, cz, F, S, 'zo')}<div class="sp"></div>${TISSUE(700, 1000, 'ts', 1)}
  <div class="abs eb" style="left:60px;top:1240px;padding:8px 28px;border-radius:24px;background:#2ee66b;color:#111;font-size:60px;z-index:14">ELBOW &#10004;</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    const o = wordT('c2', 'out'); tl.set([el.querySelector('.ts'), el.querySelector('.eb')], { opacity: 0 }, t);
    const sp = el.querySelector('.sp'); sneeze(sp, o, zx + 10, zy, -1, 8); shake(el.querySelector('.zo'), o, 14); sfx(o, 'whoosh', .5);
    pop(el.querySelector('.ts'), wordT('c2', 'tissue'), { y: 300 }); sfx(wordT('c2', 'tissue'), 'pop', .5);
    pop(el.querySelector('.eb'), wordT('c2', 'elbow'), { x: -300 }); sfx(wordT('c2', 'elbow'), 'ding', .5);
  }, 'slideU', false); }

// 12 Schritt 2: Fenster auf + Maske für staubige Kisten
{ const cd = 380, [mx, my] = MOUTH('dad', cd), [bx, by] = P('dad', cd, F, S, 200, 420);
slide(at('c3'), 'set', `${title('STEP 2', 'OPEN A WINDOW + MASK', '#2ee66b')}<div class="wind"></div>
  ${ch('dad', { mood: 'happy', L: [40, 380], R: [360, 380] }, cd, F, S, 'dd')}${BOXES(bx - 150, by - 250, 'bx', 1)}${MASK(mx - 100, my - 75, 'mk', 1)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.dd'), t, -400, 0); pop(el.querySelector('.bx'), t, { x: -400 });
    const w = wordT('c3', 'window'), wd = el.querySelector('.wind'); sfx(w, 'creak', .5); sfx(w + .2, 'wind', .6);
    for (let i = 0; i < 8; i++) { const q = document.createElement('div'); q.className = 'abs';
      Object.assign(q.style, { left: '560px', top: 560 + i * 60 + 'px', width: '260px', height: '10px', borderRadius: '5px', background: '#ffffffcc', zIndex: 14 }); wd.appendChild(q);
      tl.fromTo(q, { x: -200, opacity: 0, scaleX: .3 }, { x: 300, opacity: 1, scaleX: 1, duration: .6, repeat: 3, ease: 'power1.out', immediateRender: false }, w + i * .08); }
    const m = wordT('c3', 'mask'); tl.set(el.querySelector('.mk'), { opacity: 0 }, t); pop(el.querySelector('.mk'), m, { y: -300, scale: 2 }); sfx(m + .05, 'squish', .5);
  }, 'slideU', false); }

// 13 Schritt 3: Hände waschen, 20 Sekunden
slide(at('c4'), 'set blur', `${title('STEP 3', 'WASH YOUR HANDS', '#2ee66b')}<div class="sb"></div>
  <svg class="abs hd" style="left:290px;top:760px;z-index:12" width="500" height="420" viewBox="0 0 500 420"><path d="M60 400 Q40 250 90 160 Q110 60 150 90 Q160 20 200 50 Q220 0 250 60 L260 250" fill="#f3c9a8" stroke="#111" stroke-width="8"/><path d="M440 400 Q460 250 410 160 Q390 60 350 90 Q340 20 300 50 Q280 0 250 60 L240 250" fill="#e8b896" stroke="#111" stroke-width="8"/></svg>
  <div class="abs sec" style="left:340px;top:1240px;padding:10px 34px;border-radius:30px;background:#111c;border:6px solid #2ee66b;font-size:100px;color:#fff;z-index:14">0 SEC</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.hd'), t + .1, { y: 300 });
    tl.to(el.querySelector('.hd'), { x: 20, rotation: 3, duration: .15, yoyo: true, repeat: Math.floor(d / .15) }, t + .5);
    const sb = el.querySelector('.sb');
    for (let i = 0; i < 14; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 30 + rnd() * 40;
      Object.assign(q.style, { left: 320 + rnd() * 420 + 'px', top: 800 + rnd() * 300 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', border: '5px solid #fff', background: '#bfe6ff88', zIndex: 13 }); sb.appendChild(q);
      tl.fromTo(q, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, y: -80 - rnd() * 100, duration: .7, ease: 'back.out(2)', immediateRender: false }, t + .5 + rnd() * 1.2); }
    sfx(t + .6, 'bubble', .6); const n = wordT('c4', '20'); tl.set(el.querySelector('.sec'), { opacity: 0 }, t); pop(el.querySelector('.sec'), n - .2, { scale: 0 });
    counter(el.querySelector('.sec'), n - .1, 0, 20, Math.max(.8, t + d - n - .2), v => Math.round(v) + ' SEC'); for (let k = 0; k < 4; k++) sfx(n + k * .25, 'tick', .4);
  }, 'cut', false);

// 14 Niesen lässt nach -> "Then": Zoes Angst-Gedanke
{ const cz = 430;
slide(at('c5'), 'set', `${title('THE SNEEZING', 'SLOWS DOWN', '#2ee66b')}<div class="w2">${title('THEN ZOE GETS', 'A SCARY THOUGHT', '#ffcf2e', '#111')}</div>
  ${ch('zoe', { mood: 'happy', L: [40, 640], R: [360, 640] }, cz, F, S, 'zo')}${meter('SNEEZES', 60, 1180, 'mp', 80, '#ff2a3d')}
  ${thought('MY HEART?!', 520, 600, 420, '', 110, 'th')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set([w2, el.querySelector('.th')], { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.mp'), t + .2); meterTo(el.querySelector('.mp'), t + .4, 80, 10, 1); sfx(t + .5, 'sparkle', .4);
    const a = wordT('c5', 'Then'); tl.to([t1, el.querySelector('.mp')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.th'), { opacity: 1 }, wordT('c5', 'scary')); pop(el.querySelector('.th'), wordT('c5', 'scary'), { scale: 0 }); sfx(wordT('c5', 'scary'), 'rise', .5);
    tl.fromTo(el.querySelector('.zo'), { filter: 'brightness(1)' }, { filter: 'brightness(.85)', duration: .3, immediateRender: false }, a + .3); tilt(el, 'zo', -8, a + .2);
  }, 'slideL'); }

// 15 Zoe: bleibt das Herz stehen? -> "Lots" -> "But": Herz schlägt weiter (Regel 9)
{ const cz = 320;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("ZOE'S FEAR:", 'DOES MY HEART STOP?', '#ffcf2e', '#111')}
  ${ch('zoe', { mood: 'shock', L: [60, 300], R: [340, 300] }, cz, F, S, 'zo')}${HEART(640, 660, 'hr', 1.2)}
  <div class="w2">${title('LOTS OF PEOPLE', 'THINK THAT', '#111')}</div><div class="w3">${title('NOPE: YOUR HEART', 'KEEPS BEATING', '#2ee66b', '#111')}</div>
  <div class="bubble b1" style="left:60px;top:560px;font-size:56px">WAIT...</div>
  <div class="bigx" style="left:560px;top:600px;width:380px;height:380px"><i class="x1" style="transform:rotate(45deg);width:440px;top:150px;height:60px"></i><i class="x2" style="transform:rotate(-45deg);width:440px;top:150px;height:60px"></i></div>
  ${ECG(400, 1000, 'ecg')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title');
    const xs = [el.querySelector('.x1'), el.querySelector('.x2')];
    tl.set(xs, { scaleX: 0 }, t); tl.set([w2, w3, el.querySelector('.ecg')], { opacity: 0 }, t);
    enter(el.querySelector('.zo'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 }); pop(el.querySelector('.hr'), t + .3, { scale: 0 }); sfx(t + .35, 'heartbeat', .6);
    const m = wordT('d2', 'Lots');
    tl.to([t1, el.querySelector('.b1')], { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(xs[0], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .4);
    tl.fromTo(xs[1], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .55); sfx(m + .45, 'hit', .5);
    const b = wordT('d2', 'But'); tl.to([w2].concat(xs), { opacity: 0, duration: .15 }, b); tl.to(el.querySelector('.redov'), { opacity: 0, duration: .3 }, b);
    tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3);
    tl.to(el.querySelector('.hr'), { scale: 1.15, duration: .18, yoyo: true, repeat: Math.max(3, Math.floor((t + d - b) / .36) * 2 - 1) }, b + .2); heartbeat(el.querySelector('.hr'), b + .2, Math.max(1, t + d - b - .4), .4);
    tl.set(el.querySelector('.ecg'), { opacity: 1 }, b + .3); pop(el.querySelector('.ecg'), b + .3, { x: 400 }); draw(el.querySelector('.ecg .ln'), b + .4, Math.max(.8, t + d - b - .6));
    const o = wordT('d2', 'Only'); tl.to(el.querySelector('.ecg .ln'), { stroke: '#ffd23a', duration: .2, yoyo: true, repeat: 1 }, wordT('d2', 'shifts'));
  }, 'slideL', false); }

// 16 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO SEE A DOCTOR', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['SNEEZING FOR WEEKS', 'ITCHY EYES', 'TROUBLE BREATHING'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:52px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6;${i === 2 ? 'background:#ff2a3d;color:#fff' : ''}">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    const ts = [wordT('d4', 'sneezing'), wordT('d4', 'itchy'), wordT('d4', 'trouble')];
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), ts[i], { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, ts[i] + .3); sfx(ts[i] + .05, 'pop', .4); });
    sfx(wordT('d4', 'doctor') + .1, 'ding', .5);
  }, 'slideU', false);

// 17 Geschafft: Masken, Fenster auf, nicht mehr anhalten
{ const cd = 300, cm = 760, [mx, my] = MOUTH('dad', cd);
slide(at('e1'), 'set', `${title('PHEW!', 'MASKS ON, WINDOWS OPEN', '#2ee66b')}
  ${ch('dad', { mood: 'proud', L: [20, 120], R: [380, 120] }, cd, F, S, 'dd')}${MASK(mx - 100, my - 75, 'mk', 1)}${ch('max', { mood: 'happy', L: [40, 200], R: [360, 200] }, cm, F, S, 'mx')}
  <div class="conf"></div><div class="emo er" style="left:560px;top:600px;background:#13994a">NO HOLDING!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.dd'), t, -300, 0); enter(el.querySelector('.mx'), t + .1, 300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 });
    tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), wordT('e1', 'holding'), { rotation: 30 }); sfx(wordT('e1', 'holding'), 'pop', .5);
    pop(el.querySelector('.mk'), t + .3, { y: -200 }); sfx(t + .35, 'squish', .4);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 18 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:48px;display:flex;align-items:center;justify-content:center;z-index:6">A: CHOKING ON WATER</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">B: FROSTBITE</div>`,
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
