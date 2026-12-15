const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for (const f of process.argv.slice(2)) { await p.setContent('<html><body style="margin:0">'+fs.readFileSync(f,'utf8')+'</body></html>'); await p.screenshot({path:f.replace('.svg','.png')}); console.log(f); }
process.exit(0);})();
