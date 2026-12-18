F='/home/claude/blueblaze/app/index.html';h=open(F).read()
def rep(a,b,n=1):
    global h
    c=h.count(a)
    assert c==n,(c,a[:80]);h=h.replace(a,b)
# ---- save: transient caches stay off the cloud; merges for thread, banks and dyes
rep("const slim=({miles,xpf,drops,laid,active,day,at,...g})=>g;","const slim=({miles,xpf,drops,caches,laid,active,day,at,...g})=>g;")
rep("const wardMerge=(a,b)=>{if(!a||!b)return a||b;const have={...a.have};for(const[k,v]of Object.entries(b.have||{})){const o=have[k];have[k]=o?{n:Math.max(o.n,v.n),d:[o.d,v.d].sort()[0]}:v}return{have,worn:{...a.worn,...b.worn}}};",
"""const wardMerge=(a,b)=>{if(!a||!b)return a||b;const have={...a.have};for(const[k,v]of Object.entries(b.have||{})){const o=have[k];have[k]=o?{n:Math.max(o.n,v.n),d:[o.d,v.d].sort()[0]}:v}const dyes={...a.dyes};for(const[k,v]of Object.entries(b.dyes||{}))dyes[k]=[...new Set([...(dyes[k]||[]),...v])];return{have,worn:{...a.worn,...b.worn},dye:{...a.dye,...b.dye},dyes}};
/* caches: counts for the same day take the larger; banked caches already opened on either phone stay opened */
const dayMax=(a,b)=>!a||!b?a||b:a.d!==b.d?(a.d>b.d?a:b):{d:a.d,n:Math.max(a.n,b.n)};""")
rep("carried:Math.max(a.carried||0,b.carried||0)}};",
"carried:Math.max(a.carried||0,b.carried||0),thr:{e:Math.max((a.thr||{}).e||0,(b.thr||{}).e||0),s:Math.max((a.thr||{}).s||0,(b.thr||{}).s||0)},cday:dayMax(a.cday,b.cday),eday:dayMax(a.eday,b.eday),earned:{...o.earned,...n.earned},bank:Object.fromEntries(Object.entries({...o.bank,...n.bank}).filter(([k])=>!(a.earned||{})[k]&&!(b.earned||{})[k])),wait:[0,1,2,3,4,5].map(i=>Math.max(((a.wait||[])[i])||0,((b.wait||[])[i])||0))}};")
# ---- the day turns
rep("function rollDay(){const k=dayKey();if(S.day!==k){S.day=k;S.drops=[];S.laid=null}}","function rollDay(){const k=dayKey();if(S.day!==k){S.day=k;S.drops=[];S.caches=[];S.laid=null}}")
# ---- caches are laid with the relics
rep(" laying=false;if(out.length){if(S.active&&S.drops.some(d=>d.id===S.active)){S.active=null;route=null}S.drops=out;S.laid=o;target()}save();paint()}",
""" const left=Math.min(3,5-cdayN()),co=[];let cf=0;
 for(let i=0;i<6&&co.length<left&&cf<2;i++){const want=move(o,250+r()*650,r()*360);let at=null;try{at=await snap(want,140)}catch{cf++;if(sim)at=want}
  if(at&&[...out,...co].every(d=>dist(d,at)>90)&&!pgAt(at,30))co.push({id:'k'+dayKey()+i,cache:1,name:'A cache',...at,...croll(r)});if(!sim)await new Promise(f=>setTimeout(f,1100))}
 if(co.length||left<=0){if(S.active&&(S.caches||[]).some(c=>c.id===S.active)&&!co.some(c=>c.id===S.active)){S.active=null;route=null}S.caches=co}
 laying=false;if(out.length){if(S.active&&S.drops.some(d=>d.id===S.active)){S.active=null;route=null}S.drops=out;S.laid=o;target()}save();paint()}""")
