// ---------- Folien-Liste (Folge 6 "Muscle cramp") ----------
const IMG = { cr: 'ki_cramp.jpg', td: 'ki_tendon.jpg', bn: 'ki_banana.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
// harte, rote Wade am rechten Bein einer Figur
const CALF = (name, cx, s, cls = 'calf', ff = F) => { const [x, y] = P(name, cx, ff, s, 241, 770);
  return `<div class="abs ${cls}" style="left:${x - 42 * s}px;top:${y - 70 * s}px;width:${84 * s}px;height:${140 * s}px;border-radius:50%;background:radial-gradient(#ff6a5a,#b0101a 75%);border:${5 * s}px solid #4a0508;z-index:9;box-shadow:0 0 30px 10px #ff2a3d88"></div>`; };
// Fussball
const BALL = (x, y, r = 70, cls = 'ball') => `<svg class="abs ${cls}" style="left:${x - r}px;top:${y - r}px;z-index:9" width="${2 * r}" height="${2 * r}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#fff" stroke="#111" stroke-width="6"/><path d="M50 30 L68 43 L61 64 L39 64 L32 43Z" fill="#111"/><path d="M50 30 L50 6 M68 43 L90 36 M61 64 L74 86 M39 64 L26 86 M32 43 L10 36" stroke="#111" stroke-width="5"/></svg>`;
// Banane (Code)
const BAN = (x, y, w = 200, cls = 'ban') => `<svg class="abs ${cls}" style="left:${x - w / 2}px;top:${y - w / 2}px;z-index:11" width="${w}" height="${w}" viewBox="0 0 200 200"><path d="M30 40 Q40 150 170 160 Q120 130 80 40Z" fill="#ffd93a" stroke="#7a5a10" stroke-width="8" stroke-linejoin="round"/><path d="M28 32 L40 48" stroke="#5a3a10" stroke-width="12" stroke-linecap="round"/></svg>`;
// Bein von der Seite (Code) fuer die Schritte
const LEGSIDE = (extra = '') => `<svg class="abs lg" style="left:40px;top:760px;z-index:6" width="1000" height="700" viewBox="0 0 1000 700">
  <rect x="0" y="250" width="1000" height="40" rx="20" fill="#5a3a22" opacity=".5"/>
  <path d="M0 120 L420 140 Q520 110 640 150 Q720 180 760 200 L760 250 L0 250Z" fill="#f6d0b1" stroke="#c89470" stroke-width="10"/>
  <path class="cv" d="M430 240 Q560 300 720 250 L720 240Z" fill="#f6d0b1" stroke="#c89470" stroke-width="10"/>
  <ellipse class="cm" cx="580" cy="230" rx="140" ry="44" fill="#ff2a3d" opacity=".55"/>
  <g class="ft"><path d="M760 200 L790 40 Q800 0 840 10 Q870 20 860 60 L840 250 L760 250Z" fill="#f6d0b1" stroke="#c89470" stroke-width="10"/></g>${extra}</svg>`;

// 1 Hook: Zoes Wade blockiert
{ const cx = 560, s = 1.05, FF = 1400;
slide(0, 'set red', `<div class="rays"></div>${title("ZOE'S CALF", 'LOCKS UP!', '#ff2a3d')}
  ${ch('zoe', { mood: 'pain', L: [40, 380], R: [360, 380] }, cx, FF, s, 'z1')}${CALF('zoe', cx, s, 'calf', FF)}<div class="lks"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.z1'), t + .2, 16); pop(el.querySelector('.calf'), t + .3, { scale: 0 });
    tl.to(el.querySelector('.calf'), { scale: 1.25, duration: .25, yoyo: true, repeat: Math.floor(d / .25) }, t + .7);
    const [x, y] = P('zoe', cx, FF, s, 241, 770); const lk = el.querySelector('.lks');
    for (let i = 0; i < 3; i++) { const q = document.createElement('div'); q.className = 'abs'; q.innerHTML = '&#128274;';
      Object.assign(q.style, { left: x + 60 + i * 20 + 'px', top: y - 160 + i * 110 + 'px', fontSize: '80px', zIndex: 12, filter: 'grayscale(1) brightness(2)' }); lk.appendChild(q);
      pop(q, t + .4 + i * .15, { scale: 0, rotation: 90 }); }
    sfx(t + .25, 'crackle', .7); sfx(t + .5, 'hit', .6); pop(el.querySelector('.title'), t + .1, { x: -300 });
  }, 'cut', false); }

// 2 Hook: Dad greift zu einem Snack, der nicht rechtzeitig hilft
{ const cx = 540, [hx, hy] = P('dad', cx, F, S, 350, 110);
slide(at('h1', 'And'), 'set dark', `${title('DAD GRABS A SNACK', "THAT CAN'T HELP IN TIME", '#ffd23a', '#111')}
  ${ch('dad', { mood: 'proud', L: [70, 300], R: [350, 110] }, cx, F, S, 'd1')}${BAN(hx, hy, 220)}
  <div class="abs clk" style="left:60px;top:700px;font-size:150px;z-index:12">&#9200;</div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #ffd23a)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #ffd23a)', duration: .6 }, t + d - .7);
    pop(el.querySelector('.ban'), t + .3, { scale: 0, rotation: -90 }); tl.to(el.querySelector('.ban'), { rotation: 15, duration: .3, yoyo: true, repeat: 4 }, t + .8);
    pop(el.querySelector('.clk'), t + .6, { scale: 0 }); tl.to(el.querySelector('.clk'), { rotation: 12, duration: .08, yoyo: true, repeat: 15 }, t + 1); sfx(t + 1, 'tick', .5);
    pop(el.querySelector('.title'), t, { y: -200 }); sfx(t + .3, 'pop', .5);
  }, 'slideL'); }

