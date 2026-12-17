// ---------- Folien-Liste (Folge 5 "Stubbed toe") ----------
const IMG = { nv: 'ki_nerves.jpg', xr: 'ki_xray.jpg', ice: 'ki_ice.jpg', sw: 'ki_swell.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
CAST.dad.shoes = CAST.dad.skin; // Dad ist barfuss (7 Uhr morgens)
// lila Zeh am rechten Fuss einer Figur
const TOE = (name, cx, s, cls = 'toe') => { const [x, y] = P(name, cx, F, s, 300, 1062);
  return `<div class="abs ${cls}" style="left:${x - 30}px;top:${y - 26}px;width:60px;height:52px;border-radius:50%;background:radial-gradient(#b07bff,#5a1a8a 75%);border:4px solid #2a0a40;z-index:9"></div>`; };
// Tischbein (Code)
const LEG = (x) => `<div class="abs tleg" style="left:${x}px;top:1180px;width:70px;height:500px;background:linear-gradient(90deg,#8a5a32,#b07a48 50%,#7a4a26);border:6px solid #4a2a12;border-radius:8px;z-index:7"></div>`;
// Grosser Fuss von oben (Code) fuer die Schritte
const FOOT = (extra = '') => `<svg class="abs ft" style="left:190px;top:600px;z-index:6" width="700" height="1000" viewBox="0 0 700 1000">
  <path d="M150 260 Q120 120 260 110 Q520 100 600 260 Q650 420 600 640 Q560 900 380 980 Q200 1000 170 800 Q130 560 150 260Z" fill="#eab896" stroke="#b07a58" stroke-width="12"/>
  <circle cx="230" cy="130" r="72" fill="#eab896" stroke="#b07a58" stroke-width="10"/><circle cx="345" cy="105" r="52" fill="#eab896" stroke="#b07a58" stroke-width="10"/>
  <circle cx="440" cy="120" r="46" fill="#eab896" stroke="#b07a58" stroke-width="10"/><circle cx="520" cy="160" r="42" fill="#eab896" stroke="#b07a58" stroke-width="10"/>
  <circle class="lt" cx="590" cy="225" r="40" fill="#9a5ad0" stroke="#4a1a70" stroke-width="10"/>${extra}</svg>`;

// 1 Hook: Dad stoesst sich den Zeh
{ const cx = 600, s = .95;
slide(0, 'set red', `<div class="rays"></div>${title('DAD STUBS HIS', 'TOE!', '#b07bff')}
  ${ch('dad', { mood: 'pain', L: [60, 330], R: [340, 330] }, cx, F, s, 'd1')}${TOE('dad', cx, s)}${LEG(820)}<div class="stars"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.d1'), t + .2, 18); pop(el.querySelector('.toe'), t + .3, { scale: 0 });
    tl.to(el.querySelector('.toe'), { scale: 1.3, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t + .7);
    const [x, y] = P('dad', cx, F, s, 300, 1062); const st = el.querySelector('.stars');
    for (let i = 0; i < 5; i++) { const q = document.createElement('div'); q.className = 'abs'; q.innerHTML = '&#9733;';
      Object.assign(q.style, { left: x - 30 + 'px', top: y - 60 + 'px', fontSize: '70px', color: '#ffd23a', webkitTextStroke: '4px #111', zIndex: 12 }); st.appendChild(q);
      tl.fromTo(q, { x: 0, y: 0, opacity: 0 }, { x: Math.cos(i * 1.26) * 160, y: -120 + Math.sin(i * 1.26) * 80, opacity: 1, rotation: 200, duration: .6, ease: 'power2.out', immediateRender: false }, t + .3 + i * .05); }
    sfx(t + .25, 'hit', .8); pop(el.querySelector('.title'), t + .1, { x: -300 });
  }, 'cut', false); }

// 2 Hook: dann sagt er einen Mythos (Silhouette)
slide(at('h1', 'Then'), 'set dark', `${title('THEN HE SAYS', 'A TOTAL MYTH!', '#ff5a4a')}
  ${ch('dad', { mood: 'happy', L: [70, 170], R: [330, 170] }, 540, F, S, 'd1')}<div class="qs"></div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #b07bff)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #b07bff)', duration: .6 }, t + d - .7);
    const qs = el.querySelector('.qs');
    [[150, 760, -20], [880, 700, 18], [900, 1120, -8], [130, 1160, 12]].forEach(([x, y, r], i) => {
      const q = document.createElement('div'); q.className = 'abs'; q.textContent = '?';
      Object.assign(q.style, { left: x + 'px', top: y + 'px', fontSize: '200px', color: '#b07bff', webkitTextStroke: '6px #111', zIndex: 14 });
      qs.appendChild(q); pop(q, t + .3 + i * .25, { rotation: r * 3 }); tl.to(q, { rotation: r, y: -30, duration: 1.2, yoyo: true, repeat: 1 }, t + .8 + i * .25);
    });
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL');

// 3 Freitag 7 Uhr: Dad kommt barfuss in die Kueche
slide(at('a1'), 'set', `${title('FRIDAY', '7:00 AM', '#3d7bff')}
  ${ch('dad', { mood: 'happy', L: [70, 200], R: [330, 330] }, 420, F, S, 'd1')}${LEG(820)}
  <div class="abs zz" style="left:560px;top:640px;font-size:90px;color:#3d7bff;-webkit-text-stroke:5px #111;z-index:10">Z z</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.d1'), t, -500, 0); sfx(t + .2, 'step', .5); sfx(t + .6, 'step', .5);
    pop(el.querySelector('.zz'), t + .6, { y: 60 }); tl.to(el.querySelector('.zz'), { y: -60, opacity: .3, duration: 1.2, yoyo: true, repeat: 1 }, t + 1);
    pop(el.querySelector('.tleg'), t + .3, { y: 300 });
  }, 'slideL');

// 4 "Ow! My toe!"
{ const cx = 700, s = S;
slide(at('a2'), 'set red', `${title('OUCH!', 'TABLE LEG!', '#ff2a3d')}
  ${ch('dad', { mood: 'shock', L: [60, 120], R: [340, 120] }, cx, F, s, 'd1')}${TOE('dad', cx, s)}${LEG(900)}
  <div class="bubble b1" style="left:40px;top:600px">OW! MY TOE!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.d1'), t + .05, 30); flash(t, '#ff2a3d');
    pop(el.querySelector('.toe'), t + .1, { scale: 0 }); shake(el.querySelector('.tleg'), t, 10);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Erst ZAP, 2 Sekunden spaeter Schmerz (Titelwechsel bei "Then")
slide(at('a2b'), 'set blur', `${title('FIRST:', 'A SHARP ZAP!', '#ffd23a', '#111')}<div class="w2">${title('2 SECONDS LATER:', 'A DEEP ACHE', '#ff2a3d')}</div>
  <svg class="abs zap" style="left:360px;top:620px;z-index:10" width="360" height="560" viewBox="0 0 360 560"><path d="M210 0 L60 300 L170 300 L110 560 L320 220 L200 220 L280 0Z" fill="#ffd23a" stroke="#111" stroke-width="14" stroke-linejoin="round"/></svg>
  <div class="ache"></div><div class="abs tm" style="left:380px;top:1150px;font-size:110px;color:#fff;-webkit-text-stroke:6px #111;paint-order:stroke fill;z-index:12">0.0 S</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.zap'), t + .05, { scale: 3 }, .25); flash(t + .05, '#ffd23a', .7); sfx(t + .05, 'zap', .8);
    const a = wordT('a2b', 'Then'); counter(el.querySelector('.tm'), t + .3, 0, 2, Math.max(.6, a - t), v => v.toFixed(1) + ' S'); sfx(t + .4, 'tick', .4); sfx(t + .9, 'tick', .4);
    tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.zap'), { opacity: 0, scale: .5, duration: .3 }, a);
    const ac = el.querySelector('.ache');
    for (let i = 0; i < 4; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: '490px', top: '850px', width: '100px', height: '100px', border: '14px solid #ff2a3d', borderRadius: '50%', zIndex: 9 }); ac.appendChild(c);
      tl.fromTo(c, { scale: .3, opacity: 1 }, { scale: 6, opacity: 0, duration: 1.1, repeat: 2, ease: 'power1.out', immediateRender: false }, a + .1 + i * .28); }
    sfx(a + .1, 'heartbeat', .6); sfx(a + .9, 'heartbeat', .6);
  }, 'slideL', false);

// 6 Dad will hart wirken (Gefuehle)
{ const cx = 760, [hx, hy] = P('dad', cx, F, S, 40, 200);
slide(at('a2b', 'And'), 'set', `${title('DAD TRIES', 'TO LOOK TOUGH', '#ff5a4a')}
  ${ch('dad', { mood: 'worried', L: [60, 760], R: [340, 760] }, cx, F, S, 'd1')}${TOE('dad', cx, S)}
  ${thought("DON'T CRY IN FRONT<br>OF THE KIDS...", 30, 640, 470, 'DAD THINKS', 340)}
  ${meter('PAIN', 60, 1180, 'mp')}<div class="heart hd2" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.th'), t + .2, { y: 60 });
    pop(el.querySelector('.mp'), t + .2, { x: 200 }); meterTo(el.querySelector('.mp'), t + .3, 20, 90, .9);
    heartbeat(el.querySelector('.hd2'), t + .2, d, .26); sweat(el.querySelector('.fx'), t + .3, hx, hy, 3, .45);
  }, 'slideL'); }

// 7 Dads Mythos: wackeln geht, also nicht gebrochen
{ const cx = 620, [tx, ty] = P('dad', cx, F, S, 300, 1062);
const DAD7 = `${ch('dad', { mood: 'proud', L: [60, 330], R: [380, 100] }, cx, F, S, 'd1')}${TOE('dad', cx, S)}`;
slide(at('a3'), 'set', `${title("DAD'S LOGIC:", 'NOT BROKEN!', '#ff5a4a')}${DAD7}
  <div class="bubble b1" style="left:30px;top:560px;font-size:58px;--tx:300px">I CAN WIGGLE IT!</div>
  <div class="abs wg" style="left:${tx + 40}px;top:${ty - 90}px;font-size:80px;color:#111;z-index:12">)))</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15);
    tl.to(el.querySelector('.toe'), { rotation: 25, duration: .12, yoyo: true, repeat: Math.floor(d / .12) }, t + .4);
    pop(el.querySelector('.wg'), t + .4, { x: -60 }); sfx(t + .4, 'wiggle', .6);
  }, 'slideU');

// 8 WRONG!
slide(at('a4'), 'set grey', `${DAD7}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WRONG!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.toe')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut'); }

// 9 KI-Roentgen: gebrochen und trotzdem beweglich
slide(at('a4', 'still'), 'inside', `${inside(IMG.xr, `<g class="crk"></g>`)}
  ${title('A BROKEN TOE', 'CAN STILL MOVE', '#ff2a3d')}
  ${label('HAIRLINE CRACK', 60, 1180, 740, 990, 'lk')}<div class="zoomtag">X-RAY</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.15, filter: 'brightness(2.2)' }, { scale: 1, filter: 'brightness(1)', duration: .7, ease: 'power2.out', immediateRender: false }, t); sfx(t, 'glitch', .6);
    const g = el.querySelector('.crk');
    g.insertAdjacentHTML('beforeend', `<path class="cl" d="M738 915 L760 940 L748 958 L772 985" stroke="#ff2a3d" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="120" stroke-dashoffset="120"/>`);
    tl.to(g.querySelector('.cl'), { strokeDashoffset: 0, duration: .4 }, t + .3); sfx(t + .3, 'crackle', .5);
    g.insertAdjacentHTML('beforeend', `<circle cx="760" cy="950" r="70" fill="none" stroke="#ff2a3d" stroke-width="10"/>`);
    tl.fromTo(g.lastElementChild, { scale: .4, opacity: 0, svgOrigin: '760 950' }, { scale: 1.2, opacity: 1, duration: .4, yoyo: true, repeat: Math.floor(d / .4), immediateRender: false }, t + .4);
    popLabel(el, 'lk', t + .6);
  }, 'wipe', false);

// 10 "Let's zoom in" – Dr. Liam schrumpft in den Zeh
{ const cx = 800, s = .85, [nx, ny] = P('dad', cx, F, s, 300, 1062);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 320, F, S, 'l1')}${ch('dad', { mood: 'worried' }, cx, F, s, 'd1')}${TOE('dad', cx, s)}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 320, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 11 KI: 2 Nerven, schneller Nerv 30 m/s (Titelwechsel bei "Fast")
slide(at('b2'), 'inside', `${inside(IMG.nv, `<g class="fp"></g>`)}
  ${title('YOUR TOE HAS', '2 PAIN NERVES', '#ffd23a', '#111')}<div class="w2">${title('FAST NERVE:', 'UP TO 30 M/S', '#ffd23a', '#111')}</div>
  ${label('FAST NERVE', 600, 560, 700, 820, 'lf')}${label('SLOW NERVE', 40, 1300, 300, 1120, 'ls')}
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1340, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'lf', t + .5); popLabel(el, 'ls', t + .8); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const a = wordT('b2', 'Fast'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    const g = el.querySelector('.fp');
    for (let i = 0; i < 5; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="900" cy="840" r="26" fill="#fff6a0" stroke="#ffd23a" stroke-width="8"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, y: 0, opacity: 1 }, { x: -940, y: -40, opacity: 1, duration: .5, repeat: Math.floor((d - (a - t)) / .5), ease: 'none', immediateRender: false }, a + .1 + i * .1); }
    sfx(a + .1, 'zap', .6); sfx(a + .6, 'zap', .5); depth(el, t, d);
  }, 'wipe', false);

