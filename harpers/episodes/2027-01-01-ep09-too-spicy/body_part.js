// ---------- Folien-Liste (Folge 9 "Too spicy") ----------
const IMG = { oil: 'ki_oil.jpg', se: 'ki_sensor.jpg', mi: 'ki_milk.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
const MOUTH = (name, cx, s = S, ff = F) => P(name, cx, ff, s, 200, 290);
// Requisiten (Code)
const SAUCE = (x, y, cls = 'sauce', r = 0) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11;transform:rotate(${r}deg)" width="120" height="260" viewBox="0 0 120 260"><rect x="42" y="0" width="36" height="60" rx="8" fill="#111"/><path d="M30 60 H90 L100 110 V240 Q100 256 84 256 H36 Q20 256 20 240 V110Z" fill="#d81e1e" stroke="#111" stroke-width="7"/><rect x="26" y="130" width="68" height="70" rx="8" fill="#fff"/><path d="M60 140 q16 18 0 50 q-16 -32 0 -50z" fill="#ff5a1a"/></svg>`;
const GLASS = (x, y, fill = '#bfe6ff', cls = 'gl', ice = true) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11" width="170" height="230" viewBox="0 0 170 230"><path d="M10 10 H160 L145 220 H25Z" fill="#ffffff55" stroke="#111" stroke-width="7"/><path d="M20 60 H150 L140 214 H30Z" fill="${fill}"/>${ice ? '<rect x="40" y="70" width="42" height="42" rx="8" fill="#fff" opacity=".9" transform="rotate(12 61 91)"/><rect x="90" y="90" width="40" height="40" rx="8" fill="#fff" opacity=".9" transform="rotate(-10 110 110)"/>' : ''}</svg>`;
const TACO = (x, y, cls = 'taco') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11" width="240" height="150" viewBox="0 0 240 150"><path d="M10 140 Q120 -40 230 140Z" fill="#f2b84b" stroke="#111" stroke-width="7"/><path d="M40 112 Q120 10 200 112" stroke="#3ab54a" stroke-width="18" fill="none"/><path d="M58 118 Q120 40 182 118" stroke="#d81e1e" stroke-width="14" fill="none" stroke-dasharray="20 10"/></svg>`;
function flames(box, t, d, x, y, n = 7, cls = 'fl') {
  for (let i = 0; i < n; i++) { const f = document.createElement('div'); f.className = 'abs';
    const w = 40 + rnd() * 40;
    Object.assign(f.style, { left: x + (i - n / 2) * 26 + 'px', top: y + 'px', width: w + 'px', height: w * 1.6 + 'px', borderRadius: '50% 50% 50% 50% / 70% 70% 30% 30%', background: i % 2 ? '#ffd23a' : '#ff5a1a', boxShadow: '0 0 30px #ff5a1a', zIndex: 13, opacity: 0 });
    box.appendChild(f);
    tl.fromTo(f, { opacity: 0, scaleY: .3, y: 0, transformOrigin: '50% 100%' }, { opacity: 1, scaleY: 1.2, y: -30 - rnd() * 40, duration: .18 + rnd() * .12, yoyo: true, repeat: Math.max(1, Math.floor(d / .25)), ease: 'sine.inOut', immediateRender: false }, t + rnd() * .2); }
  sfx(t, 'crackle', .5);
}
function tears(box, t, d, x, y) {
  for (let k = 0; k < Math.max(1, Math.floor(d / .5)); k++) [-55, 55].forEach(dx => { const q = document.createElement('div'); q.className = 'sweat'; box.appendChild(q);
    tl.fromTo(q, { left: x + dx - 17, top: y, opacity: 0, scale: .4 }, { top: y + 160, opacity: 1, scale: 1, duration: .6, ease: 'power1.in', immediateRender: false }, t + k * .5);
    tl.set(q, { opacity: 0 }, t + k * .5 + .6); });
}

// 1 Hook: Max ertränkt seinen Taco in Hot Sauce
{ const cx = 540, [mx, my] = MOUTH('max', cx);
slide(0, 'set red', `<div class="rays"></div>${title("MAX'S TACO:", 'DROWNED IN HOT SAUCE', '#3d7bff')}
  ${ch('max', { mood: 'shock', L: [60, 420], R: [330, 300] }, cx, F, S, 'm1')}${TACO(cx - 260, my - 40)}${SAUCE(cx + 150, my - 330, 'sauce', 150)}
  <div class="fz"></div><div class="dr"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    pop(el.querySelector('.title'), t + .1, { x: -300 }); tl.to(el.querySelector('.sauce'), { rotation: 175, duration: .2, yoyo: true, repeat: 5 }, t + .2);
    dropFall(el.querySelector('.dr'), t + .2, cx - 150, my - 180, my - 30, 5, .2);
    flames(el.querySelector('.fz'), t + 1.2, d - 1.2, mx, my); shake(el.querySelector('.m1'), t + 1.2, 16);
  }, 'cut', false); }

// 2 Hook: Dad bringt den schlechtesten Drink
{ const cx = 560, [hx, hy] = P('dad', cx, F, S, 330, 470);
slide(at('h1', 'Then'), 'set dark', `${title('DAD BRINGS', 'ICE WATER?!', '#ff5a4a')}
  ${ch('dad', { mood: 'shock', L: [20, 60], R: [330, 470] }, cx, F, S, 'd1')}${GLASS(hx - 60, hy - 200, '#bfe6ff', 'gl')}
  <div class="stamp st" style="top:1050px;font-size:140px">WORST DRINK!</div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #5ee0ff)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #5ee0ff)', duration: .6 }, t + d - .7);
    pop(el.querySelector('.gl'), t + .2, { y: -200 }); sfx(t + .3, 'freeze', .4);
    tl.set(el.querySelector('.st'), { opacity: 0 }, t); const w = wordT('h1', 'worst');
    pop(el.querySelector('.st'), w, { scale: 3, rotation: -12 }, .3); shake(el.querySelector('.cam'), w + .1, 26); sfx(w + .1, 'boom', .6);
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL'); }

// 3 Freitag 13 Uhr: Max probiert Dads neue Sauce
{ const cx = 520, [mx, my] = MOUTH('max', cx);
slide(at('a1'), 'set warm', `${title('FRIDAY', '1:00 PM', '#3d7bff')}
  ${ch('max', { mood: 'happy', L: [60, 420], R: [330, 330] }, cx, F, S, 'm1')}${TACO(cx - 250, my + 20)}${SAUCE(cx + 200, my - 120, 'sauce', 0)}
  <div class="abs tg" style="left:${cx + 330}px;top:${my - 200}px;padding:8px 22px;border-radius:16px;background:#d81e1e;color:#fff;font-size:44px;z-index:12;transform:rotate(8deg)">DAD'S NEW SAUCE</div>
  <div class="abs cnt" style="left:80px;top:1240px;padding:10px 30px;border-radius:30px;background:#111c;border:6px solid #ff5a1a;font-size:80px;color:#fff;z-index:12">0 DROPS</div><div class="dr"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.m1'), t, -500, 0);
    tl.set([el.querySelector('.tg'), el.querySelector('.cnt')], { opacity: 0 }, t); pop(el.querySelector('.tg'), t + .5, { scale: 0 });
    tl.to(el.querySelector('.sauce'), { rotation: -130, x: -160, y: -40, duration: .35 }, t + .8);
    pop(el.querySelector('.cnt'), t + .9, { x: -200 }); counter(el.querySelector('.cnt'), t + 1, 0, 12, Math.max(.8, d - 1.2), v => Math.round(v) + ' DROPS');
    dropFall(el.querySelector('.dr'), t + 1.1, cx - 110, my - 40, my + 40, Math.max(2, Math.floor((d - 1.2) / .25)), .25);
  }, 'slideL'); }

// 4 "My mouth is on fire!"
{ const cx = 560, [mx, my] = MOUTH('max', cx);
slide(at('a2'), 'set red', `${title('MY MOUTH', 'IS ON FIRE!', '#3d7bff')}
  ${ch('max', { mood: 'shock', L: [40, 120], R: [360, 120] }, cx, F, S, 'm1')}
  <div class="bubble b1" style="left:40px;top:560px;font-size:64px">WATER! WATER!</div><div class="fz"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.m1'), t + .05, 24); flash(t, '#ff5a1a');
    flames(el.querySelector('.fz'), t + .1, d, mx, my + 10, 9); pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Augen tränen, Gesicht rot -> "Max": Panik, Dad holt Eiswasser in 3 s -> a3: Dads Fix (Regel 9, nur Titelwechsel)
{ const cm = 330, cd = 790, [ex, ey] = P('max', cm, F, S, 200, 214), [hx, hy] = P('dad', cd, F, S, 330, 470);
slide(at('a2b'), 'set', `<div class="abs redface" style="left:${ex - 110}px;top:${ey - 150}px;width:220px;height:240px;border-radius:50%;background:#ff2a3d;opacity:0;z-index:12;mix-blend-mode:multiply"></div>
  ${title('EYES WATER,', 'FACE TURNS RED', '#3d7bff')}<div class="w2">${title('MAX: PANIC', 'DAD: 3 SECONDS', '#ff5a4a')}</div>
  ${ch('max', { mood: 'worried', L: [40, 300], R: [360, 300] }, cm, F, S, 'm1')}
  ${ch('dad', { mood: 'worried', L: [20, 400], R: [330, 470] }, cd, F, S, 'd1')}${GLASS(hx - 60, hy - 200, '#bfe6ff', 'gl')}
  ${meter('PANIC', 40, 1180, 'mp')}<div class="abs tmr" style="left:700px;top:560px;padding:10px 34px;border-radius:30px;background:#08102acc;border:6px solid #5ee0ff;font-size:90px;color:#fff;z-index:12">3 S</div>
  <div class="tr"></div><div class="w3">${title("DAD'S FIX:", 'ICE WATER!', '#ff5a4a')}</div>
  <div class="bubble b3" style="left:420px;top:600px;font-size:52px;--tx:380px">PUT THE FIRE OUT!</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); tears(el.querySelector('.tr'), t + .2, d, ex, ey + 20); sfx(t + .3, 'drip', .4);
    tl.to(el.querySelector('.redface'), { opacity: .55, duration: .8 }, wordT('a2b', 'face'));
    tl.set([el.querySelector('.d1'), el.querySelector('.gl'), el.querySelector('.mp'), el.querySelector('.tmr')], { opacity: 0 }, t);
    const a = wordT('a2b', 'Max'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.mp'), { opacity: 1 }, a); pop(el.querySelector('.mp'), a, { x: -200 }); meterTo(el.querySelector('.mp'), a + .1, 10, 95, .7); heartbeat(el.querySelector('.m1'), a, .9, .3);
    const b = wordT('a2b', 'and'); tl.set([el.querySelector('.d1'), el.querySelector('.gl')], { opacity: 1 }, b); enter(el.querySelector('.d1'), b, 400, 0); pop(el.querySelector('.gl'), b + .2, { x: 300 });
    tl.set(el.querySelector('.tmr'), { opacity: 1 }, b); pop(el.querySelector('.tmr'), b, { scale: 0 }); counter(el.querySelector('.tmr'), b + .1, 3, 0, 1.2, v => Math.ceil(v) + ' S'); sfx(b + .2, 'tick', .4); sfx(b + .6, 'tick', .4); sfx(b + 1, 'tick', .4);
    const w3 = el.querySelector('.w3 .title'); tl.set([w3, el.querySelector('.b3')], { opacity: 0 }, t);
    const c = at('a3'); tl.to([w2, el.querySelector('.mp'), el.querySelector('.tmr')], { opacity: 0, duration: .15 }, c);
    tl.set(w3, { opacity: 1 }, c); pop(w3, c, { x: -300 }, .3); pop(el.querySelector('.b3'), c + .15);
    tl.to(el.querySelector('.gl'), { x: -260, y: -60, rotation: -20, duration: .4 }, c + .4); sfx(c + .5, 'whoosh', .5);
  }, 'slideL'); }

// 6 WAIT! -> "The": Capsaicin ist ein Öl
{ const cx = 720;
slide(at('a4'), 'set grey', `${ch('dad', { mood: 'proud', L: [20, 60], R: [330, 470] }, cx, F, S, 'd1')}${ch('max', { mood: 'worried' }, 260, F, S, 'm1')}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WAIT!</div><div class="w2">${title('THE HEAT:', 'CAPSAICIN = OIL', '#ff2a3d')}</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.m1')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const w2 = el.querySelector('.w2 .title') || el.querySelector(':scope > .title'); tl.set(w2, { opacity: 0 }, t);
    const a = wordT('a4', 'The'); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -200 });
  }, 'cut'); }

// 7 KI: Öl schwimmt auf Wasser
slide(at('a4', 'Water'), 'inside', `${inside(IMG.oil, `<g class="og"></g>`)}
  ${title('WATER + OIL', "DON'T MIX", '#ff8a1a')}
  ${label('CHILI OIL', 60, 1240, 480, 630, 'lo')}${label('WATER', 640, 1420, 600, 1150, 'lw')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff8a1a', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, filter: 'blur(8px)' }, { scale: 1.04, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    tl.to(el.querySelector('.kibg'), { x: 14, duration: .25, yoyo: true, repeat: Math.floor(d / .25), ease: 'sine.inOut' }, t + 1);
    popLabel(el, 'lo', t + .4); popLabel(el, 'lw', t + .7); sfx(t + .3, 'bubble', .6); sfx(t + 1, 'gulp', .4); depth(el, t, d);
  }, 'wipe', false);

// 8 "Let's zoom in" – Dr. Liam schrumpft in Max' Mund
{ const cx = 760, s = 1, [nx, ny] = MOUTH('max', cx, s);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('max', { mood: 'shock' }, cx, F, s, 'm1')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #ff8a1a', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 9 KI: Capsaicin dockt an TRPV1 (109 °F) -> "So": Gehirn denkt Feuer
slide(at('b2'), 'inside', `${inside(IMG.se, `<g class="cg"></g>`)}
  ${title('CAPSAICIN', 'LOCKS ONTO TRPV1', '#ff8a1a')}<div class="w2">${title('BRAIN THINKS:', 'FIRE!', '#ff2a3d')}</div>
  ${label('HEAT SENSOR', 40, 760, 306, 600, 'ls')}${label('NERVE', 640, 1420, 698, 1250, 'ln')}
  <div class="abs th1" style="left:800px;top:620px;padding:10px 26px;border-radius:24px;background:#111c;border:6px solid #ff2a3d;font-size:72px;color:#fff;z-index:12">70°F</div>
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'ls', t + .5); popLabel(el, 'ln', t + .8); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const g = el.querySelector('.cg');
    [[306, 600], [504, 600], [698, 600], [900, 600], [112, 600]].forEach(([x, y], i) => {
      g.insertAdjacentHTML('beforeend', `<g><circle cx="${x}" cy="${y - 300}" r="22" fill="#ff8a1a" stroke="#fff" stroke-width="6"/><path d="M${x - 14} ${y - 300} h28 M${x} ${y - 314} v28" stroke="#fff" stroke-width="5"/></g>`);
      tl.fromTo(g.lastElementChild, { y: 0, opacity: 0 }, { y: 290, opacity: 1, duration: .5, ease: 'power2.in', immediateRender: false }, t + .5 + i * .2); sfx(t + 1 + i * .2, 'pop', .4); });
    const w = wordT('b2', 'fires'); tl.set(el.querySelector('.th1'), { opacity: 0 }, t); pop(el.querySelector('.th1'), wordT('b2', 'a'), { scale: 0 });
    counter(el.querySelector('.th1'), wordT('b2', 'a') + .2, 70, 109, Math.max(.6, w - wordT('b2', 'a')), v => Math.round(v) + '°F'); sfx(w, 'rise', .5);
    const a = wordT('b2', 'So'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.fromTo(el.querySelector('.kibg'), { filter: 'brightness(1) saturate(1) blur(0px)' }, { filter: 'brightness(1.3) saturate(1.8) blur(0px)', duration: .3, yoyo: true, repeat: 5, immediateRender: false }, a);
    shake(el.querySelector('.kibg'), a + .1, 10); for (let k = 0; k < 4; k++) sfx(a + .1 + k * .3, 'zap', .4); depth(el, t, d);
  }, 'wipe', false);

// 10 KI: Nichts verbrannt -> "it's": Fehlalarm
slide(at('b3'), 'inside', `${inside(IMG.se, '')}
  ${title('NOTHING', 'IS BURNED', '#2ee66b', '#111')}<div class="w2">${title("IT'S A", 'FALSE ALARM', '#ffd23a', '#111')}</div>
  <div class="abs al" style="left:390px;top:640px;width:300px;height:300px;border-radius:50%;background:radial-gradient(#ff2a3d,#a3101a);border:12px solid #fff;z-index:12;opacity:0"></div>
  <div class="abs ok" style="left:430px;top:1260px;padding:10px 34px;border-radius:26px;background:#2ee66b;color:#111;font-size:62px;z-index:12">TONGUE: FINE</div><div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); tl.fromTo(el.querySelector('.kibg'), { scale: 1.05, filter: 'grayscale(0)' }, { scale: 1.12, filter: 'grayscale(.3)', duration: d, ease: 'none', immediateRender: false }, t);
    tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), wordT('b3', 'His'), { y: 100 }); sfx(wordT('b3', 'His') + .1, 'ding', .5);
    const a = wordT('b3', "it's"); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.al'), { opacity: 1, scale: 1.15, duration: .2, yoyo: true, repeat: Math.max(1, Math.floor((d - (a - t)) / .2)) }, a);
    for (let k = 0; k < 3; k++) sfx(a + .1 + k * .4, 'tick', .5); depth(el, t, d);
  }, 'cut', false);

// 11 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'WHAT SHOULD HE DRINK?', '#ffcf2e', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:80px;top:600px;font-size:58px">SO WHAT NOW?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 12 Schritt 1: kalte Milch
{ const cx = 520, [hx, hy] = P('max', cx, F, S, 330, 330);
slide(at('c2'), 'set', `${title('STEP 1', 'A GLASS OF COLD MILK', '#2ee66b')}
  ${ch('max', { mood: 'worried', L: [60, 420], R: [330, 330] }, cx, F, S, 'm1')}${GLASS(hx - 60, hy - 180, '#fbfaf2', 'gl', false)}
  ${meter('BURN', 60, 1300, 'mp', 90, '#ff5a1a')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.gl'), t + .3, { y: 300 }); sfx(t + .4, 'pop', .5);
    tl.to(el.querySelector('.gl'), { x: -120, y: -140, rotation: -40, duration: .4 }, t + .9); sfx(t + 1.2, 'gulp', .6); sfx(t + 1.6, 'gulp', .5);
    pop(el.querySelector('.mp'), t + .5); meterTo(el.querySelector('.mp'), t + 1.2, 90, 40, Math.max(.6, d - 1.4));
  }, 'slideU', false); }