// 3 Freitag 19 Uhr, Zoe kommt vom Fussball
{ const cx = 560, [hx, hy] = P('zoe', cx, F, S, 40, 200);
slide(at('a1'), 'set', `${title('FRIDAY', '7:00 PM', '#3d7bff')}
  ${ch('zoe', { mood: 'happy', L: [40, 260], R: [360, 680] }, cx, F, S, 'z1')}${BALL(870, 1560, 70)}
  <div class="abs sc" style="left:560px;top:560px;padding:12px 30px;border-radius:24px;background:#13994a;color:#fff;font-size:54px;z-index:10">LONG SOCCER GAME</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.z1'), t, -500, 0); sfx(t + .2, 'step', .5); sfx(t + .5, 'step', .5);
    tl.fromTo(el.querySelector('.ball'), { x: -700, rotation: -720 }, { x: 0, rotation: 0, duration: .8, ease: 'power2.out', immediateRender: false }, t + .2); sfx(t + .9, 'pop', .5);
    sweat(el.querySelector('.fx'), t + .5, hx, hy, 3, .5);
  }, 'slideL'); }

// 4 "Ow! My leg! It's stuck!"
{ const cx = 600, s = S;
slide(at('a2'), 'set red', `${title('OW!', "IT'S STUCK!", '#ff2a3d')}
  ${ch('zoe', { mood: 'shock', L: [30, 120], R: [370, 120] }, cx, F, s, 'z1')}${CALF('zoe', cx, s)}
  <div class="bubble b1" style="left:60px;top:560px">OW! MY LEG!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.z1'), t + .05, 30); flash(t, '#ff2a3d');
    pop(el.querySelector('.calf'), t + .1, { scale: 0 }); sfx(t + .1, 'crackle', .6);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Wade steinhart -> Titelwechsel bei "Zoe": Angst + Dad panisch
{ const cz = 330, cd = 800, [hx, hy] = P('dad', cd, F, S, 40, 200);
slide(at('a2b'), 'set', `${title('HER CALF IS', 'ROCK HARD', '#ff2a3d')}<div class="w2">${title('ZOE: SCARED', 'DAD: PANICS', '#ff5a4a')}</div>
  ${ch('zoe', { mood: 'pain', L: [40, 700], R: [360, 700] }, cz, F, S, 'z1')}${CALF('zoe', cz, S)}
  ${ch('dad', { mood: 'shock', L: [20, 60], R: [380, 60] }, cd, F, S, 'd1')}
  <div class="abs rk" style="left:${P('zoe', cz, F, S, 241, 770)[0] + 50}px;top:${P('zoe', cz, F, S, 241, 770)[1] - 230}px;padding:8px 20px;border-radius:16px;background:#666;color:#fff;font-size:44px;border:5px solid #222;z-index:12">ROCK!</div>
  ${meter('PANIC', 600, 1180, 'mp')}<div class="fx"></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 }); pop(el.querySelector('.rk'), t + .3, { scale: 0 }); sfx(t + .3, 'hit', .6);
    tl.set([el.querySelector('.d1'), el.querySelector('.mp')], { opacity: 0 }, t);
    const a = wordT('a2b', 'Zoe'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.d1'), { opacity: 1 }, a); enter(el.querySelector('.d1'), a, 400, 0); shake(el.querySelector('.z1'), a, 10);
    tl.set(el.querySelector('.mp'), { opacity: 1 }, a + .2); pop(el.querySelector('.mp'), a + .2, { x: 200 }); meterTo(el.querySelector('.mp'), a + .3, 10, 100, .7);
    sweat(el.querySelector('.fx'), a + .3, hx, hy, 3, .35); sfx(a + .3, 'rise', .5);
  }, 'slideL'); }

// 6 Dad: Banane essen!
{ const cx = 720, [hx, hy] = P('dad', cx, F, S, 340, 100);
const DAD6 = `${ch('dad', { mood: 'proud', L: [60, 330], R: [340, 100] }, cx, F, S, 'd1')}${BAN(hx, hy, 230)}${ch('zoe', { mood: 'pain' }, 250, F, .85, 'z1')}${CALF('zoe', 250, .85)}`;
slide(at('a3'), 'set', `${title("DAD'S FIX:", 'EAT A BANANA!', '#ffd23a', '#111')}${DAD6}
  <div class="bubble b1" style="left:330px;top:560px;font-size:56px;--tx:340px">POTASSIUM!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15);
    pop(el.querySelector('.ban'), t + .3, { y: -300, rotation: 180 }); tl.to(el.querySelector('.ban'), { scale: 1.15, duration: .25, yoyo: true, repeat: Math.floor(d / .25) }, t + .8); sfx(t + .4, 'pop', .6);
  }, 'slideU');

// 7 NOT NOW!
slide(at('a4'), 'set grey', `${DAD6}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">NOT NOW!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.ban'), el.querySelector('.z1'), el.querySelector('.calf')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut'); }

// 8 KI: Banane im Magen, 30+ Minuten bis ins Blut
slide(at('a4', 'banana'), 'inside', `${inside(IMG.bn, `<g class="bb"></g>`)}
  ${title('BANANA TO BLOOD:', '30+ MINUTES', '#ffd23a', '#111')}
  ${label('STOMACH', 640, 560, 520, 760, 'ls')}
  <div class="abs tmr" style="left:300px;top:1150px;padding:10px 40px;border-radius:30px;background:#08102acc;border:6px solid #ffd23a;font-size:110px;color:#fff;z-index:12">0 MIN</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.2, filter: 'blur(8px)' }, { scale: 1.03, filter: 'blur(0px)', duration: 1, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'ls', t + .5); pop(el.querySelector('.tmr'), t + .3, { scale: 0 });
    counter(el.querySelector('.tmr'), t + .4, 0, 30, Math.max(1, d - .5), v => Math.round(v) + ' MIN'); sfx(t + .4, 'tick', .4); sfx(t + 1.2, 'tick', .4); sfx(t + 2, 'tick', .4);
    const g = el.querySelector('.bb');
    for (let i = 0; i < 6; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="${560 + (i % 3) * 70}" cy="${1060 + (i % 2) * 60}" r="16" fill="#f2dc78" opacity=".9"/>`);
      tl.fromTo(g.lastElementChild, { y: 0, opacity: 0 }, { y: 120, opacity: .9, duration: 1.4, repeat: 2, ease: 'sine.inOut', immediateRender: false }, t + .3 + i * .2); }
    sfx(t + .5, 'gulp', .5); depth(el, t, d);
  }, 'wipe', false);

// 9 Wettrennen: Krampf vorbei, bevor die Banane ankommt
slide(at('a4', 'Most'), 'set blur', `${title('MOST CRAMPS:', 'SECONDS TO 10 MIN', '#2ee66b')}
  <div class="abs" style="left:60px;top:760px;width:960px;height:420px;border-radius:30px;background:#08102acc;border:6px solid #fff;z-index:11"></div>
  <div class="abs" style="left:100px;top:800px;font-size:56px;color:#ff5a5a;z-index:12">CRAMP</div><div class="abs" style="left:100px;top:1000px;font-size:56px;color:#ffd23a;z-index:12">BANANA</div>
  <div class="abs r1" style="left:100px;top:880px;width:20px;height:70px;border-radius:35px;background:#ff5a5a;z-index:12"></div>
  <div class="abs r2" style="left:100px;top:1080px;width:20px;height:70px;border-radius:35px;background:#ffd23a;z-index:12"></div>
  <div class="abs dn" style="left:640px;top:870px;font-size:64px;color:#2ee66b;-webkit-text-stroke:4px #111;z-index:13">OVER!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); tl.set(el.querySelector('.dn'), { opacity: 0 }, t);
    tl.to(el.querySelector('.r1'), { width: 520, duration: Math.min(1.4, d * .5), ease: 'power1.out' }, t + .3); sfx(t + .3, 'rise', .5);
    pop(el.querySelector('.dn'), t + .3 + Math.min(1.4, d * .5), { scale: 0 }); sfx(t + .3 + Math.min(1.4, d * .5), 'ding', .6);
    tl.to(el.querySelector('.r2'), { width: 360, duration: Math.max(1, d - .4), ease: 'none' }, t + .3);
  }, 'cut', false);

