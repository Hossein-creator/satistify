// ---------- Folien-Liste (Folge 8 "Pins and needles") ----------
const IMG = { nv: 'ki_nerve.jpg', fi: 'ki_fire.jpg', an: 'ki_ankle.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// rechter Fuss einer Figur (Bildschirm-Koordinaten)
const FOOT = (name, cx, s, ff = F) => P(name, cx, ff, s, 251, 850);
// "Ameisenkribbeln": flackernde Punkte (wie TV-Rauschen) um den Fuss
function fizz(el, box, t, d, x, y, n = 26, r = 110, col = ['#ffffff', '#9ad8ff', '#ffd23a']) {
  for (let i = 0; i < n; i++) { const q = document.createElement('div'); q.className = 'abs';
    const a = rnd() * 6.283, rr = 20 + rnd() * r, sz = 8 + rnd() * 14;
    Object.assign(q.style, { left: x + Math.cos(a) * rr * 1.3 - sz / 2 + 'px', top: y + Math.sin(a) * rr * .7 - sz / 2 + 'px', width: sz + 'px', height: sz + 'px', borderRadius: i % 3 ? '50%' : '2px', background: col[i % col.length], zIndex: 13, boxShadow: '0 0 12px #fff' });
    box.appendChild(q);
    tl.fromTo(q, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1.2, duration: .07 + rnd() * .08, yoyo: true, repeat: Math.max(1, Math.floor(d / .12)), ease: 'none', immediateRender: false }, t + rnd() * .3); }
  sfx(t, 'crackle', .45);
}
// "Zzz" ueber dem schlafenden Fuss
const ZZZ = (x, y, cls = 'zz') => `<div class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:14;font-size:90px;color:#9ad8ff;-webkit-text-stroke:5px #111">Z<span style="font-size:70px">z</span><span style="font-size:50px">z</span></div>`;
// Zeichenblock + Stift (Code)
const PAD = (x, y, cls = 'pad') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:10" width="260" height="200" viewBox="0 0 260 200"><rect x="10" y="10" width="240" height="180" rx="10" fill="#fff" stroke="#111" stroke-width="7"/><path d="M40 140 Q80 60 120 120 T200 80" stroke="#ff5a4a" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="190" cy="50" r="22" fill="#ffd23a" stroke="#111" stroke-width="5"/><rect class="pen" x="150" y="110" width="90" height="16" rx="8" fill="#3d7bff" stroke="#111" stroke-width="4" transform="rotate(-35 195 118)"/></svg>`;
// Bein von der Seite (Code) fuer Schritt 2
const LEGSIDE = (extra = '') => `<svg class="abs lg" style="left:40px;top:760px;z-index:6" width="1000" height="700" viewBox="0 0 1000 700">
  <rect x="0" y="250" width="1000" height="40" rx="20" fill="#5a3a22" opacity=".5"/>
  <path d="M0 120 L420 140 Q520 110 640 150 Q720 180 760 200 L760 250 L0 250Z" fill="#ff7fae" stroke="#c0507e" stroke-width="10"/>
  <g class="ft"><path d="M760 200 L790 40 Q800 0 840 10 Q870 20 860 60 L840 250 L760 250Z" fill="#f6d0b1" stroke="#c89470" stroke-width="10"/>
  <g class="toes">${[0, 1, 2, 3, 4].map(i => `<circle cx="${800 + i * 14}" cy="${18 + i * 6}" r="${14 - i * 1.5}" fill="#f6d0b1" stroke="#c89470" stroke-width="6"/>`).join('')}</g></g>
  <ellipse class="glow" cx="810" cy="140" rx="110" ry="140" fill="#9ad8ff" opacity=".45"/>${extra}</svg>`;

