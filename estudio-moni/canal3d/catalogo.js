const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const p=await b.newPage();p.on('pageerror',e=>console.error(e.message));await p.goto('file://'+path.resolve('catalogo.html'));await p.waitForFunction(()=>window.ready);
const fs2=fs.readdirSync('modelos').filter(f=>f.endsWith('.glb')).sort();fs.mkdirSync('/tmp/cat',{recursive:true});
for(const f of fs2){try{const u=await p.evaluate(f=>window.shot(f),f);fs.writeFileSync('/tmp/cat/'+f+'.jpg',Buffer.from(u.split(',')[1],'base64'))}catch(e){console.error(f,e.message.slice(0,80))}}
await b.close()})();