// 10 "Let's zoom in" – Dr. Liam schrumpft in die Wade
{ const cx = 760, s = 1, [nx, ny] = P('zoe', cx, F, s, 241, 770);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 300, F, S, 'l1')}${ch('zoe', { mood: 'pain' }, cx, F, s, 'z1')}${CALF('zoe', cx, s)}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.l1'), { scale: .03, x: nx - 300, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 11 KI: zu viele Signale -> Fasern ziehen sich zusammen (Titelwechsel bei "So")
slide(at('b2'), 'inside', `${inside(IMG.cr, `<g class="sg"></g>`)}
  ${title('TIRED MUSCLE:', 'TOO MANY SIGNALS', '#ffd23a', '#111')}<div class="w2">${title('ALL FIBERS TIGHTEN', "AND WON'T LET GO", '#ff2a3d')}</div>
  ${label('NERVE', 700, 520, 560, 420, 'ln')}${label('MUSCLE FIBERS', 40, 1300, 300, 1100, 'lm')}
  ${ch('liam', { mood: 'proud', R: [380, 200] }, 950, 1560, .22, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    popLabel(el, 'ln', t + .5); popLabel(el, 'lm', t + .8); pop(el.querySelector('.ml'), t + .3, { y: 100 });
    const g = el.querySelector('.sg'); const a = wordT('b2', 'So');
    [[330, 780], [760, 760], [540, 700]].forEach(([ex, ey], k) => {
      for (let i = 0; i < 4; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="540" cy="300" r="20" fill="#fff6a0" stroke="#ffd23a" stroke-width="6"/>`);
        tl.fromTo(g.lastElementChild, { x: 0, y: 0, opacity: 1 }, { keyframes: [{ x: 0, y: 220, duration: .25 }, { x: ex - 540, y: ey - 300, duration: .25 }], repeat: Math.max(1, Math.floor((a - t) / .5)), ease: 'none', immediateRender: false }, t + .4 + i * .12 + k * .05); } });
    sfx(t + .5, 'zap', .5); sfx(t + 1, 'zap', .5); sfx(t + 1.5, 'zap', .5);
    tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.to(el.querySelector('.kibg'), { scaleX: .9, scaleY: 1.1, duration: .25, yoyo: true, repeat: Math.floor((d - (a - t)) / .25) }, a); sfx(a, 'squish', .7); sfx(a + .5, 'crackle', .5);
    flash(a, '#ff2a3d', .5); depth(el, t, d);
  }, 'wipe', false);