# ---- caches are targets like relics
rep("const n=[...openStops(),...S.drops].filter(s=>dist(pos,s)<MI)","const n=[...openStops(),...S.drops,...(S.caches||[])].filter(s=>dist(pos,s)<MI)")
rep("[l,...openStops(),...S.drops,...carryT()].filter(t=>t&&dist(pos,t)<=reach(t))","[l,...openStops(),...S.drops,...(S.caches||[]),...carryT()].filter(t=>t&&dist(pos,t)<=reach(t))")
rep("const goal=()=>[legT(),roundT(),...stops(),...S.drops,...carryT(),...pgT()]","const goal=()=>[legT(),roundT(),...stops(),...S.drops,...(S.caches||[]),...carryT(),...pgT()]")
rep("if(t.ca||t.cb)return carryClaim(t);","if(t.ca||t.cb)return carryClaim(t);if(t.cache)return openWalked(t);")
# ---- earned caches: first-time deeds
rep(";jot(t.rel?'rrelic':t.court==='own'?'own':t.court==='reach'?(t.plain?'rec':'rseal'):'seal',t.name,(t.court==='own'?60:xp)+more,{c:t.court});",
";jot(t.rel?'rrelic':t.court==='own'?'own':t.court==='reach'?(t.plain?'rec':'rseal'):'seal',t.name,(t.court==='own'?60:xp)+more,{c:t.court});if(t.rel)bank('rrel:'+t.id,t.name+' carried');else if(!gen&&t.court!=='own')bank('seal:'+t.id,t.name+' lit');else if(t.court==='reach'){const k=RX?RX.seals.filter(x=>lit(x.id)).length:0;if(k&&k%5===0)bank('reach5:'+k,k+' seals of the Reach lit')}if(more)bank('court:'+t.court,COURTS[t.court]+' lit');")
rep("if(b>a){tone(392,494,587,784);","if(b>a){for(let k=a+1;k<=b;k++)bank('rank'+k,'Rank '+k);tone(392,494,587,784);")
rep("rites();target();save();paint();\n reader(`${sigilSVG(e.id)}<h2>${e.name}</h2>","if(ok&&!(old&&old.ok))bank('err:'+e.id,'Read truly: '+e.name);rites();target();save();paint();\n reader(`${sigilSVG(e.id)}<h2>${e.name}</h2>")
rep("if(!solemn){tone(392,523,659,784);","if(!solemn){if(!n)bank('round:'+r.id,'The Round closed: '+(r.n?r.n+', ':'')+g.n);tone(392,523,659,784);")
rep("if(first||!x.div[k]){x.div[k]=1;","if(first||!x.div[k]){x.div[k]=1;if(first)bank('div:'+k,'A new crossing of the Divide');")
rep("S.carried=(S.carried||0)+1;","S.carried=(S.carried||0)+1;if(S.carried%5===0)bank('carry:'+S.carried,S.carried+' things carried');")
# ---- the cache's mark
rep(" if(k==='take')return[",""" if(k==='cache')return[['p','M10 22Q10 12 24 12Q38 12 38 22V39H10Z','f'],['p','M10 22H38M24 12V22','o'],['p','M21 24H27V31H21Z','k']];
 if(k==='take')return[""")
rep("if(/^gate/.test(id))return['gate',{n:(+id.slice(4))+1}];if(s.pg)return['pilg'];","if(/^gate/.test(id))return['gate',{n:(+id.slice(4))+1}];if(s.cache)return['cache'];if(s.pg)return['pilg'];")
rep(" ['Carry work',[['take','',{},'Take it up'],['give','',{},'Hand it over']]],"," ['Carry work',[['take','',{},'Take it up'],['give','',{},'Hand it over']]],\n ['Caches',[['cache','',{},'A cache: walk to it to open it'],['cache','on',{},'Your bearing now']]],")
rep("own:'Marked',pilg:'Pilgrimage'};","own:'Marked',pilg:'Pilgrimage',cache:'Cache opened'};")
rep("rite:['relic',{grade:2}],pilg:['pilg']}[v.k]","rite:['relic',{grade:2}],pilg:['pilg'],cache:['cache']}[v.k]")
# ---- on the map, the radar and the camera
rep("for(const d of S.drops)want[d.id]=[d,'mk relic'+(S.active===d.id?' on':''),d.name];","for(const d of S.drops)want[d.id]=[d,'mk relic'+(S.active===d.id?' on':''),d.name];for(const c of S.caches||[])want[c.id]=[c,'mk'+(S.active===c.id?' on':''),'A cache'];")
rep(" for(const d of S.drops){const[a,b]=at(d);glyphOn(g,'relic',{grade:d.kind},a,b,full?(S.active===d.id?32:24):12,S.active===d.id?'on':'open')}",
" for(const d of S.drops){const[a,b]=at(d);glyphOn(g,'relic',{grade:d.kind},a,b,full?(S.active===d.id?32:24):12,S.active===d.id?'on':'open')}\n for(const d of S.caches||[]){const[a,b]=at(d);glyphOn(g,'cache',{},a,b,full?(S.active===d.id?32:24):12,S.active===d.id?'on':'open')}")
rep("...S.drops.map(s=>({s,d:dist(pos,s)})).filter(x=>x.d<500||x.s.id===S.active)]","...S.drops.map(s=>({s,d:dist(pos,s)})).filter(x=>x.d<500||x.s.id===S.active),...(S.caches||[]).map(s=>({s,d:dist(pos,s)})).filter(x=>x.d<500||x.s.id===S.active)]")
rep("""<h3 style="font-size:32px;margin-top:40px">Seals</h3>""","""${(S.caches||[]).length||cdayN()?`<h3>Caches near you</h3><p class="dim">${cdayN()} of 5 opened today.${cdayN()>=5?' More at 5 am.':''}</p>${(S.caches||[]).map(crow).join('')}`:''}
  <h3 style="font-size:32px;margin-top:40px">Seals</h3>""")
