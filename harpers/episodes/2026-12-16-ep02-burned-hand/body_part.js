// ---------- Folien-Liste (Folge 2 "Burned hand") ----------
const IMG = { skin: 'ki_skin.jpg', but: 'ki_butter.jpg', bli: 'ki_blister.jpg', tap: 'ki_tap.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }
const PAN = `<svg class="abs pan" style="left:230px;top:1290px;z-index:6" width="460" height="90"><ellipse cx="160" cy="40" rx="150" ry="34" fill="#222"/><ellipse cx="160" cy="30" rx="130" ry="22" fill="#3a3a3a"/><rect x="290" y="26" width="170" height="22" rx="11" fill="#555"/></svg>`;
const STEAM = (x, y, n = 3) => Array.from({ length: n }, (_, i) => `<svg class="abs st" style="left:${x + i * 70}px;top:${y}px;z-index:7" width="60" height="220"><path d="M30 210 Q0 160 30 110 Q60 60 30 0" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/></svg>`).join('');
function steamUp(el, t, d) { el.querySelectorAll('.st').forEach((s, i) => tl.fromTo(s, { y: 40, opacity: 0 }, { y: -120, opacity: .9, duration: 1.1, repeat: Math.max(0, Math.floor(d / 1.1)), ease: 'none', immediateRender: false }, t + i * .25)); }
// Hitze-Front im Gewebe: rote Flaeche, die langsam nach unten waechst
const HEAT = (y0, cls = 'heat') => `<div class="abs ${cls}" style="left:0;top:${y0}px;width:1080px;height:10px;background:linear-gradient(#ff3a10cc,#ff7a1000);z-index:3;mix-blend-mode:screen"></div>`;

// 1 Hook: Max haelt die verbrannte Hand
{ const cx = 540, s = 1.0, [hx, hy] = P('max', cx, F, s, 330, 330);
slide(0, 'set red', `<div class="rays"></div>${title("YOUR BROTHER'S HAND", 'BURNED!', '#ff2a3d')}
  ${ch('max', { mood: 'pain', R: [330, 330], L: [260, 380] }, cx, F, s, 'm1')}
  <div class="abs glow" style="left:${hx - 90}px;top:${hy - 90}px;width:180px;height:180px;border-radius:50%;background:radial-gradient(#ff5a1aee,#ff2a0000 70%);z-index:7"></div>
  ${STEAM(hx - 90, hy - 260)}`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.m1'), t + .3, 16); steamUp(el, t + .1, d);
    tl.fromTo(el.querySelector('.glow'), { scale: .4, opacity: 0 }, { scale: 1.2, opacity: 1, duration: .5, yoyo: true, repeat: 5, immediateRender: false }, t + .1);
    pop(el.querySelector('.title'), t + .1, { x: -300 });
  }, 'cut', false); }

