
// ---------- Folien-Liste ----------
const IMG = { sto: 'ki_stomach.jpg', sag: 'ki_sagittal.jpg', sep: 'ki_septum.jpg', web: 'ki_web.jpg', cut: 'ki_cut.jpg' };
const SL = [];
function slide(t, bg, html, go, trans = 'cut', host = true) { SL.push({ t, bg, html, go, trans, host }); }

// 1 Hook: Zoe blutet (Haende unter der Nase)
{ const cx = 540, s = 1.05, [nx, ny] = P('zoe', cx, F, s, 200, 256);
slide(0, 'set red', `<div class="rays"></div>${title("YOUR SISTER'S NOSE", "WON'T STOP!", '#ff2a3d')}
  ${ch('zoe', { mood: 'pain', L: [168, 330], R: [232, 330] }, cx, F, s, 'z1')}
  <svg class="abs" style="left:${nx - 60}px;top:${ny}px;z-index:6" width="120" height="120"><path class="trail" d="M52 0 Q46 40 56 90" stroke="#d0021b" stroke-width="20" fill="none" stroke-linecap="round"/><path class="trail2" d="M74 0 Q80 30 72 70" stroke="#d0021b" stroke-width="14" fill="none" stroke-linecap="round"/></svg>
  <div class="drops"></div>`,
  (el, t, d) => {
    tl.to(el.querySelector('.rays'), { rotation: 40, duration: d, ease: 'none' }, t);
    shake(el.querySelector('.z1'), t + .3, 16);
    draw(el.querySelector('.trail'), t + .1, .6); draw(el.querySelector('.trail2'), t + .3, .5);
    dropFall(el.querySelector('.drops'), t + .6, nx - 10, ny + 130, F - 20, 9, .55);
    pop(el.querySelector('.title'), t + .1, { x: -300 });
  }, 'cut', false); }

// 2 Hook: Dad macht es schlimmer (Silhouette)
slide(at('h1', 'And'), 'set dark', `${title('AND DAD MAKES IT', 'WORSE!', '#ff8a00')}
  ${ch('dad', { mood: 'worried', L: [70, 170], R: [330, 170] }, 540, F, S, 'd1')}<div class="qs"></div>`,
  (el, t, d) => {
    const dd = el.querySelector('.d1'); gsap.set(dd, { filter: 'brightness(0) drop-shadow(0 0 30px #ff8a00)' });
    enter(dd, t, 0, 80); tl.to(dd, { filter: 'brightness(1) drop-shadow(0 0 0px #ff8a00)', duration: .6 }, t + d - .7);
    const qs = el.querySelector('.qs');
    [[150, 760, -20], [880, 700, 18], [900, 1120, -8], [130, 1160, 12]].forEach(([x, y, r], i) => {
      const q = document.createElement('div'); q.className = 'abs'; q.textContent = '?';
      Object.assign(q.style, { left: x + 'px', top: y + 'px', fontSize: '200px', color: '#ff8a00', webkitTextStroke: '6px #111', zIndex: 14 });
      qs.appendChild(q); pop(q, t + .3 + i * .25, { rotation: r * 3 }); tl.to(q, { rotation: r, y: -30, duration: 1.2, yoyo: true, repeat: 1 }, t + .8 + i * .25);
    });
    pop(el.querySelector('.title'), t, { y: -200 });
  }, 'slideL');

// 3 Kueche: Zoe malt am Tisch
{ const cx = 420, s = S;
slide(at('a1'), 'set', `${title('SATURDAY', '9:00 AM', '#3d7bff')}
  ${ch('zoe', { mood: 'happy', R: [340, 545], L: [90, 560] }, cx, F, s, 'z1')}
  <div class="abs" style="left:140px;top:1340px;width:800px;height:34px;background:#a26a3a;border-radius:8px;z-index:5"></div>
  <div class="abs" style="left:170px;top:1374px;width:740px;height:290px;background:#7a4a25;z-index:5"></div>
  <svg class="abs paper" style="left:480px;top:1270px;z-index:6" width="330" height="80"><polygon points="30,0 330,0 300,78 0,78" fill="#fff"/><path class="scrib" d="M50 50 Q80 10 110 50 T170 40 Q200 15 230 50 T290 30" stroke="#e8662f" stroke-width="8" fill="none"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 400 }); enter(el.querySelector('.z1'), t, -200, 0);
    draw(el.querySelector('.scrib'), t + .3, d - .5);
    armTo(el, 'z1', 'R', [330, 545], [395, 540], t + .3, .35, Math.floor((d - .4) / .35));
  }, 'slideL'); }

// 4 "Dad! My nose!"
{ const cx = 540, s = 1.05, [nx, ny] = P('zoe', cx, F, s, 200, 256);
slide(at('a2'), 'set red', `${title('SUDDENLY', 'BLOOD!', '#ff2a3d')}
  ${ch('zoe', { mood: 'shock', R: [212, 262], L: [-40, 330] }, cx, F, s, 'z1')}<div class="bubble b1" style="left:70px;top:600px">DAD! MY NOSE!</div><div class="drops"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.b1'), t + .05, { rotation: -10 }); shake(el.querySelector('.z1'), t + .05, 30); flash(t, '#ff2a3d');
    dropFall(el.querySelector('.drops'), t + .2, nx + 40, ny + 40, F - 20, 3, .4);
    pop(el.querySelector('.title'), t + .2, { y: 200 });
  }, 'cut'); }