# ---- the engine wears dyes and draws coats' sleeves from the worn list
rep("const gear=Object.entries(worn||{}).map(([s,id])=>[s,GEAR[id]]).filter(x=>x[1]),","const gear=Object.entries(worn||{}).map(([s,v])=>{const[id,dy]=String(v).split(':');return[s,GEAR[id],dy]}).filter(x=>x[1]),")
rep("palOf=it=>{const q={...P};for(const k in it.pal||{})q[k]=hx3(it.pal[k]);return q};","palOf=(it,dy)=>{const q={...P};for(const k in it.pal||{})q[k]=hx3(it.pal[k]);if(dy&&it.main)for(const k of it.main)if(q[k])q[k]=dyeRGB(q[k],dy);return q};")
a=h.index('function avFrame(');b=h.index('const avBuf=')
seg=h[a:b].replace("for(const[s,it]of gear)","for(const[s,it,dy]of gear)").replace("palOf(it)","palOf(it,dy)")
seg=seg.replace("for(const sl of['body','cloak']){const it=GEAR[(worn||{})[sl]];if(!it||!it.sleeve)continue;const q=palOf(it,dy);","for(const sl of['body','cloak']){const e=gear.find(x=>x[0]===sl);if(!e||!e[1].sleeve)continue;const it=e[1],q=palOf(it,e[2]);")
assert "gear.find(x=>x[0]===sl)" in seg
h=h[:a]+seg+h[b:]
rep("function avDraw(cv,d,f){if(!AV||!cv)return;const N=AV.cell;if(avBuf.width!==N)avBuf.width=avBuf.height=N;avBuf.getContext('2d').putImageData(avFrame(walkerNow(),wardNow().worn,d,f),0,0);",
    "function avDraw(cv,d,f,worn){if(!AV||!cv)return;const N=AV.cell;if(avBuf.width!==N)avBuf.width=avBuf.height=N;avBuf.getContext('2d').putImageData(avFrame(walkerNow(),worn||wornNow(),d,f),0,0);")
rep("const p=$('wprev');if(p&&!$('read').hidden)avDraw(p,'fewb'[Math.floor(wT/16)%4],wStep?1+(wT%4):0)},125);",
    "const p=$('wprev');if(p&&!$('read').hidden)avDraw(p,'fewb'[Math.floor(wT/16)%4],wStep?1+(wT%4):0);const q=$('wnew');if(q&&!$('read').hidden)avDraw(q,'fewb'[Math.floor(wT/16)%4],1+(wT%4),{...wornNow(),[q.dataset.slot]:q.dataset.id+((wardNow().dye||{})[q.dataset.id]?':'+wardNow().dye[q.dataset.id]:'')})},125);")
# ---- the Character tab: worn ids, dyes, caches, the log
rep("async function avatarLoad(){try{AV=await(await fetch('avatar.json')).json();GEAR=Object.fromEntries((AV.items||[]).map(i=>[i.id,i]));",
    "async function avatarLoad(){try{AV=await(await fetch('avatar.json')).json();GEAR=Object.fromEntries((AV.items||[]).map(i=>[i.id,i]));waits();")
