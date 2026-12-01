import { createRequire } from 'module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const [url,pref,w,h,n]=process.argv.slice(2);
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto(url,{waitUntil:'networkidle'});await p.waitForTimeout(1500);
const H=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);
const N=+n;for(let i=0;i<N;i++){const y=Math.round(H*i/(N-1));
 for(let k=0;k<6;k++){await p.mouse.wheel(0,0);await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150)}
 await p.waitForTimeout(900);await p.screenshot({path:`${pref}-${String(i).padStart(2,'0')}.png`});}
await b.close();
