// ---------- Folien-Liste (Folge 7 "Bitten tongue") ----------
const IMG = { tg: 'ki_tongue.jpg', hl: 'ki_heal.jpg', dr: 'ki_drops.jpg', ice: 'ki_ice.jpg', st: 'ki_salt.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// Mund einer Figur (Bildschirm-Koordinaten)
const MOUTH = (name, cx, s, ff = F) => P(name, cx, ff, s, 200, 292);
// Blutstropfen am Mund, fallen nach unten
function drips(el, box, t, x, y, n = 5, gap = .35) {
  for (let i = 0; i < n; i++) { const q = document.createElement('div'); q.className = 'abs';
    Object.assign(q.style, { left: x - 12 + (i % 2 ? 14 : -10) + 'px', top: y + 'px', width: '24px', height: '34px', borderRadius: '50% 50% 50% 50% / 60% 60% 40% 40%', background: '#d0101e', border: '3px solid #600008', zIndex: 12 });
    box.appendChild(q); tl.fromTo(q, { y: 0, opacity: 0, scale: .4 }, { y: 260, opacity: 1, scale: 1, duration: .9, ease: 'power2.in', immediateRender: false }, t + i * gap);
    tl.to(q, { opacity: 0, duration: .2 }, t + i * gap + .9); sfx(t + i * gap + .85, 'drip', .4); }
}
// Chips-Schale (Code)
const CHIPS = (x, y, cls = 'chips') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:10" width="240" height="150" viewBox="0 0 240 150"><path d="M10 50 Q120 170 230 50Z" fill="#3d7bff" stroke="#111" stroke-width="8"/>${[30, 70, 110, 150, 190].map((cx, i) => `<ellipse cx="${cx + 10}" cy="${40 - (i % 2) * 14}" rx="34" ry="22" fill="#f2c94c" stroke="#b08830" stroke-width="5" transform="rotate(${i * 25 - 40} ${cx + 10} 40)"/>`).join('')}</svg>`;
// Sandwich (Code)
const SANDW = (x, y, cls = 'sw') => `<svg class="abs ${cls}" style="left:${x - 90}px;top:${y - 60}px;z-index:11" width="180" height="120" viewBox="0 0 180 120"><path d="M10 40 Q90 0 170 40 L170 60 L10 60Z" fill="#e8b468" stroke="#8a5a20" stroke-width="6"/><rect x="6" y="58" width="168" height="16" fill="#5ac04a"/><rect x="10" y="72" width="160" height="14" fill="#e85a4a"/><path d="M10 86 L170 86 L170 106 Q90 120 10 106Z" fill="#e8b468" stroke="#8a5a20" stroke-width="6"/></svg>`;

// 1 Hook: Max beisst sich auf die Zunge
{ const cx = 560, s = 1.05, FF = 1460, [mx, my] = MOUTH('max', cx, s, FF);
slide(0, 'set red', `<div class="rays"></div>${title('MAX BITES', 'HIS TONGUE!', '#ff2a3d')}
  ${ch('max', { mood: 'pain', L: [150, 300], R: [360, 380] }, cx, FF, s, 'm1')}<div class="dr"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.m1'), t + .2, 16); sfx(t + .15, 'slice', .7);
    drips(el, el.querySelector('.dr'), t + .4, mx, my + 20, 6, .4);
    pop(el.querySelector('.title'), t + .1, { x: -300 });
  }, 'cut', false); }

// 2 Hook: dann gibt Mom ihm den schlimmsten Snack
{ const cx = 540, [hx, hy] = P('mom', cx, F, .95, 360, 300);
slide(at('h1', 'Then'), 'set dark', `${title('THEN MOM HANDS HIM', 'THE WORST SNACK', '#b07bff')}
  ${ch('mom', { mood: 'happy', L: [70, 640], R: [360, 300] }, cx, F, .95, 'o1')}${CHIPS(hx - 120, hy - 90)}<div class="qs"></div>`,
  (el, t, d) => {
    const dd = el.querySelector('.o1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #b07bff)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #b07bff)', duration: .6 }, t + d - .7);
    tl.set(el.querySelector('.chips'), { opacity: 0 }, t); pop(el.querySelector('.chips'), t + .4, { y: -200, rotation: -30 }); sfx(t + .5, 'crackle', .5);
    const qs = el.querySelector('.qs');
    [[120, 760, -20], [880, 720, 18]].forEach(([x, y, r], i) => { const q = document.createElement('div'); q.className = 'abs'; q.textContent = '?';
      Object.assign(q.style, { left: x + 'px', top: y + 'px', fontSize: '200px', color: '#b07bff', webkitTextStroke: '6px #111', zIndex: 14 }); qs.appendChild(q);
      tl.set(q, { opacity: 0 }, t); pop(q, t + .3 + i * .25, { rotation: r * 3 }); });
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL'); }

// 3 Samstag Mittag: Max schlingt ein Sandwich
{ const cx = 540, [mx, my] = MOUTH('max', cx, S);
slide(at('a1'), 'set', `${title('SATURDAY', '12:00 PM', '#3d7bff')}
  ${ch('max', { mood: 'happy', L: [150, 300], R: [330, 330] }, cx, F, S, 'm1')}${SANDW(mx, my + 20)}
  <div class="abs ch" style="left:${mx + 120}px;top:${my - 120}px;font-size:70px;color:#fff;-webkit-text-stroke:5px #111;z-index:12">CHOMP!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.m1'), t, -500, 0); sfx(t + .2, 'step', .5);
    tl.set(el.querySelector('.ch'), { opacity: 0 }, t);
    for (let i = 0; i < 3; i++) { pop(el.querySelector('.ch'), t + .7 + i * .6, { scale: .3 }); sfx(t + .7 + i * .6, 'gulp', .5); }
    tl.to(el.querySelector('.sw'), { y: -14, duration: .15, yoyo: true, repeat: Math.floor(d / .15) }, t + .5);
  }, 'slideL'); }