// 5 Zoe hat Angst (Gedanken)
{ const cx = 760, [hx, hy] = P('zoe', cx, F, S, 40, 180);
slide(at('a2b'), 'set', `${title('ZOE FEELS', 'SCARED', '#7a3cff')}
  ${ch('zoe', { mood: 'worried', R: [212, 262], L: [150, 560] }, cx, F, S, 'z1')}
  ${thought('SO MUCH BLOOD...<br>AM I OKAY?', 40, 620, 430, 'ZOE THINKS', 300)}
  ${meter('FEAR', 60, 1180, 'mf')}<div class="heart hz" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 });
    pop(el.querySelector('.th'), t + .25, { y: 60 }); pop(el.querySelector('.mf'), t + .3, { x: 200 });
    meterTo(el.querySelector('.mf'), t + .4, 10, 85, 1.1); heartbeat(el.querySelector('.hz'), t + .3, d);
    sweat(el.querySelector('.fx'), t + .5, hx, hy, 2);
    tl.to(el.querySelector('.z1'), { x: 6, duration: .05, yoyo: true, repeat: Math.floor(d / .05) }, t + .4);
  }, 'slideL'); }

// 6 Dad panisch + Erinnerung an seine Mutter
{ const cx = 760, s = .9, [hx, hy] = P('dad', cx, F, s, 40, 200);
slide(at('a2b', 'And'), 'set', `${title('DAD', 'PANICS', '#ff8a00')}
  ${ch('dad', { mood: 'worried', L: [70, 170], R: [330, 170] }, cx, F, s, 'd1')}
  ${thought('MOM ALWAYS SAID:<br>"HEAD BACK!"', 30, 640, 470, 'MEMORY', 340, 'th mem')}
  ${meter('PANIC', 60, 1180, 'mp')}<div class="heart hd2" style="left:150px;top:960px">&#10084;</div><div class="fx"></div>
  <div class="emo eo" style="left:60px;top:760px">WHAT DO I DO?!</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.d1'), t, 300, 0);
    pop(el.querySelector('.mp'), t + .2, { x: 200 }); meterTo(el.querySelector('.mp'), t + .3, 10, 95, .9);
    heartbeat(el.querySelector('.hd2'), t + .2, d, .24); sweat(el.querySelector('.fx'), t + .3, hx, hy, 4, .45);
    pop(el.querySelector('.eo'), t + .4, { rotation: -30 });
    armTo(el, 'd1', 'L', [70, 170], [90, 200], t + .2, .2, Math.floor(d / .2));
    const m = wordT('a2b', 'what'); const th = el.querySelector('.mem');
    gsap.set(th, { filter: 'sepia(.6)' }); pop(th, m, { y: 60 }); tl.to(el.querySelector('.eo'), { opacity: 0, duration: .2 }, m);
  }, 'slideL'); }

// 7 Dad: Kopf nach hinten
const HB = `${ch('dad', { mood: 'worried', R: [420, -20], L: [60, 700] }, 300, F, .9, 'd1')}${ch('zoe', { mood: 'pain', R: [212, 262] }, 790, F, S, 'z1')}`;
slide(at('a3'), 'set', `${title("DAD'S FIX:", 'HEAD BACK!', '#ff8a00')}${HB}
  <div class="bubble b1" style="left:40px;top:560px;font-size:64px;--tx:240px">HEAD BACK, QUICK!</div>
  <svg class="abs" style="left:840px;top:640px;z-index:9" width="220" height="260"><path class="arr" d="M40 240 Q20 90 150 40" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M118 14 L180 34 L140 84Z" fill="#fff" class="ah"/></svg>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -300 }); pop(el.querySelector('.b1'), t + .15);
    tilt(el, 'z1', -28, t + .7); draw(el.querySelector('.arr'), t + .4, .5); pop(el.querySelector('.ah'), t + .85);
  }, 'slideU');

// 8 WRONG!
slide(at('a4'), 'set grey', `${HB}
  <div class="bigx"><i class="x1" style="transform:rotate(45deg)"></i><i class="x2" style="transform:rotate(-45deg)"></i></div>
  <div class="stamp" style="top:280px">WRONG!</div>`,
  (el, t, d) => {
    gsap.set([el.querySelector('.d1'), el.querySelector('.z1')], { filter: 'grayscale(1) brightness(.7)' });
    gsap.set(head(el, 'z1'), { rotation: -28, svgOrigin: '200 385' });
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .05);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, t + .2);
    pop(el.querySelector('.stamp'), t, { scale: 3, rotation: -15 }, .3); flash(t, '#ff1e2d', .9); shake(el.querySelector('.cam'), t + .3, 34);
  }, 'cut');

// 9 Blut laeuft in den Magen (KI-Querschnitt, Kopf nach hinten)
slide(at('a4', 'Now'), 'inside', `${inside(IMG.sag, `<path class="pulse0" d="M640 740 Q560 760 500 820 Q470 900 490 1000 Q510 1150 560 1330 Q585 1420 600 1500" stroke="#ff0022" stroke-width="22" fill="none" stroke-linecap="round" opacity=".85"/>
  <path class="pulse" d="M640 740 Q560 760 500 820 Q470 900 490 1000 Q510 1150 560 1330 Q585 1420 600 1500" stroke="#ffd0d6" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="30 90"/>
  <path class="ar" d="M600 1480 L560 1430 M600 1480 L640 1430" stroke="#ff0022" stroke-width="16" stroke-linecap="round"/>`)}
  ${title('BLOOD RUNS', 'DOWN THE THROAT', '#ff2a3d')}
  ${label('NOSE', 760, 600, 640, 740, 'l1')}${label('THROAT', 60, 900, 488, 960, 'l2')}${label('TO THE STOMACH', 640, 1180, 560, 1330, 'l3')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.08 }, { scale: 1, duration: .8, ease: 'power2.out', immediateRender: false }, t);
    draw(el.querySelector('.pulse0'), t + .1, .9);
    tl.fromTo(el.querySelector('.pulse'), { strokeDashoffset: 0 }, { strokeDashoffset: -120 * 8, duration: d + .4, ease: 'none', immediateRender: false }, t + .3);
    pop(el.querySelector('.ar'), t + .9);
    popLabel(el, 'l1', t + .1); popLabel(el, 'l2', t + .4); popLabel(el, 'l3', t + .8);
  }, 'wipe');