// 2 Hook: Mom macht es schlimmer (Silhouette)
slide(at('h1', 'And'), 'set dark', `${title('AND MOM MAKES IT', 'WORSE!', '#b07bff')}
  ${ch('mom', { mood: 'worried', L: [70, 170], R: [330, 170] }, 540, F, S, 'o1')}<div class="qs"></div>`,
  (el, t, d) => {
    const dd = el.querySelector('.o1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #b07bff)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #b07bff)', duration: .6 }, t + d - .7);
    const qs = el.querySelector('.qs');
    [[150, 760, -20], [880, 700, 18], [900, 1120, -8], [130, 1160, 12]].forEach(([x, y, r], i) => {
      const q = document.createElement('div'); q.className = 'abs'; q.textContent = '?';
      Object.assign(q.style, { left: x + 'px', top: y + 'px', fontSize: '200px', color: '#b07bff', webkitTextStroke: '6px #111', zIndex: 14 });
      qs.appendChild(q); pop(q, t + .3 + i * .25, { rotation: r * 3 }); tl.to(q, { rotation: r, y: -30, duration: 1.2, yoyo: true, repeat: 1 }, t + .8 + i * .25);
    });
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL');

// 3 Kueche: Max kocht Nudeln
{ const cx = 640, s = S;
slide(at('a1'), 'set', `${title('TUESDAY', '6:00 PM', '#3d7bff')}
  ${ch('max', { mood: 'happy', L: [40, 560], R: [-60, 520] }, cx, F, s, 'm1')}${STEAM(300, 1060)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.m1'), t, 300, 0); steamUp(el, t + .2, d);
    armTo(el, 'm1', 'R', [-60, 520], [-40, 560], t + .3, .35, Math.floor((d - .4) / .35));
  }, 'slideL'); }

// 4 "Ow! My hand!" – heisse Pfanne
{ const cx = 640, s = S, [hx, hy] = P('max', cx, F, s, -60, 520);
slide(at('a2'), 'set red', `${title('SUDDENLY', 'HOT PAN!', '#ff2a3d')}${PAN}
  ${ch('max', { mood: 'shock', R: [-60, 520], L: [250, 380] }, cx, F, s, 'm1')}<div class="bubble b1" style="left:90px;top:600px">OW! MY HAND!</div>
  <div class="abs glow" style="left:${hx - 80}px;top:${hy - 80}px;width:160px;height:160px;border-radius:50%;background:radial-gradient(#ffa21aee,#ff2a0000 70%);z-index:8"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.m1'), t + .05, 30); flash(t, '#ff2a3d');
    tl.fromTo(el.querySelector('.glow'), { scale: 0 }, { scale: 1.4, opacity: 0, duration: .6, immediateRender: false }, t);
    armTo(el, 'm1', 'R', [-60, 520], [300, 300], t + .15, .2);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Max hat Schmerzen (Gedanken)
{ const cx = 760, [hx, hy] = P('max', cx, F, S, 40, 180);
slide(at('a2b'), 'set', `${title('MAX FEELS', 'PAIN', '#ff2a3d')}
  ${ch('max', { mood: 'pain', R: [330, 330], L: [260, 380] }, cx, F, S, 'm1')}
  ${thought('IT BURNS!<br>IT BURNS!', 40, 620, 430, 'MAX THINKS', 300)}
  ${meter('PAIN', 60, 1180, 'mf')}<div class="heart hz" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    pop(el.querySelector('.th'), t + .25, { y: 60 }); pop(el.querySelector('.mf'), t + .3, { x: 200 });
    meterTo(el.querySelector('.mf'), t + .4, 10, 90, 1.1); heartbeat(el.querySelector('.hz'), t + .3, d);
    sweat(el.querySelector('.fx'), t + .5, hx, hy, 2);
    tl.to(el.querySelector('.m1'), { x: 6, duration: .05, yoyo: true, repeat: Math.floor(d / .05) }, t + .4);
  }, 'slideL'); }

// 6 Mom + Erinnerung an ihre Oma
{ const cx = 760, s = .9, [hx, hy] = P('mom', cx, F, s, 40, 200);
slide(at('a2b', 'And'), 'set', `${title('MOM', 'PANICS', '#b07bff')}
  ${ch('mom', { mood: 'worried', L: [70, 170], R: [330, 170] }, cx, F, s, 'o1')}
  ${thought('GRANDMA ALWAYS SAID:<br>"BUTTER!"', 30, 640, 470, 'MEMORY', 340, 'th mem')}
  ${meter('PANIC', 60, 1180, 'mp')}<div class="heart hd2" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.o1'), t, 300, 0);
    pop(el.querySelector('.mp'), t + .2, { x: 200 }); meterTo(el.querySelector('.mp'), t + .3, 10, 90, .9);
    heartbeat(el.querySelector('.hd2'), t + .2, d, .24); sweat(el.querySelector('.fx'), t + .3, hx, hy, 3, .45);
    const th = el.querySelector('.mem'); gsap.set(th, { filter: 'sepia(.6)' }); pop(th, t + .5, { y: 60 });
    armTo(el, 'o1', 'L', [70, 170], [90, 200], t + .2, .2, Math.floor(d / .2));
  }, 'slideL'); }

// 7 Moms Loesung: Butter
const BUT = `${ch('mom', { mood: 'worried', R: [420, 420], L: [60, 700] }, 300, F, .9, 'o1')}${ch('max', { mood: 'pain', L: [-40, 420] }, 790, F, S, 'm1')}
  <div class="abs butter" style="left:440px;top:1020px;width:130px;height:80px;background:#ffe27a;border:6px solid #e8b830;border-radius:10px;z-index:9"></div>`;
slide(at('a3'), 'set', `${title("MOM'S FIX:", 'BUTTER!', '#b07bff')}${BUT}
  <div class="bubble b1" style="left:40px;top:560px;font-size:64px;--tx:240px">QUICK, BUTTER!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15);
    pop(el.querySelector('.butter'), t + .3, { rotation: 90 });
    tl.to(el.querySelector('.butter'), { x: 120, y: -20, duration: .6, ease: 'power2.inOut' }, t + .8);
  }, 'slideU');

// 8 WRONG!
slide(at('a4'), 'set grey', `${BUT}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WRONG!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.o1'), el.querySelector('.m1'), el.querySelector('.butter')], { filter: 'grayscale(1) brightness(.7)' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut');

// 9 KI: Butter liegt auf der Haut, Hitze kommt nicht raus
slide(at('a4', 'Butter'), 'inside', `${inside(IMG.but, `<g class="arrs"></g>`)}
  ${title('BUTTER TRAPS', 'THE HEAT IN', '#ff8a00')}
  ${label('BUTTER', 640, 330, 760, 510, 'l1')}${label('TRAPPED HEAT', 40, 900, 400, 760, 'l2')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.08 }, { scale: 1, duration: .8, ease: 'power2.out', immediateRender: false }, t);
    const g = el.querySelector('.arrs');
    for (let i = 0; i < 6; i++) { const x = 120 + i * 170;
      g.insertAdjacentHTML('beforeend', `<path d="M${x} 860 L${x} 600 M${x - 26} 640 L${x} 600 L${x + 26} 640" stroke="#ffb01a" stroke-width="14" fill="none" stroke-linecap="round"/>`);
      const a = g.lastElementChild;
      tl.fromTo(a, { y: 0, opacity: 0 }, { y: -60, opacity: 1, duration: .45, yoyo: true, repeat: Math.max(1, Math.floor(d / .45)), ease: 'power1.inOut', immediateRender: false }, t + .3 + i * .1); }
    popLabel(el, 'l1', t + .2); popLabel(el, 'l2', t + .6);
  }, 'wipe');

// 10 KI: die Verbrennung kocht tiefer (Hitze-Front sinkt)
slide(at('a4', 'So'), 'inside', `${inside(IMG.but)}${HEAT(560)}
  ${title('THE BURN KEEPS', 'COOKING DEEPER', '#ff2a3d')}
  <div class="abs therm" style="left:820px;top:1260px;font-size:120px;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:12">40°</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    tl.fromTo(el.querySelector('.heat'), { height: 40 }, { height: 620, duration: d + .2, ease: 'power1.out', immediateRender: false }, t);
    pop(el.querySelector('.therm'), t + .3); counter(el.querySelector('.therm'), t + .3, 40, 70, d - .4, v => Math.round(v) + '°');
  }, 'cut', false);

// 11 "Let's zoom in" – Dr. Liam schrumpft in Max' Hand
{ const [nx, ny] = P('max', 800, F, .85, 330, 330);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 320, F, S, 'l1')}${ch('max', { mood: 'pain', R: [330, 330] }, 800, F, .85, 'm1')}<div class="zoomtag zt">X1</div>`,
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

// 12 KI: 3 Hautschichten
slide(at('b2'), 'inside', `${inside(IMG.skin, `<g class="lay"><rect class="r1" x="0" y="560" width="1080" height="170" fill="#ffd23a" opacity="0"/><rect class="r2" x="0" y="730" width="1080" height="490" fill="#ff8a00" opacity="0"/><rect class="r3" x="0" y="1220" width="1080" height="500" fill="#3d7bff" opacity="0"/></g>`)}
  ${title('YOUR SKIN HAS', '3 LAYERS', '#ffd23a', '#111')}
  ${label('1 EPIDERMIS', 620, 470, 760, 640, 'la')}${label('2 DERMIS', 40, 1000, 300, 900, 'lb2')}${label('3 FAT LAYER', 620, 1300, 760, 1450, 'lc')}
  ${ch('liam', { mood: 'happy', R: [380, 200] }, 150, 1400, .24, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    ['r1', 'r2', 'r3'].forEach((c, i) => tl.to(el.querySelector('.' + c), { opacity: .28, duration: .25, yoyo: true, repeat: 1 }, t + .5 + i * .45));
    popLabel(el, 'la', t + .5); popLabel(el, 'lb2', t + .95); popLabel(el, 'lc', t + 1.4);
    pop(el.querySelector('.ml'), t + .3, { y: 100 }); depth(el, t, d);
  }, 'wipe', false);

