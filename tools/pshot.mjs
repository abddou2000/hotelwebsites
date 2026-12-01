import { createRequire } from 'module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const [url,out,w,h,full]=process.argv.slice(2);
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:+w,height:+h}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto(url,{waitUntil:'networkidle'});await p.waitForTimeout(2000);
if(full){const H=await p.evaluate(()=>document.body.scrollHeight);for(let y=0;y<H;y+=400){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(120)}
 await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(800);}
await p.screenshot({path:out,fullPage:!!full});
console.log('sw',await p.evaluate(()=>document.documentElement.scrollWidth),'errs',errs);
await b.close();