// 9b KI: Speiseroehre + Magen, Blut laeuft hinunter und sammelt sich im Magen (kurz)
const STOM = 'M440 1000 Q400 1080 430 1180 Q480 1360 650 1380 Q800 1390 840 1280 Q870 1180 800 1120 Q760 1090 720 1120 Q680 1160 620 1120 Q560 1060 540 1000 Z';
slide(at('a4', 'It'), 'inside', `${inside(IMG.sto, `<defs><clipPath id="stc"><path d="${STOM}"/></clipPath></defs>
  <g clip-path="url(#stc)"><rect class="pool" x="380" y="1400" width="520" height="420" fill="#c4001c" opacity=".8"/></g>
  <path class="trk" d="M470 540 Q480 800 470 1020 Q470 1100 520 1200" stroke="#e0001f" stroke-width="18" fill="none" stroke-linecap="round" opacity=".9"/><g class="bl"></g>`)}
  ${title('AND STRAIGHT', 'INTO THE STOMACH', '#ff2a3d')}
  ${label('ESOPHAGUS', 60, 640, 450, 760, 'le')}${label('STOMACH', 700, 860, 790, 1120, 'lm2')}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -150 }, .3);
    draw(el.querySelector('.trk'), t, .6);
    const g = el.querySelector('.bl'); const path = el.querySelector('.trk'); const L0 = path.getTotalLength(); const items = [];
    for (let i = 0; i < 9; i++) { g.insertAdjacentHTML('beforeend', `<path d="M0 -22 Q16 0 0 14 Q-16 0 0 -22Z" fill="#ff1a33" stroke="#7a0010" stroke-width="3"/>`); items.push({ e: g.lastElementChild, ph: i / 9 }); }
    const o = { v: 0 };
    const upd = () => items.forEach(it => { const k = (it.ph + o.v) % 1; const pt = path.getPointAtLength(k * L0);
      it.e.setAttribute('transform', `translate(${pt.x.toFixed(1)} ${pt.y.toFixed(1)}) scale(1.6)`); it.e.setAttribute('opacity', k > .92 ? 0 : 1); });
    tl.to(o, { v: 2.2, duration: d + .4, ease: 'none', onUpdate: upd }, t); upd();
    tl.fromTo(el.querySelector('.pool'), { attr: { y: 1400 } }, { attr: { y: 1250 }, duration: d + .3, ease: 'power1.out', immediateRender: false }, t + .3);
    popLabel(el, 'le', t + .1); popLabel(el, 'lm2', t + .4);
  }, 'cut', false);

// 10 Uebelkeit
slide(at('a4', 'And'), 'set green', `${title('THAT CAN MAKE HER', 'THROW UP', '#7a3cff')}
  ${ch('zoe', { mood: 'pain', L: [150, 560], R: [250, 580] }, 540, F, 1.0, 'z1')}<div class="swirl abs" style="left:440px;top:640px;width:200px;height:200px;border-radius:50%;border:14px dashed #1f7a3a;z-index:9"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    tl.to(el.querySelector('.swirl'), { rotation: 360, duration: d, ease: 'none' }, t);
    tl.to(head(el, 'z1'), { rotation: 6, svgOrigin: '200 385', duration: .3, yoyo: true, repeat: Math.floor(d / .3), ease: 'sine.inOut' }, t);
    gsap.set(el.querySelector('.z1 .hd'), { filter: 'hue-rotate(70deg) saturate(.7)' });
  }, 'slideL');

// 11 "Let's zoom in" – Dr. Liam schrumpft in Zoes Nase (Zoom hier inhaltlich noetig)
{ const [nx, ny] = P('zoe', 800, F, .8, 200, 250);
slide(at('b1'), 'set', `<div class="rings"></div>${title('DR. LIAM:', "LET'S ZOOM IN", '#18c3b0')}
  ${ch('liam', { mood: 'proud', R: [360, 110] }, 320, F, S, 'l1')}${ch('zoe', { mood: 'worried', R: [205, 330] }, 800, F, .8, 'z1')}<div class="zoomtag zt">X1</div>`,
  (el, t, d) => {
    const r = el.querySelector('.rings');
    for (let i = 0; i < 6; i++) { const c = document.createElement('div'); c.className = 'abs';
      Object.assign(c.style, { left: nx - 5 + 'px', top: ny - 5 + 'px', width: '10px', height: '10px', border: '6px solid #5ee0ff', borderRadius: '50%', zIndex: 20 }); r.appendChild(c);
      tl.fromTo(c, { scale: 1, opacity: 1 }, { scale: 60, opacity: 0, duration: .9, ease: 'power1.out', immediateRender: false }, t + .3 + i * .12); }
    pop(el.querySelector('.title'), t, { y: -200 });
    const lb = el.querySelector('.l1'); const lr = lb.getBoundingClientRect ? 0 : 0;
    tl.to(lb, { scale: .03, x: nx - 320, y: ny - (F - 520), rotation: 360, duration: d + .2, ease: 'power3.in', transformOrigin: '50% 50%' }, t + .2);
    counter(el.querySelector('.zt'), t + .2, 1, 100, d, v => 'X' + Math.round(v));
  }, 'cut'); }