// 4 "Ow! I bit my tongue!"
{ const cx = 600, [mx, my] = MOUTH('max', cx, S);
slide(at('a2'), 'set red', `${title('OW!', 'BIT MY TONGUE!', '#ff2a3d')}
  ${ch('max', { mood: 'shock', L: [170, 300], R: [370, 120] }, cx, F, S, 'm1')}
  <div class="bubble b1" style="left:40px;top:580px">OW!!</div><div class="dr"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.m1'), t + .05, 30); flash(t, '#ff2a3d');
    drips(el, el.querySelector('.dr'), t + .2, mx, my + 20, 4, .3); pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Mund voll Rot -> Titelwechsel bei "Max": Angst + Dad mit Autoschluessel
{ const cm = 330, cd = 800, [mx, my] = MOUTH('max', cm, S), [hx, hy] = P('dad', cd, F, S, 40, 200), [kx, ky] = P('dad', cd, F, S, 380, 60);
slide(at('a2b'), 'set', `${title('HIS MOUTH', 'FILLS WITH RED', '#ff2a3d')}<div class="w2">${title('MAX: SCARED', 'DAD: CAR KEYS!', '#ff5a4a')}</div>
  ${ch('max', { mood: 'worried', L: [170, 300], R: [360, 700] }, cm, F, S, 'm1')}
  ${ch('dad', { mood: 'shock', L: [20, 60], R: [380, 60] }, cd, F, S, 'd1')}
  <div class="abs ky" style="left:${kx - 40}px;top:${ky - 90}px;font-size:90px;z-index:12;color:#ffd23a;-webkit-text-stroke:4px #111">&#128273;</div>
  ${meter('PANIC', 600, 1180, 'mp')}<div class="dr"></div><div class="fx"></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); drips(el, el.querySelector('.dr'), t + .2, mx, my + 20, 4, .4);
    tl.set([el.querySelector('.d1'), el.querySelector('.mp'), el.querySelector('.ky')], { opacity: 0 }, t);
    const a = wordT('a2b', 'Max'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.d1'), { opacity: 1 }, a); enter(el.querySelector('.d1'), a, 400, 0); heartbeat(el.querySelector('.m1'), a, .9, .3);
    pop(el.querySelector('.ky'), a + .4, { scale: 0, rotation: 90 }); tl.to(el.querySelector('.ky'), { rotation: 20, duration: .08, yoyo: true, repeat: 9 }, a + .8); sfx(a + .8, 'ding', .3);
    tl.set(el.querySelector('.mp'), { opacity: 1 }, a + .2); pop(el.querySelector('.mp'), a + .2, { x: 200 }); meterTo(el.querySelector('.mp'), a + .3, 10, 100, .7);
    sweat(el.querySelector('.fx'), a + .3, hx, hy, 3, .35);
  }, 'slideL'); }