// 13 KI: Verbrennung bis Schicht 2 -> Blase
slide(at('b2', 'This'), 'inside', `${inside(IMG.bli)}
  ${title('BURN IN LAYER 2', 'A BLISTER FORMS', '#ff2a3d')}
  ${label('BLISTER FLUID', 640, 300, 560, 450, 'lf')}${label('RED, SORE DERMIS', 40, 1050, 400, 900, 'ld')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    tl.fromTo(el.querySelector('.kibg'), { scaleY: .9, transformOrigin: '50% 60%' }, { scaleY: 1, duration: 1, ease: 'back.out(1.6)', immediateRender: false }, t);
    popLabel(el, 'lf', t + .4); popLabel(el, 'ld', t + .8); depth(el, t, d);
  }, 'cut', false);

// 14 Hitze sinkt minutenlang weiter
slide(at('b3'), 'inside', `${inside(IMG.skin)}${HEAT(560, 'heat h2')}
  ${title('HEAT KEEPS', 'SINKING DOWN', '#ff6a00')}
  <div class="abs clkm" style="left:760px;top:1240px;width:240px;height:240px;border-radius:50%;background:#fff;border:10px solid #111;color:#111;display:flex;align-items:center;justify-content:center;font-size:78px;z-index:12">0:00</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.h2'), { height: 80 }, { height: 700, duration: d, ease: 'none', immediateRender: false }, t);
    pop(el.querySelector('.clkm'), t + .2, { rotation: 180 }); counter(el.querySelector('.clkm'), t + .3, 0, 5, d - .5, v => Math.round(v) + ':00');
  }, 'wipe', false);

