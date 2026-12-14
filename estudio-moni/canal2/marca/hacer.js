const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});
await p.goto('file://'+path.join(__dirname,'marca.html'));await p.evaluate(()=>document.fonts.ready);
for(const k of ['avatar','banner']){await p.evaluate(k=>window[k](),k);const el=await p.$('canvas');await el.screenshot({path:path.join(__dirname,'out',k+'.png')})}
await b.close()})();
