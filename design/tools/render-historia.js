// Uso: node design/tools/render-historia.js <archivo.html> <carpeta>
// Render + verificación para historias 1080×1920 (mismas reglas que render-instagram.js, zona segura de historias).
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const raiz=path.resolve(__dirname,'..','..'), entrada=path.resolve(process.argv[2]), salida=path.resolve(process.argv[3]);
const svg=n=>fs.readFileSync(path.join(raiz,'brand/logo',`kafu-${n}-recorte.svg`),'utf8').replace(/<\?xml[^>]*>/,'');
const Z={x1:60,y1:250,x2:1020,y2:1580};
const sep=(a,b)=>Math.hypot(Math.max(0,Math.max(a.x1,b.x1)-Math.min(a.x2,b.x2)),Math.max(0,Math.max(a.y1,b.y1)-Math.min(a.y2,b.y2)));
(async()=>{const html=fs.readFileSync(entrada,'utf8').replaceAll('{{LOGO_COMPLETO}}',svg('completo')).replace('<body>','<body class="exportar">');
const tmp=path.join(path.dirname(entrada),'.render-'+path.basename(entrada));fs.writeFileSync(tmp,html);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:3600,height:2100}});await p.goto('file://'+tmp,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
fs.mkdirSync(salida,{recursive:true});let total=0;
const piezas=await p.$$eval('section.frame[id]',ss=>ss.map(s=>{const o=s.getBoundingClientRect();const rel=r=>({x1:r.left-o.left,y1:r.top-o.top,x2:r.right-o.left,y2:r.bottom-o.top});
const bl=[...s.querySelectorAll('.bloque,.logo')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const cs=e.matches('.logo')?[e.getBoundingClientRect()]:[...g.getClientRects()].filter(r=>r.width&&r.height);
const r=cs.reduce((a,c)=>({left:Math.min(a.left,c.left),top:Math.min(a.top,c.top),right:Math.max(a.right,c.right),bottom:Math.max(a.bottom,c.bottom)}),{left:1e9,top:1e9,right:-1e9,bottom:-1e9});return{n:e.innerText.trim().slice(0,28)||'logo',...rel(r)}});
const pr=(s.dataset.producto||'').split(';').filter(Boolean).map(t=>{const[x1,y1,x2,y2]=t.split(',').map(Number);return{x1,y1,x2,y2}});return{id:s.id,bl,pr}}));
for(const q of piezas){await p.locator(`[id="${q.id}"]`).screenshot({path:path.join(salida,q.id+'.png')});const f=[];
for(const x of q.bl) if(x.x1<Z.x1||x.y1<Z.y1||x.x2>Z.x2||x.y2>Z.y2) f.push(`"${x.n}" sale de la zona segura (${[x.x1,x.y1,x.x2,x.y2].map(Math.round)})`);
for(const r of q.pr){if(r.x1<96||1080-r.x2<96)f.push('producto cerca de un lado');if(r.y1<64||1920-r.y2<64)f.push('producto cerca arriba/abajo');for(const x of q.bl){const d=sep(x,r);if(d<48)f.push(`"${x.n}" a ${Math.round(d)} px del producto`)}}
for(let i=0;i<q.bl.length;i++)for(let j=i+1;j<q.bl.length;j++){const d=sep(q.bl[i],q.bl[j]);if(d<32)f.push(`"${q.bl[i].n}" y "${q.bl[j].n}" a ${Math.round(d)} px`)}
total+=f.length;console.log((f.length?'✗ ':'✓ ')+q.id);f.forEach(x=>console.log('   - '+x))}
console.log(`${piezas.length} historias; ${total} fallas`);await b.close();fs.unlinkSync(tmp);})();