// 12 Innen: Kiesselbach-Geflecht (realistisch)
slide(at('b2'), 'inside', `${inside(IMG.web, `<g class="flow"></g><circle class="hot" cx="560" cy="980" r="120" fill="none" stroke="#ffd23a" stroke-width="10" stroke-dasharray="22 14"/>`)}
  ${title('INSIDE YOUR NOSE TIP', 'A WEB OF VESSELS', '#ff2a3d')}
  ${label('NASAL SEPTUM', 60, 1150, 250, 1260, 'la')}${label('CAPILLARY WEB', 640, 1180, 600, 1010, 'lc')}${label('MUCUS LAYER', 620, 620, 700, 760, 'lm')}
  ${ch('liam', { mood: 'happy', R: [380, 200] }, 150, 1400, .24, 'ml')}<div class="zoomtag">X100</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.fromTo(el.querySelector('.kibg'), { scale: 1.25, filter: 'blur(8px)' }, { scale: 1.05, filter: 'blur(0px)', duration: 1.2, ease: 'power2.out', immediateRender: false }, t);
    // Blutkoerperchen im Geflecht: kreisen langsam um die Stelle
    const g = el.querySelector('.flow'); const items = [];
    for (let i = 0; i < 18; i++) { g.insertAdjacentHTML('beforeend', i % 5 === 4 ? platelet(0, 0, 9) : rbc(0, 0, 13 + rnd() * 5, rnd() * 90));
      items.push({ e: g.lastElementChild, a0: rnd() * 6.28, r: 60 + rnd() * 300, sp: .3 + rnd() * .5 }); }
    const o = { v: 0 }; const upd = () => items.forEach(it => { const a = it.a0 + o.v * it.sp, rr = it.r * (1 - (o.v * .08 % 1) * .3);
      it.e.setAttribute('transform', `translate(${(560 + Math.cos(a) * rr).toFixed(1)} ${(980 + Math.sin(a) * rr * .6).toFixed(1)}) rotate(${(a * 57) % 360})`); });
    tl.to(o, { v: d + .5, duration: d + .5, ease: 'none', onUpdate: upd }, t); upd();
    tl.fromTo(el.querySelector('.hot'), { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, t + 1.6);
    tl.to(el.querySelector('.hot'), { scale: 1.12, svgOrigin: '560 980', duration: .4, yoyo: true, repeat: 7 }, t + 1.9);
    popLabel(el, 'lm', t + .5); popLabel(el, 'la', t + .9); popLabel(el, 'lc', t + 1.4);
    pop(el.querySelector('.ml'), t + .3, { y: 100 }); depth(el, t, d);
  }, 'wipe', false);

// 13 9 von 10 (KI-Seitenschnitt der Nase, Stelle markiert)
slide(at('b2', 'About'), 'inside', `${inside(IMG.sep, `<circle class="hot" cx="700" cy="950" r="95" fill="none" stroke="#ffd23a" stroke-width="12" stroke-dasharray="24 14"/>`)}
  ${title('ABOUT', '9 IN 10 START HERE', '#ffd23a', '#111')}
  ${label('THE HOT SPOT', 640, 1180, 720, 1040, 'lh')}${label('NASAL SEPTUM', 60, 600, 330, 800, 'ls')}
  <div class="grid abs" style="left:60px;top:1270px;width:600px;height:90px"></div>
  <div class="abs big9" style="left:60px;top:1080px;font-size:150px;-webkit-text-stroke:6px #111;paint-order:stroke fill;z-index:12">0/10</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 });
    tl.fromTo(el.querySelector('.hot'), { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, t + .4);
    tl.to(el.querySelector('.hot'), { scale: 1.15, svgOrigin: '700 950', rotation: 30, duration: .4, yoyo: true, repeat: 5 }, t + .6);
    popLabel(el, 'ls', t + .2); popLabel(el, 'lh', t + .6);
    const g = el.querySelector('.grid');
    for (let i = 0; i < 10; i++) { const dr = document.createElement('div'); dr.className = 'drop';
      Object.assign(dr.style, { left: i * 58 + 'px', top: '20px', width: '42px', height: '42px', background: '#666', boxShadow: 'none' }); g.appendChild(dr);
      tl.fromTo(dr, { scale: 0, rotation: 45 }, { scale: 1, rotation: 45, duration: .3, ease: 'back.out(2)', immediateRender: false }, t + .1 + i * .05);
      if (i < 9) tl.to(dr, { background: '#e0102a', duration: .1 }, t + .8 + i * .15); }
    pop(el.querySelector('.big9'), t + .6); counter(el.querySelector('.big9'), t + .8, 0, 9, 1.4, v => Math.round(v) + '/10');
  }, 'cut', false);

// 14 Trockene Heizungsluft
slide(at('b3'), 'set warm', `${title('DRY AIR', 'FROM THE HEATER', '#ff6a00')}
  <div class="abs rad" style="left:100px;top:1320px;width:520px;height:300px;background:repeating-linear-gradient(90deg,#fff 0 60px,#d9d9d9 60px 80px);border:8px solid #111;border-radius:18px;z-index:4"></div>
  ${ch('zoe', { mood: 'worried', R: [215, 262] }, 840, F, .8, 'z1')}<div class="waves"></div>
  <div class="abs gauge" style="left:640px;top:640px;width:240px;height:240px;border-radius:50%;background:#fff;border:10px solid #111;color:#111;display:flex;align-items:center;justify-content:center;font-size:84px;z-index:6">60%</div>
  <div class="lbl" style="left:640px;top:890px">HUMIDITY</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    const w = el.querySelector('.waves');
    for (let i = 0; i < 4; i++) { const sv = document.createElementNS(NS, 'svg');
      sv.setAttribute('width', 80); sv.setAttribute('height', 300); sv.setAttribute('class', 'abs');
      sv.style.left = 150 + i * 120 + 'px'; sv.style.top = '1000px';
      sv.innerHTML = '<path d="M40 290 Q0 240 40 190 Q80 140 40 90 Q0 40 40 0" stroke="#ff6a00" stroke-width="14" fill="none" stroke-linecap="round"/>';
      w.appendChild(sv); tl.fromTo(sv, { y: 60, opacity: 0 }, { y: -80, opacity: 1, duration: 1, repeat: 2, ease: 'none', immediateRender: false }, t + .2 + i * .2); }
    counter(el.querySelector('.gauge'), t + .4, 60, 20, 2, v => Math.round(v) + '%');
    tl.to(el.querySelector('.gauge'), { background: '#ffb3a3', duration: 2 }, t + .4);
  }, 'slideU');

// 15 Innen: Schleimhaut trocknet, reisst, Kapillare platzt (realistisch)
const CUT_FX = `<rect class="crust" x="0" y="596" width="1080" height="58" fill="#b9875a" opacity="0"/>
  <path class="cr1" d="M200 600 L230 660 L205 720 L245 800" stroke="#3a0b10" stroke-width="12" fill="none"/>
  <path class="cr2" d="M820 600 L790 670 L830 740 L800 810" stroke="#3a0b10" stroke-width="12" fill="none"/>
  <path class="cr3" d="M540 600 L575 680 L520 760 L560 850 L530 930 L548 1000" stroke="#2a0508" stroke-width="18" fill="none"/>
  <g class="flow"></g><g class="leak"></g><g class="plug" opacity="0"></g>`;
slide(at('b3', 'It'), 'inside', `${inside(IMG.cut, CUT_FX)}
  ${title('IT CRACKS', 'ONE VESSEL TEARS', '#ff2a3d')}
  ${label('DRY MUCUS', 40, 470, 150, 620, 'la')}${label('LINING CELLS', 620, 470, 760, 740, 'lb2')}${label('CAPILLARY', 680, 1200, 800, 1070, 'lc')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    bloodFlow(el, t, d, 1020, 1110, 24, 240);
    tl.to(el.querySelector('.crust'), { opacity: .85, duration: .8 }, t);
    popLabel(el, 'la', t + .2); popLabel(el, 'lb2', t + .6); popLabel(el, 'lc', t + 1);
    draw(el.querySelector('.cr1'), t + .2, .5); draw(el.querySelector('.cr2'), t + .5, .5); draw(el.querySelector('.cr3'), t + .8, .8);
    const tear = wordT('b3', 'tears'); const g = el.querySelector('.leak');
    for (let i = 0; i < 16; i++) { g.insertAdjacentHTML('beforeend', rbc(0, 0, 18 + rnd() * 8, rnd() * 180)); const c = g.lastElementChild;
      const tx = 540 + (rnd() - .5) * 320, ty = 560 - rnd() * 260;
      tl.fromTo(c, { attr: { transform: 'translate(545 1010) rotate(0)' } }, { attr: { transform: `translate(${tx.toFixed(0)} ${ty.toFixed(0)}) rotate(${(rnd() * 360).toFixed(0)})` }, duration: .9 + rnd() * .5, ease: 'power2.out', immediateRender: false }, tear + i * .05);
      tl.set(c, { opacity: 0 }, t - .01); tl.set(c, { opacity: 1 }, tear + i * .05); }
    flash(tear, '#ff1e2d', .6); shake(el.querySelector('.cam'), tear, 24); depth(el, t, d);
  }, 'wipe', false);