// 12 KI: langsamer Nerv 1 m/s, darum kommt der Schmerz spaeter
slide(at('b3'), 'inside', `${inside(IMG.nv, `<g class="sp"></g>`)}
  ${title('SLOW NERVE:', 'ABOUT 1 M/S', '#ff2a3d')}
  <div class="abs" style="left:80px;top:1150px;width:920px;height:250px;border-radius:30px;background:#08102acc;border:6px solid #fff;z-index:11"></div>
  <div class="abs" style="left:110px;top:1175px;font-size:52px;color:#ffd23a;z-index:12">ZAP</div><div class="abs" style="left:110px;top:1295px;font-size:52px;color:#ff5a5a;z-index:12">ACHE</div>
  <div class="abs r1" style="left:300px;top:1180px;width:20px;height:56px;border-radius:28px;background:#ffd23a;z-index:12"></div>
  <div class="abs r2" style="left:300px;top:1300px;width:20px;height:56px;border-radius:28px;background:#ff5a5a;z-index:12"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    const g = el.querySelector('.sp');
    for (let i = 0; i < 3; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="900" cy="1090" r="22" fill="#ff8a8a" stroke="#e8303a" stroke-width="8"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, y: 0 }, { x: -940, y: 30, duration: d, ease: 'none', immediateRender: false }, t + .2 + i * .6); }
    tl.to(el.querySelector('.r1'), { width: 640, duration: .4, ease: 'power2.out' }, t + .4); sfx(t + .4, 'zap', .5);
    tl.to(el.querySelector('.r2'), { width: 640, duration: Math.max(1, d - .8), ease: 'none' }, t + .4); sfx(t + .6, 'rise', .5);
    depth(el, t, d);
  }, 'cut', false);

// 13 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'HOW TO HELP DAD?', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:100px;top:600px;font-size:58px">HOW DO WE HELP DAD?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 14 Schritt 1: hinsetzen, Fuss hochlegen
slide(at('c2'), 'set', `${title('STEP 1', 'SIT + RAISE THE FOOT', '#2ee66b')}
  <div class="abs cush" style="left:150px;top:1380px;width:780px;height:170px;border-radius:70px;background:#3d6a9c;border:8px solid #1f3a5c;z-index:5"></div>
  ${FOOT()}<svg class="abs up" style="left:860px;top:760px;z-index:9" width="160" height="360" viewBox="0 0 160 360"><path d="M80 20 L150 140 L105 140 L105 340 L55 340 L55 140 L10 140Z" fill="#2ee66b" stroke="#111" stroke-width="10" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.cush'), t + .1, { y: 300 });
    tl.fromTo(el.querySelector('.ft'), { y: 500 }, { y: 0, duration: .7, ease: 'back.out(1.4)', immediateRender: false }, t + .3); sfx(t + .4, 'rise', .5);
    pop(el.querySelector('.up'), t + .6, { y: 200 }); tl.to(el.querySelector('.up'), { y: -30, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t + 1);
  }, 'slideU', false);