// 6 Dad: ins Krankenhaus!
{ const cx = 720, [kx, ky] = P('dad', cx, F, S, 380, 80);
const DAD6 = `${ch('dad', { mood: 'shock', L: [20, 330], R: [380, 80] }, cx, F, S, 'd1')}<div class="abs ky" style="left:${kx - 40}px;top:${ky - 90}px;font-size:90px;z-index:12">&#128273;</div>${ch('max', { mood: 'worried' }, 250, F, .9, 'm1')}`;
slide(at('a3'), 'set red', `${title("DAD'S PLAN:", 'HOSPITAL, NOW!', '#ff2a3d')}${DAD6}
  <div class="bubble b1" style="left:300px;top:560px;font-size:56px;--tx:380px">SO MUCH BLOOD!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15); shake(el.querySelector('.d1'), t + .2, 14);
    tl.to(el.querySelector('.ky'), { rotation: 25, duration: .1, yoyo: true, repeat: Math.floor(d / .1) }, t + .3); sfx(t + .3, 'ding', .3); sfx(t + 1, 'ding', .3);
  }, 'slideU');

// 7 WAIT!
slide(at('a4'), 'set grey', `${DAD6}${title('IT LOOKS WAY WORSE', 'THAN IT IS', '#2ee66b')}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WAIT!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.m1'), el.querySelector('.ky')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const a = wordT('a4', 'It'); tl.set(el.querySelector('.title'), { opacity: 0 }, t); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); pop(el.querySelector('.title'), a, { y: -200 });
  }, 'cut'); }

// 8 KI: ein paar Tropfen im Wasser sehen nach viel aus (Titelwechsel bei "Spit")
slide(at('a4', 'Spit'), 'inside', `${inside(IMG.dr, `<g class="dd"></g>`)}
  ${title('SPIT + A FEW DROPS', '= LOOKS LIKE A LOT', '#ff2a3d')}
  <div class="abs cnt" style="left:90px;top:1150px;padding:10px 34px;border-radius:30px;background:#08102acc;border:6px solid #ff5a5a;font-size:90px;color:#fff;z-index:12">0 DROPS</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); const a = t;
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.15, filter: 'blur(8px)' }, { scale: 1.02, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    const g = el.querySelector('.dd');
    for (let i = 0; i < 3; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="${510 + i * 30}" cy="420" r="18" fill="#c01020"/>`);
      tl.fromTo(g.lastElementChild, { y: 0, opacity: 0 }, { y: 440, opacity: 1, duration: .5, ease: 'power2.in', immediateRender: false }, a + .1 + i * .35);
      tl.to(g.lastElementChild, { opacity: 0, scale: 4, svgOrigin: `${510 + i * 30} 860`, duration: .5 }, a + .6 + i * .35); sfx(a + .6 + i * .35, 'drip', .5); }
    tl.set(el.querySelector('.cnt'), { opacity: 0 }, t); pop(el.querySelector('.cnt'), a + .1, { scale: 0 });
    counter(el.querySelector('.cnt'), a + .2, 0, 3, 1, v => Math.round(v) + ' DROPS');
    tl.fromTo(el.querySelector('.kibg'), { filter: 'saturate(1) hue-rotate(0deg)' }, { filter: 'saturate(1.6) hue-rotate(-8deg)', duration: 1.2, immediateRender: false }, a + .8);
  }, 'wipe', false);