// 1 Hook: Zoes Fuss ist eingeschlafen
{ const cx = 560, s = 1.05, FF = 1460, [fx, fy] = FOOT('zoe', cx, s, FF);
slide(0, 'set red', `<div class="rays"></div>${title("ZOE'S FOOT", 'FELL ASLEEP!', '#3d7bff')}
  ${ch('zoe', { mood: 'shock', L: [40, 380], R: [360, 380] }, cx, FF, s, 'z1')}${ZZZ(fx + 40, fy - 260)}<div class="fz"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.z1'), t + .2, 14); fizz(el, el.querySelector('.fz'), t + .2, d, fx, fy, 30);
    pop(el.querySelector('.zz'), t + .4, { scale: 0, rotation: -40 }); tl.to(el.querySelector('.zz'), { y: -40, duration: .5, yoyo: true, repeat: Math.floor(d / .5) }, t + .8);
    pop(el.querySelector('.title'), t + .1, { x: -300 }); sfx(t + .5, 'wiggle', .5);
  }, 'cut', false); }

// 2 Hook: Dad brüllt den schlechtesten Rat
{ const cx = 540;
slide(at('h1', 'Then'), 'set dark', `${title('DAD YELLS', 'STOMP ON IT!', '#ff5a4a')}
  ${ch('dad', { mood: 'shock', L: [20, 60], R: [380, 60] }, cx, F, S, 'd1')}
  <div class="stamp st" style="top:1020px;left:140px;font-size:150px">STOMP!</div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #ff5a4a)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #ff5a4a)', duration: .6 }, t + d - .7);
    tl.set(el.querySelector('.st'), { opacity: 0 }, t); const w = wordT('h1', 'stomp');
    pop(el.querySelector('.st'), w, { scale: 3, rotation: -20 }, .3); shake(el.querySelector('.cam'), w + .1, 30); sfx(w + .1, 'boom', .6);
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL'); }

// 3 Donnerstag 15 Uhr: Zoe sitzt 40 Minuten auf dem Fuss und malt
{ const cx = 520;
slide(at('a1'), 'set', `${title('THURSDAY', '3:00 PM', '#3d7bff')}
  ${ch('zoe', { mood: 'happy', L: [140, 640], R: [300, 640] }, cx, F, S, 'z1')}${PAD(cx - 130, 1060)}
  <div class="abs tmr" style="left:620px;top:600px;padding:10px 34px;border-radius:30px;background:#08102acc;border:6px solid #3d7bff;font-size:90px;color:#fff;z-index:12">0 MIN</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.z1'), t, -500, 0);
    tl.set(el.querySelector('.pad'), { opacity: 0 }, t); pop(el.querySelector('.pad'), t + .3, { y: 200 });
    tl.to(el.querySelector('.pen'), { x: 30, y: -10, duration: .2, yoyo: true, repeat: Math.floor(d / .2) }, t + .6); sfx(t + .7, 'stretch', .3); sfx(t + 1.5, 'stretch', .3);
    tl.set(el.querySelector('.tmr'), { opacity: 0 }, t); pop(el.querySelector('.tmr'), t + .4, { scale: 0 });
    counter(el.querySelector('.tmr'), t + .5, 0, 40, Math.max(1, d - .6), v => Math.round(v) + ' MIN'); sfx(t + .8, 'tick', .4); sfx(t + 1.6, 'tick', .4); sfx(t + 2.4, 'tick', .4);
  }, 'slideL'); }

// 4 "My foot is all fizzy!"
{ const cx = 600, [fx, fy] = FOOT('zoe', cx, S);
slide(at('a2'), 'set red', `${title('MY FOOT!', "IT'S ALL FIZZY!", '#3d7bff')}
  ${ch('zoe', { mood: 'shock', L: [30, 120], R: [370, 120] }, cx, F, S, 'z1')}
  <div class="bubble b1" style="left:40px;top:560px;font-size:58px">I CAN'T FEEL IT!</div><div class="fz"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.z1'), t + .05, 24); flash(t, '#3d7bff');
    fizz(el, el.querySelector('.fz'), t + .1, d, fx, fy, 34); pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Wie TV-Rauschen -> Titelwechsel bei "Zoe": Angst + Dad erinnert sich an seinen Trainer
{ const cz = 330, cd = 800, [fx, fy] = FOOT('zoe', cz, S), [hx, hy] = P('dad', cd, F, S, 40, 200);
slide(at('a2b'), 'set', `${title('IT BUZZES LIKE', 'TV STATIC', '#3d7bff')}<div class="w2">${title('ZOE: SCARED', 'DAD: OLD MEMORY', '#ff5a4a')}</div>
  ${ch('zoe', { mood: 'worried', L: [40, 700], R: [360, 700] }, cz, F, S, 'z1')}
  <div class="abs tv" style="left:${fx - 20}px;top:${fy - 330}px;width:300px;height:220px;border-radius:24px;border:10px solid #111;z-index:12;overflow:hidden;background:repeating-linear-gradient(0deg,#ddd 0 6px,#555 6px 9px,#fff 9px 13px,#222 13px 16px)"></div>
  ${ch('dad', { mood: 'worried', L: [20, 400], R: [380, 400] }, cd, F, S, 'd1')}
  ${thought('STOMP IT OFF,<br>KID!', 560, 640, 440, 'COACH, 1995', 120, 'th')}
  ${meter('SCARED', 40, 1180, 'mp')}<div class="fz"></div><div class="w3">${title("DAD'S FIX:", 'STOMP IT AWAKE!', '#ff5a4a')}</div>
  <div class="bubble b3" style="left:420px;top:600px;font-size:56px;--tx:380px">JUMP ON IT!</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); fizz(el, el.querySelector('.fz'), t, d, fx, fy, 20);
    tl.set(el.querySelector('.tv'), { opacity: 0 }, t); pop(el.querySelector('.tv'), t + .3, { scale: 0 }); sfx(t + .35, 'glitch', .5);
    tl.fromTo(el.querySelector('.tv'), { backgroundPositionY: '0px' }, { backgroundPositionY: '320px', duration: d, ease: 'steps(40)', immediateRender: false }, t + .3);
    tl.set([el.querySelector('.d1'), el.querySelector('.mp'), el.querySelector('.th')], { opacity: 0 }, t);
    const a = wordT('a2b', 'Zoe'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.mp'), { opacity: 1 }, a); pop(el.querySelector('.mp'), a, { x: -200 }); meterTo(el.querySelector('.mp'), a + .1, 10, 90, .7); heartbeat(el.querySelector('.z1'), a, .9, .3);
    const b = wordT('a2b', 'and'); tl.to(el.querySelector('.tv'), { opacity: 0, duration: .2 }, b);
    tl.set(el.querySelector('.d1'), { opacity: 1 }, b); enter(el.querySelector('.d1'), b, 400, 0);
    tl.set(el.querySelector('.th'), { opacity: 1 }, b + .4); pop(el.querySelector('.th'), b + .4, { scale: 0 });
    tl.fromTo(el.querySelector('.th'), { filter: 'sepia(0)' }, { filter: 'sepia(.8)', duration: .4, immediateRender: false }, b + .8);
    const w3 = el.querySelector('.w3 .title'); tl.set([w3, el.querySelector('.b3')], { opacity: 0 }, t);
    const c = at('a3'); tl.to([w2, el.querySelector('.th'), el.querySelector('.mp')], { opacity: 0, duration: .15 }, c);
    tl.set(w3, { opacity: 1 }, c); pop(w3, c, { x: -300 }, .3); pop(el.querySelector('.b3'), c + .15);
    tl.to(el.querySelector('.d1'), { y: -60, duration: .18, yoyo: true, repeat: Math.max(1, Math.floor((d - (c - t)) / .18)), ease: 'power1.out' }, c + .2);
    for (let k = 0; k < Math.floor((d - (c - t)) / .36); k++) sfx(c + .38 + k * .36, 'step', .6);
  }, 'slideL'); }

// 6 Dad (gleiches Bild wie Folie 5, nur Titel + Sprechblase, Regel 9) -> Folie 7 nutzt DAD6
{ const cx = 720;
const DAD6 = `${ch('dad', { mood: 'proud', L: [20, 60], R: [380, 60] }, cx, F, S, 'd1')}${ch('zoe', { mood: 'worried' }, 250, F, .9, 'z1')}`;
// 7 WAIT! -> Titelwechsel bei "A": taubes Bein spürt den Boden nicht
slide(at('a4'), 'set grey', `${DAD6}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WAIT!</div><div class="w2">${title('A NUMB FOOT', "CAN'T FEEL THE FLOOR", '#ff2a3d')}</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.z1')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
    const w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    const a = wordT('a4', 'A'); tl.to([el.querySelector('.stamp'), el.querySelector('.bigx')], { opacity: 0, duration: .2 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -200 });
  }, 'cut'); }

// 8 KI: Knöchel knickt um
slide(at('a4', 'If'), 'inside', `${inside(IMG.an, `<g class="rg"></g>`)}
  ${title('IF SHE STOMPS:', 'TWISTED ANKLE', '#ff2a3d')}
  ${label('ANKLE', 60, 1300, 540, 1090, 'la')}${label('LIGAMENT', 640, 1400, 680, 1170, 'lg2')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff2a3d', .5);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, rotation: -4, filter: 'blur(8px)' }, { scale: 1.04, rotation: 3, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    const g = el.querySelector('.rg'); g.insertAdjacentHTML('beforeend', `<circle cx="700" cy="1160" r="90" fill="none" stroke="#ff2a3d" stroke-width="14"/>`);
    tl.fromTo(g.lastElementChild, { scale: .5, opacity: 1, svgOrigin: '700 1160' }, { scale: 2, opacity: 0, duration: .5, repeat: Math.floor(d / .5), immediateRender: false }, t + .4);
    popLabel(el, 'la', t + .4); popLabel(el, 'lg2', t + .7); sfx(t + .4, 'creak', .6); sfx(t + .9, 'hit', .5); depth(el, t, d);
  }, 'wipe', false);

// 9 "Let's zoom in" – Dr. Liam schrumpft in den Fuss
{ const cx = 760, s = 1, [nx, ny] = FOOT('zoe', cx, s);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('zoe', { mood: 'worried' }, cx, F, s, 'z1')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 10 KI: Nerv + Gefäss werden gequetscht (Titelwechsel bei "Sitting")
slide(at('b2'), 'inside', `${inside(IMG.nv, `<g class="sg"></g>`)}
  ${title('NERVE SIGNALS:', '120 M PER SECOND', '#ffd23a', '#111')}<div class="w2">${title('SITTING ON IT', 'SQUEEZES IT', '#ff2a3d')}</div>
  ${label('NERVE', 40, 860, 300, 1020, 'ln')}${label('BLOOD VESSEL', 520, 1420, 760, 1275, 'lv')}
  <div class="abs prs" style="left:330px;top:300px;width:420px;height:300px;z-index:9;background:linear-gradient(#000c,#0006);border-radius:0 0 200px 200px"></div>
  <div class="abs nb" style="left:380px;top:1330px;padding:10px 34px;border-radius:26px;background:#3d7bff;color:#fff;font-size:62px;z-index:12">FOOT GOES NUMB</div>
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'ln', t + .5); popLabel(el, 'lv', t + .8); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const a = wordT('b2', 'Sitting'), g = el.querySelector('.sg');
    for (let i = 0; i < 5; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="0" cy="1020" r="18" fill="#fff6a0" stroke="#ffd23a" stroke-width="6"/>`);
      tl.fromTo(g.lastElementChild, { x: -40, opacity: 1 }, { x: 1120, opacity: 1, duration: .45, repeat: Math.max(1, Math.floor((a - t) / .45)), ease: 'none', immediateRender: false }, t + .3 + i * .09);
      tl.set(g.lastElementChild, { opacity: 0 }, a + .4); }
    sfx(t + .4, 'zap', .5); sfx(t + .9, 'zap', .5); sfx(t + 1.4, 'zap', .5);
    tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.fromTo(el.querySelector('.prs'), { y: -360 }, { y: 0, duration: .4, ease: 'power2.in', immediateRender: false }, a); sfx(a + .4, 'squish', .7); shake(el.querySelector('.kibg'), a + .4, 10);
    tl.to(el.querySelector('.kibg'), { scaleY: .9, duration: .3, transformOrigin: '50% 100%' }, a + .4);
    for (let i = 0; i < 4; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="0" cy="1020" r="18" fill="#fff6a0" stroke="#ffd23a" stroke-width="6"/>`);
      tl.fromTo(g.lastElementChild, { x: -40, opacity: 0 }, { x: 420, opacity: 1, duration: .5, repeat: Math.max(1, Math.floor((d - (a - t)) / .5)), ease: 'power2.out', immediateRender: false }, a + .5 + i * .12); }
    const n = wordT('b2', 'so'); tl.set(el.querySelector('.nb'), { opacity: 0 }, t); pop(el.querySelector('.nb'), n, { y: 100 }); sfx(n + .1, 'freeze', .5);
    tl.fromTo(el.querySelector('.kibg'), { filter: 'saturate(1) brightness(1) blur(0px)' }, { filter: 'saturate(.4) brightness(.75) blur(0px)', duration: .6, immediateRender: false }, n);
    depth(el, t, d);
  }, 'wipe', false);