rep("const wardNow=()=>S.ward=S.ward||{have:{},worn:{}};","const wardNow=()=>S.ward=S.ward||{have:{},worn:{}};\nconst wornNow=()=>{const W=wardNow(),o={};for(const[s,id]of Object.entries(W.worn||{}))if(id)o[s]=id+((W.dye||{})[id]?':'+W.dye[id]:'');return o};")
rep("""Found ${v.n>1?v.n+' times, first ':''}${esc(dayName(v.d))}</small>""","""Found ${v.n>1?v.n+' times, first ':''}${esc(dayName(v.d))}${(W.dye||{})[it.id]?'. Dyed '+DYE.find(x=>x[0]===W.dye[it.id])[1].toLowerCase():''}</small>""")
rep("""${it?`<button data-wear="" data-slot="${slot}" style="width:100%;margin-bottom:10px">Take it off</button>`:''}${wardRows(slot)}`,'Done');avDraw($('wprev'),'f',0)}""",
    """${it?`<button data-wear="" data-slot="${slot}" style="width:100%;margin-bottom:10px">Take it off</button>`:''}${it?dyeRow(it):''}<h3>Found for this slot</h3>${wardRows(slot)}`,'Done');avDraw($('wprev'),'f',0)}""")
rep("""<h3>Wardrobe</h3><p class="dim">${have?have+' of '+known+' pieces found.':'Nothing found yet.'}""","""${cacheBox()}
 <h3>Wardrobe</h3><p class="dim">${have?have+' of '+((AV.catalog||{}).tiers||[]).reduce((a,b)=>a+b,0)+' pieces found.':'Nothing found yet.'}""")
