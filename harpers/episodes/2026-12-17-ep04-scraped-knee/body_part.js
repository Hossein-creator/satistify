// ---------- Folien-Liste (Folge 4 "Scraped knee") ----------
const IMG = { gr: 'ki_graze.jpg', per: 'ki_peroxide.jpg', heal: 'ki_heal.jpg', rin: 'ki_rinse.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// Skateboard (Code)
const BOARD = (x, y, cls = 'brd') => `<svg class="abs ${cls}" style="left:${x}px;top:${y}px;z-index:8" width="380" height="90" viewBox="0 0 380 90">
  <rect x="10" y="14" width="360" height="34" rx="17" fill="#ff8a00" stroke="#111" stroke-width="8"/>
  <circle cx="80" cy="68" r="18" fill="#fff" stroke="#111" stroke-width="7"/><circle cx="300" cy="68" r="18" fill="#fff" stroke="#111" stroke-width="7"/></svg>`;
// Schuerfwunde am Knie einer Figur
const GRAZE = (name, cx, s, cls = 'grz', px = 150) => { const [x, y] = P(name, cx, F, s, px, 830);
  return `<div class="abs ${cls}" style="left:${x - 34}px;top:${y - 26}px;width:68px;height:52px;border-radius:50%;background:radial-gradient(#ff2a3d,#b0101a 70%);border:4px solid #6a0a10;z-index:9"></div>`; };
// Grosses Knie (Code) fuer Schritte
const KNEE = (extra = '') => `<svg class="abs kn" style="left:140px;top:640px;z-index:6" width="800" height="820" viewBox="0 0 800 820">
  <path d="M250 0 L550 0 Q600 300 580 420 Q570 520 600 820 L200 820 Q230 520 220 420 Q200 300 250 0Z" fill="#9a6440" stroke="#5a3a24" stroke-width="12"/>
  <ellipse cx="400" cy="420" rx="150" ry="110" fill="#8a5636" opacity=".6"/>
  <ellipse class="wnd" cx="400" cy="420" rx="110" ry="70" fill="#d8303a"/>
  ${[[350, 400], [420, 440], [450, 395], [380, 450]].map(([x, y]) => `<circle class="drt" cx="${x}" cy="${y}" r="9" fill="#4a3a2a"/>`).join('')}${extra}</svg>`;

// 1 Hook: Max sturzt, Knie blutet
{ const cx = 540, s = 1.0;
slide(0, 'set red', `<div class="rays"></div>${title("YOUR BROTHER", 'CRASHES!', '#ff2a3d')}
  ${ch('max', { mood: 'pain', L: [120, 760], R: [280, 760] }, cx, F, s, 'm1')}${GRAZE('max', cx, s)}${BOARD(600, 1560)}`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.m1'), t + .3, 16); pop(el.querySelector('.grz'), t + .4, { scale: 0 });
    tl.to(el.querySelector('.grz'), { scale: 1.25, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t + .8);
    tl.fromTo(el.querySelector('.brd'), { x: -400, rotation: 0 }, { x: 260, rotation: 200, duration: .8, ease: 'power2.out', immediateRender: false }, t); sfx(t + .1, 'whoosh', .5);
    pop(el.querySelector('.title'), t + .1, { x: -300 });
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

// 3 Donnerstag 16 Uhr: Max rollt auf dem Skateboard rein
slide(at('a1'), 'set', `${title('THURSDAY', '4:00 PM', '#3d7bff')}
  <div class="abs rid" style="left:0;top:0;width:1080px;height:1920px">${ch('max', { mood: 'happy', L: [10, 360], R: [390, 360] }, 540, F - 50, S, 'm1')}${BOARD(355, F - 60)}</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 });
    tl.fromTo(el.querySelector('.rid'), { x: -700 }, { x: 0, duration: 1.2, ease: 'power2.out', immediateRender: false }, t); sfx(t + .1, 'whoosh', .5);
    tl.to(el.querySelector('.rid'), { y: -14, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t + 1.2);
  }, 'slideL');

// 4 "Ow! My knee!" – Sturz
{ const cx = 640, s = S;
slide(at('a2'), 'set red', `${title('SKATEBOARD', 'CRASH!', '#ff2a3d')}
  ${ch('max', { mood: 'shock', L: [120, 760], R: [280, 760] }, cx, F, s, 'm1')}${GRAZE('max', cx, s)}${BOARD(80, 1540)}
  <div class="bubble b1" style="left:60px;top:600px">OW! MY KNEE!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.m1'), t + .05, 30); flash(t, '#ff2a3d');
    pop(el.querySelector('.grz'), t + .2, { scale: 0 });
    tl.fromTo(el.querySelector('.brd'), { x: 400, rotation: 0 }, { x: 0, rotation: -380, duration: .7, ease: 'power2.out', immediateRender: false }, t);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Max: Schmerz und Scham
{ const cx = 760, [hx, hy] = P('max', cx, F, S, 40, 180);
slide(at('a2b'), 'set', `${title('MAX FEELS', 'PAIN + SHAME', '#ff2a3d')}
  ${ch('max', { mood: 'pain', L: [120, 760], R: [280, 760] }, cx, F, S, 'm1')}${GRAZE('max', cx, S)}
  ${thought('DID ZOE<br>SEE THAT?', 40, 620, 430, 'MAX THINKS', 300)}
  ${meter('PAIN', 60, 1180, 'mf')}<div class="heart hz" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    pop(el.querySelector('.th'), t + .25, { y: 60 }); pop(el.querySelector('.mf'), t + .3, { x: 200 });
    meterTo(el.querySelector('.mf'), t + .4, 10, 80, 1.1); heartbeat(el.querySelector('.hz'), t + .3, d);
    sweat(el.querySelector('.fx'), t + .5, hx, hy, 2);
    tl.to(el.querySelector('.m1 .hd'), { filter: 'drop-shadow(0 0 0 #ff2a3d) saturate(1.6)', duration: .5 }, t + .5);
  }, 'slideL'); }

// 6 Dad + Erinnerung
{ const cx = 760, s = .9, [hx, hy] = P('dad', cx, F, s, 40, 200);
slide(at('a2b', 'And'), 'set', `${title('DAD', 'PANICS', '#ff5a4a')}
  ${ch('dad', { mood: 'worried', L: [70, 170], R: [330, 170] }, cx, F, s, 'd1')}
  ${thought('MY DAD ALWAYS USED:<br>"PEROXIDE!"', 30, 640, 470, 'MEMORY', 340, 'th mem')}
  ${meter('PANIC', 60, 1180, 'mp')}<div class="heart hd2" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.d1'), t, 300, 0);
    pop(el.querySelector('.mp'), t + .2, { x: 200 }); meterTo(el.querySelector('.mp'), t + .3, 10, 90, .9);
    heartbeat(el.querySelector('.hd2'), t + .2, d, .24); sweat(el.querySelector('.fx'), t + .3, hx, hy, 3, .45);
    const th = el.querySelector('.mem'); gsap.set(th, { filter: 'sepia(.6)' }); pop(th, t + .5, { y: 60 });
    armTo(el, 'd1', 'L', [70, 170], [90, 200], t + .2, .2, Math.floor(d / .2));
  }, 'slideL'); }

// 7 Dads Loesung: Wasserstoffperoxid, schaeumt
const [KX, KY] = P('max', 760, F, S, 150, 830);
const PER = `${ch('dad', { mood: 'happy', R: [430, 420], L: [60, 700] }, 300, F, .9, 'd1')}${ch('max', { mood: 'pain', L: [120, 760], R: [280, 760] }, 760, F, S, 'm1')}${GRAZE('max', 760, S)}
  <div class="abs btl" style="left:${KX - 180}px;top:${KY - 330}px;width:110px;height:200px;background:#5a3a1a;border:7px solid #111;border-radius:22px 22px 14px 14px;z-index:10;transform:rotate(40deg)">
    <div class="abs" style="left:10px;top:60px;width:76px;height:80px;background:#fff;border-radius:8px;font-size:22px;color:#111;text-align:center;line-height:26px;padding-top:8px">H2O2</div></div>
  <div class="foam">${Array.from({ length: 12 }, (_, i) => `<div class="abs fm" style="left:${KX - 50 + (i % 4) * 26}px;top:${KY - 40 - Math.floor(i / 4) * 24}px;width:${26 + (i % 3) * 8}px;height:${26 + (i % 3) * 8}px;border-radius:50%;background:#fff;border:3px solid #cfe0e8;z-index:11"></div>`).join('')}</div>`;
slide(at('a3'), 'set', `${title("DAD'S FIX:", 'PEROXIDE!', '#ff5a4a')}${PER}
  <div class="bubble b1" style="left:40px;top:560px;font-size:60px;--tx:200px">SEE IT BUBBLE?</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15); pop(el.querySelector('.btl'), t + .2, { y: -300 });
    el.querySelectorAll('.fm').forEach((f, i) => { pop(f, t + .6 + i * .08, { scale: 0 }, .25); tl.to(f, { y: -20, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t + .9 + i * .05); });
    sfx(t + .6, 'bubble', .6); sfx(t + 1.1, 'bubble', .5);
  }, 'slideU');

// 8 WRONG!
slide(at('a4'), 'set grey', `${PER}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WRONG!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.m1'), el.querySelector('.btl'), el.querySelector('.foam')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut');

// 9 KI: Schaum trifft auch gesunde Zellen
slide(at('a4', 'Those'), 'inside', `${inside(IMG.per, `<g class="bub"></g>`)}
  ${title('BUBBLES HIT', 'HEALTHY CELLS TOO', '#ff8a00')}
  ${label('FOAM', 680, 470, 640, 640, 'l1')}${label('HURT CELLS', 40, 1000, 380, 800, 'l2')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.08 }, { scale: 1, duration: .8, ease: 'power2.out', immediateRender: false }, t);
    const g = el.querySelector('.bub');
    for (let i = 0; i < 16; i++) { const x = 300 + rnd() * 480, y = 700 + rnd() * 120;
      g.insertAdjacentHTML('beforeend', `<circle cx="${x}" cy="${y}" r="${10 + rnd() * 16}" fill="#ffffffcc" stroke="#cfe0e8" stroke-width="3"/>`);
      tl.fromTo(g.lastElementChild, { y: 0, opacity: 1 }, { y: -160, opacity: 0, duration: .9, repeat: Math.floor(d / .9), ease: 'power1.out', immediateRender: false }, t + .2 + i * .06); }
    popLabel(el, 'l1', t + .2); popLabel(el, 'l2', t + .6);
    tl.fromTo(el.querySelector('.kibg'), { filter: 'saturate(1) brightness(1)' }, { filter: 'saturate(.6) brightness(.85)', duration: d, ease: 'none', immediateRender: false }, t + .5);
  }, 'wipe');

// 10 Heilt langsamer
slide(at('a4', 'So'), 'inside', `${inside(IMG.per)}
  ${title('SO THE GRAZE', 'HEALS SLOWER', '#ff2a3d')}
  <div class="abs" style="left:140px;top:1040px;width:800px;height:80px;border-radius:40px;background:#111c;border:6px solid #fff;z-index:12"><div class="abs hbar" style="left:8px;top:8px;width:100px;height:52px;border-radius:26px;background:#ff8a00"></div></div>
  <div class="abs" style="left:140px;top:960px;font-size:60px;color:#fff;-webkit-text-stroke:4px #111;paint-order:stroke fill;z-index:12">HEALING</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    tl.fromTo(el.querySelector('.hbar'), { width: 100 }, { width: 240, duration: d, ease: 'none', immediateRender: false }, t);
    tl.to(el.querySelector('.hbar'), { opacity: .5, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t);
  }, 'cut', false);

// 11 "Let's zoom in" – Dr. Liam schrumpft ins Knie
{ const [nx, ny] = P('max', 800, F, .85, 150, 830);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 320, F, S, 'l1')}${ch('max', { mood: 'worried' }, 800, F, .85, 'm1')}${GRAZE('max', 800, .85)}<div class="zoomtag zt">X1</div>`,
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

// 12 KI: oberste Schicht weg, Dreck drin (Titelwechsel bei "And")
slide(at('b2'), 'inside', `${inside(IMG.gr, `<g class="dirt"></g>`)}
  ${title('TOP SKIN LAYER', 'SCRAPED OFF', '#ff2a3d')}<div class="w2">${title('TINY BITS OF', 'DIRT INSIDE', '#8a6a4a')}</div>
  ${label('ONLY 0.1 MM THIN', 620, 560, 820, 650, 'la')}${label('DIRT', 40, 1000, 420, 760, 'ld')}
  ${ch('liam', { mood: 'worried', R: [380, 200] }, 950, 1300, .24, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'la', t + .5); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const a = wordT('b2', 'And'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    popLabel(el, 'ld', a + .2);
    const g = el.querySelector('.dirt');
    for (let i = 0; i < 8; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="${380 + i * 45}" cy="${740 + (i % 3) * 22}" r="14" fill="none" stroke="#ffd23a" stroke-width="6"/>`);
      tl.fromTo(g.lastElementChild, { scale: 0, opacity: 0, svgOrigin: `${380 + i * 45} ${740 + (i % 3) * 22}` }, { scale: 1.6, opacity: 1, duration: .3, yoyo: true, repeat: 3, immediateRender: false }, a + .3 + i * .08); }
    depth(el, t, d);
  }, 'wipe', false);

// 13 KI: neue Hautzellen kriechen von den Raendern
slide(at('b3'), 'inside', `${inside(IMG.heal, `<g class="arr"></g>`)}
  ${title('NEW SKIN CELLS', 'CRAWL IN', '#2ee66b')}
  ${label('NEW CELLS', 40, 1000, 330, 720, 'lc')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.12 }, { scale: 1, duration: 1, ease: 'power2.out', immediateRender: false }, t);
    const g = el.querySelector('.arr');
    [[260, 1], [820, -1]].forEach(([x, dir], k) => { for (let i = 0; i < 3; i++) {
      g.insertAdjacentHTML('beforeend', `<path d="M${x} ${700 + i * 40} l${dir * 90} 0 m${-dir * 26} -24 l${dir * 26} 24 l${-dir * 26} 24" stroke="#2ee66b" stroke-width="12" fill="none" stroke-linecap="round"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, opacity: 0 }, { x: dir * 120, opacity: 1, duration: .7, repeat: Math.floor(d / .7), ease: 'power1.inOut', immediateRender: false }, t + .3 + i * .15 + k * .1); } });
    popLabel(el, 'lc', t + .5); sfx(t + .4, 'stretch', .5); depth(el, t, d);
  }, 'cut', false);

// 14 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'HOW TO FIX IT?', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:120px;top:600px">HOW DO WE FIX IT?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 15 Schritt 1: sauberes Tuch drauf druecken
slide(at('c2'), 'set', `${title('STEP 1', 'PRESS A CLEAN CLOTH', '#2ee66b')}
  ${KNEE(`<rect class="cl" x="240" y="300" width="320" height="240" rx="26" fill="#fff" stroke="#9fb8c8" stroke-width="8"/>`)}
  <div class="abs hnd2" style="left:390px;top:780px;width:300px;height:150px;border-radius:70px;background:#e8b48e;border:8px solid #8a5a3a;z-index:8"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.kn'), t, { y: 300 });
    tl.fromTo(el.querySelector('.cl'), { y: -400, opacity: 0 }, { y: 0, opacity: 1, duration: .4, immediateRender: false }, t + .4); sfx(t + .7, 'squish', .5);
    tl.fromTo(el.querySelector('.hnd2'), { y: -500 }, { y: 0, duration: .4, immediateRender: false }, t + .7);
    tl.to(el.querySelector('.hnd2'), { y: 20, duration: .25, yoyo: true, repeat: Math.floor((d - 1.2) / .25) }, t + 1.2);
  }, 'slideU', false);

// 16 Schritt 2: unter kaltem Wasser abspuelen (Titelwechsel bei "Get")
slide(at('c3'), 'inside', `${inside(IMG.rin, `<g class="wat"></g>`)}
  ${title('STEP 2', 'RINSE: TAP WATER', '#2ee66b')}<div class="w2">${title('GET ALL', 'THE DIRT OUT', '#2ee66b')}</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    const g = el.querySelector('.wat');
    for (let i = 0; i < 10; i++) { g.insertAdjacentHTML('beforeend', `<line x1="${560 + (i % 4) * 8}" y1="820" x2="${560 + (i % 4) * 8}" y2="880" stroke="#e8f8ff" stroke-width="6" stroke-linecap="round" opacity=".9"/>`);
      tl.fromTo(g.lastElementChild, { y: 0 }, { y: 420, duration: .5, repeat: Math.floor(d / .5), ease: 'none', immediateRender: false }, t + i * .05); }
    sfx(t + .2, 'drip', .5);
    const a = wordT('c3', 'Get'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
  }, 'slideU', false);

// 17 Schritt 3: trocken tupfen, Pflaster drauf
slide(at('c4'), 'set', `${title('STEP 3', 'PAT DRY, PLASTER ON', '#2ee66b')}
  ${KNEE(`<g class="pl"><rect x="220" y="330" width="360" height="180" rx="50" fill="#f2c79a" stroke="#b8865a" stroke-width="8"/><rect x="320" y="360" width="160" height="120" rx="14" fill="#fff4e8"/>
    ${[250, 280, 520, 550].map(x => `<circle cx="${x}" cy="420" r="5" fill="#b8865a"/>`).join('')}</g>`)}
  <div class="abs ok1" style="left:800px;top:680px;font-size:180px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:12">&#10004;</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.kn'), t, { y: 300 });
    el.querySelectorAll('.kn .drt').forEach(x => gsap.set(x, { opacity: 0 }));
    tl.fromTo(el.querySelector('.pl'), { y: -500, rotation: -20, opacity: 0, svgOrigin: '400 420' }, { y: 0, rotation: 0, opacity: 1, duration: .45, ease: 'back.out(1.6)', immediateRender: false }, t + .8);
    sfx(t + 1.2, 'pop', .6); pop(el.querySelector('.ok1'), t + 1.4, { scale: 3 });
  }, 'cut', false);

// 18 Zwei Tage spaeter: es juckt
{ const cx = 760, [hx, hy] = P('max', cx, F, S, 150, 830);
slide(at('c5'), 'set', `${title('2 DAYS LATER', 'IT ITCHES!', '#ffd23a', '#111')}
  ${ch('max', { mood: 'worried', L: [140, 820], R: [280, 760] }, cx, F, S, 'm1')}
  <div class="abs" style="left:${hx - 40}px;top:${hy - 30}px;width:80px;height:56px;border-radius:16px;background:#f2c79a;border:5px solid #b8865a;z-index:9"></div>
  ${thought('SO ITCHY...', 40, 640, 420, 'MAX THINKS', 280)}${meter('ITCH', 60, 1180, 'mi', 20)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.th'), t + .2, { y: 60 }); pop(el.querySelector('.mi'), t + .1);
    meterTo(el.querySelector('.mi'), t + .3, 20, 85, 1);
    armTo(el, 'm1', 'L', [140, 820], [170, 780], t + .3, .12, Math.floor((d - .4) / .12));
  }, 'slideL'); }

// 19 Mom hat eine alte Idee
slide(at('c5', 'And'), 'set', `${title('MOM HAS', 'AN OLD IDEA', '#b07bff')}
  ${ch('mom', { mood: 'happy', L: [300, 160], R: [100, 560] }, 760, F, .9, 'o1')}
  ${thought('MY MOM SAID:<br>"AIR HEALS IT!"', 30, 640, 470, 'MEMORY', 320, 'th mem')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.o1'), t, 300, 0);
    const th = el.querySelector('.mem'); gsap.set(th, { filter: 'sepia(.6)' }); pop(th, t + .3, { y: 60 });
  }, 'slideL');

// 20 Mom: Pflaster ab -> bei d2 nur Titelwechsel (Regel 9)
{ const [px, py] = P('max', 360, F, S, 150, 830);
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S FIX:", 'LET IT BREATHE!', '#b07bff')}
  ${ch('max', { mood: 'worried' }, 360, F, S, 'm1')}${GRAZE('max', 360, S)}
  <div class="abs plst" style="left:${px - 40}px;top:${py - 30}px;width:80px;height:56px;border-radius:16px;background:#f2c79a;border:5px solid #b8865a;z-index:10"></div>
  ${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 820, F, .9, 'o1')}
  <div class="w2">${title('LOTS OF PEOPLE', 'THINK AIR HELPS', '#111')}</div>
  <div class="bubble b1" style="left:520px;top:600px;font-size:60px;--tx:300px">TAKE IT OFF!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    tl.to(el.querySelector('.plst'), { y: -700, x: 300, rotation: 300, duration: .8, ease: 'power2.in' }, t + .8); sfx(t + .8, 'whoosh', .5);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.o1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false); }

// 21 KI: feucht heilt etwa doppelt so schnell (Rennen der Balken)
slide(at('d2', 'But'), 'inside', `${inside(IMG.heal)}
  ${title('KEPT MOIST:', 'ABOUT 2X FASTER', '#2ee66b')}
  <div class="abs" style="left:80px;top:1000px;width:920px;height:300px;border-radius:30px;background:#08102acc;border:6px solid #fff;z-index:11"></div>
  <div class="abs" style="left:110px;top:1030px;font-size:56px;color:#fff;z-index:12">DRY SCAB</div><div class="abs" style="left:110px;top:1160px;font-size:56px;color:#2ee66b;z-index:12">MOIST</div>
  <div class="abs b1x" style="left:420px;top:1035px;width:20px;height:60px;border-radius:30px;background:#c08a5a;z-index:12"></div>
  <div class="abs b2x" style="left:420px;top:1165px;width:20px;height:60px;border-radius:30px;background:#2ee66b;z-index:12"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#2ee66b', .4);
    const du = Math.max(1, d - .6);
    tl.to(el.querySelector('.b1x'), { width: 270, duration: du, ease: 'none' }, t + .3);
    tl.to(el.querySelector('.b2x'), { width: 540, duration: du, ease: 'none' }, t + .3); sfx(t + .3, 'rise', .5);
    depth(el, t, d);
  }, 'wipe', false);

// 22 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 23 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO SEE A DOCTOR', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 280, F, S, 'l1')}
  ${["DIRT WON'T COME OUT", 'RED, HOT, SWOLLEN'].map((s, i) => `<div class="card c${i}" style="left:500px;top:${760 + i * 210}px;width:540px;height:160px;font-size:54px;display:flex;align-items:center;justify-content:center;z-index:6">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    [0, 1].forEach(i => { pop(el.querySelector('.c' + i), t + .4 + i * .7, { x: 400 }); tl.to(el.querySelector('.c' + i), { background: '#ff2a3d', color: '#fff', duration: .2, yoyo: true, repeat: 3 }, t + .7 + i * .7); });
  }, 'slideU', false);

// 24 Geschafft
slide(at('e1'), 'set', `${title('PHEW!', 'ALMOST GONE!', '#ffd23a', '#111')}
  ${ch('max', { mood: 'proud', L: [40, 110], R: [360, 110] }, 400, F, 1.0, 'm1')}${ch('dad', { mood: 'happy', L: [60, 700], R: [340, 700] }, 830, F, .85, 'd1')}
  <div class="conf"></div>${meter('PAIN', 640, 1180, 'mg', 80)}<div class="emo er" style="left:640px;top:600px;background:#13994a">HEALED!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.m1'), t, 0, 200); pop(el.querySelector('.title'), t + .1, { y: -150 });
    pop(el.querySelector('.mg'), t + .1); meterTo(el.querySelector('.mg'), t + .2, 80, 0, .8); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.m1'), { y: -40, duration: .2, yoyo: true, repeat: 3, ease: 'power1.out' }, t + .2);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#b07bff'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
  }, 'cut', false);

// 25 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:6">A: BEE STING</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:60px;display:flex;align-items:center;justify-content:center;z-index:6">B: STUBBED TOE</div>`,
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