// 15 Schritt 2: Eis im Handtuch, bis 20 Minuten (KI-Foto)
slide(at('c3'), 'inside', `${inside(IMG.ice, `<g class="snow"></g>`)}
  ${title('STEP 2', 'ICE PACK IN A TOWEL', '#2ee66b')}
  <div class="abs tmr" style="left:320px;top:1080px;padding:10px 40px;border-radius:30px;background:#08102acc;border:6px solid #5ee0ff;font-size:110px;color:#fff;z-index:12">0 MIN</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.tmr'), t + .3, { scale: 0 });
    counter(el.querySelector('.tmr'), t + .4, 0, 20, Math.max(1, d - .6), v => Math.round(v) + ' MIN'); sfx(t + .4, 'tick', .4); sfx(t + 1.2, 'tick', .4);
    const g = el.querySelector('.snow');
    for (let i = 0; i < 14; i++) { const x = 80 + rnd() * 920; g.insertAdjacentHTML('beforeend', `<text x="${x}" y="500" font-size="60" fill="#e8f8ff">&#10052;</text>`);
      tl.fromTo(g.lastElementChild, { y: 0, opacity: 0 }, { y: 600 + rnd() * 300, opacity: 1, rotation: 180, svgOrigin: `${x} 480`, duration: 2, repeat: 1, ease: 'none', immediateRender: false }, t + i * .12); }
    sfx(t + .2, 'wind', .4);
  }, 'slideU', false);