// 9 "Let's zoom in" – Dr. Liam schrumpft in den Mund
{ const cx = 760, s = 1, [nx, ny] = MOUTH('max', cx, s);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('max', { mood: 'worried', L: [170, 300] }, cx, F, s, 'm1')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 10 KI: Zunge = 8 Muskeln + viele Gefaesse (Titelwechsel bei "That's")
slide(at('b2'), 'inside', `${inside(IMG.tg, `<g class="bf"></g>`)}
  ${title('YOUR TONGUE:', '8 MUSCLES', '#ff5a7a')}<div class="w2">${title('PACKED WITH VESSELS', '= LOTS OF BLOOD', '#ff2a3d')}</div>
  ${label('MUSCLE', 640, 560, 760, 820, 'lmu')}${label('BLOOD VESSELS', 40, 1300, 300, 1050, 'lve')}${label('CUT', 760, 1180, 540, 700, 'lcu')}
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'lmu', t + .4); popLabel(el, 'lve', t + .7); popLabel(el, 'lcu', t + 1); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const a = wordT('b2', "That's"); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const g = el.querySelector('.bf');
    [900, 1050, 1200].forEach((y, k) => { for (let i = 0; i < 4; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="100" cy="${y}" r="16" fill="#ff3a4a" stroke="#7a0010" stroke-width="5"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, opacity: 1 }, { x: 880, opacity: 1, duration: .9, repeat: Math.max(1, Math.floor((d - (a - t)) / .9)), ease: 'none', immediateRender: false }, a + i * .22 + k * .1); } });
    sfx(a + .1, 'bubble', .6); sfx(a + .7, 'heartbeat', .5); depth(el, t, d);
  }, 'wipe', false);

// 11 KI: Spucke mit Histatin hilft heilen (Titelwechsel bei "It")
slide(at('b3'), 'inside', `${inside(IMG.hl, `<g class="hc"></g>`)}
  ${title('GOOD NEWS:', 'SPIT HELPS HEAL', '#2ee66b')}<div class="w2">${title('HISTATIN HELPS', 'CELLS CLOSE THE CUT', '#2ee66b')}</div>
  ${label('SPIT', 700, 520, 640, 680, 'lsp')}${label('NEW CELLS', 40, 1250, 440, 920, 'lnc')}<div class="zoomtag">X500</div>
  <div class="abs dy" style="left:250px;top:1090px;padding:10px 30px;border-radius:26px;background:#13994a;color:#fff;font-size:56px;z-index:12">HEALS IN A FEW DAYS</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); popLabel(el, 'lsp', t + .4); popLabel(el, 'lnc', t + .7);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.1 }, { scale: 1.02, duration: d, ease: 'none', immediateRender: false }, t); sfx(t + .3, 'bubble', .5);
    const a = wordT('b3', 'It'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const g = el.querySelector('.hc');
    [[360, 1], [720, -1]].forEach(([x0, dir]) => { for (let i = 0; i < 3; i++) { g.insertAdjacentHTML('beforeend', `<ellipse cx="${x0}" cy="${900 + i * 14}" rx="36" ry="24" fill="#ffd0d8" stroke="#2ee66b" stroke-width="6"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, opacity: 0 }, { x: dir * (110 - i * 20), opacity: 1, duration: 1.4, ease: 'power1.inOut', immediateRender: false }, a + .2 + i * .25); } });
    sfx(a + .3, 'sparkle', .5); tl.set(el.querySelector('.dy'), { opacity: 0 }, t);
    const w = wordT('b3', 'so'); pop(el.querySelector('.dy'), w, { y: 100 }); sfx(w + .1, 'ding', .5); depth(el, t, d);
  }, 'cut', false);

// 12 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'WHAT DO WE DO?', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:100px;top:600px;font-size:58px">SO WHAT DO WE DO?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 13 Schritt 1: aufsetzen, nach vorne lehnen, ausspucken
{ const cx = 480, [mx, my] = MOUTH('max', cx, S);
slide(at('c2'), 'set', `${title('STEP 1', 'LEAN FORWARD + SPIT', '#2ee66b')}
  ${ch('max', { mood: 'worried', L: [60, 640], R: [340, 640] }, cx, F, S, 'm1')}
  <div class="abs bowl" style="left:${mx + 60}px;top:${my + 300}px;width:220px;height:110px;border-radius:0 0 110px 110px;background:#f0f4f8;border:8px solid #8a98a6;z-index:10"></div>
  <svg class="abs arw" style="left:${mx + 120}px;top:${my - 140}px;z-index:11" width="200" height="200" viewBox="0 0 200 200"><path d="M20 30 Q160 20 170 160" stroke="#2ee66b" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M130 140 L172 190 L196 130Z" fill="#2ee66b"/></svg><div class="dr"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.m1'), { rotation: 14, transformOrigin: '50% 100%', duration: .6, ease: 'power2.out' }, t + .3); sfx(t + .3, 'whoosh', .4);
    tl.set(el.querySelector('.arw'), { opacity: 0 }, t); pop(el.querySelector('.arw'), t + .5, { scale: 0 });
    tl.set(el.querySelector('.bowl'), { opacity: 0 }, t); pop(el.querySelector('.bowl'), t + .6, { y: 200 });
    drips(el, el.querySelector('.dr'), t + 1.1, mx + 170, my + 60, 3, .35);
  }, 'slideU', false); }

// 14 Schritt 2: sauberes Tuch 10 Minuten draufdruecken (KI-Foto)
slide(at('c3'), 'inside', `${inside(IMG.ice, '')}
  ${title('STEP 2', 'PRESS A CLEAN CLOTH', '#2ee66b')}
  <div class="abs tmr" style="left:320px;top:1080px;padding:10px 40px;border-radius:30px;background:#08102acc;border:6px solid #2ee66b;font-size:110px;color:#fff;z-index:12">0 MIN</div>
  <svg class="abs prs" style="left:720px;top:820px;z-index:12" width="200" height="220" viewBox="0 0 200 220"><path d="M100 10 L100 150" stroke="#2ee66b" stroke-width="26" stroke-linecap="round"/><path d="M40 120 L100 210 L160 120Z" fill="#2ee66b"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); tl.set(el.querySelector('.tmr'), { opacity: 0 }, t); pop(el.querySelector('.tmr'), t + .3, { scale: 0 });
    counter(el.querySelector('.tmr'), t + .4, 0, 10, Math.max(1, d - .6), v => Math.round(v) + ' MIN'); sfx(t + .4, 'tick', .4); sfx(t + 1.2, 'tick', .4); sfx(t + 2, 'tick', .4);
    tl.fromTo(el.querySelector('.prs'), { y: -60 }, { y: 20, duration: .4, yoyo: true, repeat: Math.floor(d / .4), ease: 'power1.inOut', immediateRender: false }, t + .3); sfx(t + .5, 'squish', .4);
  }, 'slideU', false);

// 15 Schritt 3: Eiswuerfel lutschen, Schwellung sinkt
{ const cx = 560, [mx, my] = MOUTH('max', cx, S);
slide(at('c4'), 'set', `${title('STEP 3', 'SUCK AN ICE CUBE', '#5ee0ff', '#111')}
  ${ch('max', { mood: 'happy', L: [175, 300], R: [360, 700] }, cx, F, S, 'm1')}
  <div class="abs cube" style="left:${mx - 30}px;top:${my - 10}px;width:60px;height:56px;border-radius:12px;background:linear-gradient(135deg,#ffffff,#a8e4ff);border:5px solid #4aa8d0;z-index:12"></div>
  ${meter('SWELLING', 60, 1180, 'mp', 70)}<g></g><div class="snow"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); tl.set(el.querySelector('.cube'), { opacity: 0 }, t); pop(el.querySelector('.cube'), t + .3, { scale: 0 });
    pop(el.querySelector('.mp'), t + .2); meterTo(el.querySelector('.mp'), t + .5, 70, 25, Math.max(1, d - .8)); sfx(t + .4, 'wind', .4);
    const sn = el.querySelector('.snow');
    for (let i = 0; i < 8; i++) { const q = document.createElement('div'); q.className = 'abs'; q.innerHTML = '&#10052;';
      Object.assign(q.style, { left: mx - 60 + i * 18 + 'px', top: my - 40 + 'px', fontSize: '46px', color: '#bff0ff', zIndex: 13 }); sn.appendChild(q);
      tl.fromTo(q, { x: 0, y: 0, opacity: 0 }, { x: (i - 4) * 30, y: -120 - (i % 3) * 40, opacity: 1, rotation: 180, duration: 1.2, repeat: 1, immediateRender: false }, t + .5 + i * .08); }
  }, 'cut', false); }