// 11 KI: Druck weg, Nerv feuert wild (Titelwechsel bei "That's")
slide(at('b3'), 'inside', `${inside(IMG.fi, `<g class="sp"></g>`)}
  ${title('PRESSURE OFF:', 'NERVE WAKES UP', '#5ee0ff', '#111')}<div class="w2">${title('RANDOM SIGNALS', '= THE TINGLE', '#ffd23a', '#111')}</div>
  ${label('NERVE FIBERS', 40, 1400, 400, 1100, 'lf')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); popLabel(el, 'lf', t + .5);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.12, filter: 'brightness(.6)' }, { scale: 1.02, filter: 'brightness(1.15)', duration: 1, ease: 'power2.out', immediateRender: false }, t); sfx(t + .2, 'rise', .5);
    const g = el.querySelector('.sp');
    for (let i = 0; i < 26; i++) { const x = 80 + rnd() * 920, y = 640 + rnd() * 760;
      g.insertAdjacentHTML('beforeend', `<g><circle cx="${x}" cy="${y}" r="16" fill="#fff"/><path d="M${x - 40} ${y} L${x + 40} ${y} M${x} ${y - 40} L${x} ${y + 40}" stroke="#9ad8ff" stroke-width="6"/></g>`);
      tl.fromTo(g.lastElementChild, { opacity: 0, scale: .2, svgOrigin: `${x} ${y}` }, { opacity: 1, scale: 1.3, duration: .1, yoyo: true, repeat: Math.max(1, Math.floor(d / (.3 + rnd() * .3))), repeatDelay: .15 + rnd() * .3, ease: 'none', immediateRender: false }, t + .3 + rnd() * .8); }
    for (let k = 0; k < 6; k++) sfx(t + .4 + k * .35, 'zap', .35);
    const a = wordT('b3', "That's"); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    shake(el.querySelector('.kibg'), a + .1, 8); sfx(a + .1, 'crackle', .6); depth(el, t, d);
  }, 'cut', false);

// 12 Max fragt
slide(at('c1'), 'set', `${title('BIG BROTHER MAX', 'WHAT SHOULD SHE DO?', '#3d7bff')}
  ${ch('max', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'm1')}<div class="bubble b1" style="left:80px;top:560px;font-size:58px">SO WHAT NOW?</div>`,
  (el, t, d) => { enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 13 Schritt 1: hinsetzen, Gewicht weg vom Fuss
{ const cx = 540, [fx, fy] = FOOT('zoe', cx, S);
slide(at('c2'), 'set', `${title('STEP 1', 'SIT + WEIGHT OFF', '#2ee66b')}
  <div class="abs chair" style="left:${cx - 210}px;top:1250px;width:420px;height:420px;z-index:4"><svg width="420" height="420" viewBox="0 0 420 420"><rect x="20" y="0" width="40" height="420" rx="14" fill="#8a5a30"/><rect x="20" y="200" width="380" height="50" rx="16" fill="#b8743f" stroke="#5a3a1a" stroke-width="6"/><rect x="40" y="240" width="30" height="180" fill="#8a5a30"/><rect x="350" y="240" width="30" height="180" fill="#8a5a30"/></svg></div>
  ${ch('zoe', { mood: 'worried', L: [40, 700], R: [360, 700] }, cx, F, S, 'z1')}
  <div class="abs wt" style="left:${fx + 40}px;top:${fy - 300}px;padding:8px 22px;border-radius:16px;background:#2ee66b;color:#111;font-size:50px;z-index:12">WEIGHT OFF!</div><div class="fz"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); tl.set(el.querySelector('.chair'), { opacity: 0 }, t); pop(el.querySelector('.chair'), t + .2, { x: -300 });
    tl.to(el.querySelector('.z1'), { y: 140, duration: .5, ease: 'power2.inOut' }, t + .6); sfx(t + .9, 'creak', .5);
    tl.set(el.querySelector('.wt'), { opacity: 0 }, t); pop(el.querySelector('.wt'), t + 1.1, { scale: 0 });
    fizz(el, el.querySelector('.fz'), t, Math.min(1.2, d), fx, fy + 140, 14);
  }, 'slideU', false); }