// 12 KI: Dehnen zieht am Sensor in der Sehne (Titelwechsel bei "It")
slide(at('b3'), 'inside', `${inside(IMG.td, `<g class="sn"></g>`)}
  ${title('STRETCHING PULLS', 'A TINY SENSOR', '#5ee0ff', '#111')}<div class="w2">${title('SENSOR TO MUSCLE:', 'RELAX!', '#2ee66b')}</div>
  ${label('TENDON', 680, 1120, 600, 1300, 'lt')}${label('SENSOR', 60, 1180, 500, 1040, 'lse')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); popLabel(el, 'lt', t + .4); popLabel(el, 'lse', t + .7);
    tl.fromTo(el.querySelector('.kibg'), { scaleY: 1 }, { scaleY: 1.06, duration: 1, ease: 'sine.inOut', yoyo: true, repeat: 1, immediateRender: false }, t); sfx(t + .2, 'stretch', .6);
    const g = el.querySelector('.sn');
    g.insertAdjacentHTML('beforeend', `<circle cx="540" cy="1040" r="70" fill="none" stroke="#5ee0ff" stroke-width="12"/>`);
    tl.fromTo(g.lastElementChild, { scale: .5, opacity: 1, svgOrigin: '540 1040' }, { scale: 2.2, opacity: 0, duration: .7, repeat: Math.floor(d / .7), ease: 'power1.out', immediateRender: false }, t + .5);
    const a = wordT('b3', 'It'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    for (let i = 0; i < 4; i++) { g.insertAdjacentHTML('beforeend', `<circle cx="540" cy="1040" r="20" fill="#bff0ff" stroke="#5ee0ff" stroke-width="6"/>`);
      tl.fromTo(g.lastElementChild, { x: 0, y: 0, opacity: 1 }, { x: 280, y: -340, opacity: 1, duration: .5, repeat: Math.max(1, Math.floor((d - (a - t)) / .5)), ease: 'none', immediateRender: false }, a + .1 + i * .12); }
    sfx(a + .1, 'sparkle', .6); tl.to(el.querySelector('.kibg'), { filter: 'hue-rotate(0deg) saturate(.8) brightness(1.1)', duration: .6 }, a + .3); depth(el, t, d);
  }, 'cut', false);

// 13 Max fragt
slide(at('c1'), 'set', `${title('BIG BROTHER MAX', 'WHAT DO WE DO?', '#3d7bff')}
  ${ch('max', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'm1')}<div class="bubble b1" style="left:80px;top:560px;font-size:58px">SO WHAT DO WE DO?</div>`,
  (el, t, d) => { enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 14 Schritt 1: Bein strecken, Zehen zum Knie, 30 Sekunden
slide(at('c2'), 'set', `${title('STEP 1', 'TOES TOWARD THE KNEE', '#2ee66b')}
  ${LEGSIDE(`<path class="ar" d="M900 20 Q760 -60 640 40" stroke="#2ee66b" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/><path class="ah" d="M600 60 L690 -10 L680 70Z" fill="#2ee66b" opacity="0"/>`)}
  <div class="abs tmr" style="left:320px;top:1130px;padding:10px 40px;border-radius:30px;background:#08102acc;border:6px solid #2ee66b;font-size:110px;color:#fff;z-index:12">0 S</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.lg'), t, { x: -500 });
    tl.to(el.querySelector('.ar'), { strokeDashoffset: 0, duration: .5 }, t + .4); tl.to(el.querySelector('.ah'), { opacity: 1, duration: .1 }, t + .85);
    tl.to(el.querySelector('.ft'), { rotation: -22, svgOrigin: '800 250', duration: .6, ease: 'power2.out' }, t + .6); sfx(t + .6, 'stretch', .6);
    tl.to(el.querySelector('.cm'), { opacity: .15, duration: Math.max(1, d - 1) }, t + 1);
    pop(el.querySelector('.tmr'), t + .5, { scale: 0 }); counter(el.querySelector('.tmr'), t + .6, 0, 30, Math.max(1, d - .8), v => Math.round(v) + ' S'); sfx(t + 1, 'tick', .4); sfx(t + 2, 'tick', .4);
  }, 'slideU', false);

