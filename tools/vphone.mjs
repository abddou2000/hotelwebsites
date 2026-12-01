import { createRequire } from 'module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto('http://localhost:8765/voir/09-plan/',{waitUntil:'networkidle'});await p.click('[data-v=phone]');await p.waitForTimeout(2500);await p.screenshot({path:'v-p.png'});
await p.goto('http://localhost:8765/',{waitUntil:'networkidle'});await p.evaluate(()=>document.querySelector('#derb').scrollIntoView());await p.waitForTimeout(1500);
await p.evaluate(()=>scrollBy(0,600));await p.waitForTimeout(1200);
const d=await p.$$('a.door');await d[2].click();await p.waitForTimeout(450);await p.screenshot({path:'portal.png'});
await p.waitForURL(u=>String(u).includes('/voir/'),{timeout:5000});console.log(p.url());
await b.close();