// 15 Darum schnell kuehlen
slide(at('b3', "That's"), 'set blur', `${title('THAT IS WHY', 'COOL IT FAST!', '#3d7bff')}
  <div class="abs drop2" style="left:380px;top:720px;width:320px;height:420px;background:#5ec8ff;border:10px solid #111;border-radius:50% 50% 50% 50% / 60% 60% 40% 40%;transform:rotate(0deg);z-index:6"></div>
  <div class="abs" style="left:300px;top:1220px;width:480px;text-align:center;font-size:96px;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:7">GO!</div>`,
  (el, t, d) => { pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.drop2'), t + .2, { y: -400 });
    tl.to(el.querySelector('.drop2'), { y: -30, duration: .25, yoyo: true, repeat: Math.floor(d / .25) }, t + .7); }, 'slideU');

// 16 Zoe fragt
slide(at('c1'), 'set', `${title('LITTLE SISTER ZOE', 'WHAT NOW?', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'worried', L: [10, 500], R: [390, 500] }, 600, F, S, 'z1')}<div class="bubble b1" style="left:120px;top:600px">SO WHAT DO WE DO?</div>`,
  (el, t, d) => { enter(el.querySelector('.z1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 }); },
  'slideL', false);

// 17 Schritt 1: kuehles fliessendes Wasser (KI-Bild + Wasserstrahl)
slide(at('c2'), 'inside', `${inside(IMG.tap, `<g class="wat"></g>`)}
  ${title('STEP 1', 'COOL RUNNING WATER', '#2ee66b')}
  <div class="abs therm2" style="left:70px;top:1300px;font-size:110px;color:#5ec8ff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:12">COOL</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    const g = el.querySelector('.wat');
    for (let i = 0; i < 10; i++) { g.insertAdjacentHTML('beforeend', `<line x1="${588 + (i % 4) * 8}" y1="470" x2="${588 + (i % 4) * 8}" y2="530" stroke="#e8f8ff" stroke-width="6" stroke-linecap="round" opacity=".9"/>`);
      tl.fromTo(g.lastElementChild, { y: 0 }, { y: 520, duration: .5, repeat: Math.floor(d / .5), ease: 'none', immediateRender: false }, t + i * .05); }
    pop(el.querySelector('.therm2'), t + .6, { x: -200 });
  }, 'slideU', false);

// 18 Schritt 2: 20 Minuten (Uhr)
slide(at('c3'), 'inside', `${inside(IMG.tap)}<div class="abs" style="inset:0;background:#08102a99"></div>
  ${title('STEP 2', 'KEEP IT 20 MINUTES', '#2ee66b')}
  <svg class="abs" style="left:260px;top:620px;z-index:10" width="560" height="560" viewBox="0 0 600 600">
    <circle cx="300" cy="300" r="250" fill="#fff" stroke="#111" stroke-width="14"/>
    <circle class="ring" cx="300" cy="300" r="210" fill="none" stroke="#2ee66b" stroke-width="40" transform="rotate(-90 300 300)"/>
    <line class="hand" x1="300" y1="300" x2="300" y2="110" stroke="#111" stroke-width="16" stroke-linecap="round"/>
  </svg>
  <div class="abs mins" style="left:260px;width:560px;top:830px;text-align:center;font-size:140px;color:#111;z-index:11">0</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    const ring = el.querySelector('.ring'); const len = 2 * Math.PI * 210; gsap.set(ring, { strokeDasharray: len, strokeDashoffset: len });
    tl.to(ring, { strokeDashoffset: 0, duration: d - .4, ease: 'none' }, t + .2);
    tl.to(el.querySelector('.hand'), { rotation: 360 * 3, svgOrigin: '300 300', duration: d - .4, ease: 'none' }, t + .2);
    counter(el.querySelector('.mins'), t + .2, 0, 20, d - .4, v => Math.round(v) + "'");
  }, 'cut', false);

// 19 Kein Eis
slide(at('c3', 'No'), 'set blur', `${title('NO ICE!', 'IT HURTS SKIN TOO', '#ff2a3d')}
  <div class="abs ice" style="left:360px;top:760px;width:360px;height:360px;background:linear-gradient(135deg,#e8f8ff,#9fd8f0);border:10px solid #111;border-radius:40px;z-index:6"></div>
  <div class="bigx" style="left:290px;top:690px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.ice'), t + .1, { rotation: 45 });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .65); shake(el.querySelector('.cam'), t + .7, 20);
  }, 'cut');

// 20 Schritt 3: Ringe ab
const HANDSVG = (ring) => `<svg class="abs hnd" style="left:240px;top:700px;z-index:6" width="600" height="560" viewBox="0 0 600 560">
  <path d="M120 540 L140 300 Q140 250 180 250 L420 250 Q470 250 470 300 L470 540Z" fill="#9a6440" stroke="#5a3a24" stroke-width="10"/>
  ${[150, 230, 310, 390].map((x, i) => `<rect x="${x}" y="${60 + (i === 0 || i === 3 ? 40 : 0)}" width="66" height="${220 - (i === 0 || i === 3 ? 40 : 0)}" rx="33" fill="#9a6440" stroke="#5a3a24" stroke-width="10"/>`).join('')}
  <path d="M470 380 Q560 340 570 260" stroke="#9a6440" stroke-width="70" fill="none" stroke-linecap="round"/>
  <ellipse cx="300" cy="380" rx="110" ry="70" fill="#ff7a6a" opacity=".8"/>
  ${ring ? `<rect class="ring1" x="222" y="170" width="82" height="30" rx="12" fill="#ffd23a" stroke="#b8901a" stroke-width="6"/>` : ''}</svg>`;
slide(at('c4'), 'set', `${title('STEP 3', 'RINGS OFF FIRST', '#2ee66b')}${HANDSVG(true)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.hnd'), t, { y: 300 });
    tl.to(el.querySelector('.ring1'), { y: -260, x: 120, rotation: 200, duration: .7, ease: 'power2.in', svgOrigin: '263 185' }, t + .8);
    tl.to(el.querySelector('.hnd'), { scale: 1.06, duration: .5, yoyo: true, repeat: 2, transformOrigin: '50% 80%' }, t + 1.4);
  }, 'slideU');

// 21 Locker mit Frischhaltefolie abdecken
slide(at('c4', 'Then'), 'set', `${title('THEN COVER IT', 'LOOSELY, CLING FILM', '#2ee66b')}${HANDSVG(false)}
  <div class="abs film" style="left:250px;top:880px;width:600px;height:300px;background:linear-gradient(120deg,#ffffff55,#d8f4ff88,#ffffff44);border:4px solid #fff;border-radius:30px;z-index:8"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    tl.fromTo(el.querySelector('.film'), { scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: .9, ease: 'power2.out', immediateRender: false }, t + .3);
  }, 'cut', false);

// 22 Max fuehlt sich besser
slide(at('c5'), 'set', `${title('MAX FEELS', 'BETTER', '#2ee66b')}
  ${ch('max', { mood: 'happy', R: [330, 380] }, 760, F, S, 'm1')}
  ${thought('AAAH...<br>SO COOL', 40, 640, 420, 'MAX THINKS', 280)}
  ${meter('PAIN', 60, 1180, 'mf', 90)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.th'), t + .2, { y: 60 });
    pop(el.querySelector('.mf'), t + .1); meterTo(el.querySelector('.mf'), t + .3, 90, 30, 1.2);
    tl.to(el.querySelector('.mf .fill'), { background: 'linear-gradient(90deg,#7dff9a,#2ee66b)', duration: 1 }, t + .3);
    tilt(el, 'm1', 8, t + .3);
  }, 'slideL');

// 23 Mom fuehlt sich schuldig
{ const [hx, hy] = P('mom', 760, F, .9, 40, 200);
slide(at('c5', 'Mom'), 'set', `${title('MOM FEELS', 'GUILTY', '#b07bff')}
  ${ch('mom', { mood: 'worried', L: [300, 560], R: [100, 560] }, 760, F, .9, 'o1')}
  ${thought('THE BUTTER...<br>MY FAULT?', 40, 640, 420, 'MOM THINKS', 280)}
  ${meter('GUILT', 60, 1180, 'mg', 80)}<div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.th'), t + .15, { y: 60 }); pop(el.querySelector('.mg'), t + .1);
    meterTo(el.querySelector('.mg'), t + .2, 20, 80, .8); sweat(el.querySelector('.fx'), t + .2, hx, hy, 2, .5);
    tilt(el, 'o1', -10, t + .3);
  }, 'slideL'); }

// 24 Mom will nach 5 Minuten aufhoeren -> bei "Most" nur Titelwechsel (Regel 9, kein neues Bild)
const STOP = `${ch('mom', { mood: 'happy', R: [470, 470], L: [60, 700] }, 360, F, .9, 'o1')}${ch('max', { mood: 'worried', R: [330, 380] }, 800, F, .85, 'm1')}`;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title('5 MINUTES LATER', 'MOM STOPS', '#b07bff')}${STOP}
  <div class="w2">${title('THIS IS WHERE MOST', 'STOP TOO EARLY', '#111')}</div>
  <div class="bubble b1" style="left:40px;top:600px;font-size:60px;--tx:200px">THAT'S ENOUGH, RIGHT?</div>
  <div class="abs clk" style="left:790px;top:620px;width:200px;height:200px;border-radius:50%;background:#fff;border:10px solid #111;color:#111;display:flex;align-items:center;justify-content:center;font-size:84px;z-index:6">5:00</div>
  <div class="bigx" style="left:120px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.o1'), t, -300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.clk'), t + .3, { rotation: 180 }); pop(t1, t, { y: -200 });
    const m = wordT('d2', 'Most');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to([el.querySelector('.b1'), el.querySelector('.clk')], { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.o1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  }, 'slideL', false);

// 25 KI: Hitze kocht weiter unter der Haut
slide(at('d2', 'But'), 'inside', `${inside(IMG.bli)}${HEAT(600, 'heat h3')}
  ${title('THE HEAT IS STILL', 'COOKING INSIDE', '#ff2a3d')}
  ${label('STILL HOT', 40, 1250, 400, 1050, 'lh')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.h3'), { height: 200 }, { height: 650, duration: d, ease: 'none', immediateRender: false }, t);
    tl.to(el.querySelector('.h3'), { opacity: .5, duration: .3, yoyo: true, repeat: Math.floor(d / .3) }, t);
    popLabel(el, 'lh', t + .5); flash(t, '#ff6a00', .5); depth(el, t, d);
  }, 'wipe', false);

// 26 Speichern
slide(at('d3'), 'set blur', `${title('NO TIME TO GOOGLE?', 'SAVE THIS!', '#111')}
  <svg class="abs bm" style="left:390px;top:720px" width="300" height="420" viewBox="0 0 300 420"><path d="M20 20 H280 V400 L150 300 L20 400Z" fill="#fff" stroke="#111" stroke-width="18" stroke-linejoin="round"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.bm'), t + .15, { y: -400 });
    tl.to(el.querySelector('.bm path'), { fill: '#111', duration: .15 }, t + .7);
    tl.to(el.querySelector('.bm'), { y: -30, duration: .2, yoyo: true, repeat: 3 }, t + .7);
  }, 'cut');

// 27 Schritt 4: Arzt
slide(at('d4'), 'set', `${title('STEP 4', 'BIG OR WHITE? DOCTOR', '#ff2a3d')}
  <div class="abs hosp" style="left:600px;top:760px;width:400px;height:500px;background:#fff;border:9px solid #111;border-radius:20px;z-index:4">
    <div class="abs" style="left:140px;top:50px;width:120px;height:120px;background:#ff2a3d;clip-path:polygon(35% 0,65% 0,65% 35%,100% 35%,100% 65%,65% 65%,65% 100%,35% 100%,35% 65%,0 65%,0 35%,35% 35%)"></div>
    <div class="abs" style="left:50px;top:230px;width:300px;height:220px;background:repeating-linear-gradient(90deg,#9fe2ff 0 80px,#fff 80px 110px)"></div></div>
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 300, F, S, 'l1')}
  <div class="abs big1" style="left:600px;top:600px;font-size:72px;color:#fff;-webkit-text-stroke:4px #111;paint-order:stroke fill;z-index:6">&gt; 1 HAND</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.hosp'), t + .3, 0, 300); enter(el.querySelector('.l1'), t + .1, -300, 0);
    pop(el.querySelector('.big1'), t + .5); tl.to(el.querySelector('.big1'), { color: '#ff2a3d', duration: .3, yoyo: true, repeat: 5 }, t + 1);
  }, 'slideU', false);