// 15 Schritt 2: Wade sanft reiben
slide(at('c3'), 'set', `${title('STEP 2', 'GENTLY RUB THE CALF', '#2ee66b')}
  ${LEGSIDE(`<g class="hd"><ellipse cx="580" cy="300" rx="90" ry="60" fill="#eab896" stroke="#b07a58" stroke-width="10"/><path d="M500 280 Q470 340 520 360" stroke="#b07a58" stroke-width="8" fill="none"/></g>
    <path class="rb" d="M480 380 A110 40 0 1 0 690 380" stroke="#2ee66b" stroke-width="14" fill="none" stroke-dasharray="20 20"/>`)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); gsap.set(el.querySelector('.ft'), { rotation: -22, svgOrigin: '800 250' });
    tl.fromTo(el.querySelector('.hd'), { x: -60 }, { x: 60, duration: .3, yoyo: true, repeat: Math.floor(d / .3), ease: 'sine.inOut', immediateRender: false }, t + .2);
    tl.to(el.querySelector('.rb'), { strokeDashoffset: -200, duration: d, ease: 'none' }, t); sfx(t + .3, 'wiggle', .5);
    tl.to(el.querySelector('.cm'), { opacity: .05, duration: d }, t);
  }, 'cut', false);

// 16 Schritt 3: ein bisschen herumgehen
{ const cx = 300;
slide(at('c4'), 'set', `${title('STEP 3', 'WALK AROUND A LITTLE', '#2ee66b')}
  ${ch('zoe', { mood: 'happy', L: [40, 700], R: [360, 700] }, cx, F, S, 'z1')}<div class="fps"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.z1'), { x: 0 }, { x: 480, duration: Math.max(1, d - .2), ease: 'none', immediateRender: false }, t + .1);
    tl.to(el.querySelector('.z1'), { y: -18, duration: .2, yoyo: true, repeat: Math.floor(d / .2), ease: 'sine.inOut' }, t + .1);
    const f = el.querySelector('.fps'); const n = Math.max(3, Math.floor(d / .4));
    for (let i = 0; i < n; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: 220 + i * (480 / n) + 'px', top: (i % 2 ? 1700 : 1740) + 'px', width: '60px', height: '34px', borderRadius: '50%', background: '#2ee66b', zIndex: 4 }); f.appendChild(p);
      pop(p, t + .3 + i * .4, { scale: 0 }); sfx(t + .3 + i * .4, 'step', .4); }
  }, 'slideL', false); }