// 16 Schritt 3: breite Schuhe, an den Nachbarzeh kleben (Titelwechsel bei "You")
slide(at('c4'), 'set', `${title('STEP 3', 'WIDE, COMFY SHOES', '#2ee66b')}<div class="w2">${title('TAPE IT TO THE', 'NEXT TOE + PADDING', '#2ee66b')}</div>
  ${FOOT(`<g class="tp" opacity="0"><rect x="470" y="150" width="170" height="60" rx="14" fill="#f4f4f4" stroke="#9fb8c8" stroke-width="6" transform="rotate(32 555 180)"/><circle cx="555" cy="190" r="14" fill="#fff8d8"/></g>
    <path class="sh" d="M110 320 Q90 120 280 60 Q560 30 650 260 Q700 460 640 700" stroke="#3d7bff" stroke-width="22" fill="none" stroke-dasharray="1400" stroke-dashoffset="1400"/>`)}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.ft'), t, { y: 300 });
    tl.to(el.querySelector('.sh'), { strokeDashoffset: 0, duration: .9 }, t + .4); sfx(t + .4, 'stretch', .5);
    const a = wordT('c4', 'You'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.sh'), { opacity: .2, duration: .3 }, a);
    tl.fromTo(el.querySelector('.tp'), { opacity: 0, y: -200 }, { opacity: 1, y: 0, duration: .4, ease: 'back.out(1.6)', immediateRender: false }, a + .3); sfx(a + .5, 'pop', .6);
  }, 'cut', false);

// 17 Eine Stunde spaeter: es pocht noch
{ const cx = 760, [tx, ty] = P('dad', cx, F, S, 300, 1062);
slide(at('c5'), 'set', `${title('1 HOUR LATER', 'STILL THROBS', '#b07bff')}
  ${ch('dad', { mood: 'worried', L: [60, 760], R: [340, 760] }, cx, F, S, 'd1')}${TOE('dad', cx, S)}
  ${meter('PAIN', 60, 1180, 'mp', 70)}<div class="thr"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.mp'), t + .1); meterTo(el.querySelector('.mp'), t + .2, 70, 60, 1);
    const r = el.querySelector('.thr');
    for (let i = 0; i < 3; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: tx - 30 + 'px', top: ty - 30 + 'px', width: '60px', height: '60px', border: '8px solid #b07bff', borderRadius: '50%', zIndex: 10 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 4, opacity: 0, duration: .8, repeat: 2, immediateRender: false }, t + .2 + i * .27); }
    sfx(t + .2, 'heartbeat', .5); sfx(t + 1, 'heartbeat', .5);
  }, 'slideL'); }

