// Hilfe fuer tools/ton.py (Playwright, wie shots.js):
//   node ton_helfer.js szenen <folge>               -> Szenen-Anfaenge mit Anker [Zeile, Wort] (fuer Mindestlaenge)
//   node ton_helfer.js sfx   <folge>                -> JSON-Liste der Soundeffekte (window.SFX) auf stdout
//   node ton_helfer.js cover <folge> <t> <out.png>  -> Standbild bei Sekunde t ohne Untertitel/Badge (Cover)
const { chromium } = require('playwright');
const sl = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const [mode, dir, t, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + dir + '/index.html', { waitUntil: 'load' }); await sl(800);
  if (errs.length) { console.error('Seitenfehler: ' + errs.join(' | ')); process.exit(1); }
  if (mode === 'szenen') {
    console.log(JSON.stringify(await p.evaluate(() => ({ scenes: window.SCENES || [], end: window.SCENE_END }))));
  } else if (mode === 'sfx') {
    console.log(JSON.stringify(await p.evaluate(() => window.SFX || [])));
  } else if (mode === 'cover') {
    await p.evaluate(t => { window.__timelines.root.seek(t, false);
      for (const id of ['subs', 'host']) { const e = document.getElementById(id); if (e) e.style.display = 'none'; } }, Number(t));
    await sl(100); await p.screenshot({ path: out });
  }
  await b.close(); process.exit(0);
})();