// 28 Geschafft
slide(at('e1'), 'set', `${title('PHEW!', 'NO MORE PAIN!', '#ffd23a', '#111')}
  ${ch('max', { mood: 'proud', L: [40, 110], R: [360, 110] }, 400, F, 1.0, 'm1')}${ch('mom', { mood: 'happy', L: [60, 700], R: [340, 700] }, 830, F, .85, 'o1')}
  <div class="conf"></div>${meter("MOM'S GUILT", 640, 1180, 'mg', 80)}<div class="emo er" style="left:640px;top:600px;background:#13994a">RELIEF!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.m1'), t, 0, 200); pop(el.querySelector('.title'), t + .1, { y: -150 });
    pop(el.querySelector('.mg'), t + .1); meterTo(el.querySelector('.mg'), t + .2, 80, 0, .8); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.m1'), { y: -40, duration: .2, yoyo: true, repeat: 3, ease: 'power1.out' }, t + .2);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#b07bff'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
  }, 'cut', false);

// 29 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:60px;top:1190px;width:450px;height:140px;font-size:66px;display:flex;align-items:center;justify-content:center;z-index:6">A: BEE STING</div>
  <div class="card cb" style="left:540px;top:1190px;width:480px;height:140px;font-size:66px;display:flex;align-items:center;justify-content:center;z-index:6">B: HIGH FEVER</div>`,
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