// 16 Max fragt
slide(at('c1'), 'set', `${title('BIG BROTHER MAX', 'WHAT NOW?', '#ffd23a', '#111')}
  ${ch('max', { mood: 'worried', L: [10, 560], R: [390, 560] }, 600, F, S, 'm1')}<div class="bubble b1" style="left:120px;top:600px">SO WHAT DO WE DO?</div>`,
  (el, t, d) => { enter(el.querySelector('.m1'), t, 300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.title'), t + .1, { x: -300 });
    armTo(el, 'm1', 'L', [10, 560], [0, 500], t + .3, .3, 1); armTo(el, 'm1', 'R', [390, 560], [400, 500], t + .3, .3, 1); },
  'slideL', false);

// 17 Schritt 1: vorbeugen (Profil-Karten: falsch / richtig)
const prof = (rot) => `<svg width="380" height="420" viewBox="-60 -60 440 480" overflow="visible"><g transform="rotate(${rot} 150 360)">
  <rect x="90" y="300" width="150" height="70" rx="30" fill="#ff7fae"/>
  <path d="M95 320 Q90 200 150 190 Q215 195 215 320Z" fill="#ffcf2e"/>
  <rect x="135" y="160" width="34" height="40" fill="#f6d0b1"/>
  <circle cx="155" cy="105" r="78" fill="#f6d0b1"/>
  <path d="M80 120 Q70 20 160 26 Q230 30 222 80 Q170 60 130 90 Q110 130 80 120Z" fill="#e8662f"/><circle cx="90" cy="70" r="34" fill="#e8662f"/><circle cx="84" cy="128" r="28" fill="#e8662f"/>
  <ellipse cx="150" cy="112" rx="14" ry="18" fill="#f0b896"/>
  <circle cx="198" cy="96" r="9" fill="#1d1d1d"/><path d="M180 76 L210 72" stroke="#2a1d16" stroke-width="7" stroke-linecap="round"/>
  <path d="M228 100 L252 126 L226 132Z" fill="#f0b896"/><path d="M212 150 Q222 156 232 150" stroke="#5a2318" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path class="pdrip" d="M236 134 Q242 165 236 190" stroke="#d0021b" stroke-width="10" fill="none" stroke-linecap="round"/>
  <line x1="190" y1="230" x2="238" y2="140" stroke="#ffcf2e" stroke-width="30" stroke-linecap="round"/><circle cx="240" cy="132" r="17" fill="#f6d0b1"/></g></svg>`;
slide(at('c2'), 'set blur', `${title('STEP 1', 'SIT UP, LEAN FORWARD', '#2ee66b')}
  <div class="card k1" style="left:60px;top:700px;width:440px;height:560px;text-align:center;padding-top:20px">${prof(-30)}<div style="font-size:64px;color:#ff2a3d">HEAD BACK</div></div>
  <div class="card k2" style="left:580px;top:700px;width:440px;height:560px;text-align:center;padding-top:20px">${prof(22)}<div style="font-size:64px;color:#13994a">LEAN FORWARD</div></div>
  <div class="abs xb" style="left:400px;top:650px;width:150px;height:150px;border-radius:50%;background:#ff2a3d;border:8px solid #fff;box-shadow:0 10px 30px #0008;z-index:16;color:#fff;font-size:110px;line-height:140px;text-align:center">X</div>
  <div class="check c" style="left:880px;top:650px"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); enter(el.querySelector('.k1'), t, -400, 0); enter(el.querySelector('.k2'), t + .2, 400, 0);
    pop(el.querySelector('.xb'), t + .6, { rotation: 90 }); tl.to(el.querySelector('.k1'), { filter: 'grayscale(.8)', duration: .3 }, t + .7);
    pop(el.querySelector('.c'), t + 1.1, { rotation: -90 });
  }, 'slideU');

// 18 Schritt 2: weichen Teil druecken (KI-Seitenbild der Nase + animierter Finger)
slide(at('c3'), 'inside', `${inside(IMG.sep, `<path class="soft" d="M760 900 Q860 990 905 1080 Q905 1150 840 1160 L760 1160 Q720 1040 760 900Z" fill="#2ee66b" opacity="0"/>
  <path class="bone" d="M560 520 Q640 600 700 720 L760 900 L700 930 Q640 760 560 640Z" fill="#ff2a3d" opacity="0"/>`)}
  ${title('STEP 2', 'PINCH THE SOFT PART', '#2ee66b')}
  ${label('HARD BONE: NO', 60, 560, 640, 700, 'lbn')}${label('SOFT PART: YES', 60, 1220, 800, 1080, 'ls')}
  <div class="abs fing" style="left:780px;top:1010px;width:190px;height:110px;border-radius:60px;background:#eab896;border:6px solid #8a5a3c;box-shadow:0 8px 20px #0007;z-index:13"><div style="position:absolute;right:14px;top:18px;width:54px;height:66px;border-radius:24px;background:#f6d6c0"></div></div>
  <div class="abs xb" style="left:690px;top:640px;width:90px;height:90px;border-radius:50%;background:#ff2a3d;border:6px solid #fff;color:#fff;font-size:64px;line-height:82px;text-align:center;z-index:13">X</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    tl.to(el.querySelector('.bone'), { opacity: .45, duration: .3 }, t + .3); popLabel(el, 'lbn', t + .4); pop(el.querySelector('.xb'), t + .5, { rotation: 90 });
    tl.to(el.querySelector('.bone'), { opacity: .15, duration: .3 }, t + 1);
    tl.to(el.querySelector('.soft'), { opacity: .45, duration: .3, yoyo: true, repeat: 3 }, t + 1); popLabel(el, 'ls', t + 1);
    tl.fromTo(el.querySelector('.fing'), { x: 400, opacity: 0 }, { x: 0, opacity: 1, duration: .5, ease: 'power3.out', immediateRender: false }, t + 1.4);
    tl.to(el.querySelector('.fing'), { x: -18, duration: .2, yoyo: true, repeat: 5 }, t + 1.9);
  }, 'slideU', false);

