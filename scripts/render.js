// Render a scene page to PNG frames (FMT=jpg for JPEG).  Usage: node render.js <scene.html[?style=x]> <outdir> <fps> <seconds> [width height]
// The page defines window.seek(t) (may be async) that lays out everything for time t, and optionally window.EVENTS = [[time, kind], ...].
const puppeteer=require('puppeteer-core'), path=require('path'), fs=require('fs');
function chrome(){ if(process.env.CHROME) return process.env.CHROME;
  const c=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Chromium.app/Contents/MacOS/Chromium','C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe','C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe','/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'];
  const hit=c.find(p=>fs.existsSync(p)); if(!hit){ console.error('Chrome not found. Install Google Chrome or set CHROME=/path/to/chrome'); process.exit(2) } return hit }
(async()=>{ const [,,html,outdir,fpsS,durS,wS,hS]=process.argv; if(!html||!outdir||!durS){ console.error('usage: node render.js <scene.html> <outdir> <fps> <seconds> [w h]'); process.exit(2) }
  const fps=+fpsS||30, dur=+durS, W=+wS||1080, H=+hS||1920; fs.mkdirSync(outdir,{recursive:true});
  const [file,query]=html.split('?'); const url='file://'+path.resolve(file)+(query?'?'+query:'');
  const browser=await puppeteer.launch({executablePath:chrome(),headless:true,protocolTimeout:180000,args:['--allow-file-access-from-files','--hide-scrollbars','--enable-unsafe-swiftshader','--ignore-gpu-blocklist',`--window-size=${W},${H}`]});
  const page=await browser.newPage(); await page.setViewport({width:W,height:H,deviceScaleFactor:1}); let errs=0; page.on('pageerror',e=>{errs++; console.log('PAGEERROR',e.message)}); page.on('console',m=>{ if(m.type()==='error') console.log('CONSOLE',m.text()) });
  await page.goto(url,{waitUntil:'networkidle0'}); await page.evaluate(()=>document.fonts.ready);
  await page.waitForFunction('window.READY!==false',{timeout:120000});   // three.js pages set READY=false at the top and true once textures and fonts are in
  const ev=await page.evaluate(()=>window.EVENTS||null); if(ev) fs.writeFileSync(path.join(outdir,'..','events.json'),JSON.stringify(ev));
  const JPG=process.env.FMT==='jpg';   // FMT=jpg writes JPEG (q92): about 5x smaller on disk than PNG
  const only=process.env.FRAMES?process.env.FRAMES.split(',').map(Number):null, n=Math.round(dur*fps), t0=Date.now();
  for(let i=0;i<n;i++){ if(only&&!only.includes(i)) continue; await page.evaluate(t=>window.seek(t),i/fps); await page.screenshot(JPG?{path:path.join(outdir,`f${String(i).padStart(5,'0')}.jpg`),type:'jpeg',quality:92}:{path:path.join(outdir,`f${String(i).padStart(5,'0')}.png`),type:'png',omitBackground:process.env.ALPHA==='1'}); if(i%60===0) console.log('frame',i,'/',n) }
  await browser.close(); console.log('done',only?only.length:n,'frames in',((Date.now()-t0)/1000).toFixed(1),'s, page errors:',errs); process.exit(errs?1:0) })();