// 17 Krampf weg, Wade noch wund -> Titelwechsel bei "And": Mom will schnell helfen
{ const cz = 330;
slide(at('c5'), 'set', `${title('CRAMP GONE,', 'BUT STILL SORE', '#b07bff')}<div class="w2">${title('MOM WANTS', 'TO HELP FAST', '#b07bff')}</div>
  ${ch('zoe', { mood: 'worried', L: [40, 700], R: [360, 700] }, cz, F, S, 'z1')}
  ${meter('SORE', 60, 1180, 'mp', 50)}${ch('mom', { mood: 'worried', L: [40, 120], R: [360, 120] }, 800, F, .9, 'o1')}`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title'); tl.set(w2, { opacity: 0 }, t);
    pop(t1, t, { x: 300 }); pop(el.querySelector('.mp'), t + .1); meterTo(el.querySelector('.mp'), t + .2, 50, 40, 1); sfx(t + .3, 'pop', .4);
    tl.set(el.querySelector('.o1'), { opacity: 0 }, t);
    const a = wordT('c5', 'And'); tl.to(t1, { opacity: 0, duration: .15 }, a); tl.set(w2, { opacity: 1 }, a); pop(w2, a, { y: -150 }, .3);
    tl.set(el.querySelector('.o1'), { opacity: 1 }, a); enter(el.querySelector('.o1'), a, 400, 0); sfx(a + .1, 'whoosh', .5);
  }, 'slideL'); }