// 13 KI: Casein greift Capsaicin
slide(at('c2', 'protein'), 'inside', `${inside(IMG.mi, '')}
  ${title('CASEIN', 'GRABS CAPSAICIN', '#fbfaf2', '#111')}
  ${label('CASEIN', 40, 1250, 330, 800, 'lc')}${label('CAPSAICIN', 640, 1420, 742, 900, 'lk')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#fff', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, rotation: -3, filter: 'blur(8px)' }, { scale: 1.04, rotation: 2, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'lc', t + .5); popLabel(el, 'lk', t + .8); sfx(t + .6, 'squish', .5); sfx(t + 1.1, 'bubble', .5);
    tl.to(el.querySelector('.kibg'), { y: 260, duration: Math.max(1, d - 1.3), ease: 'power1.in' }, t + 1.3); sfx(t + 1.4, 'whoosh', .5); depth(el, t, d);
  }, 'wipe', false);

// 14 Schritt 2: Brot oder Reis
slide(at('c3'), 'set', `${title('STEP 2', 'BREAD OR RICE', '#2ee66b')}
  <svg class="abs br" style="left:120px;top:760px;z-index:8" width="360" height="340" viewBox="0 0 360 340"><path d="M30 120 Q30 20 180 20 Q330 20 330 120 V320 H30Z" fill="#e8b46a" stroke="#8a5a20" stroke-width="12"/><path d="M60 130 Q60 60 180 60 Q300 60 300 130 V290 H60Z" fill="#fbe7bf"/></svg>
  <svg class="abs rc" style="left:600px;top:820px;z-index:8" width="380" height="280" viewBox="0 0 380 280"><path d="M20 110 H360 Q350 270 190 270 Q30 270 20 110Z" fill="#3d7bff" stroke="#111" stroke-width="10"/><ellipse cx="190" cy="110" rx="170" ry="40" fill="#fff"/>${[...Array(18)].map((_, i) => `<ellipse cx="${60 + (i % 9) * 32}" cy="${92 + Math.floor(i / 9) * 22}" rx="12" ry="6" fill="#eee" stroke="#ccc" stroke-width="2"/>`).join('')}</svg>
  <div class="oilb"></div><div class="abs sk" style="left:330px;top:1200px;padding:10px 34px;border-radius:26px;background:#ff8a1a;color:#111;font-size:62px;z-index:12">SOAKS UP OIL</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.br'), t + .2, { x: -400 }); pop(el.querySelector('.rc'), t + .4, { x: 400 }); sfx(t + .3, 'whoosh', .5);
    const b = el.querySelector('.oilb');
    for (let i = 0; i < 10; i++) { const o = document.createElement('div'); o.className = 'abs';
      Object.assign(o.style, { left: 200 + rnd() * 680 + 'px', top: 640 + rnd() * 80 + 'px', width: '34px', height: '34px', borderRadius: '50%', background: '#ff8a1a', border: '4px solid #fff', zIndex: 9 }); b.appendChild(o);
      tl.fromTo(o, { opacity: 1, y: 0, scale: 1 }, { y: 260, scale: 0, duration: .7, ease: 'power2.in', immediateRender: false }, t + .8 + i * .1); }
    sfx(t + 1.2, 'squish', .5); tl.set(el.querySelector('.sk'), { opacity: 0 }, t); pop(el.querySelector('.sk'), t + 1.1, { y: 100 });
  }, 'slideU', false);

