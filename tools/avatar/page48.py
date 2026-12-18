import json,sys
sys.path.insert(0,'/home/claude/avatar');import art48 as art
A=json.dumps(art.export(),separators=(',',':'))
HTML=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Striddent: the walker, section 1</title>
<style>
:root{--paper:#EADFC4;--ink:#3A2E22;--sepia:#7A6248;--deep:#1B1A22;--bone:#ECE3D0;--line:#3a3842;--dim:#a9a29a;--flame:#BD95FF}
*{box-sizing:border-box}body{margin:0;background:var(--deep);color:var(--bone);font:16px/1.45 Georgia,'Iowan Old Style',serif}
main{max-width:980px;margin:0 auto;padding:22px 16px 60px}
h1{font-size:30px;margin:0 0 4px;font-weight:600;letter-spacing:.01em}h2{font-size:22px;margin:34px 0 8px;font-weight:600}
p{margin:6px 0}.dim{color:var(--dim);font-size:14px}
.stage{display:grid;grid-template-columns:minmax(260px,1fr) minmax(260px,1.2fr);gap:20px;margin-top:16px}
@media(max-width:720px){.stage{grid-template-columns:1fr}}
.plinth{background:var(--paper);border-radius:14px;padding:14px;display:grid;place-items:center;position:relative;min-height:300px;box-shadow:inset 0 0 0 2px #cbbd9a}
.plinth canvas{image-rendering:pixelated;image-rendering:crisp-edges;width:288px;height:288px}
.turn{display:flex;gap:6px;justify-content:center;margin-top:8px}.turn canvas{width:72px;height:72px;image-rendering:pixelated;background:#e3d6b6;border-radius:8px}
.row{margin:0 0 14px}.row b{display:block;font-size:14px;color:var(--dim);font-weight:500;margin-bottom:6px;letter-spacing:.04em;text-transform:uppercase}
.opts{display:flex;flex-wrap:wrap;gap:6px}
button{font:inherit;font-size:14px;color:var(--bone);background:#26252e;border:1px solid var(--line);border-radius:9px;padding:7px 11px;cursor:pointer;min-height:38px}
button[aria-pressed=true]{border-color:var(--flame);box-shadow:0 0 0 1px var(--flame) inset;background:#2f2a3d}
.sw{width:38px;height:38px;padding:0;display:grid;place-items:center}.sw i{display:block;width:24px;height:24px;border-radius:50%;box-shadow:0 0 0 1px #0006 inset}
.ctl{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px;justify-content:center}
.sheet{background:var(--paper);border-radius:14px;padding:12px;overflow-x:auto}.sheet canvas{image-rendering:pixelated;display:block}
.cap{display:flex;gap:0;font-size:12px;color:var(--ink);font-family:Georgia,serif}
table{border-collapse:collapse;width:100%;font-size:14px}td{padding:6px 8px;border-top:1px solid var(--line);vertical-align:top}td:first-child{color:var(--dim);width:34%}
.ramps{display:flex;flex-wrap:wrap;gap:10px}.ramp{display:flex;flex-direction:column;align-items:center;font-size:12px;color:var(--dim)}.ramp span{display:flex}.ramp i{width:16px;height:22px}
</style></head><body><main>
<h1>The walker of the Order</h1>
<p class="dim">Striddent, character section 1 of 5, now at 48 pixels: the base figure and every way to make it yours. Clothing slots, gear and caches come in later sections. Pick anything below; the figure walks in all four directions.</p>
<div class="stage">
 <div><div class="plinth"><canvas id="big" width="48" height="48" aria-label="Your walker"></canvas></div>
  <div class="turn" aria-label="Four directions"><canvas width="48" height="48"></canvas><canvas width="48" height="48"></canvas><canvas width="48" height="48"></canvas><canvas width="48" height="48"></canvas></div>
  <div class="ctl"><button id="walk" aria-pressed="true">Walking</button><button id="spin" aria-pressed="true">Turning</button><button id="dice">Surprise me</button></div></div>
 <div id="picks"></div>
</div>
<h2>Every hairstyle</h2><p class="dim">Facing you, away and to the side, in your colours.</p><div class="sheet"><canvas id="hairs"></canvas></div>
<h2>Every skin tone</h2><div class="sheet"><canvas id="skins"></canvas></div>
<h2>The walk, frame by frame</h2><p class="dim">Standing, then four steps. Eight steps a second in the game.</p><div class="sheet"><canvas id="frames"></canvas></div>
<h2>The style sheet</h2>
<table>
<tr><td>Grid</td><td>A 48 by 48 pixel cell. The figure stands 43 pixels tall, with a head 20 pixels wide and 18 tall: small figures with big heads, seen three-quarters from above. The extra room is for detail on gear: embroidery, studs, engraving, gem settings.</td></tr>
<tr><td>Light</td><td>From the upper left, always. Each material has four shades: outline, shadow, base, light. Outlines take the material's own darkest colour, never pure black, so skin edges stay warm and cloth edges stay cloth.</td></tr>
<tr><td>Scale</td><td>Shown only at whole-number sizes, so every pixel stays square and sharp. Never smoothed.</td></tr>
<tr><td>Directions</td><td>Toward you, away, and to the right; left is the right view mirrored. Walking takes four frames, with a one-pixel bob on the passing steps.</td></tr>
<tr><td>Layers</td><td>Shadow, hair behind the shoulders, body, head, face, facial hair, then hair. Gear in section 2 sits between body and head, and over the hair for hats. Rigid gear (hats, weapons, trinkets) is drawn once per view and rides an anchor on the head or hand through every frame; only gear that bends with the legs and arms is drawn per frame.</td></tr>
<tr><td>Colour</td><td>One drawing serves every colour: each pixel names a material and a shade, and the palette is chosen at draw time. Your Dye Works colours can tint cloth later without new drawings.</td></tr>
<tr><td>Choices</td><td>Two builds with no gendered labels, any hairstyle and facial hair with any build, ten skin tones, twelve hair colours, six eye colours, eight shirt and six trouser colours.</td></tr>
<tr><td>Origin</td><td>Every pixel drawn new for this game, in the spirit of 16-bit adventure games. Nothing traced or copied from any other game.</td></tr>
</table>
<h2>Palettes</h2><div id="ramps" class="ramps"></div>
<h2>Decided for gear</h2>
<table>
<tr><td>Caches</td><td>Laid on the map, opened only by walking to them. At most five a day, so the rarest pieces reward days walked, not miles piled on. The odds of each cache are fixed when it is laid; reloading cannot reroll it.</td></tr>
<tr><td>Drop table</td><td>Common 1 in 4. Uncommon 1 in 16. Rare 1 in 64. Very rare 1 in 256. Legendary 1 in 1,024. Mythic 1 in 4,096, over two years on average at five a day. Odds are shown in the game; there is no pity timer.</td></tr>
<tr><td>Duplicates</td><td>Counted. Enough of one piece unlocks a recolour of it.</td></tr>
<tr><td>To show it off</td><td>A collection log of every slot, with silhouettes for what is still unknown, the odds, your count and the date of each first find, and a portrait card of your walker to share. A public board would need a server and accounts; that waits for the App Store.</td></tr>
</table>
<p class="dim" style="margin-top:30px">Next, section 2: the Character tab in the game, with six slots (head, body, cloak, boots, weapon, trinket) and an inventory kept apart from the satchel.</p>
</main>
<script>
const A=__AVATAR__;
const N=A.cell,HX=A.at.hx,HY=A.at.hy,BX=A.at.bx,BY=A.at.by,CUT=A.at.cut;
const hexa=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
function pal(o){const sk=A.skin[o.skin][1],hc=A.hairc[o.hairc][1],ey=A.eyes[o.eyes][1],cl=A.cloth[o.shirt][1],lg=A.legs[o.legs][1],sh=A.shoes;
 const m={K:sk[0],s:sk[1],S:sk[2],L:sk[3],Q:hc[0],h:hc[1],H:hc[2],J:hc[3],X:cl[0],c:cl[1],C:cl[2],D:cl[3],Y:lg[0],t:lg[1],T:lg[2],Z:sh[0],b:sh[1],B:sh[2],I:ey[0],i:ey[1],w:'#FFFFFF',m:sk[0]};
 const o2={};for(const k in m)o2[k]=hexa(m[k]);return o2}
function put(px,g,x,y,P){for(let r=0;r<g.length;r++){const row=g[r];for(let c=0;c<row.length;c++){const ch=row[c];if(ch==='.'||ch===' ')continue;const xx=x+c,yy=y+r;if(xx<0||xx>=N||yy<0||yy>=N)continue;const v=P[ch];if(!v)continue;const i=(yy*N+xx)*4;px[i]=v[0];px[i+1]=v[1];px[i+2]=v[2];px[i+3]=255}}}
function legsUp(g,c0,c1,r0=CUT){const a=g.map(r=>r.split('')),o=a.map(r=>r.slice());for(let r=r0;r<a.length;r++)for(let c=c0;c<=c1;c++)o[r][c]='.';for(let r=r0;r<a.length;r++)for(let c=c0;c<=c1;c++)if(a[r][c]!=='.')o[r-1][c]=a[r][c];return o.map(r=>r.join(''))}
const bob=g=>g.slice(0,CUT+1).concat(g.slice(CUT));
/* d: f toward you, b away, e right, w left. f: 0 standing, 1-4 the walk */
function frame(o,d,f){const P=pal(o),im=new ImageData(N,N),px=im.data;
 for(let y=43;y<N;y++)for(let x=13;x<=34;x++){const dx=(x-23.5)/9.8,dy=(y-45.3)/2.1;if(dx*dx+dy*dy<=1){const i=(y*N+x)*4;px[i]=20;px[i+1]=12;px[i+2]=8;px[i+3]=70}}
 const side=d==='e'||d==='w',v=side?'s':d,bd=A.body[o.body];let g;
 if(side)g=[bd.s,bd.sA,bob(bd.s),bd.sC,bob(bd.s)][f];else{const b0=bd[v];g=[b0,legsUp(b0,12,17),bob(b0),legsUp(b0,6,11),bob(b0)][f]}
 const up=(f===2||f===4)?-1:0,hs=A.hair[o.hair],bs=A.beard[o.beard],L=s=>{if(s)put(px,s[2],HX+s[0],HY+s[1]+up,P)};
 if(v==='f'&&hs.fb)L(hs.fb);put(px,g,BX,BY+up,P);put(px,v==='f'?A.head.f:v==='b'?A.head.b:A.head.s,HX,HY+up,P);
 if(v==='f'){put(px,A.face.f,HX,HY+up,P);L(bs.f);L(hs.f)}else if(v==='s'){put(px,A.face.s,HX,HY+up,P);L(bs.s);L(hs.s)}else L(hs.b);
 if(d==='w'){const c=new ImageData(N,N);for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let k=0;k<4;k++)c.data[(y*N+x)*4+k]=px[(y*N+N-1-x)*4+k];return c}return im}
const buf=document.createElement('canvas');buf.width=buf.height=N;const bg=buf.getContext('2d');
function draw(ctx,o,d,f,x=0,y=0,s=1){bg.putImageData(frame(o,d,f),0,0);ctx.imageSmoothingEnabled=false;ctx.drawImage(buf,x,y,N*s,N*s)}
let O={body:'1',skin:2,hair:'crop',hairc:1,eyes:0,beard:'none',shirt:0,legs:0};
try{const s=JSON.parse(localStorage.getItem('walker'));if(s)O={...O,...s}}catch{}
const keep=()=>{try{localStorage.setItem('walker',JSON.stringify(O))}catch{}};
const ROWS=[['Build','body',[['1','One'],['2','Two']]],['Skin','skin',A.skin.map((s,i)=>[i,s[0],s[1][2]])],['Hair','hair',Object.entries(A.hair).map(([k,v])=>[k,v.n])],
 ['Hair colour','hairc',A.hairc.map((s,i)=>[i,s[0],s[1][2]])],['Eyes','eyes',A.eyes.map((s,i)=>[i,s[0],s[1][1]])],['Facial hair','beard',Object.entries(A.beard).map(([k,v])=>[k,v.n])],
 ['Shirt','shirt',A.cloth.map((s,i)=>[i,s[0],s[1][2]])],['Trousers','legs',A.legs.map((s,i)=>[i,s[0],s[1][2]])]];
function picks(){document.getElementById('picks').innerHTML=ROWS.map(([t,k,l])=>`<div class="row"><b>${t}</b><div class="opts">${l.map(([v,n,c])=>c?`<button class="sw" data-k="${k}" data-v="${v}" aria-pressed="${O[k]==v}" aria-label="${n}" title="${n}"><i style="background:${c}"></i></button>`:`<button data-k="${k}" data-v="${v}" aria-pressed="${O[k]==v}">${n}</button>`).join('')}</div></div>`).join('')}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.k){const k=b.dataset.k,v=b.dataset.v;O[k]=/^\d+$/.test(v)&&k!=='body'?+v:v;keep();picks();sheets()}
 else if(b.id==='walk'){walking=!walking;b.setAttribute('aria-pressed',walking);b.textContent=walking?'Walking':'Standing'}else if(b.id==='spin'){spin=!spin;b.setAttribute('aria-pressed',spin);b.textContent=spin?'Turning':'Holding'}
 else if(b.id==='dice'){const r=n=>Math.floor(Math.random()*n),hk=Object.keys(A.hair),bk=Object.keys(A.beard);O={body:r(2)?'1':'2',skin:r(10),hair:hk[r(hk.length)],hairc:r(12),eyes:r(6),beard:r(3)?'none':bk[r(bk.length)],shirt:r(8),legs:r(6)};keep();picks();sheets()}});
let walking=true,spin=true,t=0,di=0;const DIRS=['f','e','b','w'];
const big=document.getElementById('big').getContext('2d'),turns=[...document.querySelectorAll('.turn canvas')].map(c=>c.getContext('2d'));
function tick(){t++;if(spin&&t%16===0)di=(di+1)%4;const f=walking?1+(t%4):0;big.clearRect(0,0,N,N);draw(big,O,DIRS[di],f);turns.forEach((c,i)=>{c.clearRect(0,0,N,N);draw(c,O,DIRS[i],walking?1+(t%4):0)})}
setInterval(tick,125);
function sheets(){const H=Object.keys(A.hair),c=document.getElementById('hairs'),s=2,cw=N*s;c.width=H.length*cw*1+H.length*0;c.height=3*cw;const g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);
 H.forEach((h,i)=>['f','b','e'].forEach((d,j)=>draw(g,{...O,hair:h},d,0,i*cw,j*cw,s)));c.style.width=c.width+'px';
 const k=document.getElementById('skins'),kk=k.getContext('2d');k.width=A.skin.length*cw;k.height=cw;A.skin.forEach((_,i)=>draw(kk,{...O,skin:i},'f',0,i*cw,0,s));k.style.width=k.width+'px';
 const fr=document.getElementById('frames'),fg=fr.getContext('2d');fr.width=20*cw*.5*1;fr.height=cw;let n=0;fr.width=20*96;fr.height=96;['f','e','b','w'].forEach(d=>[0,1,2,3,4].forEach(f=>{draw(fg,O,d,f,n*96,0,2);n++}));fr.style.width=fr.width+'px'}
document.getElementById('ramps').innerHTML=[['Skin',A.skin],['Hair',A.hairc],['Shirt',A.cloth]].map(([t,l])=>l.map(([n,r])=>`<div class="ramp"><span>${r.map(c=>`<i style="background:${c}"></i>`).join('')}</span>${n}</div>`).join('')).join('');
picks();sheets();tick();
</script></body></html>'''
open('/home/claude/avatar/walker48.html','w').write(HTML.replace('__AVATAR__',A));print('ok',len(HTML)+len(A))
