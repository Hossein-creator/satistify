// ---------- Badge + Untertitel + Mundbewegung ----------
document.getElementById('hostRing').innerHTML = person('liam', { mood: 'happy' });
const subs = document.getElementById('subs');
LINES.forEach(l => {
  const ws = l.w; const chunks = [];
  for (let i = 0; i < ws.length; i += 3) chunks.push(ws.slice(i, i + 3));
  chunks.forEach((c, ci) => {
    const div = document.createElement('div'); div.className = 'chunk'; div.style.setProperty('--c', COL[l.who]);
    div.innerHTML = c.map(w => `<b>${w[0].toUpperCase()}</b>`).join(''); subs.appendChild(div);
    const s0 = c[0][1], e0 = ci + 1 < chunks.length ? chunks[ci + 1][0][1] : c[c.length - 1][2] + .15;
    tl.set(div, { visibility: 'visible' }, s0); tl.set(div, { visibility: 'hidden' }, e0);
    tl.fromTo(div, { scale: .8 }, { scale: 1, duration: .12, immediateRender: false }, s0);
    div.querySelectorAll('b').forEach((b, k) => tl.set(b, { color: '#ffd23a' }, c[k][1]));
  });
  // Mund auf/zu pro Wort fuer alle Figuren dieses Sprechers
  const opens = root.querySelectorAll('.person.' + l.who + ' .m-open'), closeds = root.querySelectorAll('.person.' + l.who + ' .m-closed');
  ws.forEach(w => {
    const mid = (w[1] + w[2]) / 2;
    tl.set(opens, { opacity: 1 }, w[1] + .02); tl.set(closeds, { opacity: 0 }, w[1] + .02);
    tl.set(opens, { opacity: 0 }, Math.max(w[1] + .07, w[2] - .05)); tl.set(closeds, { opacity: 1 }, Math.max(w[1] + .07, w[2] - .05));
    if (w[2] - w[1] > .38) { tl.set(opens, { opacity: 0 }, mid); tl.set(opens, { opacity: 1 }, mid + .06); }
  });
});
// Blinzeln
const eyes = root.querySelectorAll('.eyes');
for (let t = 1.3; t < END; t += 2.7 + rnd() * 1.4) {
  tl.to(eyes, { scaleY: .08, transformOrigin: '50% 50%', duration: .06 }, t);
  tl.to(eyes, { scaleY: 1, duration: .07 }, t + .09);
}
tl.to({}, { duration: .01 }, END - .01);
window.SCENES = (typeof SL !== 'undefined' ? SL : []).map(s => [Math.round(s.t * 1000) / 1000, ATK[s.t.toFixed(3)] || null]); window.SCENE_END = END;
window.__timelines = window.__timelines || {}; window.__timelines['root'] = tl;
})();