// 14 Schritt 2: Bein strecken, Zehen bewegen
slide(at('c3'), 'set', `${title('STEP 2', 'STRETCH + WIGGLE TOES', '#2ee66b')}
  ${LEGSIDE(`<path class="ar" d="M900 20 Q760 -60 640 40" stroke="#2ee66b" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/>`)}
  <div class="abs wg" style="left:740px;top:600px;font-size:70px;color:#fff;-webkit-text-stroke:5px #111;z-index:12">WIGGLE!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.lg'), t, { x: -500 });
    tl.to(el.querySelector('.ar'), { strokeDashoffset: 0, duration: .5 }, t + .3);
    tl.to(el.querySelector('.toes'), { rotation: -14, svgOrigin: '820 40', duration: .14, yoyo: true, repeat: Math.floor(d / .14) }, t + .6); sfx(t + .6, 'wiggle', .6); sfx(t + 1.4, 'wiggle', .5);
    tl.to(el.querySelector('.ft'), { rotation: -10, svgOrigin: '800 250', duration: .35, yoyo: true, repeat: Math.floor(d / .35) }, t + .5);
    tl.set(el.querySelector('.wg'), { opacity: 0 }, t); pop(el.querySelector('.wg'), t + .7, { scale: 0, rotation: 20 });
    tl.to(el.querySelector('.glow'), { opacity: .15, duration: Math.max(1, d - .5) }, t + .5);
  }, 'slideU', false);

// 15 Schritt 3: ein paar Minuten warten, Kribbeln sinkt
slide(at('c4'), 'set blur', `${title('STEP 3', 'WAIT A FEW MINUTES', '#2ee66b')}
  <div class="abs clk" style="left:390px;top:640px;width:300px;height:300px;border-radius:50%;background:#fff;border:14px solid #111;z-index:10"><div class="hand" style="position:absolute;left:142px;top:30px;width:16px;height:120px;background:#111;border-radius:8px;transform-origin:50% 100%"></div></div>
  ${meter('TINGLE', 60, 1100, 'mp', 90, '#9ad8ff')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); tl.set(el.querySelector('.clk'), { opacity: 0 }, t); pop(el.querySelector('.clk'), t + .2, { scale: 0 });
    tl.to(el.querySelector('.hand'), { rotation: 360 * 2, duration: Math.max(1, d - .4), ease: 'none' }, t + .4);
    for (let k = 0; k < 4; k++) sfx(t + .5 + k * .6, 'tick', .4);
    tl.set(el.querySelector('.mp'), { opacity: 0 }, t); pop(el.querySelector('.mp'), t + .3); meterTo(el.querySelector('.mp'), t + .6, 90, 0, Math.max(1, d - .8));
  }, 'cut', false);