// 19 Schritt 3: 10-15 Minuten halten (KI-Bild bleibt, Timer darueber)
slide(at('c4'), 'inside', `${inside(IMG.sep)}<div class="abs" style="inset:0;background:#08102a99"></div>
  ${title('STEP 3', 'HOLD 10-15 MIN', '#2ee66b')}
  <svg class="abs" style="left:260px;top:620px;z-index:10" width="560" height="560" viewBox="0 0 600 600">
    <circle cx="300" cy="300" r="250" fill="#fff" stroke="#111" stroke-width="14"/>
    <circle class="ring" cx="300" cy="300" r="210" fill="none" stroke="#2ee66b" stroke-width="40" transform="rotate(-90 300 300)"/>
    <line class="hand" x1="300" y1="300" x2="300" y2="110" stroke="#111" stroke-width="16" stroke-linecap="round"/>
  </svg>
  <div class="abs mins" style="left:260px;width:560px;top:830px;text-align:center;font-size:140px;color:#111;z-index:11">0</div>
  <div class="lbl lm" style="left:220px;top:1220px">BREATHE THROUGH THE MOUTH</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 });
    const ring = el.querySelector('.ring'); const len = 2 * Math.PI * 210; gsap.set(ring, { strokeDasharray: len, strokeDashoffset: len });
    tl.to(ring, { strokeDashoffset: 0, duration: d - .6, ease: 'none' }, t + .2);
    tl.to(el.querySelector('.hand'), { rotation: 360 * 3, svgOrigin: '300 300', duration: d - .6, ease: 'none' }, t + .2);
    counter(el.querySelector('.mins'), t + .2, 0, 15, d - .6, v => Math.round(v) + "'");
    pop(el.querySelector('.lm'), wordT('c4', 'breathe'));
  }, 'cut', false);

// 20 Zoe wird ruhiger
slide(at('c5'), 'set', `${title('ZOE FEELS', 'CALMER', '#2ee66b')}
  ${ch('zoe', { mood: 'happy', R: [208, 255], L: [195, 258] }, 760, F, S, 'z1')}
  ${thought("IT'S SLOWING<br>DOWN...", 40, 640, 420, 'ZOE THINKS', 280)}
  ${meter('FEAR', 60, 1180, 'mf', 85)}`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: 300 }); pop(el.querySelector('.th'), t + .2, { y: 60 });
    pop(el.querySelector('.mf'), t + .1); meterTo(el.querySelector('.mf'), t + .3, 85, 25, 1.2);
    tl.to(el.querySelector('.mf .fill'), { background: 'linear-gradient(90deg,#7dff9a,#2ee66b)', duration: 1 }, t + .3);
    tilt(el, 'z1', 8, t + .3);
  }, 'slideL');

// 21 Dad haelt es nicht aus
{ const [hx, hy] = P('dad', 760, F, .9, 40, 200);
slide(at('c5', 'Dad'), 'set', `${title('DAD', "CAN'T WAIT", '#ff8a00')}
  ${ch('dad', { mood: 'worried', L: [300, 560], R: [100, 560] }, 760, F, .9, 'd1')}
  ${thought('IS IT OVER<br>YET??', 40, 640, 420, 'DAD THINKS', 280)}
  ${meter('PANIC', 60, 1180, 'mp', 95)}<div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.th'), t + .15, { y: 60 }); pop(el.querySelector('.mp'), t + .1);
    tl.to(el.querySelector('.mp .fill'), { opacity: .4, duration: .15, yoyo: true, repeat: Math.floor(d / .15) }, t + .3);
    tl.to(el.querySelector('.d1'), { y: -14, duration: .12, yoyo: true, repeat: Math.floor(d / .12) }, t + .2);
    sweat(el.querySelector('.fx'), t + .2, hx, hy, 3, .4);
  }, 'slideL'); }

