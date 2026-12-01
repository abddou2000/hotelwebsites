import { createRequire } from 'module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const T=['01-seuil','02-lanternes','03-vapeur','04-mosaique','05-horizon','06-affiche','07-nouara','08-lentille','09-plan','10-cinema'];
const out=process.argv[2];
const b=await chromium.launch();
for (const [name,vp] of [['d',{width:1440,height:900}],['m',{width:390,height:844}]]){
  const p=await b.newPage({viewport:vp,deviceScaleFactor:(name==='m'?2:1)});
  for(const t of T){
    await p.goto(`http://localhost:8765/themes/${t}/`,{waitUntil:'networkidle'}).catch(()=>{});
    await p.waitForTimeout(3500);
    await p.screenshot({path:`${out}/${t}-${name}.png`});
  }
  await p.close();
}
await b.close();