// 15 Schritt 3: 10 Minuten warten
slide(at('c4'), 'set blur', `${title('STEP 3', 'WAIT 10 MINUTES', '#2ee66b')}
  <div class="abs clk" style="left:390px;top:640px;width:300px;height:300px;border-radius:50%;background:#fff;border:14px solid #111;z-index:10"><div class="hand" style="position:absolute;left:142px;top:30px;width:16px;height:120px;background:#111;border-radius:8px;transform-origin:50% 100%"></div></div>
  <div class="abs mn" style="left:400px;top:1000px;font-size:90px;color:#fff;-webkit-text-stroke:5px #111;z-index:12">0 MIN</div>
  ${meter('BURN', 60, 1180, 'mp', 40, '#ff5a1a')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); tl.set(el.querySelector('.clk'), { opacity: 0 }, t); pop(el.querySelector('.clk'), t + .2, { scale: 0 });
    tl.to(el.querySelector('.hand'), { rotation: 360 * 2, duration: Math.max(1, d - .4), ease: 'none' }, t + .4);
    counter(el.querySelector('.mn'), t + .4, 0, 10, Math.max(1, d - .6), v => Math.round(v) + ' MIN');
    for (let k = 0; k < 4; k++) sfx(t + .5 + k * .6, 'tick', .4);
    tl.set(el.querySelector('.mp'), { opacity: 0 }, t); pop(el.querySelector('.mp'), t + .3); meterTo(el.querySelector('.mp'), t + .6, 40, 0, Math.max(1, d - .8));
  }, 'cut', false);

// 16 Feuer geht aus -> "But": Augen tränen noch
{ const cm = 540, [ex, ey] = P('max', cm, F, S, 200, 214);
slide(at('c5'), 'set', `${title('THE FIRE', 'IS GOING OUT', '#2ee66b')}<div class="w2">${title('BUT HIS EYES', 'STILL WATER', '#3d7bff')}</div>
  ${ch('max', { mood: 'happy', L: [60, 640], R: [340, 640] }, cm, F, S, 'm1')}<div class="tr"></div>
  <div class="abs ok" style="left:760px;top:700px;font-size:140px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), t + .3, { scale: 0 }); sfx(t + .35, 'ding', .5);
    const a = wordT('c5', 'But'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.ok'), { opacity: 0, duration: .2 }, a); tears(el.querySelector('.tr'), a + .1, d - (a - t), ex, ey + 20);
  }, 'slideL'); }