// 22 2 Minuten = ewig
slide(at('c5', 'Two'), 'set blur', `${title('2 MINUTES FEEL', 'LIKE FOREVER', '#7a3cff')}
  <svg class="abs clk" style="left:200px;top:640px" width="560" height="560" viewBox="0 0 600 600">
    <circle cx="300" cy="300" r="260" fill="#fff" stroke="#111" stroke-width="16"/>
    ${Array.from({ length: 12 }, (_, i) => `<line x1="300" y1="60" x2="300" y2="100" stroke="#111" stroke-width="12" transform="rotate(${i * 30} 300 300)"/>`).join('')}
    <line class="hand" x1="300" y1="300" x2="300" y2="90" stroke="#ff2a3d" stroke-width="14" stroke-linecap="round"/>
  </svg>${ch('dad', { mood: 'worried', L: [300, 560], R: [100, 560] }, 920, F, .45, 'd1')}<div class="fx"></div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 }); pop(el.querySelector('.clk'), t, { rotation: -90 });
    tl.to(el.querySelector('.hand'), { rotation: 12, svgOrigin: '300 300', duration: d, ease: 'none' }, t);
    tl.to(el.querySelector('.clk'), { scaleY: 1.08, scaleX: .94, duration: .6, yoyo: true, repeat: 5, ease: 'sine.inOut', transformOrigin: '50% 50%' }, t + .3);
  }, 'cut');

// 23 Dad will nach 2 Minuten nachsehen
const PEEK = `${ch('dad', { mood: 'happy', R: [470, 470], L: [60, 700] }, 360, F, .9, 'd1')}${ch('zoe', { mood: 'worried', R: [208, 255] }, 800, F, .8, 'z1')}`;
slide(at('d1'), 'set', `<div class="abs redov" style="left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 50%,#ff2a3d33,#a3101acc 85%);opacity:0;z-index:1"></div>
  ${title('2 MINUTES LATER', 'DAD PEEKS', '#ff8a00')}${PEEK}
  <div class="w2">${title('THIS IS WHERE MOST', 'GET IT WRONG', '#111')}</div>
  <div class="bubble b1" style="left:50px;top:600px;--tx:200px">LET'S CHECK!</div>
  <div class="abs clk" style="left:790px;top:600px;width:200px;height:200px;border-radius:50%;background:#fff;border:10px solid #111;color:#111;display:flex;align-items:center;justify-content:center;font-size:84px;z-index:6">2:00</div>
  <div class="bigx" style="left:120px;top:760px;width:500px;height:500px"><i class="x1" style="transform:rotate(45deg);width:560px;top:210px"></i><i class="x2" style="transform:rotate(-45deg);width:560px;top:210px"></i></div>`,
  (el, t, d) => {
    // Nutzer 15.12.2026: "Let's check" darf nicht sofort weg sein -> EIN Bild fuer d1 + d2, bei "Most" wechselt nur der Titel (ohne Extra-Pause)
    const t1 = el.querySelector(':scope > .title'), w2 = el.querySelector('.w2 .title');
    tl.set([el.querySelector('.x1'), el.querySelector('.x2')], { scaleX: 0 }, t); tl.set(w2, { opacity: 0 }, t);
    enter(el.querySelector('.d1'), t, -300, 0); pop(el.querySelector('.b1'), t + .2); pop(el.querySelector('.clk'), t + .3, { rotation: 180 }); pop(t1, t, { y: -200 });
    armTo(el, 'd1', 'R', [380, 560], [470, 470], t + .4, .6);
    const m = wordT('d2', 'Most');
    tl.to(t1, { opacity: 0, duration: .15 }, m); tl.to(el.querySelector('.redov'), { opacity: 1, duration: .3 }, m);
    tl.to([el.querySelector('.b1'), el.querySelector('.clk')], { opacity: 0, duration: .2 }, m);
    tl.set(w2, { opacity: 1 }, m); pop(w2, m, { y: -150 }, .3); flash(m, '#ff1e2d');
    tl.to(el.querySelector('.d1'), { filter: 'grayscale(1) brightness(.6)', duration: .3 }, m + .3);
    tl.fromTo(el.querySelector('.x1'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .5);
    tl.fromTo(el.querySelector('.x2'), { scaleX: 0 }, { scaleX: 1, duration: .18, immediateRender: false }, m + .65); shake(el.querySelector('.cam'), m + .7, 30);
  },
  'slideL', false);

// 25 Innen: frischer Pfropf (Plaettchen + Fibrin) reisst wieder auf
slide(at('d2', 'Every'), 'inside', `${inside(IMG.cut, CUT_FX)}
  ${title('EVERY PEEK', 'RIPS THE PLUG OPEN', '#ff2a3d')}
  ${label('PLATELETS', 40, 1180, 470, 1000, 'lp')}${label('FIBRIN NET', 640, 470, 580, 760, 'lf')}${label('FRESH PLUG', 680, 1200, 600, 900, 'lg')}<div class="zoomtag">X500</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    bloodFlow(el, t, d, 1020, 1110, 24, 240);
    gsap.set(el.querySelector('.crust'), { opacity: .85 });
    ['.cr1', '.cr2', '.cr3'].forEach(c => gsap.set(el.querySelector(c), { strokeDasharray: 'none' }));
    // Pfropf aus Plaettchen und Fibrin baut sich im Riss auf
    const pg = el.querySelector('.plug'); let h = '';
    for (let i = 0; i < 14; i++) h += platelet(510 + rnd() * 70, 640 + i * 26 + rnd() * 10, 12 + rnd() * 6);
    for (let i = 0; i < 8; i++) h += rbc(500 + rnd() * 90, 660 + rnd() * 320, 15, rnd() * 180);
    for (let i = 0; i < 16; i++) { const y = 620 + rnd() * 380; h += `<path class="fib" d="M${470 + rnd() * 40} ${y} Q${545} ${y + (rnd() - .5) * 80} ${590 + rnd() * 40} ${y + (rnd() - .5) * 60}" stroke="#ffe28a" stroke-width="4" fill="none" opacity=".9"/>`; }
    pg.innerHTML = h;
    tl.to(pg, { opacity: 1, duration: .5 }, t + .1);
    pg.querySelectorAll('.plt').forEach((p, i) => tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: .2, immediateRender: false }, t + .2 + i * .05));
    pg.querySelectorAll('.fib').forEach((p, i) => draw(p, t + .6 + i * .04, .4));
    popLabel(el, 'lp', t + .3); popLabel(el, 'lf', t + .8); popLabel(el, 'lg', t + 1.2);
    const rip = wordT('d2', 'rips');
    tl.to(pg, { y: -520, rotation: 25, opacity: 0, duration: .55, ease: 'power2.in', transformOrigin: '540px 800px' }, rip);
    ['.lpl', '.lp', '.lfl', '.lf', '.lgl', '.lg'].forEach(c => tl.to(el.querySelector(c), { opacity: 0, duration: .2 }, rip));
    const g = el.querySelector('.leak');
    for (let i = 0; i < 16; i++) { g.insertAdjacentHTML('beforeend', rbc(0, 0, 18 + rnd() * 8, rnd() * 180)); const c = g.lastElementChild;
      const tx = 540 + (rnd() - .5) * 340, ty = 560 - rnd() * 260;
      tl.set(c, { opacity: 0 }, t - .01); tl.set(c, { opacity: 1 }, rip + .2 + i * .04);
      tl.fromTo(c, { attr: { transform: 'translate(545 1010)' } }, { attr: { transform: `translate(${tx.toFixed(0)} ${ty.toFixed(0)}) rotate(${(rnd() * 360).toFixed(0)})` }, duration: .9, ease: 'power2.out', immediateRender: false }, rip + .2 + i * .04); }
    flash(rip + .2, '#ff1e2d', .6); shake(el.querySelector('.cam'), rip + .2, 30); depth(el, t, d);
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
slide(at('d4'), 'set', `${title('STEP 4', 'OVER 15 MIN? DOCTOR', '#ff2a3d')}
  <div class="abs hosp" style="left:600px;top:760px;width:400px;height:500px;background:#fff;border:9px solid #111;border-radius:20px;z-index:4">
    <div class="abs" style="left:140px;top:50px;width:120px;height:120px;background:#ff2a3d;clip-path:polygon(35% 0,65% 0,65% 35%,100% 35%,100% 65%,65% 65%,65% 100%,35% 100%,35% 65%,0 65%,0 35%,35% 35%)"></div>
    <div class="abs" style="left:50px;top:230px;width:300px;height:220px;background:repeating-linear-gradient(90deg,#9fe2ff 0 80px,#fff 80px 110px)"></div></div>
  ${ch('liam', { mood: 'happy', R: [470, 330] }, 300, F, S, 'l1')}<div class="abs t15" style="left:640px;top:620px;font-size:110px;color:#fff;-webkit-text-stroke:5px #111;paint-order:stroke fill;z-index:6">15:00+</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { x: -400 }); enter(el.querySelector('.hosp'), t + .3, 0, 300); enter(el.querySelector('.l1'), t + .1, -300, 0);
    pop(el.querySelector('.t15'), t + .5); tl.to(el.querySelector('.t15'), { color: '#ff2a3d', duration: .3, yoyo: true, repeat: 5 }, t + 1);
  }, 'slideU', false);

// 28 Geschafft
slide(at('e1'), 'set', `${title('PHEW!', 'IT STOPPED!', '#ffd23a', '#111')}
  ${ch('zoe', { mood: 'proud', L: [40, 110], R: [360, 110] }, 400, F, 1.0, 'z1')}${ch('dad', { mood: 'happy', L: [60, 700], R: [340, 700] }, 830, F, .85, 'd1')}
  <div class="conf"></div>${meter("DAD'S PANIC", 640, 1180, 'mp', 95)}<div class="emo er" style="left:640px;top:600px;background:#13994a">RELIEF!</div>`,
  (el, t, d) => {
    enter(el.querySelector('.z1'), t, 0, 200); pop(el.querySelector('.title'), t + .1, { y: -150 });
    pop(el.querySelector('.mp'), t + .1); meterTo(el.querySelector('.mp'), t + .2, 95, 0, .8); pop(el.querySelector('.er'), t + .3, { rotation: 30 });
    tl.to(el.querySelector('.z1'), { y: -40, duration: .2, yoyo: true, repeat: 3, ease: 'power1.out' }, t + .2);
    const c = el.querySelector('.conf'); const cols = ['#ffd23a', '#ff2a3d', '#3d7bff', '#fff', '#b07bff'];
    for (let i = 0; i < 40; i++) { const p = document.createElement('div'); p.className = 'abs';
      Object.assign(p.style, { left: '540px', top: '700px', width: '24px', height: '14px', background: cols[i % 5], zIndex: 15 }); c.appendChild(p);
      tl.fromTo(p, { x: 0, y: 0, opacity: 1 }, { x: (rnd() - .5) * 1100, y: 300 + rnd() * 700, rotation: rnd() * 720, duration: 1.6, ease: 'power2.out', immediateRender: false }, t + .05); }
  }, 'cut', false);

// 29 Kommentar-Frage, Familie
slide(at('e2'), 'set', `${title('NEXT EPISODE?', 'COMMENT A OR B', '#ffd23a', '#111')}
  ${ch('mom', { mood: 'happy' }, 150, 1170, .55, 'p1')}${ch('dad', { mood: 'happy', R: [330, 300] }, 370, 1170, .55, 'p2')}${ch('max', { mood: 'happy' }, 610, 1170, .55, 'p3')}${ch('zoe', { mood: 'happy', L: [60, 200] }, 840, 1170, .55, 'p4')}
  <div class="card ca" style="left:60px;top:1190px;width:450px;height:140px;font-size:66px;display:flex;align-items:center;justify-content:center;z-index:6">A: BEE STING</div>
  <div class="card cb" style="left:540px;top:1190px;width:480px;height:140px;font-size:66px;display:flex;align-items:center;justify-content:center;z-index:6">B: BURNED HAND</div>`,
  (el, t, d) => {
    pop(el.querySelector('.title'), t, { y: -200 });
    ['p1', 'p2', 'p3', 'p4'].forEach((p, i) => enter(el.querySelector('.' + p), t + .1 + i * .12, 0, 120));
    const q = wordT('e2', 'Which'); pop(el.querySelector('.ca'), q + .2, { x: -300 }); pop(el.querySelector('.cb'), q + .45, { x: 300 });
    tl.to([el.querySelector('.ca'), el.querySelector('.cb')], { y: -14, duration: .3, yoyo: true, repeat: 7, stagger: .15 }, q + 1);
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