// 16 Kribbeln weg -> Titelwechsel bei "And": Zoe malt sofort weiter
{ const cz = 430;
slide(at('c5'), 'set', `${title('THE FIZZ', 'IS GONE!', '#2ee66b')}<div class="w2">${title('ZOE GOES BACK', 'TO DRAWING', '#3d7bff')}</div>
  ${ch('zoe', { mood: 'happy', L: [140, 640], R: [300, 640] }, cz, F, S, 'z1')}${PAD(cz - 130, 1060)}
  <div class="abs ok" style="left:720px;top:700px;font-size:140px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); tl.set(el.querySelector('.ok'), { opacity: 0 }, t); pop(el.querySelector('.ok'), t + .3, { scale: 0 }); sfx(t + .35, 'ding', .5);
    tl.set(el.querySelector('.pad'), { opacity: 0 }, t);
    const a = wordT('c5', 'And'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.ok'), { opacity: 0, duration: .2 }, a); tl.set(el.querySelector('.pad'), { opacity: 1 }, a + .2); pop(el.querySelector('.pad'), a + .2, { y: 200 });
  }, 'slideL'); }

// 17 Zoe: wieder auf den Fuss setzen -> bei d2 nur Titelwechsel (Regel 9)
{ const cz = 540, [fx, fy] = FOOT('zoe', cz, S);
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("ZOE'S PLAN:", 'SAME SPOT AGAIN!', '#3d7bff')}
  ${ch('zoe', { mood: 'happy', L: [60, 300], R: [340, 640] }, cz, F, S, 'z1')}
  <div class="w2">${title('LOTS OF KIDS', 'DO THAT', '#111')}</div>
  <div class="bubble b1" style="left:80px;top:560px;font-size:52px">I'LL SIT ON MY FOOT AGAIN!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    tl.to(el.querySelector('.z1'), { y: 120, duration: .4, ease: 'power2.in' }, t + .8); sfx(t + 1.2, 'squish', .5);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.fromTo(el.querySelector('.z1'), { filter: 'grayscale(0) brightness(1)' }, { filter: 'grayscale(1) brightness(.6)', duration: .3, immediateRender: false }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false); }

// 18 KI: gleiche Stelle = gleicher Druck, Kribbeln kommt zurück
slide(at('d2', 'But'), 'inside', `${inside(IMG.nv, `<g class="sg2"></g>`)}
  ${title('SAME SPOT =', 'SAME SQUEEZE', '#ff2a3d')}
  <div class="abs prs" style="left:330px;top:300px;width:420px;height:300px;z-index:9;background:linear-gradient(#a3101acc,#ff2a3d55);border-radius:0 0 200px 200px"></div>
  ${label('SAME NERVE', 40, 860, 300, 1020, 'ln2')}${meter('TINGLE', 60, 1360, 'mp', 0, '#9ad8ff')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff2a3d', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.05, filter: 'hue-rotate(0deg) saturate(1)' }, { scale: 1.1, filter: 'hue-rotate(-12deg) saturate(1.5)', duration: d, ease: 'none', immediateRender: false }, t);
    tl.fromTo(el.querySelector('.prs'), { y: -360 }, { y: 0, duration: .4, ease: 'power2.in', immediateRender: false }, t + .2); sfx(t + .6, 'squish', .7); shake(el.querySelector('.kibg'), t + .6, 10);
    popLabel(el, 'ln2', t + .7); pop(el.querySelector('.mp'), t + .5); meterTo(el.querySelector('.mp'), t + 1, 0, 100, Math.max(1, d - 1.2)); depth(el, t, d);
  }, 'wipe', false);

// 19 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 20 Schritt 4: Arzt / 911
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO GET HELP', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['WON\'T GO AWAY', 'KEEPS COMING BACK', 'SUDDEN, ONE SIDE: 911'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:50px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6;${i === 2 ? 'background:#ff2a3d;color:#fff' : ''}">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    const ts = [t + .5, wordT('d4', 'keeps'), wordT('d4', 'Sudden')];
    [0, 1, 2].forEach(i => { tl.set(el.querySelector('.c' + i), { opacity: 0 }, t); pop(el.querySelector('.c' + i), ts[i], { x: 400 }); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, ts[i] + .3); });
    sfx(ts[2] + .2, 'ding', .5);
  }, 'slideU', false);

// 21 Geschafft: Füsse raus, mehr bewegen
{ const cx = 420;
slide(at('e1'), 'set', `${title('PHEW!', 'FEET OUT, MOVE MORE', '#2ee66b')}
  ${ch('zoe', { mood: 'proud', L: [20, 120], R: [380, 120] }, cx, F, S, 'z1')}
  <div class="conf"></div><div class="emo er" style="left:600px;top:600px;background:#13994a">NO MORE FIZZ!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.z1'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 }); tl.set(el.querySelector('.er'), { opacity: 0 }, t); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.z1'), { y: -50, duration: .2, yoyo: true, repeat: 5, ease: 'power1.out' }, t + .3); sfx(t + .5, 'step', .5); sfx(t + .9, 'step', .5);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 22 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:52px;display:flex;align-items:center;justify-content:center;z-index:6">A: BRAIN FREEZE</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">B: HICCUPS</div>`,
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
