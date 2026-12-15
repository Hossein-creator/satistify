// Folge 1 "Nosebleed" – Folien, Animation, Untertitel. Zeiten kommen aus timing.js (LINES).
// v2: Figuren mit ganzem Koerper, feste Kueche ohne Kamera-Zoom, realistische Innenansicht.
(function () {
const root = document.getElementById('root');
const stage = document.getElementById('stage');
const tl = gsap.timeline({ paused: true });
const L = {}; LINES.forEach(l => L[l.id] = l);
const COL = { liam: '#18c3b0', zoe: '#ffcf2e', dad: '#ff5a4a', max: '#3d7bff', mom: '#b07bff' };
const F = 1660, S = 0.95; // Fusslinie in der Kueche, Standard-Groesse

// ---------- Helfer ----------
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
// Figur: o = {mood, L:[x,y], R:[x,y]} (Hand-Ziele in SVG-Koordinaten)
function ch(name, o, cx, feet = F, s = S, cls = '') {
  const w = 400 * s, h = charH(name) * s;
  return `<div class="ch ${cls}" data-n="${name}" style="left:${cx - w / 2}px;top:${feet - h}px;width:${w}px">${person(name, o)}</div>`;
}
// SVG-Punkt einer Figur -> Bildschirm
function P(name, cx, feet, s, px, py) { return [cx - 200 * s + px * s, feet - charH(name) * s + py * s]; }
function title(t1, t2, col = '#2ee66b', fg = '#fff') {
  const fs = t2.length <= 11 ? 132 : t2.length <= 15 ? 108 : 88;
  return `<div class="title"><span class="t1">${t1}</span><span class="t2" style="background:${col};color:${fg};font-size:${fs}px;${fg === '#111' ? '-webkit-text-stroke:0;text-shadow:none;box-shadow:9px 9px 0 #111' : ''}">${t2}</span></div>`;
}
const ATK = {}; // Zeit -> [Zeile, Wort]: damit tools/ton.py zu kurze Szenen findet und dort eine Pause einbaut
function at(id, word) {
  const l = L[id]; if (!word) { ATK[l.s.toFixed(3)] = [id, null]; return l.s; }
  const w = l.w.find(x => x[0].replace(/[^\w']/g, '').toLowerCase().startsWith(word.toLowerCase()));
  const r = w ? w[1] - 0.06 : l.s; ATK[r.toFixed(3)] = [id, w ? word : null]; return r;
}
const wordT = at;
// ---- Soundeffekte: jedes Ereignis traegt sich hier ein, tools/ton.py mischt sie (Nutzer-Wunsch: jedes Ereignis ein Effekt) ----
window.SFX = [];
function sfx(t, kind, g = 1) { if (isFinite(t) && t >= 0) SFX.push([Math.round(t * 1000) / 1000, kind, g]); }
function shake(el, t, amt = 26, n = 8) {
  sfx(t, 'hit', .9);
  for (let i = 0; i < n; i++) tl.to(el, { x: (i % 2 ? -1 : 1) * amt * (1 - i / n), y: (rnd() - .5) * amt, duration: .04 }, t + i * .04);
  tl.to(el, { x: 0, y: 0, duration: .05 }, t + n * .04);
}
function flash(t, col = '#fff', o = .8) {
  sfx(t, 'whoosh', .8);
  tl.set('#flash', { background: col }, t);
  tl.fromTo('#flash', { opacity: o }, { opacity: 0, duration: .25, immediateRender: false }, t);
}
function pop(sel, t, from = {}, dur = .45) {
  sfx(t, 'pop', .7);
  tl.fromTo(sel, Object.assign({ scale: 0, opacity: 0 }, from), { scale: 1, opacity: 1, x: 0, y: 0, rotation: 0, duration: dur, ease: 'back.out(2.2)', immediateRender: false }, t);
}
function enter(sel, t, dx = 0, dy = 0) { // Figur laeuft/rutscht ins Bild (kein Zoom)
  sfx(t, 'step', .6);
  tl.fromTo(sel, { x: dx, y: dy, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: .4, ease: 'power3.out', immediateRender: false }, t);
}
function draw(path, t, dur) {
  sfx(t, 'stretch', .35);
  const len = path.getTotalLength(); gsap.set(path, { strokeDasharray: len, strokeDashoffset: len });
  tl.to(path, { strokeDashoffset: 0, duration: dur, ease: 'power1.inOut' }, t);
}
function counter(el, t, from, to, dur, fmt = v => Math.round(v)) {
  const o = { v: from };
  tl.to(o, { v: to, duration: dur, ease: 'power1.out', onUpdate: () => el.textContent = fmt(o.v) }, t);
  tl.call(() => el.textContent = fmt(from), null, t - 0.001);
}
function head(el, cls) { return el.querySelector('.' + cls + ' .hd'); }
function tilt(el, cls, deg, t, dur = .5) { tl.to(head(el, cls), { rotation: deg, svgOrigin: '200 385', duration: dur, ease: 'back.out(1.8)' }, t); }
// Arm animieren (Hand-Ziel von a nach b, optional hin und her)
function armTo(el, cls, side, a, b, t, dur, repeat = 0) {
  const box = el.querySelector('.' + cls); const svg = box.querySelector('svg'); const n = box.dataset.n; const o = { k: 0 };
  tl.to(o, { k: 1, duration: dur, ease: 'sine.inOut', repeat, yoyo: repeat > 0,
    onUpdate: () => setArm(svg, n, side, [a[0] + (b[0] - a[0]) * o.k, a[1] + (b[1] - a[1]) * o.k]) }, t);
}
// ---- Gefuehle + Gedanken ----
function thought(txt, x, y, w, small = '', tx = 80, cls = 'th') {
  return `<div class="thought ${cls}" style="left:${x}px;top:${y}px;width:${w}px">${small ? `<small>${small}</small>` : ''}${txt}
    <i style="left:${tx}px;bottom:-46px;width:44px;height:44px"></i><i style="left:${tx + 40}px;bottom:-92px;width:26px;height:26px"></i></div>`;
}
function meter(label, x, y, cls, pct = 10, col = '') {
  return `<div class="meter ${cls}" style="left:${x}px;top:${y}px"><div class="lab"><span>${label}</span><span class="pc">${pct}%</span></div>
    <div class="bar"><div class="fill" style="width:${pct}%;${col ? 'background:' + col : ''}"></div></div></div>`;
}
function meterTo(m, t, from, to, dur = 1) {
  sfx(t, 'rise', .5);
  tl.fromTo(m.querySelector('.fill'), { width: from + '%' }, { width: to + '%', duration: dur, ease: 'power2.out', immediateRender: false }, t);
  counter(m.querySelector('.pc'), t, from, to, dur, v => Math.round(v) + '%');
}
function sweat(box, t, x, y, n = 3, gap = .7) {
  for (let i = 0; i < n; i++) { const d = document.createElement('div'); d.className = 'sweat'; box.appendChild(d);
    tl.fromTo(d, { left: x + (i % 2) * 30, top: y, opacity: 0, scale: .4 }, { top: y + 140, opacity: 1, scale: 1, duration: .8, ease: 'power1.in', immediateRender: false }, t + i * gap);
    tl.set(d, { opacity: 0 }, t + i * gap + .8); sfx(t + i * gap + .7, 'drip', .4); }
}
function heartbeat(h, t, d, fast = .32) { for (let k = 0; k < Math.max(1, Math.floor(d / (fast * 2.5))); k++) sfx(t + k * fast * 2.5, 'heartbeat', .6); tl.to(h, { scale: 1.3, duration: fast / 2, yoyo: true, repeat: Math.max(1, Math.floor(d / fast) * 2 - 1), ease: 'power1.inOut' }, t); }
function dropFall(box, t, x, y, y2, n = 1, gap = .5) {
  for (let i = 0; i < n; i++) { const dr = document.createElement('div'); dr.className = 'drop'; box.appendChild(dr);
    tl.fromTo(dr, { left: x + (i % 3 - 1) * 10, top: y, scale: .4, opacity: 1 }, { top: y2, scale: 1, duration: .6, ease: 'power2.in', immediateRender: false }, t + i * gap);
    tl.set(dr, { opacity: 0 }, t + i * gap + .6); sfx(t + i * gap + .55, 'drip', .5); }
}
// ---- Realistische Innenansicht: Bausteine ----
const NS = 'http://www.w3.org/2000/svg';
function rbc(x, y, r = 26, rot = 0) { // rotes Blutkoerperchen (Scheibe mit Delle)
  return `<g class="rbc" transform="translate(${x} ${y}) rotate(${rot})"><ellipse rx="${r}" ry="${r * .62}" fill="#c8102e" stroke="#7a0616" stroke-width="3"/>
    <ellipse rx="${r * .5}" ry="${r * .28}" fill="#8d0a1e" opacity=".7"/><ellipse cx="${-r * .35}" cy="${-r * .25}" rx="${r * .3}" ry="${r * .12}" fill="#ff8a9a" opacity=".55"/></g>`;
}
function platelet(x, y, r = 12) {
  const pts = Array.from({ length: 7 }, (_, i) => { const a = i / 7 * 6.283, rr = r * (i % 2 ? .55 : 1); return `${(Math.cos(a) * rr).toFixed(1)},${(Math.sin(a) * rr).toFixed(1)}`; }).join(' ');
  return `<g class="plt" transform="translate(${x} ${y})"><polygon points="${pts}" fill="#c9a0ff" stroke="#7a4fc0" stroke-width="2"/><circle r="${r * .3}" fill="#7a4fc0"/></g>`;
}
function wbc(x, y, r = 40) {
  return `<g class="wbc" transform="translate(${x} ${y})"><circle r="${r}" fill="#f4f1ff" stroke="#b9b2e0" stroke-width="3" opacity=".95"/>
    <path d="M${-r * .5} 0 Q${-r * .2} ${-r * .5} ${r * .2} ${-r * .2} Q${r * .5} ${r * .1} ${r * .1} ${r * .4} Q${-r * .4} ${r * .5} ${-r * .5} 0Z" fill="#8c6bd6"/></g>`;
}
function label(txt, x, y, lx, ly, cls = 'lb') { // Fachbeschriftung mit Linie zum Punkt (lx,ly)
  return `<svg class="abs ${cls}l" style="left:0;top:0;z-index:12;overflow:visible" width="1080" height="1920"><line x1="${x + 10}" y1="${y + 40}" x2="${lx}" y2="${ly}" stroke="#fff" stroke-width="5"/><circle cx="${lx}" cy="${ly}" r="10" fill="#fff"/></svg>
    <div class="lbl ${cls}" style="left:${x}px;top:${y}px;font-size:46px;background:#0b1a2ee6;border-color:#5ee0ff">${txt}</div>`;
}
function popLabel(el, cls, t) { pop(el.querySelector('.' + cls), t, { x: -60 }); tl.fromTo(el.querySelector('.' + cls + 'l'), { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, t); }
// Blutstrom: Koerperchen laufen in einem Band von links nach rechts (seek-sicher)
function bloodFlow(el, t, d, y0, y1, n = 22, speed = 260, cls = 'flow') {
  sfx(t, 'bubble', .35);
  const g = el.querySelector('.' + cls); const items = [];
  for (let i = 0; i < n; i++) {
    const isP = i % 6 === 5; const x0 = rnd() * 1200, y = y0 + rnd() * (y1 - y0), r = 20 + rnd() * 10;
    g.insertAdjacentHTML('beforeend', isP ? platelet(0, 0, 11) : rbc(0, 0, r, (rnd() - .5) * 70));
    items.push({ e: g.lastElementChild, x0, y, sp: speed * (.8 + rnd() * .4), wob: rnd() * 6 });
  }
  const o = { v: 0 };
  const upd = () => items.forEach(it => { const x = ((it.x0 + o.v * it.sp) % 1260) - 90; it.e.setAttribute('transform', `translate(${x.toFixed(1)} ${(it.y + Math.sin(o.v * 3 + it.wob) * 6).toFixed(1)}) rotate(${(o.v * 40 + it.wob * 30) % 360})`); });
  tl.to(o, { v: d + .5, duration: d + .5, ease: 'none', onUpdate: upd }, t);
  upd();
}
// Schwebeteilchen fuer Tiefe (Vordergrund unscharf)
function depth(el, t, d, n = 8) {
  const box = el.querySelector('.depth');
  for (let i = 0; i < n; i++) { const p = document.createElement('div'); p.className = 'part';
    const big = i < 3; const sz = big ? 90 + rnd() * 80 : 14 + rnd() * 20;
    Object.assign(p.style, { width: sz + 'px', height: sz + 'px', left: rnd() * 1000 + 'px', top: 600 + rnd() * 900 + 'px',
      background: big ? '#ffb3b355' : '#ffe0e0aa', filter: big ? 'blur(14px)' : 'blur(1px)', zIndex: big ? 18 : 6 });
    box.appendChild(p); tl.fromTo(p, { x: 0, y: 0 }, { x: (rnd() - .5) * 160, y: -60 - rnd() * 120, duration: d + .5, ease: 'none', immediateRender: false }, t);
  }
}
const inside = (img, extra = '') => `<img class="abs kibg" src="assets/${img}" style="left:0;top:0;width:1080px;height:1920px">
  <div class="abs" style="inset:0;background:linear-gradient(#08102acc 0,#08102a33 34%,#08102a00 60%,#08102a99 100%)"></div>
  <svg class="abs fx" style="left:0;top:0;z-index:8;overflow:visible" width="1080" height="1920">${extra}</svg><div class="depth"></div>`;