// 18 Mom hat eine alte Idee
slide(at('c5', 'And'), 'set', `${title('MOM HAS', 'AN OLD IDEA', '#b07bff')}
  ${ch('mom', { mood: 'happy', L: [300, 160], R: [100, 560] }, 760, F, .9, 'o1')}
  ${thought('MY MOM SAID:<br>"HEAT HELPS!"', 30, 640, 470, 'MEMORY', 320, 'th mem')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.o1'), t, 300, 0);
    const th = el.querySelector('.mem'); gsap.set(th, { filter: 'sepia(.6)' }); pop(th, t + .3, { y: 60 });
  }, 'slideL');

// 19 Mom: Waermflasche -> bei d2 nur Titelwechsel (Regel 9)
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S FIX:", 'HOT WATER BOTTLE!', '#b07bff')}
  ${ch('dad', { mood: 'worried' }, 330, F, S, 'd1')}${TOE('dad', 330, S)}
  ${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 820, F, .9, 'o1')}
  <div class="abs hwb" style="left:560px;top:1060px;width:200px;height:150px;border-radius:50px;background:#e84a2a;border:8px solid #8a1a0a;z-index:10"></div>
  <div class="w2">${title('LOTS OF PEOPLE', 'DO THAT', '#111')}</div>
  <div class="bubble b1" style="left:480px;top:560px;font-size:56px;--tx:300px">PUT HEAT ON IT!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    pop(el.querySelector('.hwb'), t + .5, { y: -300 }); sfx(t + .6, 'squish', .5);
    tl.to(el.querySelector('.hwb'), { boxShadow: '0 0 60px 30px #ff8a00', duration: .4, yoyo: true, repeat: 3 }, t + .8);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.o1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false);

// 20 KI: Waerme in den ersten 2 Tagen = mehr Schwellung
slide(at('d2', 'But'), 'inside', `${inside(IMG.sw, `<g class="hw"></g>`)}
  ${title('HEAT IN THE FIRST 2 DAYS:', 'MORE SWELLING', '#ff2a3d')}
  ${label('LEAKY VESSELS', 40, 1260, 380, 860, 'lv')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); flash(t, '#ff8a00', .4);
    tl.fromTo(el.querySelector('.kibg'), { scale: 1 }, { scale: 1.08, duration: d, ease: 'none', immediateRender: false }, t);
    const g = el.querySelector('.hw');
    for (let i = 0; i < 5; i++) { const x = 300 + i * 120;
      g.insertAdjacentHTML('beforeend', `<path d="M${x} 560 q20 -30 0 -60 q-20 -30 0 -60" stroke="#ff8a00" stroke-width="12" fill="none" stroke-linecap="round"/>`);
      tl.fromTo(g.lastElementChild, { y: 60, opacity: 0 }, { y: -40, opacity: 1, duration: .7, repeat: Math.floor(d / .7), ease: 'none', immediateRender: false }, t + i * .1); }
    popLabel(el, 'lv', t + .5); sfx(t + .3, 'rise', .5); sfx(t + .9, 'bubble', .4); depth(el, t, d);
  }, 'wipe', false);