// 16 Blutung stoppt -> Titelwechsel bei "And": Mom will aufmuntern
{ const cm = 330;
slide(at('c5'), 'set', `${title('THE BLEEDING', 'STOPS!', '#2ee66b')}<div class="w2">${title('MOM WANTS', 'TO CHEER HIM UP', '#b07bff')}</div>
  ${ch('max', { mood: 'happy', L: [40, 700], R: [360, 700] }, cm, F, S, 'm1')}
  ${ch('mom', { mood: 'happy', L: [40, 120], R: [360, 120] }, 800, F, .9, 'o1')}<div class="abs ok" style="left:120px;top:680px;font-size:120px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), t + .3, { scale: 0 }); sfx(t + .35, 'ding', .5);
    tl.set(el.querySelector('.o1'), { opacity: 0 }, t);
    const a = wordT('c5', 'And'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.o1'), { opacity: 1 }, a); enter(el.querySelector('.o1'), a, 400, 0); sfx(a + .1, 'whoosh', .5);
  }, 'slideL'); }

// 17 Mom: salzige Chips -> bei d2 nur Titelwechsel (Regel 9)
{ const [hx, hy] = P('mom', 820, F, .9, 470, 470);
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S FIX:", 'SALTY CHIPS!', '#b07bff')}
  ${ch('max', { mood: 'happy' }, 300, F, S, 'm1')}
  ${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 820, F, .9, 'o1')}${CHIPS(hx - 150, hy - 110)}
  <div class="w2">${title('LOTS OF PEOPLE', 'DO THAT', '#111')}</div>
  <div class="bubble b1" style="left:420px;top:560px;font-size:52px;--tx:360px">HAVE SOME CHIPS!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    tl.set(el.querySelector('.chips'), { opacity: 0 }, t); pop(el.querySelector('.chips'), t + .5, { y: -300, rotation: 30 }); sfx(t + .6, 'crackle', .6);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(el.querySelector('.o1'), { filter: 'grayscale(0) brightness(1)' }, { filter: 'grayscale(1) brightness(.6)', duration: .3, immediateRender: false }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false); }

// 18 KI: Salz brennt in der Wunde und reibt sie auf
slide(at('d2', 'But'), 'inside', `${inside(IMG.st, `<g class="sa"></g>`)}
  ${title('SALTY, SPICY, CRUNCHY:', 'STINGS THE CUT', '#ff2a3d')}
  ${label('CUT', 40, 1260, 520, 990, 'lct')}${label('SALT', 700, 560, 560, 780, 'lsa')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff2a3d', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1 }, { scale: 1.08, duration: d, ease: 'none', immediateRender: false }, t);
    const g = el.querySelector('.sa');
    for (let i = 0; i < 8; i++) { const x = 440 + (i % 4) * 60; g.insertAdjacentHTML('beforeend', `<rect x="${x}" y="560" width="22" height="22" fill="#fff" stroke="#9aa" stroke-width="3"/>`);
      tl.fromTo(g.lastElementChild, { y: -200, opacity: 0 }, { y: 300 + (i % 3) * 30, opacity: 1, duration: .7, ease: 'power2.in', immediateRender: false }, t + .3 + i * .12); }
    g.insertAdjacentHTML('beforeend', `<circle cx="540" cy="990" r="80" fill="none" stroke="#ff2a3d" stroke-width="12"/>`);
    tl.fromTo(g.lastElementChild, { scale: .5, opacity: 1, svgOrigin: '540 990' }, { scale: 2, opacity: 0, duration: .5, repeat: Math.floor(d / .5), immediateRender: false }, t + 1.2);
    popLabel(el, 'lct', t + .5); popLabel(el, 'lsa', t + .8); sfx(t + .4, 'crackle', .5); sfx(t + 1.2, 'zap', .6); shake(el.querySelector('.kibg'), t + 1.2, 8); depth(el, t, d);
  }, 'wipe', false);

// 19 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 20 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO SEE A DOCTOR', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['BLEEDS OVER 15 MIN', 'DEEP, GAPING CUT', 'FEVER OR PUS LATER'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:50px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), t + .4 + i * .9, { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, t + .7 + i * .9); });
  }, 'slideU', false);

// 21 Geschafft: weiches Essen
{ const cx = 420, [hx, hy] = P('max', cx, F, S, 380, 330);
slide(at('e1'), 'set', `${title('PHEW!', 'SOFT FOOD FOR 2 DAYS', '#2ee66b')}
  ${ch('max', { mood: 'proud', L: [20, 120], R: [380, 330] }, cx, F, S, 'm1')}
  <div class="abs yg" style="left:${hx - 80}px;top:${hy - 60}px;width:160px;height:120px;border-radius:0 0 80px 80px;background:#fff6e8;border:7px solid #d0b088;z-index:11"></div>
  <div class="conf"></div><div class="emo er" style="left:620px;top:620px;background:#13994a">BETTER!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.m1'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 });
    tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), t + .3, { rotation: 30 }); pop(el.querySelector('.yg'), t + .2, { scale: 0 });
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 22 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">A: BEE STING</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:46px;display:flex;align-items:center;justify-content:center;z-index:6">B: PINS AND NEEDLES</div>`,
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
