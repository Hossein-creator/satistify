const { chromium } = require('playwright');
const sl=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
  const dir=process.argv[2], times=process.argv[3].split(',').map(Number), out=process.argv[4];
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto('file://'+dir+'/index.html',{waitUntil:'load'}); await sl(800);
  for(const t of times){ await p.evaluate(t=>{window.__timelines.root.seek(t,false)},t); await sl(50);
    await p.screenshot({path:`${out}/f_${t.toFixed(1)}.png`}); }
  console.log('ERR',JSON.stringify(errs)); process.exit(0);
})();