rep("""<td>${Object.keys(W.have).filter(k=>GEAR[k]&&(GEAR[k].tier||0)===i).length} found</td>""","""<td>${Object.keys(W.have).filter(k=>GEAR[k]&&(GEAR[k].tier||0)===i).length} of ${CAT_N()[i]}</td>""")
rep("case'wlook':readLook();break;","case'wlook':readLook();break;case'wopen':openEarned();break;case'wlog':readLog();break;")
rep("}else if(d.wk){","}else if(d.dye!=null)dyeIt(d.dfor,d.dye);else if(d.logit)readLogIt(d.logit);else if(d.wk){")
# ---- the module itself, after the wardrobe rows
CODE=r"""
/* ---------- Caches. Gear for show, never for power.
   Walked caches lie on the map and open when you reach them: five a day. Earned caches are banked for first-time deeds and open three a day.
   Each roll is fixed when the cache is laid or banked. One cache in three holds gear, by the odds shown; the rest hold thread, which pays for dyes.
   Within a tier, pieces you have not found come first. A piece still being drawn keeps its cache sealed until the art arrives ---------- */
const CODDS=[1/4,1/16,1/64,1/256,1/1024,1/4096],DYECOST=[40,80,160,320,640,1280],CAT_N=()=>(AV&&AV.catalog&&AV.catalog.tiers)||[60,45,35,20,10,5];
const DYE=[['madder','Madder',4],['indigo','Indigo',222],['weld','Weld',50],['walnut','Walnut',null]];
const croll=r=>({x:r(),u:r(),th:6+Math.floor(r()*9)});
const ctier=x=>{let a=0;for(let i=5;i>=0;i--){a+=CODDS[i];if(x<a)return i}return -1};
const cdayN=()=>S.cday&&S.cday.d===dayKey()?S.cday.n:0,edayN=()=>S.eday&&S.eday.d===dayKey()?S.eday.n:0;
const thr=()=>((S.thr||{}).e||0)-((S.thr||{}).s||0),addThr=n=>{S.thr=S.thr||{e:0,s:0};S.thr.e+=n};
function dyeRGB([r,g,b],dy){const D=DYE.find(x=>x[0]===dy);if(!D)return[r,g,b];r/=255;g/=255;b/=255;const mx=Math.max(r,g,b),mn=Math.min(r,g,b);let h=0,s=0,l=(mx+mn)/2;
 if(mx!==mn){const d=mx-mn;s=l>.5?d/(2-mx-mn):d/(mx+mn);h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h*=60}
 if(D[2]==null){h=28;s=Math.min(s,.35)+.08;l*=.62}else{h=D[2];s=s<.12?.22:Math.min(.85,Math.max(.3,s*1.05))}
 const q=l<.5?l*(1+s):l+s-l*s,p=2*l-q,f=t=>{t=(t%360+360)%360/360;return t<1/6?p+(q-p)*6*t:t<.5?q:t<2/3?p+(q-p)*(2/3-t)*6:p};return[f(h+120),f(h),f(h-120)].map(v=>Math.round(v*255))}
function openRoll(c){const W=wardNow(),t=ctier(c.x);if(t<0){addThr(c.th);return{th:c.th}}
 const pool=Object.values(GEAR).filter(i=>(i.tier||0)===t),fresh=pool.filter(i=>!W.have[i.id]);
 if(fresh.length){const it=fresh[Math.min(fresh.length-1,Math.floor(c.u*fresh.length))];W.have[it.id]={n:1,d:dayKey()};return{it,t}}
 if(pool.length<CAT_N()[t]){S.wait=S.wait||[0,0,0,0,0,0];S.wait[t]++;return{wait:t}}
 const it=pool[Math.min(pool.length-1,Math.floor(c.u*pool.length))],b=DYECOST[t]/2;W.have[it.id].n++;addThr(b);return{it,t,dup:1,th:b}}
/* a cache sealed for a piece still being drawn opens when the art arrives */
function waits(){const w=S.wait;if(!w||!AV)return;let n=0;for(let t=0;t<6;t++)while(w[t]>0){const f=Object.values(GEAR).filter(i=>(i.tier||0)===t&&!wardNow().have[i.id]);if(!f.length)break;w[t]--;const it=f[Math.floor(Math.random()*f.length)];wardNow().have[it.id]={n:1,d:dayKey()};jot('cache',it.n,null,{t});n++}
 if(n){save();setTimeout(()=>toast(n===1?'A sealed cache has opened: its piece is drawn':n+' sealed caches have opened'),1500)}}
function bank(key,why){S.earned=S.earned||{};S.bank=S.bank||{};if(S.earned[key]||S.bank[key])return;S.bank[key]={d:dayKey(),why,...croll(Math.random)};clearTimeout(bank.t);bank.t=setTimeout(()=>toast('An earned cache is banked: '+why+'. Open it from the Character tab'),7400)}
const cjot=(res,why)=>jot('cache',res.it?res.it.n:res.wait!=null?'A sealed '+TIERS[res.wait][0].toLowerCase()+' cache':res.th+' thread',null,{t:res.it?res.t:res.wait,w:why||''});
const ctone=res=>res.it?[[523,659,784],[523,659,784,1047],[392,523,659,784,1047]][Math.min(2,res.t)]:[523,659];
function openWalked(t){near=null;if(cdayN()>=5){toast('Five caches opened today. More at 5 am');return}S.caches=(S.caches||[]).filter(c=>c.id!==t.id);S.cday={d:dayKey(),n:cdayN()+1};if(cdayN()>=5)S.caches=[];if(S.active===t.id)S.active=null;
 const res=openRoll(t);tone(...ctone(res));cjot(res,'walked');target();save();paint();readCache(res,'A cache on the road')}
function openEarned(){const b=Object.entries(S.bank||{}).sort((x,y)=>x[1].d<y[1].d?-1:1)[0];if(!b)return toast('No earned caches banked');if(edayN()>=3)return toast('Three earned caches opened today. More at 5 am');
 const[k,v]=b;delete S.bank[k];S.earned=S.earned||{};S.earned[k]=dayKey();S.eday={d:dayKey(),n:edayN()+1};const res=openRoll(v);tone(...ctone(res));cjot(res,v.why);save();if(cur==='walker')page('walker');readCache(res,'Earned: '+v.why)}
const SPOOL='<svg viewBox="0 0 48 48" fill="none" stroke="var(--paint)" stroke-width="2.2" aria-hidden="true"><path d="M12 8H36M12 40H36M15 8V40M33 8V40"/><path d="M15 14L33 18M15 20L33 24M15 26L33 30M15 32L33 36" stroke-width="1.6"/></svg>';
function readCache(res,head){const H=`<p class="dim">${esc(head)}</p>`;
 if(res.it){const it=res.it,[tn,od]=TIERS[it.tier||0],w=wardNow().worn[it.slot]===it.id;reader(`<div class="plinth small"><canvas id="wnew" data-id="${it.id}" data-slot="${it.slot}" width="48" height="48" aria-label="Your walker wearing ${esc(it.n)}"></canvas></div>${H}<h2>${esc(it.n)}</h2><p class="tline">${tn}, 1 in ${od.toLocaleString()} a cache. ${esc(it.set||'')}.</p><p class="lore">${esc(it.lore||'')}</p><p class="dim">${res.dup?'Found before. The copy is unpicked for '+res.th+' thread; you have '+thr()+'.':'New to your wardrobe.'}</p>${w?'':`<button data-wear="${it.id}" style="width:100%">Wear it</button>`}`,'Walk on');return}
 if(res.wait!=null){const[tn,od]=TIERS[res.wait];reader(`${H}<h2>A sealed cache</h2><p class="lore">${tn}, 1 in ${od.toLocaleString()}. Its piece is still being drawn. The cache is kept for you and opens by itself when the art arrives.</p>`,'Walk on');return}
 reader(`<div class="spool">${SPOOL}</div>${H}<h2>Thread</h2><p class="lore">${res.th} lengths of good thread. You have ${thr()}.</p><p class="dim">Thread pays for dyes. Open any slot on the Character tab to dye what you wear.</p>`,'Walk on')}
function cacheBox(){const b=Object.keys(S.bank||{}).length,e=3-edayN(),w=(S.wait||[]).reduce((a,x)=>a+x,0);
 return`<h3>Caches</h3><p class="dim">Walked caches lie on the map and open when you reach them: ${cdayN()} of 5 today. Earned caches come from first-time deeds: ${b?b+' banked':'none banked'}${b?', '+Math.max(0,e)+' can be opened today':''}.${w?' '+w+(w===1?' sealed cache waits':' sealed caches wait')+' for pieces still being drawn.':''} Thread: ${thr()}.</p>
 <div class="two"><button class="main" id="wopen"${b&&e>0?'':' disabled'}>Open an earned cache</button><button id="wlog">Collection log</button></div>`}
const crow=s=>{const d=pos?dist(pos,s):null;return`<button class="item" data-go="${esc(s.id)}"><span class="kg${S.active===s.id?' on':''}">${glyphSVG('cache')}</span><span><b>A cache</b><small>Walk to it to open it</small></span><span class="x">${d==null?'':say(d)}</span></button>`};
function dyeRow(it){const W=wardNow(),own=(W.dyes||{})[it.id]||[],now=(W.dye||{})[it.id]||'',cost=DYECOST[it.tier||0];
 return`<h3>Dyes</h3><p class="dim">Thread: ${thr()}. A dye for this piece costs ${cost} thread, once. After that it is yours to change back and forth.</p><div class="opts">${[['','Undyed'],...DYE].map(([k,n])=>`<button data-dye="${k}" data-dfor="${it.id}" aria-pressed="${now===k}">${n}${!k||own.includes(k)?'':', '+cost}</button>`).join('')}</div>`}
let dyePend='';function dyeIt(id,k){const it=GEAR[id];if(!it)return;const W=wardNow();W.dye=W.dye||{};W.dyes=W.dyes||{};const own=W.dyes[id]||[],cost=DYECOST[it.tier||0];
 if(k&&!own.includes(k)){if(thr()<cost){toast('Not enough thread: '+(cost-thr())+' more');return}if(dyePend!==id+k){dyePend=id+k;toast('Tap '+DYE.find(x=>x[0]===k)[1]+' again to dye it for '+cost+' thread');return}S.thr.s+=cost;W.dyes[id]=[...own,k];tone(523,659)}
 dyePend='';if(k)W.dye[id]=k;else delete W.dye[id];save();readSlot(it.slot);if(cur==='walker')page('walker')}
/* the collection log: each piece alone, cut from the walker wearing it. Pieces not yet found stand in shadow */
function pieceIcon(cv,it,got){const o={...walkerNow(),hair:'shaved',beard:'none'},A=avFrame(o,{},'f',0).data,B=avFrame(o,{[it.slot]:it.id},'f',0).data,N=AV.cell;let x0=N,y0=N,x1=-1,y1=-1;const m=new Uint8Array(N*N);
 for(let i=0;i<N*N;i++){const k=i*4;if(B[k+3]>200&&(A[k]!==B[k]||A[k+1]!==B[k+1]||A[k+2]!==B[k+2]||A[k+3]!==B[k+3])){m[i]=1;const x=i%N,y=(i/N)|0;x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}}
 const g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);if(x1<0)return;const w=x1-x0+1,h=y1-y0+1,s=Math.max(1,Math.floor(Math.min(cv.width/w,cv.height/h))),ox=Math.floor((cv.width-w*s)/2),oy=Math.floor((cv.height-h*s)/2),sh=hx3(C.idle||'#8E9C98');
 for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const i=y*N+x;if(!m[i])continue;const k=i*4;g.fillStyle=got?`rgb(${B[k]},${B[k+1]},${B[k+2]})`:`rgba(${sh[0]},${sh[1]},${sh[2]},.55)`;g.fillRect(ox+(x-x0)*s,oy+(y-y0)*s,s,s)}}
function readLog(){const W=wardNow(),A=AV.catalog||{sets:[]},items=Object.values(GEAR),tot=A.sets.reduce((a,s)=>a+s[1],0),have=items.filter(i=>W.have[i.id]).length;
 reader(`<h2>The collection log</h2><p class="dim">${have} of ${tot} pieces found. Shapes in shadow are drawn and waiting to be found. The rest of each set is still being drawn.</p>${A.sets.map(([n,c])=>{const l=items.filter(i=>i.set===n),k=l.filter(i=>W.have[i.id]).length;return`<h3>${esc(n)} <small class="dim">${k} of ${c}</small></h3><div class="clog">${l.map(i=>`<button class="ci${W.have[i.id]?' got':''}" data-logit="${i.id}" aria-label="${W.have[i.id]?esc(i.n):'Not yet found: '+TIERS[i.tier||0][0].toLowerCase()+' '+i.slot}"><canvas width="44" height="44" data-ic="${i.id}"></canvas></button>`).join('')}${c>l.length?`<span class="cmore">${c-l.length} still being drawn</span>`:''}</div>`}).join('')}`,'Done');
 document.querySelectorAll('#read canvas[data-ic]').forEach(c=>pieceIcon(c,GEAR[c.dataset.ic],!!W.have[c.dataset.ic]))}
function readLogIt(id){const it=GEAR[id],v=wardNow().have[id],[tn,od]=TIERS[it.tier||0],sl=WSLOT.find(s=>s[0]===it.slot)[1];
 if(!v){reader(`<div class="plinth small"><canvas width="44" height="44" id="licon" aria-hidden="true"></canvas></div><h2>Not yet found</h2><p class="tline">${tn}, 1 in ${od.toLocaleString()} a cache. ${sl}. ${esc(it.set||'')}.</p><button id="wlog" style="width:100%">Back to the log</button>`,'Done');pieceIcon($('licon'),it,false);return}
 reader(`<div class="plinth small"><canvas id="wnew" data-id="${it.id}" data-slot="${it.slot}" width="48" height="48" aria-label="Your walker wearing ${esc(it.n)}"></canvas></div><h2>${esc(it.n)}</h2><p class="tline">${tn}, 1 in ${od.toLocaleString()} a cache. ${sl}. ${esc(it.set||'')}.</p><p class="lore">${esc(it.lore||'')}</p><p class="dim">Found ${v.n>1?v.n+' times, first ':''}${esc(dayName(v.d))}.</p><div class="two"><button data-wear="${it.id}">${wardNow().worn[it.slot]===it.id?'Take it off':'Wear it'}</button><button id="wlog">Back to the log</button></div>`,'Done')}
"""
rep("const PICKS=()=>[","/*@caches*/\nconst PICKS=()=>[")
h=h.replace("/*@caches*/\n",CODE.lstrip('\n'))
# ---- styles
CSS=""".clog{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px;align-items:center}.ci{width:54px;height:54px;min-height:54px;padding:4px;border-radius:10px;background:color-mix(in srgb,var(--cpaper) 22%,transparent);display:grid;place-items:center}.ci.got{background:#EADFC4}.ci canvas{width:44px;height:44px;image-rendering:pixelated}.cmore{font-size:13px;color:var(--idle);padding:0 6px}.tline{font-size:15px;color:var(--paint);margin:4px 0}.spool{width:72px;height:72px;margin:8px auto}#licon{width:132px;height:132px;image-rendering:pixelated}
"""
i=h.index('</style>');h=h[:i]+CSS+h[i:]
open(F,'w').write(h);print('patched')
