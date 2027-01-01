// ---------- Folien-Liste (Folge 11 "Snow sunburn") ----------
const IMG = { sn: 'ki_snow.jpg', dn: 'ki_dna.jpg', ve: 'ki_vessels.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// Gesichtsmitte einer Figur (Bildschirm-Koordinaten)
const FACE = (name, cx, s = S, ff = F) => P(name, cx, ff, s, 200, 214);
// rotes Gesicht mit 2 hellen Ringen um die Augen (Maske = Brillen-Abdruck)
const REDFACE = (fx, fy, cls = 'rf', s = S, op = .6) => `<svg class="abs ${cls}" style="left:${fx - 116 * s}px;top:${fy - 158 * s}px;z-index:12;mix-blend-mode:multiply;opacity:${op}" width="${232 * s}" height="${252 * s}" viewBox="0 0 232 252">
  <defs><mask id="m${cls}"><ellipse cx="116" cy="126" rx="116" ry="126" fill="#fff"/><ellipse class="h1" cx="61" cy="154" rx="42" ry="34" fill="#000"/><ellipse class="h2" cx="171" cy="154" rx="42" ry="34" fill="#000"/></mask>
  <radialGradient id="g${cls}"><stop offset="0" stop-color="#ff1e2d"/><stop offset=".8" stop-color="#ff4a4a"/><stop offset="1" stop-color="#ff4a4a00"/></radialGradient></defs>
  <ellipse cx="116" cy="126" rx="116" ry="126" fill="url(#g${cls})" mask="url(#m${cls})"/></svg>`;
// helle Ringe extra betonen (weisse Linie um die Augen)
const RINGS = (fx, fy, cls = 'rg', s = S) => `<svg class="abs ${cls}" style="left:${fx - 116 * s}px;top:${fy - 158 * s}px;z-index:13" width="${232 * s}" height="${252 * s}" viewBox="0 0 232 252"><g fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="14 9"><ellipse cx="61" cy="154" rx="46" ry="38"/><ellipse cx="171" cy="154" rx="46" ry="38"/></g></svg>`;
const SLED = (x, y, cls = 'sl', s = 1, r = 0) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11;transform:rotate(${r}deg)" width="${300 * s}" height="${150 * s}" viewBox="0 0 300 150"><path d="M20 40 Q10 10 40 20 L280 60 Q295 70 280 90 L60 130 Q20 130 20 100Z" fill="#e8222e" stroke="#111" stroke-width="7"/><path d="M50 60 L250 80" stroke="#ff8a8a" stroke-width="8"/><path d="M40 30 Q0 -10 -10 60" stroke="#111" stroke-width="5" fill="none"/></svg>`;
const SPF = (x, y, cls = 'spf', s = 1, r = 0) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12;transform:rotate(${r}deg)" width="${140 * s}" height="${260 * s}" viewBox="0 0 140 260"><rect x="45" y="0" width="50" height="40" rx="8" fill="#111"/><rect x="10" y="36" width="120" height="220" rx="30" fill="#ffb020" stroke="#111" stroke-width="7"/><rect x="18" y="110" width="104" height="70" fill="#fff"/><text x="70" y="140" font-size="30" text-anchor="middle" font-family="Anton" fill="#111">SPF</text><text x="70" y="174" font-size="36" text-anchor="middle" font-family="Anton" fill="#e8222e">30</text></svg>`;
const BALL = (x, y, cls = 'sb', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:12" width="${150 * s}" height="${150 * s}" viewBox="0 0 150 150"><circle cx="75" cy="75" r="68" fill="#fff" stroke="#9cc7ff" stroke-width="7"/><circle cx="55" cy="55" r="14" fill="#e6f2ff"/><circle cx="95" cy="95" r="10" fill="#cfe4ff"/><circle cx="100" cy="50" r="7" fill="#cfe4ff"/></svg>`;
const GOGGLES = (x, y, cls = 'gg', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:13" width="${260 * s}" height="${110 * s}" viewBox="0 0 260 110"><path d="M0 55 H260" stroke="#111" stroke-width="14"/><rect x="25" y="10" width="210" height="90" rx="45" fill="#ff8a1a" stroke="#111" stroke-width="7"/><rect x="40" y="22" width="180" height="66" rx="33" fill="#3d7bff"/><path d="M60 40 Q90 28 120 36" stroke="#cfe4ff" stroke-width="8" fill="none"/></svg>`;
const CLOUD = (x, y, cls = 'cl', s = 1) => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:11" width="${520 * s}" height="${260 * s}" viewBox="0 0 520 260"><path d="M90 230 Q10 230 20 160 Q30 100 100 110 Q120 30 210 40 Q280 0 330 60 Q420 40 440 120 Q510 130 500 190 Q490 235 420 230Z" fill="#e9eef5" stroke="#7a8799" stroke-width="8"/></svg>`;
// UV-Strahl als Zickzack-Pfeil (violett)
const UV = (pts, cls) => `<path class="${cls}" d="M${pts.map(p => p.join(' ')).join(' L')}" stroke="#c060ff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#uvg)"/>`;
const UVDEF = `<defs><filter id="uvg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>`;
function zig(x1, y1, x2, y2, n = 6, a = 26) { const p = []; for (let i = 0; i <= n; i++) { const f = i / n, dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy), o = (i % 2 ? a : -a) * (i > 0 && i < n ? 1 : 0);
  p.push([Math.round(x1 + dx * f - dy / L * o), Math.round(y1 + dy * f + dx / L * o)]); } return p; }
function snowfall(box, t, d, n = 26, y0 = -40) { for (let i = 0; i < n; i++) { const q = document.createElement('div'); q.className = 'abs'; const sz = 10 + rnd() * 18;
  Object.assign(q.style, { left: rnd() * 1080 + 'px', top: y0 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: '50%', background: '#fff', opacity: .9, zIndex: 16 }); box.appendChild(q);
  tl.fromTo(q, { y: -rnd() * 600, x: 0 }, { y: 2000, x: (rnd() - .5) * 200, duration: 3 + rnd() * 3, ease: 'none', repeat: Math.ceil(d / 3), immediateRender: false }, t - rnd() * 2 > 0 ? t : t); } }

// 1 Hook: Dad mit rotem Gesicht und 2 weissen Ringen
{ const cx = 560, s = 1.25, ff = 1880, [fx, fy] = FACE('dad', cx, s, ff);
slide(0, 'set', `<div class="rays"></div><div class="sf"></div>${title('SLEDDING ALL DAY,', 'NO SUNSCREEN!', '#ff8a1a')}<div class="w2">${title('NOW HIS FACE:', 'BRIGHT RED!', '#ff2a3d')}</div>
  ${ch('dad', { mood: 'pain', L: [40, 420], R: [360, 420] }, cx, ff, s, 'dd')}${REDFACE(fx, fy, 'rf', s, .62)}${RINGS(fx, fy, 'rg', s)}
  ${SLED(30, 1130, 'sl', 1.1, -12)}${SPF(850, 1000, 'spf', 1)}
  <div class="bigx" style="left:780px;top:980px;width:300px;height:300px"><i class="x1" style="transform:rotate(45deg);width:340px;top:110px;height:50px"></i><i class="x2" style="transform:rotate(-45deg);width:340px;top:110px;height:50px"></i></div>
  <div class="abs lab2" style="left:60px;top:560px;padding:10px 26px;border-radius:24px;background:#111c;border:6px solid #fff;font-size:64px;color:#fff;z-index:14">2 WHITE RINGS</div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t); snowfall(el.querySelector('.sf'), t, d, 22);
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t + .1, { x: -300 }); shake(el.querySelector('.dd'), t + .3, 12); sfx(t + .2, 'wind', .5);
    const xs = [el.querySelector('.x1'), el.querySelector('.x2')], n = wordT('h1', 'no');
    tl.set(xs, { scaleX: 0 }, t); tl.fromTo(xs[0], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n); tl.fromTo(xs[1], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, n + .15); sfx(n + .1, 'hit', .5);
    const a = wordT('h1', 'Now'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3); flash(a, '#ff2a3d', .6);
    tl.to(el.querySelector('.rf'), { opacity: .85, duration: .3, yoyo: true, repeat: 3 }, wordT('h1', 'red')); sfx(wordT('h1', 'red'), 'rise', .5);
    const r = wordT('h1', '2'); tl.set([el.querySelector('.rg'), el.querySelector('.lab2')], { opacity: 0 }, t);
    tl.set(el.querySelector('.rg'), { opacity: 1 }, r); tl.fromTo(el.querySelector('.rg'), { scale: 1.6 }, { scale: 1, duration: .4, ease: 'back.out(2)', immediateRender: false }, r);
    pop(el.querySelector('.lab2'), r + .1, { x: -200 }); sfx(r, 'ding', .5); tl.to(el.querySelector('.rg'), { opacity: .4, duration: .25, yoyo: true, repeat: 5 }, r + .5);
  }, 'cut', false); }

// 2 Samstag 16 Uhr: 5 Stunden Rodeln
{ const cd = 330, cm = 650, cz = 880;
slide(at('a1'), 'set', `<div class="sf"></div>${title('SATURDAY', '4:00 PM', '#ff8a1a')}
  ${ch('dad', { mood: 'happy', L: [20, 700], R: [380, 500] }, cd, F, S, 'dd')}${ch('max', { mood: 'happy', R: [360, 200] }, cm, F, S, 'mx')}${ch('zoe', { mood: 'happy', L: [40, 200] }, cz, F, S, 'zo')}
  ${SLED(cd - 300, 1060, 'sl', .9, 20)}
  <div class="abs cnt" style="left:60px;top:1240px;padding:10px 30px;border-radius:30px;background:#111c;border:6px solid #ff8a1a;font-size:76px;color:#fff;z-index:14">0 HOURS</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); snowfall(el.querySelector('.sf'), t, d, 16);
    enter(el.querySelector('.dd'), t, -500, 0); enter(el.querySelector('.mx'), t + .15, 500, 0); enter(el.querySelector('.zo'), t + .3, 500, 0);
    pop(el.querySelector('.sl'), t + .3, { x: -400 }); sfx(t + .2, 'whoosh', .5);
    for (let k = 0; k < 4; k++) sfx(t + .4 + k * .45, 'step', .5);
    const a = wordT('a1', 'After'); tl.set(el.querySelector('.cnt'), { opacity: 0 }, t); pop(el.querySelector('.cnt'), a, { x: -200 });
    counter(el.querySelector('.cnt'), a + .1, 0, 5, Math.max(.8, d - (a - t) - .4), v => Math.round(v) + ' HOURS'); for (let k = 0; k < 5; k++) sfx(a + .2 + k * .3, 'tick', .4);
  }, 'slideL'); }