// 17 Max will die Augen reiben -> "Lots" -> "But" -> "Wash" (Regel 9: gleiches Bild, nur Titel)
{ const cm = 540;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MAX'S PLAN:", 'RUB MY EYES!', '#3d7bff')}
  ${ch('max', { mood: 'pain', L: [130, 220], R: [270, 220] }, cm, F, S, 'm1')}
  <div class="w2">${title('LOTS OF PEOPLE', 'DO THAT', '#111')}</div><div class="w3">${title('SAUCE ON FINGERS', '= MORE BURN', '#ff2a3d')}</div>
  <div class="w4">${title('WASH HANDS', 'WITH SOAP FIRST', '#2ee66b')}</div>
  <div class="bubble b1" style="left:80px;top:560px;font-size:56px">LET ME RUB THEM!</div><div class="sp"></div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title'), w4 = el.querySelector('.w4 .title');
    const xs = [el.querySelector('.x1'), el.querySelector('.x2')];
    tl.set(xs, { scaleX: 0 }, t); tl.set([w2, w3, w4], { opacity: 0 }, t);
    enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 }); shake(el.querySelector('.m1'), t + .6, 10);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m); tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(el.querySelector('.m1'), { filter: 'grayscale(0) brightness(1)' }, { filter: 'grayscale(1) brightness(.6)', duration: .3, immediateRender: false }, m + .3);
    tl.fromTo(xs[0], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(xs[1], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
    const b = wordT('d2', 'But'); tl.to(w2, { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3); sfx(b + .1, 'zap', .5);
    const w = wordT('d2', 'Wash'); tl.to([w3].concat(xs), { opacity: 0, duration: .15 }, w); tl.to(el.querySelector('.redov'), { opacity: 0, duration: .3 }, w);
    tl.set(w4, { opacity: 1 }, w); pop(w4, w, { y: -150 }, .3);
    tl.to(el.querySelector('.m1'), { filter: 'grayscale(0) brightness(1)', duration: .3 }, w);
    const sp = el.querySelector('.sp');
    for (let i = 0; i < 16; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 30 + rnd() * 50;
      Object.assign(q.style, { left: 320 + rnd() * 440 + 'px', top: 1000 + rnd() * 300 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', border: '5px solid #fff', background: '#bfe6ff88', zIndex: 13, opacity: 0 }); sp.appendChild(q);
      tl.fromTo(q, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, y: -80 - rnd() * 120, duration: .6, ease: 'back.out(2)', immediateRender: false }, w + .1 + rnd() * .6); }
    sfx(w + .2, 'bubble', .6); sfx(w + .6, 'bubble', .5);
  }, 'slideL', false); }

// 18 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 19 Schritt 4: 911
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO CALL 911', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['TROUBLE BREATHING', 'CHEST PAIN', "VOMITING WON'T STOP"].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:50px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6;background:#ff2a3d;color:#fff">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    const ts = [wordT('d4', 'trouble'), wordT('d4', 'chest'), wordT('d4', 'vomiting')];
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), ts[i], { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#fff', duration: .2, yoyo: true, repeat: 3 }, ts[i] + .3); });
    sfx(wordT('d4', 'Call') + .1, 'ding', .5);
  }, 'slideU', false);

// 20 Geschafft: Milch zuerst, weniger Sauce
{ const cx = 440, [hx, hy] = P('max', cx, F, S, 330, 330);
slide(at('e1'), 'set', `${title('PHEW!', 'MILK FIRST, LESS SAUCE', '#2ee66b')}
  ${ch('max', { mood: 'proud', L: [20, 120], R: [330, 330] }, cx, F, S, 'm1')}${GLASS(hx - 60, hy - 180, '#fbfaf2', 'gl', false)}
  <div class="conf"></div><div class="emo er" style="left:620px;top:600px;background:#13994a">FIRE OUT!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.m1'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 }); tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    pop(el.querySelector('.gl'), t + .2, { y: 200 });
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 21 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">A: SUNBURN</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">B: BEE STING</div>`,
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