// 21 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 22 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO SEE A DOCTOR', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['TOE POINTS WRONG WAY', "IT'S THE BIG TOE", 'NO BETTER IN A FEW DAYS'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:48px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    [0, 1, 2].forEach(i => { pop(el.querySelector('.c' + i), t + .4 + i * .6, { x: 400 }); tl.to(el.querySelector('.c' + i), { background: '#ff2a3d', color: '#fff', duration: .2, yoyo: true, repeat: 3 }, t + .7 + i * .6); });
  }, 'slideU', false);

// 23 Geschafft: Eis
slide(at('e1'), 'set', `${title('PHEW!', 'ICE IT IS!', '#5ee0ff', '#111')}
  ${ch('dad', { mood: 'happy', L: [40, 110], R: [360, 110] }, 380, F, S, 'd1')}${ch('zoe', { mood: 'proud', L: [60, 400], R: [340, 400] }, 820, F, S, 'z1')}
  <div class="conf"></div>${meter('PAIN', 640, 1180, 'mg', 80)}<div class="emo er" style="left:600px;top:560px;background:#13994a">BETTER!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.d1'), t, 0, 200); pop(el.querySelector('.title'), t + .1, { y: -150 });
    pop(el.querySelector('.mg'), t + .1); meterTo(el.querySelector('.mg'), t + .2, 80, 10, .8); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.z1'), { y: -40, duration: .2, yoyo: true, repeat: 3, ease: 'power1.out' }, t + .2);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#b07bff'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
  }, 'cut', false);

// 24 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">A: BEE STING</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:52px;display:flex;align-items:center;justify-content:center;z-index:6">B: BITTEN TONGUE</div>`,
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