// 3 "Why does my face burn? It's freezing!"
{ const cx = 600, [fx, fy] = FACE('dad', cx);
slide(at('a2'), 'set red', `${title('WHY DOES', 'MY FACE BURN?!', '#ff8a1a')}
  ${ch('dad', { mood: 'shock', L: [60, 240], R: [340, 240] }, cx, F, S, 'dd')}${REDFACE(fx, fy, 'rf')}
  <div class="bubble b1" style="left:40px;top:560px;font-size:56px">IT'S FREEZING!</div>
  <svg class="abs th1" style="left:60px;top:900px;z-index:12" width="160" height="420" viewBox="0 0 160 420"><rect x="55" y="10" width="50" height="320" rx="25" fill="#fff" stroke="#111" stroke-width="7"/><rect class="mq" x="67" y="250" width="26" height="80" fill="#3d7bff"/><circle cx="80" cy="360" r="50" fill="#3d7bff" stroke="#111" stroke-width="7"/></svg>
  <div class="abs deg" style="left:220px;top:1060px;font-size:96px;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:12">23°F</div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.dd'), t + .05, 24); flash(t, '#ff2a3d');
    pop(el.querySelector('.title'), t + .1, { y: 200 }); tl.to(el.querySelector('.rf'), { opacity: .85, duration: .25, yoyo: true, repeat: 5 }, t + .2); sfx(t + .2, 'rise', .5);
    const f = wordT('a2', "It's"); tl.set([el.querySelector('.th1'), el.querySelector('.deg')], { opacity: 0 }, t);
    pop(el.querySelector('.th1'), f, { y: 300 }); pop(el.querySelector('.deg'), f + .15, { x: -200 }); sfx(f, 'freeze', .6);
  }, 'cut'); }

// 4 keine Sonnencreme -> er dachte -> "Then" Max mit Schneeball -> a3: Max' Fix (Regel 9, nur Titel)
{ const cd = 330, cm = 800, [fx, fy] = FACE('dad', cd), [hx, hy] = P('max', cm, F, S, 330, 300);
slide(at('a2b'), 'set', `${title('DAD SKIPPED', 'SUNSCREEN', '#ff8a1a')}<div class="w2">${title('HE THOUGHT:', "WINTER SUN CAN'T BURN", '#3d7bff')}</div>
  <div class="w3">${title('THEN MAX RUNS IN', 'WITH A SNOWBALL', '#3d7bff')}</div><div class="w4">${title("MAX'S FIX:", 'RUB SNOW ON IT!', '#3d7bff')}</div>
  ${ch('dad', { mood: 'worried', L: [40, 300], R: [360, 300] }, cd, F, S, 'dd')}${REDFACE(fx, fy, 'rf')}${SPF(cd + 190, 1000, 'spf', .9, 15)}
  <div class="bigx" style="left:${cd + 120}px;top:980px;width:280px;height:280px"><i class="x1" style="transform:rotate(45deg);width:320px;top:100px;height:50px"></i><i class="x2" style="transform:rotate(-45deg);width:320px;top:100px;height:50px"></i></div>
  ${thought("WINTER SUN<br>CAN'T BURN", 500, 600, 460, "DAD'S IDEA", 120, 'th')}
  ${ch('max', { mood: 'happy', L: [20, 400], R: [330, 300] }, cm, F, S, 'mx')}${BALL(hx - 75, hy - 75, 'sb', 1)}
  <div class="bubble b3" style="left:420px;top:600px;font-size:54px;--tx:380px">SNOW IS COLD!</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title'), w4 = el.querySelector('.w4 .title');
    tl.set([w2, w3, w4, el.querySelector('.th'), el.querySelector('.mx'), el.querySelector('.sb'), el.querySelector('.b3')], { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.spf'), t + .2, { y: 300 });
    const xs = [el.querySelector('.x1'), el.querySelector('.x2')]; tl.set(xs, { scaleX: 0 }, t);
    tl.fromTo(xs[0], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .5); tl.fromTo(xs[1], { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .65); sfx(t + .6, 'hit', .5);
    const a = wordT('a2b', 'He'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.th'), { opacity: 1 }, a + .1); pop(el.querySelector('.th'), a + .1, { scale: 0 }); sfx(a + .15, 'pop', .4); tilt(el, 'dd', -8, a + .1);
    const b = wordT('a2b', 'Then'); tl.to([w2, el.querySelector('.th'), el.querySelector('.spf')].concat(xs), { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3);
    tl.set([el.querySelector('.mx'), el.querySelector('.sb')], { opacity: 1 }, b); enter(el.querySelector('.mx'), b, 500, 0); pop(el.querySelector('.sb'), b + .2, { scale: 0 }); sfx(b + .1, 'whoosh', .5);
    for (let k = 0; k < 3; k++) sfx(b + .2 + k * .35, 'step', .5);
    const c = at('a3'); tl.to(w3, { opacity: 0, duration: .15 }, c); tl.set(w4, { opacity: 1 }, c); pop(w4, c, { x: -300 }, .3); pop(el.querySelector('.b3'), c + .15);
    tl.fromTo(el.querySelector('.sb'), { scale: 1 }, { scale: 1.35, duration: .3, yoyo: true, repeat: 3, immediateRender: false }, c + .2); sfx(c + .25, 'squish', .5);
  }, 'slideL'); }

// 5 STOP! -> "Cool": kühles Wasser ja, Eis nein
{ const cx = 720;
slide(at('a4'), 'set grey', `${ch('max', { mood: 'proud', L: [20, 400], R: [330, 300] }, cx, F, S, 'mx')}${ch('dad', { mood: 'worried' }, 280, F, S, 'dd')}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">STOP!</div><div class="w2">${title('ICE ON A BURN', 'CAN HURT MORE', '#ff2a3d')}</div><div class="w3">${title('COOL WATER: YES', 'ICE: NO', '#2ee66b', '#111')}</div>
  <div class="card k0" style="left:60px;top:1000px;width:440px;height:170px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:14;background:#2ee66b">COOL WATER &#10004;</div>
  <div class="card k1" style="left:580px;top:1000px;width:440px;height:170px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:14;background:#ff2a3d;color:#fff">ICE &#10008;</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.mx'), el.querySelector('.dd')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const w2 = el.querySelector('.w2 .title') || el.querySelector(':scope > .title'), w3 = el.querySelector('.w3 .title');
    tl.set([w2, w3, el.querySelector('.k0'), el.querySelector('.k1')], { opacity: 0 }, t);
    const a = wordT('a4', 'Ice'); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -200 });
    const b = wordT('a4', 'Cool'); tl.to(w2, { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { y: -150 }, .3);
    pop(el.querySelector('.k0'), b + .1, { x: -300 }); sfx(b + .15, 'ding', .5);
    const c = wordT('a4', 'doesn') - .3; pop(el.querySelector('.k1'), Math.max(b + .5, c), { x: 300 }); sfx(Math.max(b + .55, c + .05), 'hit', .5);
  }, 'cut'); }

// 6 "Let's zoom in" – Dr. Liam schrumpft in Dads Wange
{ const cx = 760, s = 1, [nx, ny] = P('dad', cx, F, s, 265, 250), [fx, fy] = FACE('dad', cx, s);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('dad', { mood: 'worried' }, cx, F, s, 'dd')}${REDFACE(fx, fy, 'rf', s)}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 7 KI: Schnee wirft bis zu 80 % UV zurück -> "So": doppelt getroffen
slide(at('b2'), 'inside', `${inside(IMG.sn, '')}
  <svg class="abs uv" style="left:0;top:0;z-index:8" width="1080" height="1920" viewBox="0 0 1080 1920">${UVDEF}
    ${UV(zig(760, 380, 470, 1240), 'd1')}${UV(zig(800, 400, 640, 1280), 'd2')}${UV(zig(470, 1240, 160, 640), 'u1')}${UV(zig(640, 1280, 380, 700), 'u2')}</svg>
  ${title('FRESH SNOW BOUNCES', 'UV RAYS BACK', '#c060ff')}<div class="w2">${title('DAD GOT HIT TWICE:', 'SKY + GROUND', '#ff2a3d')}</div>
  <div class="abs pc" style="left:60px;top:640px;padding:10px 34px;border-radius:30px;background:#111c;border:6px solid #c060ff;font-size:110px;color:#fff;z-index:12">0%</div>
  ${label('SKY', 700, 600, 760, 420, 'lsk')}${label('GROUND', 60, 1380, 470, 1250, 'lgr')}
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X1</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px) brightness(1.4)' }, { scale: 1.05, filter: 'blur(0px) brightness(1)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t); sfx(t + .1, 'wind', .5);
    const uv = k => el.querySelector('.uv .' + k);
    ['d1', 'd2', 'u1', 'u2'].forEach(k => tl.set(uv(k), { opacity: 0 }, t));
    const dn = t + .5; ['d1', 'd2'].forEach((k, i) => { tl.set(uv(k), { opacity: 1 }, dn + i * .2); draw(uv(k), dn + i * .2, .5); }); sfx(dn, 'zap', .5);
    const p = wordT('b2', '80'); tl.set(el.querySelector('.pc'), { opacity: 0 }, t); pop(el.querySelector('.pc'), p, { scale: 0 });
    counter(el.querySelector('.pc'), p + .05, 0, 80, .8, v => Math.round(v) + '%'); for (let k = 0; k < 4; k++) sfx(p + .1 + k * .2, 'tick', .4);
    const bk = wordT('b2', 'back'); ['u1', 'u2'].forEach((k, i) => { tl.set(uv(k), { opacity: 1 }, bk + i * .2); draw(uv(k), bk + i * .2, .5); }); sfx(bk, 'zap', .6); flash(bk, '#c060ff', .4);
    const a = wordT('b2', 'So'); tl.to([t1, el.querySelector('.pc')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    popLabel(el, 'lsk', wordT('b2', 'sky')); sfx(wordT('b2', 'sky'), 'pop', .4); popLabel(el, 'lgr', wordT('b2', 'ground')); sfx(wordT('b2', 'ground'), 'pop', .4);
    tl.to([uv('d1'), uv('d2'), uv('u1'), uv('u2')], { opacity: .4, duration: .2, yoyo: true, repeat: 5 }, a + .3);
    depth(el, t, d);
  }, 'wipe', false);

// 8 KI: UV zerbricht die DNA in Hautzellen
slide(at('b3'), 'inside', `${inside(IMG.dn, `<g class="bm">${[0, 1, 2].map(i => `<rect x="${200 + i * 300}" y="0" width="60" height="900" fill="#c060ff" opacity=".0"/>`).join('')}</g>`)}
  ${title('UV RAYS', 'BREAK THE DNA', '#c060ff')}
  ${label('DNA', 620, 1340, 585, 1080, 'ld')}${label('SKIN CELLS', 40, 620, 300, 1200, 'lc')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.15, filter: 'brightness(.6)' }, { scale: 1.02, filter: 'brightness(1.05)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    const b = wordT('b3', 'break'); flash(b, '#c060ff', .6); shake(el.querySelector('.cam'), b + .05, 22); sfx(b, 'glitch', .6); sfx(b + .2, 'crackle', .5);
    tl.to(el.querySelector('.kibg'), { filter: 'brightness(1.05) hue-rotate(-20deg) saturate(1.5)', duration: .12, yoyo: true, repeat: 5 }, b + .1);
    popLabel(el, 'lc', t + .4); popLabel(el, 'ld', wordT('b3', 'DNA')); depth(el, t, d);
  }, 'cut', false);

// 9 KI: kaputte Zellen schalten ab, Blut strömt ein -> "That's": rot + heiß
slide(at('b3', 'Broken'), 'inside', `${inside(IMG.ve, '')}
  <div class="abs hot" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 60%,#ff2a3d88,#ff2a3d00 70%);opacity:0;z-index:7"></div>
  ${title('BROKEN CELLS', 'SHUT DOWN', '#ff8a1a')}<div class="w2">${title('BLOOD RUSHES IN', '= RED, HOT SKIN', '#ff2a3d')}</div>
  ${label('BLOOD VESSELS', 40, 1500, 540, 1100, 'lv')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); sfx(t + .1, 'freeze', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    const a = wordT('b3', 'blood'); popLabel(el, 'lv', a); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.kibg'), { scaleY: 1.08, duration: .35, yoyo: true, repeat: Math.max(1, Math.floor((t + d - a) / .35)), transformOrigin: '50% 60%' }, a + .1);
    heartbeat(el.querySelector('.kibg'), a, Math.max(1, t + d - a - .3), .35);
    tl.to(el.querySelector('.hot'), { opacity: 1, duration: .6 }, wordT('b3', 'red')); sfx(wordT('b3', 'hot'), 'rise', .6); depth(el, t, d);
  }, 'cut', false);

// 10 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'WHAT SHOULD DAD DO?', '#ffcf2e', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:80px;top:600px;font-size:58px">SO WHAT NOW?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 11 Schritt 1: kühle Dusche / feuchtes Tuch
{ const cx = 540, [fx, fy] = FACE('dad', cx);
slide(at('c2'), 'set', `${title('STEP 1', 'COOL SHOWER OR TOWEL', '#2ee66b')}<div class="dr"></div>
  ${ch('dad', { mood: 'happy', L: [40, 500], R: [360, 500] }, cx, F, S, 'dd')}${REDFACE(fx, fy, 'rf')}
  <svg class="abs shw" style="left:${cx - 160}px;top:420px;z-index:13" width="320" height="160" viewBox="0 0 320 160"><path d="M260 0 V40 Q260 60 240 60 H200" stroke="#888" stroke-width="18" fill="none"/><path d="M60 60 H260 L230 110 H90Z" fill="#cfd6de" stroke="#111" stroke-width="7"/></svg>
  <svg class="abs tw2" style="left:${cx + 150}px;top:1000px;z-index:12" width="220" height="200" viewBox="0 0 220 200"><rect x="10" y="20" width="200" height="160" rx="20" fill="#5ee0ff" stroke="#111" stroke-width="7"/><path d="M10 70 H210 M10 130 H210" stroke="#fff" stroke-width="8"/></svg>
  <div class="abs tmp" style="left:60px;top:1240px;padding:8px 28px;border-radius:24px;background:#2ee66b;color:#111;font-size:60px;z-index:14">COOL, NOT ICY</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.shw'), t + .2, { y: -300 }); sfx(t + .3, 'drip', .5);
    const box = el.querySelector('.dr');
    for (let i = 0; i < 24; i++) { const q = document.createElement('div'); q.className = 'abs';
      Object.assign(q.style, { left: cx - 110 + rnd() * 220 + 'px', top: '540px', width: '12px', height: '34px', borderRadius: '6px', background: '#8fd8ff', zIndex: 14 }); box.appendChild(q);
      tl.fromTo(q, { y: 0, opacity: 1 }, { y: 420 + rnd() * 200, opacity: 0, duration: .7, ease: 'power1.in', repeat: Math.floor(d / .7), immediateRender: false }, t + .4 + rnd() * .6); }
    tl.to(el.querySelector('.rf'), { opacity: .4, duration: Math.max(1, d - 1) }, t + .6);
    const w = wordT('c2', 'towel'); tl.set([el.querySelector('.tw2'), el.querySelector('.tmp')], { opacity: 0 }, t); pop(el.querySelector('.tw2'), w, { x: 300 }); sfx(w, 'pop', .4);
    pop(el.querySelector('.tmp'), wordT('c2', 'cool') + .1, { x: -300 }); sfx(wordT('c2', 'cool') + .1, 'freeze', .4);
  }, 'slideU', false); }

// 12 Schritt 2: Aloe vera / Feuchtigkeitscreme
{ const cx = 440, [fx, fy] = FACE('dad', cx);
slide(at('c3'), 'set', `${title('STEP 2: ALOE VERA', 'OR MOISTURIZER', '#2ee66b')}
  ${ch('dad', { mood: 'happy', L: [40, 500], R: [360, 300] }, cx, F, S, 'dd')}${REDFACE(fx, fy, 'rf', S, .4)}
  <svg class="abs al" style="left:660px;top:700px;z-index:12" width="300" height="560" viewBox="0 0 300 560"><path d="M150 550 Q60 300 120 20 Q200 250 150 550Z" fill="#3fae5a" stroke="#1d6b33" stroke-width="8"/><path d="M150 550 Q260 380 280 180 Q180 330 150 550Z" fill="#4cc46a" stroke="#1d6b33" stroke-width="8"/><path d="M150 550 Q20 420 10 240 Q110 380 150 550Z" fill="#4cc46a" stroke="#1d6b33" stroke-width="8"/></svg>
  <div class="gel"></div><div class="abs ok" style="left:780px;top:1280px;font-size:140px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.al'), t + .2, { x: 400, rotation: 20 }); sfx(t + .3, 'whoosh', .4);
    const g = el.querySelector('.gel');
    for (let i = 0; i < 8; i++) { const q = document.createElement('div'); q.className = 'abs';
      Object.assign(q.style, { left: '700px', top: '820px', width: '34px', height: '40px', borderRadius: '50% 50% 50% 50% / 60% 60% 40% 40%', background: '#c9f7d2', border: '4px solid #fff', zIndex: 14 }); g.appendChild(q);
      tl.fromTo(q, { x: 0, y: 0, opacity: 0 }, { x: fx - 700 + (rnd() - .5) * 160, y: fy - 820 + (rnd() - .5) * 140, opacity: 1, duration: .6, ease: 'power2.inOut', immediateRender: false }, t + .8 + i * .12); }
    sfx(t + .9, 'squish', .5); sfx(t + 1.3, 'squish', .4);
    tl.to(el.querySelector('.rf'), { opacity: .2, duration: 1 }, t + 1.4);
    tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), t + Math.min(d - .5, 2), { scale: 0 }); sfx(t + Math.min(d - .5, 2), 'ding', .5);
  }, 'slideU', false); }

// 13 Schritt 3: viel trinken -> "A": Sonnenbrand zieht Wasser zur Haut
{ const cx = 420, [fx, fy] = FACE('dad', cx), [bx, by] = P('dad', cx, F, S, 200, 620);
slide(at('c4'), 'set', `${title('STEP 3', 'DRINK LOTS OF WATER', '#2ee66b')}<div class="w2">${title('A BURN PULLS WATER', 'OUT TO YOUR SKIN', '#5ee0ff', '#111')}</div>
  ${ch('dad', { mood: 'happy', L: [40, 700], R: [340, 330] }, cx, F, S, 'dd')}${REDFACE(fx, fy, 'rf', S, .25)}
  <svg class="abs gl" style="left:720px;top:820px;z-index:12" width="220" height="340" viewBox="0 0 220 340"><path d="M20 10 H200 L175 330 H45Z" fill="#cfeaff88" stroke="#111" stroke-width="8"/><path class="wl" d="M30 90 H190 L172 322 H48Z" fill="#5ee0ff"/></svg>
  <div class="abs gc" style="left:690px;top:1200px;padding:8px 28px;border-radius:24px;background:#111c;border:6px solid #5ee0ff;color:#fff;font-size:64px;z-index:14">GLASS 1</div><div class="wd"></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.gl'), t + .2, { y: 300 }); pop(el.querySelector('.gc'), t + .4, { x: 300 });
    tl.to(el.querySelector('.wl'), { scaleY: .15, transformOrigin: '50% 100%', duration: .6, repeat: 2, ease: 'power1.in' }, t + .6);
    counter(el.querySelector('.gc'), t + .6, 1, 3, 1.6, v => 'GLASS ' + Math.round(v)); for (let k = 0; k < 3; k++) sfx(t + .7 + k * .6, 'gulp', .5);
    const a = wordT('c4', 'A'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const wd = el.querySelector('.wd');
    for (let i = 0; i < 10; i++) { const q = document.createElement('div'); q.className = 'abs';
      Object.assign(q.style, { left: bx - 15 + (rnd() - .5) * 120 + 'px', top: by + 'px', width: '30px', height: '38px', borderRadius: '50% 50% 50% 50% / 60% 60% 40% 40%', background: '#5ee0ff', border: '4px solid #fff', zIndex: 14 }); wd.appendChild(q);
      tl.fromTo(q, { x: 0, y: 0, opacity: 0 }, { x: fx - bx + (rnd() - .5) * 160, y: fy - by + (rnd() - .5) * 100, opacity: 1, duration: .7, ease: 'power2.inOut', immediateRender: false }, a + .2 + i * .1); }
    sfx(a + .3, 'drip', .5); sfx(a + .7, 'drip', .4);
  }, 'slideU', false); }

// 14 Brennen lässt nach -> "And": am Morgen schnappt Dad den Schlitten
{ const cx = 430;
slide(at('c5'), 'set', `${title('THE STING', 'FADES', '#2ee66b')}<div class="w2">${title('NEXT MORNING:', 'DAD GRABS HIS SLED', '#ff8a1a')}</div>
  ${ch('dad', { mood: 'happy', L: [40, 640], R: [360, 640] }, cx, F, S, 'dd')}${SLED(cx + 140, 1250, 'sl', 1.1, -10)}
  ${meter('STING', 60, 1180, 'mp', 70, '#ff2a3d')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.mp'), t + .2); meterTo(el.querySelector('.mp'), t + .4, 70, 10, 1); sfx(t + .5, 'sparkle', .4);
    tl.set(el.querySelector('.sl'), { opacity: 0 }, t);
    const a = wordT('c5', 'And'); tl.to([t1, el.querySelector('.mp')], { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.sl'), { opacity: 1 }, wordT('c5', 'grabs')); pop(el.querySelector('.sl'), wordT('c5', 'grabs'), { y: 200, rotation: 30 }); sfx(wordT('c5', 'grabs') + .05, 'pop', .5);
  }, 'slideL'); }

// 15 Dad: "bewölkt" -> "Lots" -> "But": UV geht durch Wolken (Regel 9)
{ const cx = 540;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("DAD'S PLAN: NO SUNSCREEN", "IT'S CLOUDY!", '#ff8a1a')}
  ${ch('dad', { mood: 'happy', L: [60, 300], R: [340, 640] }, cx, F, S, 'dd')}${SLED(cx + 120, 1250, 'sl', 1, -10)}
  <div class="w2">${title('LOTS OF PEOPLE', 'THINK THAT', '#111')}</div><div class="w3">${title('MOST UV GOES', 'RIGHT THROUGH CLOUDS', '#c060ff')}</div>
  <div class="bubble b1" style="left:60px;top:560px;font-size:56px">NAH, IT'S CLOUDY!</div>${CLOUD(280, 470, 'cl', 1)}
  <svg class="abs uv" style="left:0;top:0;z-index:12" width="1080" height="1920" viewBox="0 0 1080 1920">${UVDEF}${UV(zig(430, 420, 470, 1000, 7, 22), 'v1')}${UV(zig(600, 420, 640, 1000, 7, 22), 'v2')}</svg>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'), w3 = el.querySelector('.w3 .title');
    tl.set([w2, w3, el.querySelector('.cl'), el.querySelector('.uv .v1'), el.querySelector('.uv .v2')], { opacity: 0 }, t);
    enter(el.querySelector('.dd'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    tl.set(el.querySelector('.cl'), { opacity: 1 }, t + .5); pop(el.querySelector('.cl'), t + .5, { y: -300 }); sfx(t + .55, 'wind', .5);
    const m = wordT('d2', 'Lots');
    tl.to([t1, el.querySelector('.b1')], { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(el.querySelector('.dd'), { filter: 'grayscale(0) brightness(1)' }, { filter: 'grayscale(1) brightness(.6)', duration: .3, immediateRender: false }, m + .3);
    const b = wordT('d2', 'But'); tl.to(w2, { opacity: 0, duration: .15 }, b); tl.set(w3, { opacity: 1 }, b); pop(w3, b, { x: -300 }, .3);
    const g = wordT('d2', 'go'); ['v1', 'v2'].forEach((k, i) => { const p = el.querySelector('.uv .' + k); tl.set(p, { opacity: 1 }, g + i * .15); draw(p, g + i * .15, .5); }); sfx(g, 'zap', .6);
  }, 'slideL', false); }

// 16 Schritt 4: schlimmer Sonnenbrand -> Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'SIGNS OF A BAD BURN', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['BLISTERS', 'FEVER OR CHILLS', 'DIZZY: SEE A DOCTOR'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:52px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6;${i === 2 ? 'background:#ff2a3d;color:#fff' : ''}">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    const ts = [wordT('d4', 'blisters'), wordT('d4', 'fever'), wordT('d4', 'dizzy')];
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), ts[i], { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, ts[i] + .3); sfx(ts[i] + .05, 'pop', .4); });
    sfx(wordT('d4', 'doctor') + .1, 'ding', .5);
  }, 'slideU', false);

// 17 Geschafft: SPF 30 + Brille
{ const cx = 420, [fx, fy] = FACE('dad', cx), [hx, hy] = P('dad', cx, F, S, 330, 470);
slide(at('e1'), 'set', `${title('PHEW!', 'SPF 30 + GOGGLES', '#2ee66b')}
  ${ch('dad', { mood: 'proud', L: [20, 120], R: [380, 120] }, cx, F, S, 'dd')}${GOGGLES(fx - 130, fy - 190, 'gg', 1)}${SPF(cx + 220, 1060, 'spf', 1.1, 10)}
  <div class="conf"></div><div class="emo er" style="left:640px;top:620px;background:#13994a">SAFE!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.dd'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 }); tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    pop(el.querySelector('.gg'), t + .4, { y: -300 }); sfx(t + .45, 'pop', .5); pop(el.querySelector('.spf'), t + .2, { y: 300 }); sfx(t + .25, 'whoosh', .4);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 18 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:52px;display:flex;align-items:center;justify-content:center;z-index:6">A: BUMP ON THE HEAD</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">B: DOG BITE</div>`,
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