// 18 Mom: Schmerztablette -> bei d2 nur Titelwechsel (Regel 9)
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title("MOM'S FIX:", 'A PAINKILLER!', '#b07bff')}
  ${ch('zoe', { mood: 'worried' }, 300, F, S, 'z1')}
  ${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 820, F, .9, 'o1')}
  <div class="abs pill" style="left:560px;top:1060px;width:190px;height:80px;border-radius:40px;background:linear-gradient(90deg,#fff 50%,#3d7bff 50%);border:7px solid #111;z-index:10"></div>
  <div class="w2">${title('LOTS OF PEOPLE', 'DO THAT', '#111')}</div>
  <div class="bubble b1" style="left:420px;top:560px;font-size:52px;--tx:360px">QUICK, TAKE A PILL!</div>
  <div class="bigx" style="left:290px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(t1, t, { y: -200 });
    pop(el.querySelector('.pill'), t + .5, { y: -300, rotation: 360 }); sfx(t + .6, 'pop', .5);
    const m = wordT('d2', 'Lots');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to(el.querySelector('.b1'), { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.o1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false);

// 19 Krampf vorbei, bevor die Tablette wirkt (zwei Uhren)
slide(at('d2', 'But'), 'set blur', `${title('THE CRAMP IS OVER', 'BEFORE THE PILL WORKS', '#2ee66b')}
  ${['CRAMP', 'PILL'].map((s, i) => `<div class="abs ck${i}" style="left:${90 + i * 480}px;top:820px;width:420px;height:420px;border-radius:50%;background:#08102acc;border:10px solid ${i ? '#3d7bff' : '#ff5a5a'};z-index:11"></div>
    <div class="abs hn${i}" style="left:${295 + i * 480}px;top:860px;width:12px;height:170px;border-radius:6px;background:#fff;transform-origin:50% 100%;z-index:12"></div>
    <div class="abs" style="left:${90 + i * 480}px;top:1270px;width:420px;text-align:center;font-size:64px;color:${i ? '#7aa8ff' : '#ff8a8a'};-webkit-text-stroke:4px #111;z-index:12">${s}</div>`).join('')}
  <div class="abs ok" style="left:190px;top:960px;font-size:110px;color:#2ee66b;-webkit-text-stroke:6px #111;z-index:13">DONE</div>
  <div class="abs wt" style="left:640px;top:980px;font-size:76px;color:#fff;-webkit-text-stroke:5px #111;z-index:13">WAIT...</div>`,
  (el, t, d) => {
    tl.set([el.querySelector('.ok'), el.querySelector('.wt')], { opacity: 0 }, t);
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.ck0'), t + .1, { scale: 0 }); pop(el.querySelector('.ck1'), t + .25, { scale: 0 });
    tl.fromTo(el.querySelector('.hn0'), { rotation: 0 }, { rotation: 360, duration: .9, ease: 'power1.inOut', immediateRender: false }, t + .3);
    pop(el.querySelector('.ok'), t + 1.2, { scale: 0 }); sfx(t + 1.2, 'ding', .6);
    tl.fromTo(el.querySelector('.hn1'), { rotation: 0 }, { rotation: 120, duration: Math.max(1, d - .4), ease: 'none', immediateRender: false }, t + .3);
    pop(el.querySelector('.wt'), t + 1.5, { y: 60 }); sfx(t + .4, 'tick', .4); sfx(t + 1.6, 'tick', .4);
  }, 'cut', false);

// 20 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 21 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'WHEN TO SEE A DOCTOR', '#ff2a3d')}
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 260, F, S, 'l1')}
  ${['LASTS OVER 10 MIN', 'COMES BACK A LOT', 'NUMB OR SWOLLEN'].map((s, i) => `<div class="card c${i}" style="left:470px;top:${720 + i * 200}px;width:580px;height:160px;font-size:50px;display:flex;align-items:center;justify-content:center;text-align:center;z-index:6">${s}</div>`).join('')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.l1'), t + .1, -300, 0);
    [0, 1, 2].forEach(i => { pop(el.querySelector('.c' + i), t + .4 + i * .7, { x: 400 }); sfx(t + .4 + i * .7, 'pop', .4); tl.to(el.querySelector('.c' + i), { borderColor: '#ff2a3d', duration: .2, yoyo: true, repeat: 3 }, t + .7 + i * .7); });
  }, 'slideU', false);

// 22 Geschafft: Zoe rennt wieder
{ const cx = 420;
slide(at('e1'), 'set', `${title('PHEW!', 'ZOE RUNS AGAIN!', '#2ee66b')}
  ${ch('zoe', { mood: 'proud', L: [20, 120], R: [380, 120] }, cx, F, S, 'z1')}${BALL(820, 1560, 70)}
  <div class="conf"></div><div class="emo er" style="left:600px;top:600px;background:#13994a">IT'S GONE!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.z1'), t, -300, 0); pop(el.querySelector('.title'), t + .1, { y: -150 }); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.z1'), { y: -50, duration: .2, yoyo: true, repeat: 5, ease: 'power1.out' }, t + .3);
    tl.fromTo(el.querySelector('.ball'), { x: 0, y: 0, rotation: 0 }, { x: 300, y: -500, rotation: 540, duration: .8, ease: 'power2.out', immediateRender: false }, t + .5); sfx(t + .5, 'hit', .5);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#2ee66b'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
    sfx(t + .1, 'sparkle', .5);
  }, 'cut', false); }

// 23 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:40px;top:1190px;width:490px;height:140px;font-size:56px;display:flex;align-items:center;justify-content:center;z-index:6">A: SUNBURN</div>
  <div class="card cb" style="left:550px;top:1190px;width:490px;height:140px;font-size:52px;display:flex;align-items:center;justify-content:center;z-index:6">B: BRAIN FREEZE</div>`,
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
